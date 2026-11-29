# 复查：读各视频节点目录里的 report.json，列一张指标表、拼一张总览图，标出要人看的段。只读，不重新生成。
# 两个阶段都会用：生成之后（report.json 是原片自检版，stage = raw，人带着这张表去 dashboard 批）；
# 批准之后抠像完（stage = keyed，standing-video-finish 再跑一遍，只提示不拦）。
#
# 用法（从项目根跑）：
#   python -I review.py --plan <plan.json> [--out <总览图.png>] [--json <review.json>] [--no-sheet] [--only <立绘键,…>]
# 判定（自动指标只做初筛，最后要人看预览）：
#   红  末帧与立绘不够像（末帧是游戏里停住的画面：颜色平均差 > 14 / 交并比 < 0.96 / 人物高度差 > 1.5% / 脚底线差 > 3 px）
#       / 首帧残余错位 > 1.5 px（人物整体漂了）/ 任一帧贴到画布边 / 途中脚底比首尾两头都低 20 px 以上
#   看  结尾还在动（末 3 帧平均帧间差 > 4）/ 首帧残余错位 > 0.5 px / 头顶起伏大 / 内容离画布边不到 8 px / 途中腾空 > 6 px / 对齐口径是 eye（举手立绘）
#       / 原片自检阶段末帧色差离门槛不到 2 级（见 RAW_EST_TOL）
# report.json 有三种结构：原片自检版（stage = raw）、抠像版（stage = keyed，或没有 stage 但有 fidelity / shift / flags）、
# 2026-11-29 之前做过回贴的旧版（lock 段）。都认。
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402
import metrics  # noqa: E402

BG = (111, 118, 128)
# 末帧「够像立绘」的门槛，与抠像时的提示（metrics.endpoint_checks）是同一个常量
LAST_LIKE = metrics.LAST_LIKE
# 原片自检不去做溢色，末帧色差是估计值。去溢色只改绿通道（把超过阈值的绿压低），所以估计值与抠像版的差是单向来源的：
# 实测 23 段在 −1.8 ~ +0.3 之间。估计值可能比真值低近 2 级，离门槛不到这么多时不记 OK、记「看」。
RAW_EST_TOL = 2.0


def _font(size):
    for p in ("C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _endpoints(rep):
    """report.json 里首尾帧与给定端点图的差距。返回 (第 0 帧的量, 末帧的量, 首帧残余错位 px, 提示列表, 是否做过回贴)。"""
    fid = rep.get("fidelity")
    if isinstance(fid, dict) and ("first" in fid or "last" in fid):
        return fid.get("first") or {}, fid.get("last") or {}, (rep.get("shift") or {}).get("residual_px"), \
            list(rep.get("flags") or []), False
    lock = rep.get("lock") or {}                    # 2026-11-29 之前做过回贴的段
    f = lock.get("fidelity") or {}
    return f.get("first_vs_ref") or {}, f.get("last_vs_ref") or {}, lock.get("first_residual_px"), \
        list(lock.get("flags") or []), True


def _last_unlike(last):
    """末帧与立绘够不够像（颜色平均差 / 交并比 / 高度比 / 脚底线）。"""
    return (last.get("rgb_mean") is None or last["rgb_mean"] > LAST_LIKE[0] or (last.get("iou") or 0) < LAST_LIKE[1]
            or abs((last.get("h_ratio") or 0) - 1.0) > LAST_LIKE[2] or abs(last.get("feet_dy") or 0) > LAST_LIKE[3])


def judge(c, root):
    """返回 (级别, 指标 dict, 提示列表)。级别：none（还没做）/ ok / look / red。"""
    od = common.abs_path(root, c["out_dir"]) if c.get("out_dir") else None
    rep = common.load_json(os.path.join(od, "report.json")) if od else None
    run = common.load_json(os.path.join(od, "run.json")) if od else None
    if not rep or not run:
        return "none", {}, []
    if not isinstance(rep.get("fidelity"), dict) and not rep.get("lock"):
        return "none", {}, []          # 既没有首尾帧还原度也没有回贴记录：这一段的原片自检 / 抠像还没做完
    first, last, residual, flags, rebuilt = _endpoints(rep)
    det = rep.get("frames_detail") or []
    W, H = rep.get("canvas") or [0, 0]
    bb = [d["bbox"] for d in det if d.get("bbox")]
    m = {"run": run.get("run"), "frames": rep.get("frames"), "exec_seconds": (rep.get("generation") or {}).get("exec_seconds"),
         "stage": rep.get("stage") or ("keyed" if not rebuilt else "locked"),
         "mode": (rep.get("align") or {}).get("mode"), "ratio": (rep.get("align") or {}).get("ratio"),
         "last_rgb_mean": last.get("rgb_mean"), "last_iou": last.get("iou"), "last_h_ratio": last.get("h_ratio"),
         "last_feet_dy": last.get("feet_dy"),
         "first_rgb_mean": first.get("rgb_mean"), "first_iou": first.get("iou"),
         "residual": residual, "tail": (rep.get("motion") or {}).get("tail_mean"),
         "bottom": (rep.get("motion") or {}).get("bottom_y_min_max"), "top": (rep.get("motion") or {}).get("top_y_min_max"),
         "rebuilt": rebuilt,                   # 这一段是 2026-11-29 之前做过回贴的版本
         "edge": None, "flags": flags}
    if bb and W and H:
        e = {"top": min(b[1] for b in bb), "left": min(b[0] for b in bb), "right": W - 1 - max(b[2] for b in bb),
             "bottom": H - 1 - max(b[3] for b in bb)}
        m["edge"] = e
    hints = list(m["flags"])
    red = False
    if _last_unlike(last):
        red = True
        if not any("末帧" in h for h in hints):
            hints.append("末帧与立绘不够像（颜色平均差 %s、交并比 %s、高度比 %s、脚底差 %s px）" % (
                last.get("rgb_mean"), last.get("iou"), last.get("h_ratio"), last.get("feet_dy")))
    if (m["residual"] or 0) > 1.5:
        red = True
    if m["edge"] and min(m["edge"].values()) <= 0:
        hints.append("贴到画布边 %s" % m["edge"])
        red = True
    elif m["edge"] and min(m["edge"].values()) < 8:
        hints.append("内容离画布边最近只有 %d px（没贴边，但余量很小）" % min(m["edge"].values()))
    # 脚底：首帧（锚点站姿）和末帧（立绘自己的站姿）的脚底线本来就可能不同（踮脚、重心换边），
    # 所以只看「途中有没有超出两头确定的范围」：比两头都低 = 下沉（人物整体漂了，要重出）；比两头都高 = 腾空（小跳，看情况）。
    if m["edge"] is not None and len(det) >= 2 and det[0].get("bbox") and det[-1].get("bbox"):
        b0, bn = det[0]["bbox"][3], det[-1]["bbox"][3]
        sink = max(0, m["bottom"][1] - max(b0, bn))
        hop = max(0, min(b0, bn) - m["bottom"][0])
        m["feet_sink_px"], m["feet_hop_px"], m["feet_stance_diff_px"] = sink, hop, abs(b0 - bn)
        if sink > 20:
            hints.append("途中脚底比两头低 %d px" % sink)
            red = True
        if hop > 6:
            hints.append("途中腾空 %d px（小跳）" % hop)
        if abs(b0 - bn) > 6:
            hints.append("锚点与立绘的脚底线差 %d px（立绘自己的站姿）" % abs(b0 - bn))
    if (m["tail"] or 0) > common.DEFAULTS["tail_limit"]:
        hints.append("结尾还在动 %.2f" % m["tail"])
    if (m["stage"] == "raw" and not red and last.get("rgb_mean") is not None
            and last["rgb_mean"] > LAST_LIKE[0] - RAW_EST_TOL):
        hints.append("末帧色差估计 %s，离门槛 %.0f 不到 %.0f（估计值不做去溢色，误差约 ±%.0f）" % (
            last["rgb_mean"], LAST_LIKE[0], RAW_EST_TOL, RAW_EST_TOL))
    if 0.5 < (m["residual"] or 0) <= 1.5 and not any("首帧残余错位" in h or "错位相差" in h for h in hints):
        hints.append("首帧残余错位 %.2f px" % m["residual"])
    if m["top"] and m["top"][1] - m["top"][0] > 120 and not (
            m["edge"] is not None and len(det) >= 2 and det[0].get("bbox") and det[-1].get("bbox")
            and abs(det[0]["bbox"][1] - det[-1]["bbox"][1]) > 120):
        hints.append("头顶起伏 %d px" % (m["top"][1] - m["top"][0]))
    if m["mode"] == "eye":
        hints.append("举手立绘，用的是眼到脚底等长")
    level = "red" if red else ("look" if hints else "ok")
    return level, m, hints


def note(m):
    """不影响判定的标注：这一段的数字来自哪一步。原片自检（批准之前）的色差是估计值；回贴版是 2026-11-29 之前的旧结构。"""
    if m.get("rebuilt"):
        return "（回贴版）"
    return "（原片自检，色差为估计值）" if m.get("stage") == "raw" else ""


def cmd_review(args, root):
    plan = common.load_json(args.plan)
    if not plan:
        raise SystemExit("读不到清单 %s" % args.plan)
    only = set(x.strip().lower() for x in args.only.split(",")) if args.only else None
    rows = []
    print("%-3s %-5s %-8s %-6s %-22s %-5s %-7s %-8s %-8s %-8s %-7s %-7s %-5s %s" % (
        "#", "判定", "角色", "变体", "运行名", "帧", "生成秒", "末帧色差", "交并比", "残余px", "脚底漂", "末3帧", "口径", "提示"))
    for i, c in enumerate(plan["clips"], 1):
        if only and c["key"].lower() not in only:
            continue
        level, m, hints = judge(c, root)
        if level == "none":
            continue
        rows.append((i, c, level, m, hints))
        print("%-3s %-5s %-8s %-6s %-22s %-5s %-7s %-8s %-8s %-8s %-7s %-7s %-5s %s" % (
            i, {"ok": "OK", "look": "看", "red": "红"}[level], c["who"], c["variant"], m["run"], m["frames"], m["exec_seconds"],
            m["last_rgb_mean"], m["last_iou"], m["residual"],
            (m["bottom"][1] - m["bottom"][0]) if m["bottom"] else "-", m["tail"], m["mode"] or "", note(m) + "；".join(hints)))
    n = {"ok": 0, "look": 0, "red": 0}
    for _, _, level, _, _ in rows:
        n[level] += 1
    print("\n共 %d 段：OK %d，要看 %d，标红 %d" % (len(rows), n["ok"], n["look"], n["red"]))
    if args.json:
        common.save_json(args.json, {c["key"]: {"level": level, "metrics": m, "hints": hints, "who": c["who"], "variant": c["variant"],
                                                 "out_dir": c["out_dir"], "video": c["video"]} for _, c, level, m, hints in rows})
        print("明细:", args.json)
    if args.no_sheet or not rows:
        return 0
    k, cw = 6, 200
    ch = int(round(cw * 1664 / 1024))
    font = _font(15)
    sheet = Image.new("RGB", (200 + k * cw, len(rows) * (ch + 26)), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for row, (i, c, level, m, hints) in enumerate(rows):
        y = row * (ch + 26)
        d.text((6, y + 4), "#%d %s %s  %s" % (i, c["who"], c["variant"], {"ok": "OK", "look": "要看", "red": "标红"}[level]),
               fill=(0, 0, 0), font=font)
        d.text((6, y + 24), "%s  %s 帧" % (m["run"], m["frames"]), fill=(90, 90, 90), font=font)
        d.text((6, y + 44), "；".join(hints)[:60], fill=(200, 30, 30) if level == "red" else (120, 90, 0), font=font)
        fdir = common.abs_path(root, c["out_dir"] + "/frames")
        files = common.frame_files(fdir)
        if not files:
            # 还没抠像（待审）的段：总览图用原片帧（绿底），照样能看出动作路径
            files = common.frame_files(common.abs_path(root, c["out_dir"] + "/raw/" + str(m["run"])))
        if not files:
            continue
        n_f = len(files)
        for j in range(k):
            idx = int(round(j * (n_f - 1) / (k - 1)))
            im = Image.open(files[idx]).convert("RGBA")
            bgim = Image.new("RGBA", im.size, BG + (255,))
            sheet.paste(Image.alpha_composite(bgim, im).convert("RGB").resize((cw, ch), Image.LANCZOS), (200 + j * cw, y + 4))
            d.text((200 + j * cw + 3, y + 6), "#%d" % idx, fill=(255, 255, 0), font=font)
    out = args.out or os.path.join(common.work_dir(root), "review.png")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    sheet.save(out)
    print("总览图:", out, sheet.size)
    return 0


def main():
    common.utf8_stdio()
    ap = argparse.ArgumentParser(description="立绘视频复查（原片自检版与抠像版的 report.json 都认）")
    ap.add_argument("--plan", required=True, help="清单 plan.json（graph.py show 写的；standing-video-finish 会为自己的范围另写一份）")
    ap.add_argument("--only", default=None)
    ap.add_argument("--out", default=None, help="总览图路径，默认 .tmp/char-stand-video/review.png")
    ap.add_argument("--json", default=None, help="把明细写成 JSON")
    ap.add_argument("--no-sheet", action="store_true")
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    root = common.project_root(args.root)
    return cmd_review(args, root)


if __name__ == "__main__":
    sys.exit(main())
