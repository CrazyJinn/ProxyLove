# -*- coding: utf-8 -*-
"""blend_run.py —— 驱动（系统 Python，不进 Blender）：查图导出 Scene 事实 → 拉起 Blender 跑 build / check → 平面图叠机位 →
拉起 Blender 渲染 → 写提示词 → 出图（i2i）并在成图上叠界面区；另报指纹与迁移标记。

用法（在 Asset 根下，用带 requests / PIL / neo4j 的解释器，Windows 上是 D:/python/python.exe）：
    python .claude/scripts/blend_run.py <步[,步…]> --loc <hexid> [--scene <hexid> …] [--out <数据根>] [--force] [--yes]
    步：build check plan render prompt i2i status view ；all = build,check,plan,render,prompt（不含 i2i）

    build   组装 <loc>/<loc>.blend；有 <loc>.svg 走平面图，没有走旧的总平面脚本 <loc>.build.py
    check   全部相机跑一遍读数与报警，写 <loc>/check.json（只有执行类的错是 FAIL）
    plan    平面图叠机位视锥 → <loc>/plan_cams.png（机位取自 check.json）；没有 svg 的地点跳过
    render  出 render.png + render_slots.png 与总览 preview.png；只出 check 结论不是 FAIL 的 Scene，--force 才出 FAIL 的
    prompt  写各 Scene 的 prompt.md；SceneLayer 已是 10 / 11 的不重写，--force 才重写
    i2i     付费出图：渲染图 + prompt.md → background.png + background_slots.png，指纹记进 <loc>.fp.json。
            必须用 --scene 点名机位；不带 --yes 只 dry-run（落提示词、打印命令、不调接口）；
            环境变量 SCENE_BG_NO_I2I=1 时带了 --yes 也只 dry-run
    status  逐机位报门禁结论、指纹（一致 / 变了 / 无记录）、参考图是否过期；列出还带迁移标记的 Spot
    view    在 Blender 界面里按机位看 3D（须用 --scene 点名一个机位）

- 数据根缺省是 07_场景美术/，--out 指到别处试跑。
- 图只读：Spot 与 Scene 的字段经 cypher_exec.py 取出，写 <loc>/<loc>.scenes.json，供 check 与 prompt 用。
- Blender 可执行文件取环境变量 BLENDER_EXE，没有则取项目根 settings.json 的 blender_path；代码里不写死路径。
- 出图脚本要 requests：用当前解释器跑，环境变量 OFOX_PYTHON 可以另指一个。
- stdout 里大写前缀开头的行给 agent 读。
"""
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from blend_rules import cli_scenes, default_root, slot_shapes  # noqa: E402

ASSET = SCRIPTS.parent.parent
SETTINGS = ASSET / "settings.json"
OFOX = SCRIPTS.parent / "skills" / "infra-image-generator" / "scripts" / "ofoxai_api.py"
FP_FILE, MIGRATED_MARK = "{}.fp.json", "# MIGRATED_FROM_ROOM_YML"
MARKERS = ("BLEND_", "CHECK_", "RENDER_", "BUILD_", "PLAN_", "BUILD_ERROR", "CHECK_ERROR", "RENDER_ERROR")
STEPS = ("build", "check", "plan", "render", "prompt", "i2i", "status", "view")


def settings():
    """项目根的 settings.json（不入 git，机器相关的路径都在那里）；文件不在就当空的。"""
    return json.loads(SETTINGS.read_text(encoding="utf-8")) if SETTINGS.is_file() else {}


def blender_exe():
    """环境变量 BLENDER_EXE 优先，其次 settings.json 的 blender_path；不设默认路径。"""
    exe = os.environ.get("BLENDER_EXE") or settings().get("blender_path")
    if not exe:
        sys.exit("没配 Blender 路径：在项目根 settings.json 里写 blender_path，或设环境变量 BLENDER_EXE")
    if not Path(exe).is_file():
        sys.exit(f"找不到 Blender：{exe}（查环境变量 BLENDER_EXE 与 settings.json 的 blender_path）")
    return exe


def export_scenes(loc, root):
    """只读查询：Location 下的 Spot 与 Scene 文字事实，写 <loc>.scenes.json。图上找不到这个 Location 就停。"""
    cypher = (
        "MATCH (l:Location {id:'%s'})-[:part_of]->(s:Spot) " % loc
        + "OPTIONAL MATCH (s)-[:realizes]->(sc:Scene) "
        + "OPTIONAL MATCH (sc)-[:has_layer]->(ly:SceneLayer {layer_type:'background'}) "
        + "RETURN s.id AS spot_id, s.name AS spot_name, s.dsl_path AS dsl_path, sc.id AS scene_id, sc.name AS scene_name, "
        + "sc.scene_type AS scene_type, sc.time_of_day AS tod, sc.vibe AS vibe, sc.deco AS deco, "
        + "sc.status AS scene_status, ly.status AS layer_status LIMIT 500"
    )
    p = subprocess.run([sys.executable, str(SCRIPTS / "cypher_exec.py"), "--stdin", "--json"],
                       input=cypher, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        sys.exit("查图失败：\n" + p.stdout + p.stderr)
    rows = [s for s in json.loads(p.stdout[p.stdout.index("["):]) if s.get("scene_id")]
    if not rows:
        sys.exit(f"图上找不到 Location {loc}，或它下面没有 Scene")
    out = {s["scene_id"]: s for s in rows}
    path = root / loc / f"{loc}.scenes.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def in_blender(script, *args, blend=None):
    """跑一份 Blender 内的脚本；只回显标记行，失败时回显末尾日志。"""
    cmd = [blender_exe(), "-b"] + ([str(blend)] if blend else []) + ["--python", str(SCRIPTS / script), "--", *map(str, args)]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    t = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    lines = (p.stdout + p.stderr).splitlines()
    shown = [ln for ln in lines if ln.startswith(MARKERS)]
    err = p.returncode or any(ln.endswith("_ERROR") or "_ERROR " in ln for ln in shown) or not shown
    for ln in shown:
        print(ln)
    if err:
        print("── Blender 日志末尾 ──")
        print("\n".join(lines[-25:]))
    print(f"[{script} {p.returncode} {time.time() - t:.1f}s]")
    return not err


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def load_fp(loc_dir):
    """指纹状态文件 <loc>.fp.json（不入库）：scenes 里每个机位一条，出图时记 fingerprint 与成图 sha1，批准时记 approved。"""
    return load_json(loc_dir / FP_FILE.format(loc_dir.name))


def save_json(path, data):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def ofox_python():
    """跑出图脚本的解释器：ofoxai_api.py 要 requests，当前解释器不一定有。"""
    cands = [os.environ.get("OFOX_PYTHON"), sys.executable]
    for exe in cands:
        if exe and Path(exe).is_file() and subprocess.run([exe, "-c", "import requests"], capture_output=True).returncode == 0:
            return exe
    sys.exit("当前解释器没有 requests：换一个解释器跑本脚本，或用环境变量 OFOX_PYTHON 指定")


def slots_overlay(src, dst):
    """成图上叠立绘三槽与对话框，给轻审看游戏里实际露出来的部分。形状表同渲染图的槽位图。"""
    from PIL import Image, ImageDraw

    img = Image.open(src).convert("RGB")
    w, h = img.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for x0, y0, x1, y1, color, alpha in slot_shapes(w, h):
        rgb = tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))
        draw.rectangle([x0, y0, x1 - 1, y1 - 1], fill=(*rgb, int(round(alpha * 255))))
    Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB").save(dst)


def run_i2i(loc, root, facts, only, yes):
    """出图：渲染图 + prompt.md → background.png，再叠界面区存 background_slots.png。只写数据根，不写图。"""
    if not only:
        sys.exit("i2i 要用 --scene 点名机位")
    blocked = os.environ.get("SCENE_BG_NO_I2I") == "1"
    real = yes and not blocked
    checked = {s["scene_id"]: s.get("fingerprint", "") for s in load_json(root / loc / "check.json").get("scenes", [])}
    for sid in only:
        f = facts.get(sid)
        if not f:
            print(f"I2I_ERROR {sid} 不在这个 Location 下")
            continue
        bg = root / loc / f["spot_id"] / sid / "background"
        if not (bg / "prompt.md").is_file() or not (bg / "render.png").is_file():
            print(f"I2I_ERROR {sid} 缺 prompt.md 或 render.png，先跑 all")
            continue
        cmd = [ofox_python(), str(OFOX), "submit", "--prompt-stdin", "--size", "1536x1024", "-o", str(bg / "background.png"),
               "--image", str(bg / "render.png")]
        if not real:
            print(f"I2I_PLAN {sid} " + subprocess.list2cmdline(cmd[1:]) + ("（SCENE_BG_NO_I2I，只 dry-run）" if blocked else ""))
            continue
        t = time.time()
        p = subprocess.run(cmd, input=(bg / "prompt.md").read_text(encoding="utf-8"), capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        res = (p.stdout.strip().splitlines() or [""])[-1]
        ok = p.returncode == 0 and "done" in res and (bg / "background.png").is_file()
        print(f"I2I_{'OK' if ok else 'ERROR'} {sid} rc={p.returncode} {time.time() - t:.0f}s {res[:160]}")
        if not ok:
            print(f"I2I_ERROR {sid} {(p.stdout + p.stderr)[-500:]}")
            continue
        slots_overlay(bg / "background.png", bg / "background_slots.png")
        fp = load_fp(root / loc)
        fp.setdefault("scenes", {})[sid] = dict(
            fingerprint=checked.get(sid, ""), image_sha1=hashlib.sha1((bg / "background.png").read_bytes()).hexdigest(),
            generated_at=time.strftime("%Y-%m-%d %H:%M:%S"))
        save_json(root / loc / FP_FILE.format(loc), fp)


def spot_script(root, loc, spot_id):
    return root / loc / spot_id / f"{spot_id}.build.py"


def plan_cameras(scenes):
    """check.json 的 scenes → svg_plan.draw_plan 的 cameras：世界前向 (fx, fy) 换算成平面图的 rot（0 = 朝 +z，图纸上方）。"""
    cams = []
    for s in scenes:
        i = s.get("info") or {}
        if i.get("cam_xy") and i.get("fwd"):
            fx, fy = i["fwd"]
            cams.append(dict(level=i.get("level") or 1, name=s.get("name") or s.get("scene_id", ""), pos=(i["cam_xy"][0], -i["cam_xy"][1]),
                             rot=math.degrees(math.atan2(fx, -fy)), fov=i.get("fov") or 60.0))
    return cams


def draw_plan_cams(loc, root):
    """平面图叠机位视锥：<loc>.svg + check.json 里各相机的世界坐标与朝向 → <loc>/plan_cams.png。

    自检循环里 agent 看的两张图之一（另一张是 render_slots.png）：机位落在哪个房间、朝哪面墙，一眼看全。
    """
    svg = root / loc / f"{loc}.svg"
    if not svg.is_file():
        print(f"PLAN_SKIP {loc} 没有 {svg.name}（旧总平面脚本的地点）")
        return None
    import svg_plan

    plan = svg_plan.load(svg)
    cams = plan_cameras(load_json(root / loc / "check.json").get("scenes", []))
    out = root / loc / "plan_cams.png"
    svg_plan.draw_plan(plan, out, cameras=cams)
    print(f"PLAN_OK {out} 机位 {len(cams)}")
    return out


def migrated(root, loc, spot_id):
    p = spot_script(root, loc, spot_id)
    return p.is_file() and p.read_text(encoding="utf-8").lstrip().startswith(MIGRATED_MARK)


def run_status(loc, root, facts):
    """逐机位一行：门禁结论、指纹状态、参考图新不新、图层状态、Spot 还带不带迁移标记。"""
    loc_dir = root / loc
    checked = {s["scene_id"]: s for s in load_json(loc_dir / "check.json").get("scenes", [])}
    fp = load_fp(loc_dir).get("scenes", {})
    blend = loc_dir / f"{loc}.blend"
    marks, tally = {}, {}
    for sid, f in facts.items():
        res = checked.get(sid)
        appr = fp.get(sid, {}).get("approved")
        if appr:
            fps = "FP_OK" if appr.get("fingerprint") and appr["fingerprint"] == res.get("fingerprint") else "FP_DIFF"
        elif f.get("layer_status") in (10, 11):
            fps = "FP_NONE"
        else:
            fps = "FP_NA"
        render = loc_dir / f["spot_id"] / sid / "background" / "render.png"
        rs = "missing" if not render.is_file() else \
            "stale" if blend.is_file() and render.stat().st_mtime < blend.stat().st_mtime else "fresh"
        mg = marks.setdefault(f["spot_id"], migrated(root, loc, f["spot_id"]))
        key = (res or {}).get("status", "NOCHECK")
        tally[key] = tally.get(key, 0) + 1
        print(f"STATUS {sid} {f.get('scene_name', '')} gate={key} {fps} render={rs} layer={f.get('layer_status')} "
              f"spot={f['spot_id']} migrated={int(mg)}")
    for spot_id, mg in marks.items():
        if mg:
            print(f"MIGRATED_SPOT {spot_id}")
    print("STATUS_DONE 机位 " + " ".join(f"{k} {v}" for k, v in sorted(tally.items()))
          + f" 迁移标记 {sum(marks.values())}/{len(marks)}")


def open_view(loc, root, facts, only):
    """在 Blender 界面里打开 blend 并切到某个 Scene 的 3D 视图；不点名机位就列出可选的。"""
    blend = root / loc / f"{loc}.blend"
    if not blend.is_file():
        sys.exit("还没有 blend，先跑 build")
    if len(only) != 1:
        for sid, f in facts.items():
            print(f"VIEW_SCENE {sid} {f.get('scene_name', '')}")
        sys.exit("view 需要用 --scene <hexid> 点名一个机位" if facts else "view 需要用 --scene <hexid> 点名一个机位")
    subprocess.Popen([blender_exe(), str(blend), "--python", str(SCRIPTS / "blend_view.py"), "--", "--scene", only[0]])
    print(f"VIEW_LAUNCHED {only[0]} {facts.get(only[0], {}).get('scene_name', '')}")


def main():
    a = sys.argv[1:]

    def val(k, d=None):
        return a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else d

    loc = val("--loc")
    if not loc:
        sys.exit(__doc__)
    steps = a[0] if a and not a[0].startswith("--") else "all"
    todo = {"build", "check", "plan", "render", "prompt"} if steps == "all" else set(steps.split(","))
    bad = todo - set(STEPS)
    if bad:
        sys.exit(f"不认识的步：{sorted(bad)}\n{__doc__}")
    only, root = cli_scenes(), Path(val("--out") or default_root()).resolve()   # 绝对路径：Blender 里工作目录未必同这里
    facts = export_scenes(loc, root)
    if "view" in todo:
        open_view(loc, root, facts, only)
        return
    blend = root / loc / f"{loc}.blend"
    if todo & {"build", "check", "plan", "render", "prompt"} and not any((root / loc / f"{loc}{e}").is_file() for e in (".svg", ".build.py")):
        sys.exit(f"找不到平面图 {root / loc / f'{loc}.svg'}，也没有总平面脚本 {root / loc / f'{loc}.build.py'}")
    if "build" in todo and not in_blender("blend_build.py", "--loc", loc, "--root", root):
        sys.exit(1)
    if todo & {"check", "render", "plan"} and not in_blender("blend_check.py", "--loc", loc, "--root", root, blend=blend):
        sys.exit(1)
    if "plan" in todo:
        draw_plan_cams(loc, root)
    if "render" in todo:
        res = load_json(root / loc / "check.json")["scenes"]

        def want(s):
            return (not only or s["scene_id"] in only) and (s["status"] != "FAIL" or "--force" in a)

        picked = [s for s in res if want(s)]
        if not picked:
            print("RENDER_SKIP 没有 check 不是 FAIL 的 Scene（--force 可强行出 FAIL 的）")
        elif not in_blender("blend_render.py", *[x for s in picked for x in ("--scene", s["scene_id"])], blend=blend):
            sys.exit(1)
    if "prompt" in todo:
        from prompt_i2i import write_prompts
        write_prompts(loc, root, only, "--force" in a)
    if "i2i" in todo:
        run_i2i(loc, root, facts, only, "--yes" in a)
    if "status" in todo:
        run_status(loc, root, facts)
    print(f"SCENES {len(facts)}")


if __name__ == "__main__":
    main()
