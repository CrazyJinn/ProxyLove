# 按 FL2VA 模板给每段立绘视频拼提示词，写进各自视频节点的产物目录（prompt.md）。
#
# 提示词里「末帧姿势」和「中间过程」是创作内容，由调用方（LLM）先写成一张表 motions.tsv：
#   <立绘键 hexid>\t<末帧姿势（英文）>\t<中间过程（英文，2–3 个按先后的小变化，不写时间）>\t[帧数，可省]
# 「人物与背景」「锚点姿势」「画风」「衣物」是每套着装一段，写在着装档案 outfits/<IllusDesign hexid>.json 的 profile 里。
# 这个脚本只做拼接和检查，不创作。
#
# 用法（从项目根跑）：
#   python -I gen_prompts.py --plan <plan.json> --motions <motions.tsv> [--outfits <目录>] [--frames 39] [--only <键,…>] [--dry-run]
# 不给 --dry-run 时写 <产物目录>/prompt.md（要求视频节点已建，清单里有 out_dir）。
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402

DEFAULT_STYLE = "a clean lineart flat-color cel-shaded anime illustration with hard-edged two-tone shading"

ALIGN = ("How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark "
         "of the target video; Picture 2 (from Shot 1) aligns with the {sec}-second mark of the target video.")
BODY = ("integrated_multimodal_description: [Shot 1] 2D-animated, {style}, drawn in exactly the style of <Picture 1>. "
        "{description} {She} starts in exactly the pose of <Picture 1>: {anchor_pose}. "
        "The camera holds a static shot for the entire video: no zoom, no pan, no movement of any kind. The character keeps "
        "exactly the same size and the same position in the frame, and {her} feet stay on the same spot. "
        "{path} Step by step {she} comes to rest in exactly the pose of <Picture 2>: {end_pose}. "
        "{Her} head, {her} expression and the way {her} body turns all move freely and naturally. {She} does not speak. "
        "The background stays the same flat solid {bgname} from the first frame to the last, with no shadow, no floor, no "
        "gradient and no vignette.")
SOUND = "overall_soundscape: Quiet room tone with the soft rustle of {fabric} as {she} moves. {She} says nothing."
MUSIC = "non_diegetic_music: N/A"

# 提示词里不该出现的词：写时间要求违背「让模型自己把动作做完」，锁头脸违背「不限制头部与朝向」
BANNED = ("second", "seconds", "quickly", "slowly", "within", "after a moment", "head still", "head does not move",
          "keep her head", "keep his head", "without moving her head", "without moving his head")


def seconds_str(frames, fps=24.0):
    s = frames / fps
    return "%.2f" % (int(s * 100 + 0.5) / 100.0)      # 39/24 = 1.625 → 1.63（别让浮点舍成 1.62）


def pronouns(subject):
    she = subject.strip().lower() or "she"
    if she == "he":
        return {"she": "he", "She": "He", "her": "his", "Her": "His"}
    return {"she": "she", "She": "She", "her": "her", "Her": "Her"}


def sent(s):
    """去掉首尾空白，句末没有标点就补一个句号——几段文字要首尾相接拼成一段，漏了标点两句会粘在一起。"""
    s = " ".join(str(s or "").split())
    return s if s.endswith((".", "!", "?")) else s + "."


def build(prof, motion, frames, key_color):
    p = dict(prof.get("profile") or {})
    pr = pronouns(p.get("subject", "she"))
    bg = common.parse_hex(key_color)
    bgname = ("green" if (bg[1] > 180 and bg[0] < 90 and bg[2] < 90)
              else "blue" if (bg[2] > 180 and bg[0] < 90 and bg[1] < 90)
              else "chroma-key %s" % key_color)
    fill = dict(pr)
    fill.update({"sec": seconds_str(frames), "style": p.get("style") or DEFAULT_STYLE,
                 "description": sent(p["description"]), "anchor_pose": sent(p["anchor_pose"]),
                 "path": sent(motion["path"]), "end_pose": sent(motion["end_pose"]),
                 "fabric": " ".join(str(p["fabric"] or "").split()), "bgname": bgname})
    text = ALIGN.format(**fill) + "\n\n" + BODY.format(**fill) + "\n\n" + SOUND.format(**fill) + "\n\n" + MUSIC + "\n"
    return text


def read_motions(path):
    rows, order = {}, []
    if not os.path.exists(path):
        raise SystemExit("找不到动作表 %s" % path)
    with open(path, encoding="utf-8") as f:
        for ln, line in enumerate(f, 1):
            line = line.rstrip("\n").rstrip("\r")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = [x.strip() for x in line.split("\t")]
            if len(parts) < 3:
                raise SystemExit("动作表第 %d 行不足 3 列（立绘键 / 末帧姿势 / 中间过程）" % ln)
            key = parts[0].lower()
            if key in rows:
                raise SystemExit("动作表第 %d 行的立绘键 %s 重复" % (ln, key))
            rows[key] = {"end_pose": parts[1], "path": parts[2], "frames": int(parts[3]) if len(parts) > 3 and parts[3] else None}
            order.append(key)
    return rows


def main():
    common.utf8_stdio()
    ap = argparse.ArgumentParser(description="按 FL2VA 模板拼立绘视频提示词")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--motions", required=True, help="动作表 TSV：立绘键 / 末帧姿势 / 中间过程")
    ap.add_argument("--outfits", default=None, help="着装档案目录，默认 .cache/char-stand-video/outfits")
    ap.add_argument("--frames", type=int, default=39)
    ap.add_argument("--only", default=None, help="只处理这些立绘键（逗号分隔）")
    ap.add_argument("--dry-run", action="store_true", help="只检查和打印，不写文件")
    ap.add_argument("--print", action="store_true", help="把每份提示词全文打出来")
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    root = common.project_root(args.root)
    plan = common.load_json(args.plan)
    if not plan:
        raise SystemExit("读不到清单 %s" % args.plan)
    motions = read_motions(common.abs_path(root, args.motions))
    outfits_dir = args.outfits or os.path.join(common.work_dir(root), "outfits")
    only = set(x.strip().lower() for x in args.only.split(",")) if args.only else None
    problems, written = [], 0
    for c in plan["clips"]:
        key = c["key"].lower()
        if only and key not in only:
            continue
        if c["status"] != 11:
            continue
        tag = "%s %s（%s）" % (c["who"], c["variant"], key)
        m = motions.get(key)
        if not m:
            problems.append("%s：动作表里没有这一行" % tag)
            continue
        prof = common.load_json(os.path.join(outfits_dir, c["illus_hexid"] + ".json"))
        if not prof:
            problems.append("%s：缺着装档案 %s.json（先跑 anchor.py check --plan）" % (tag, c["illus_hexid"]))
            continue
        p = prof.get("profile") or {}
        miss = [k for k in ("description", "anchor_pose", "fabric") if not (p.get(k) or "").strip()]
        if miss:
            problems.append("%s：着装档案 %s.json 的 profile 还缺 %s" % (tag, c["illus_hexid"], ", ".join(miss)))
            continue
        frames = m["frames"] or args.frames
        text = build(prof, m, frames, prof.get("key", {}).get("color", common.DEFAULTS["bg"]))
        low = text.lower()
        hit = [w for w in BANNED if w in low.replace("  ", " ")]
        # 对齐声明里的「…-second mark」是官方句式，不算时间要求
        hit = [w for w in hit if not (w in ("second", "seconds") and low.count(w) == low.count("-second mark"))]
        if hit:
            problems.append("%s：提示词里有不该出现的词 %s" % (tag, hit))
        print("%-28s %d 帧 %s 秒，%d 字符%s" % (tag, frames, seconds_str(frames), len(text), "" if not hit else "  ← 有问题"))
        if args.print:
            print("-" * 100)
            print(text)
            print("-" * 100)
        if not args.dry_run:
            if not c.get("out_dir"):
                problems.append("%s：清单里没有产物目录（视频节点还没建？先跑 graph.py create / show）" % tag)
                continue
            dst = common.abs_path(root, c["out_dir"] + "/prompt.md")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            written += 1
    unused = [k for k in motions if not any(c["key"].lower() == k for c in plan["clips"])]
    if unused:
        print("提醒：动作表里这些立绘键不在清单里: %s" % ", ".join(unused))
    for p in problems:
        print("!! " + p)
    if not args.dry_run:
        print("已写 %d 份提示词" % written)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
