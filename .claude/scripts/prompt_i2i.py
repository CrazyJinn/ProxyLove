# -*- coding: utf-8 -*-
"""prompt_i2i.py —— i2i 的提示词，脚本拼接，不经 LLM。

用法（一般经 blend_run.py 的 prompt 步）：
    python .claude/scripts/prompt_i2i.py --loc <hexid> [--scene <hexid> …] [--out <数据根>] [--force]
    <数据根>/<loc>/<spot>/<scene>/background/prompt.md    短模板 + 色块对照（画面哪个位置是什么物件）
读 <loc>/<loc>.scenes.json（图上 Scene 文字）、<loc>/check.json（画内物件与开口，含实际露出的面积）、
00_init/美术风格.md 的风格收尾串。用途前缀与风格收尾串取自 slice_scenes，与旧链同源。
色块图本身不说明谁是谁：物件身份靠提示词里的色块对照带给出图模型，出图只给这一张渲染图作参考。
SceneLayer 已是 10 / 11 的机位不重写——那份提示词属于已经审过的那张图；--force 才重写。
"""
import json
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from blend_rules import cli_arg, cli_scenes, default_root, mapping_line  # noqa: E402
from slice_scenes import USE_PREFIX, style_tail  # noqa: E402

PROTECTED = (10, 11)      # SceneLayer 的状态：待审、已批

TEMPLATE = (
    "{prefix}\n\n"
    "以参考图的机位、透视、家具位置与明暗关系为准：不改构图、不增减大件、不移动相机。\n"
    "{mapping}时段：{tod}。氛围：{vibe}。\n"
    "{deco}"
    "{tail}，图面无描述性文字。\n"
)


def write_prompts(loc, root=None, only=(), force=False):
    """给 Location 下每个 Scene 写 prompt.md，返回写了的路径。

    写进正式目录时，已有 SceneLayer 是 10 / 11 的机位跳过（那份提示词属于已经审过的那张图），force 才重写；
    数据根指到别处（试跑）时不受这个限制。
    """
    root = Path(root or default_root()).resolve()
    formal = root == default_root().resolve()
    facts = json.loads((root / loc / f"{loc}.scenes.json").read_text(encoding="utf-8"))
    ck = root / loc / "check.json"
    checked = {s["scene_id"]: s for s in json.loads(ck.read_text(encoding="utf-8"))["scenes"]} if ck.is_file() else {}
    tail, out = style_tail(), []
    for sid, f in facts.items():
        if only and sid not in only:
            continue
        if formal and not force and f.get("layer_status") in PROTECTED:
            print(f"PROMPT_SKIP {sid} SceneLayer 已是 {f['layer_status']}，提示词属于那张图，不重写")
            continue
        res, bg = checked.get(sid), root / loc / f["spot_id"] / sid / "background"
        bg.mkdir(parents=True, exist_ok=True)
        text = TEMPLATE.format(prefix=USE_PREFIX.get(f.get("scene_type") or "dialogue", USE_PREFIX["dialogue"]),
                               tod=f.get("tod") or "未指定", vibe=f.get("vibe") or "以参考图为准",
                               deco=f"陈设：{f['deco']}。\n" if f.get("deco") else "", tail=tail,
                               mapping=mapping_line(res) if res else "")
        (bg / "prompt.md").write_text(text, encoding="utf-8")
        out.append(bg / "prompt.md")
        print(f"PROMPT_OK {sid}")
    return out


if __name__ == "__main__":
    loc = cli_arg("--loc")
    if not loc:
        sys.exit(__doc__)
    write_prompts(loc, cli_arg("--out") or None, cli_scenes(), bool(cli_arg("--force")))
