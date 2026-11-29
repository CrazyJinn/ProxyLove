"""指标：外接框、首尾帧还原度、整体错位、逐帧表、节点目录 report.json 的拼装。

原片自检（key_frames.py --raw-only，生成阶段在绿底原片上量）和抠像（key_frames.py，批准后在成品帧上量）共用这一套，
所以两份 report.json 结构相同、数值可以直接对比，review.py 的判定也只用写一遍。

这里的度量函数是从 key_frames.py / batch_run.py 原样搬来的，搬的时候拿 23 段的旧 report.json 逐项对过值。
以后要改公式，同样先对旧值再改（踩过一次：把「除以透明度」照抄进来，色差凭空多了一级）。"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402

# 末帧「够像立绘」的门槛（颜色平均差 / 交并比 / 高度比偏差 / 脚底线差 px）。末帧是游戏里停住的画面，差太多说明这一段没落到立绘上。
# 只在这里定义一次：抠像时的提示（endpoint_checks）和复查表（review.py）用的是同一个门槛。
LAST_LIKE = (14.0, 0.96, 0.015, 3)


def bbox(a, thr=0.5):
    ys, xs = np.nonzero(a >= thr)
    if len(xs) == 0:
        return None
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


def _solid(rgba):
    """像素的颜色（0–1）。PNG 里存的就是非预乘的 RGBA，实心像素的颜色就是 RGB 本身，不要再除以透明度——
    除了会把手写透明像素的颜色放大，量出来的色差凭空多出一级。边缘的 alpha 两张图本来就不同，不进比较（见 fid）。"""
    return rgba[..., :3].astype(np.float32) / 255.0


def _box(mask):
    ys, xs = np.nonzero(mask)
    return (int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())) if len(xs) else None


def fid(cur, ref):
    """模型出的这一帧与端点合成图有多像：只比双方都实心的像素的颜色（三通道最大差，0–255），
    再比外形——实心范围的交并比、人物高度比、脚底线与左右中心。cur / ref 都是 uint8 RGBA。"""
    su, sr = cur[..., 3] > 127, ref[..., 3] > 127
    both = su & sr
    out = {"rgb_mean": None, "rgb_p99": None, "iou": None, "h_ratio": None, "feet_dy": None, "cx_dx": None}
    if both.any():
        d = np.abs(_solid(cur) - _solid(ref)).max(axis=-1)[both] * 255.0
        out["rgb_mean"], out["rgb_p99"] = round(float(d.mean()), 3), round(float(np.percentile(d, 99)), 1)
    union = su | sr
    if union.any():
        out["iou"] = round(float(both.sum()) / float(union.sum()), 4)
    bu, br = _box(su), _box(sr)
    if bu and br:
        hu, hr = bu[0] - bu[1], br[0] - br[1]
        out["h_ratio"] = round(hu / hr, 4) if hr else None
        out["feet_dy"] = bu[1] - br[1]
        out["cx_dx"] = round(((bu[2] + bu[3]) / 2.0) - ((br[2] + br[3]) / 2.0), 1)
    return out


def endpoint_checks(ref_first, ref_last, first, last, max_shift=6.0, last_like=LAST_LIKE):
    """首尾帧相对给定端点图的差距（只量不改）。返回 (fidelity, 错位, 提示)。
    fidelity: {"first": 第 0 帧 vs 锚点合成图, "last": 末帧 vs 立绘合成图, 或 None}
    错位:    两头的整体平移各是多少（相位相关，亚像素），以及两者之差——差得多说明人物在片中整体漂了，该换种子。
    last_like: 末帧「够像立绘」的门槛（颜色平均差 / 交并比 / 高度比偏差 / 脚底线差 px）。"""
    out, shift, flags = {"first": None, "last": None}, {"last_dy_dx": [0.0, 0.0], "first_dy_dx": [0.0, 0.0], "residual_px": 0.0}, []

    def off(ref, frame, label):
        if ref is None or frame.shape != ref.shape:
            return None
        dy, dx = common.phase_shift(common.luma_pm(common.to_pm(ref)), common.luma_pm(common.to_pm(frame)))
        if math.hypot(dy, dx) > max_shift:      # 相位相关只在两张图本来就几乎重合时可信
            flags.append("%s与端点图的相位相关峰离原点 %.1f px，不可信，按不错位处理" % label)
            return 0.0, 0.0
        return dy, dx
    o_last = off(ref_last, last, "末帧")
    o_first = off(ref_first, first, "第 0 帧")
    if o_last is not None:
        shift["last_dy_dx"] = [round(o_last[0], 3), round(o_last[1], 3)]
    if o_first is not None:
        shift["first_dy_dx"] = [round(o_first[0], 3), round(o_first[1], 3)]
        ry, rx = o_first[0] + (o_last[0] if o_last else 0.0), o_first[1] + (o_last[1] if o_last else 0.0)
        shift["residual_px"] = round(float(math.hypot(ry, rx)), 3)
        if shift["residual_px"] > 1.5:
            flags.append("首尾两帧相对各自端点图的错位相差 %.2f px：人物整体漂了 → 换种子" % shift["residual_px"])
    if ref_first is not None and first.shape == ref_first.shape:
        out["first"] = fid(first, ref_first)
        if out["first"]["rgb_mean"] is not None and (out["first"]["rgb_mean"] > last_like[0] * 2 or (out["first"]["iou"] or 0) < 0.9):
            flags.append("第 0 帧与锚点合成图不够像（颜色平均差 %s、交并比 %s）" % (out["first"]["rgb_mean"], out["first"]["iou"]))
    if ref_last is not None and last.shape == ref_last.shape:
        f = out["last"] = fid(last, ref_last)
        bad = (f["rgb_mean"] is None or f["rgb_mean"] > last_like[0] or (f["iou"] or 0) < last_like[1]
               or abs((f["h_ratio"] or 0) - 1.0) > last_like[2] or abs(f["feet_dy"] or 0) > last_like[3])
        if bad:
            flags.append("末帧与立绘合成图不够像（颜色平均差 %s、交并比 %s、高度比 %s、脚底差 %s px；"
                         "门槛 %.0f / %.2f / ±%.1f%% / %d px）→ 换种子重出" % (
                             f["rgb_mean"], f["iou"], f["h_ratio"], f["feet_dy"], last_like[0], last_like[1], last_like[2] * 100, last_like[3]))
    return out, shift, flags


def frame_metrics(raws, keyed, first=None, last=None):
    """逐帧指标。raws / keyed 是等长的可迭代对象，每给一对：原片 RGB（uint8 (H, W, 3)）与带透明通道的图
    （uint8 RGBA——抠像后的成品帧，或原片近似抠像的结果）。
    帧间差只在「本帧或上一帧不是背景」的像素上算：不加这层掩码拿整帧算，差值会小一半，「结尾还在动」就看不出来。
    first / last 是喂给模型的首帧、末帧（键色底 PNG）的路径，量「这一帧离首尾多远」用。
    返回 (raws 列表, keyed 列表, 逐帧记录列表)。"""
    first = common.imread_rgba(first)[..., :3].astype(np.float32) if first else None
    last = common.imread_rgba(last)[..., :3].astype(np.float32) if last else None
    raws_l, keyed_l, info = [], [], []
    prev = None
    for i, (pr, pk) in enumerate(zip(raws, keyed)):
        rgb = pr if isinstance(pr, np.ndarray) else common.imread_rgba(pr)[..., :3]
        k = pk if isinstance(pk, np.ndarray) else common.imread_rgba(pk)
        a = k[..., 3].astype(np.float32) / 255.0
        raws_l.append(rgb)
        keyed_l.append(k)
        rec = {"i": i, "bbox": bbox(a),
               "semi_pct": round(100.0 * ((a > 0.0) & (a < 1.0)).mean(), 2)}
        cur = rgb.astype(np.float32)
        if prev is not None:
            m = (a > 0.05) | (prev[1] > 0.05)
            rec["diff_prev"] = round(float(np.abs(cur - prev[0])[m].mean()) if m.any() else 0.0, 2)
        for tag, ref in (("first", first), ("last", last)):
            if ref is not None and ref.shape == cur.shape:
                mse = float(((cur - ref) ** 2).mean())
                rec["psnr_vs_%s" % tag] = round(10 * np.log10(255.0 ** 2 / max(mse, 1e-9)), 2)
        prev = (cur, a)
        info.append(rec)
    return raws_l, keyed_l, info


def ranges(info):
    """整段里人物最高点、最低点、左右边缘的活动范围（取各帧不透明框的并）。"""
    bb = [r["bbox"] for r in info if r["bbox"]]
    if not bb:
        return {"top_y_min_max": None, "bottom_y_min_max": None, "left_x_min_max": None, "right_x_min_max": None}
    return {"top_y_min_max": [min(b[1] for b in bb), max(b[1] for b in bb)],
            "bottom_y_min_max": [min(b[3] for b in bb), max(b[3] for b in bb)],
            "left_x_min_max": [min(b[0] for b in bb), max(b[0] for b in bb)],
            "right_x_min_max": [min(b[2] for b in bb), max(b[2] for b in bb)]}


def contact_sheet(images, path, cols, cell, fps):
    """逐帧拼图，每格标帧号与时间。images 是 RGB uint8 列表（全部同尺寸）。"""
    h, w = images[0].shape[:2]
    cw = cell
    ch = int(round(cw * h / w))
    rows = -(-len(images) // cols)
    im = Image.new("RGB", (cols * cw, rows * ch), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for i, fr in enumerate(images):
        x, y = (i % cols) * cw, (i // cols) * ch
        im.paste(Image.fromarray(fr, "RGB").resize((cw, ch), Image.BILINEAR), (x, y))
        d.rectangle([x + 2, y + 2, x + 46, y + 18], fill=(0, 0, 0))
        d.text((x + 5, y + 3), "#%d %.2fs" % (i, i / fps), fill=(255, 255, 255))
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    im.save(path)


def build_node_report(stage, run, key_rep, align, generation):
    """视频节点目录里 report.json 的内容：一次后处理的报告 + 对齐记录 + 生成记录。
    stage 是 "raw"（原片自检，生成时写的）或 "keyed"（抠像后 standing-video-finish 写的）。"""
    return {"stage": stage, "run": run, "frames": key_rep.get("frames"), "fps": key_rep.get("fps"),
            "seconds": key_rep.get("seconds"), "canvas": key_rep.get("size"),
            "motion": {k: key_rep.get(k) for k in ("top_y_min_max", "bottom_y_min_max", "left_x_min_max", "right_x_min_max",
                                                   "diff_prev_total", "tail_mean", "key_color")},
            "key_params": key_rep.get("key_params"),
            "fidelity": key_rep.get("fidelity"), "shift": key_rep.get("shift"), "flags": key_rep.get("flags") or [],
            "align": {k: align.get(k) for k in (
                "mode", "mode_reason", "ratio", "k", "eye_x", "eye_y_stand", "eye_y_anchor", "anchor_margins")},
            "generation": generation or {}, "frames_detail": key_rep.get("frames_detail")}
