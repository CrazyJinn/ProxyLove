# -*- coding: utf-8 -*-
"""blend_build.py —— 按 Location 组装 blend：新建空场景 → 执行 <loc>.build.py → 依次执行各
<spot>/<spot>.build.py → 生成墙 → 存盘。每次全量重建，不增量。

在 Blender 内运行（经 blend_run.py 拉起，不用手敲）：
    blender -b --python blend_build.py -- --loc <hexid> [--root <数据根>]
数据根缺省是 07_场景美术/；产物 <root>/<loc>/<loc>.blend，不入库。
"""
import sys
from pathlib import Path

import bpy

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from blend_rules import cli_arg, default_root  # noqa: E402


def run_script(path: Path):
    """执行一份 build 脚本；脚本只依赖 blend_lib 与标准库。"""
    code = compile(path.read_text(encoding="utf-8"), str(path), "exec")
    exec(code, {"__name__": "__build__", "__file__": str(path)})


def main():
    loc = cli_arg("--loc")
    if not loc:
        raise SystemExit("需要 --loc <hexid>")
    ldir = Path(cli_arg("--root") or default_root()).resolve() / loc
    script = ldir / f"{loc}.build.py"
    if not script.is_file():
        raise SystemExit(f"找不到总平面脚本：{script}")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import blend_lib as L

    run_script(script)
    spots = sorted(p for p in ldir.glob("*/*.build.py") if p.name == f"{p.parent.name}.build.py")   # <spot>/<spot>.build.py
    for p in spots:
        run_script(p)
    L.flush()

    bpy.context.preferences.filepaths.save_version = 0
    out = ldir / f"{loc}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=False)
    print(f"BLEND_SAVED {out} spots={len(spots)} objects={len(bpy.data.objects)}")


main()
