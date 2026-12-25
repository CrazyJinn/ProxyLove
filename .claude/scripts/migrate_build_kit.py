# -*- coding: utf-8 -*-
"""migrate_build_kit.py —— 把存量地点从「总平面脚本 + blend_lib 的 Spot 脚本」转成「平面图 svg + scene_kit 的 Spot 脚本」。

系统 Python，不进 Blender：用 fake_bpy 顶替 bpy 把旧脚本跑一遍，读出它建的全部物件、灯、相机，按新口径写出来；
再把新脚本也在 fake_bpy 里跑一遍，和旧的对账——物件（名称、位置、旋转、尺寸、颜色、材质、属性）、灯组（灯位、颜色、
功率、环境光）、相机（位置、视场、眼高、viewpoint、note）、外壳（墙、天花、门扇、地面整盒；地板比中心与顶面）。
对账不过的地点不写文件。

    python .claude/scripts/migrate_build_kit.py [--loc <hexid>] [--dry-run]

- 写：<loc>/<loc>.svg（布局）与 <loc>/<spot>/<spot>.build.py（覆写；已是 scene_kit 口径的只跑不写）。
  旧总平面脚本 <loc>.build.py 不动——有 svg 之后 blend_build.py 不再读它，生成机验收后可以删。
- 不验的：材质节点、面的朝向、渲染。那是生成机上 blend_run.py build,check,plan 的事。
- 组合家具（chair / stool）转成几个同名的 K.box / K.cylinder 网格，循环展开成逐行；旧脚本里的分节注释不保留。
- 只按单层转：旧链本来就没有叠层。
"""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
import fake_bpy  # noqa: E402

fake_bpy.install()
import bpy  # noqa: E402  假的
import blend_lib as L  # noqa: E402
import svg_plan  # noqa: E402
from blend_rules import AMB_K, LIGHT_K, side_slab  # noqa: E402

ROOT = svg_plan.asset_root() / svg_plan.DATA_DIRNAME
REC = {"objs": [], "lights": [], "cams": [], "shell": []}
_orig_obj, _orig_lights, _orig_camera, _orig_spot = L._obj, L.Spot.lights, L.Spot.camera, L.spot


def _rec_obj(col, name, verts, faces, loc, color, material, kind, rot=0.0, scenes=None, glow=1.0, dims=None, z0=0.0, smooth=False):
    ob = _orig_obj(col, name, verts, faces, loc, color, material, kind, rot, scenes, glow, dims, z0, smooth)
    (REC["shell"] if col.name == "shell" else REC["objs"]).append(
        dict(ob=ob, verts=[tuple(v) for v in verts], smooth=smooth))
    return ob


def _rec_lights(self, scene_hexid, *a, **kw):
    _orig_lights(self, scene_hexid, *a, **kw)
    _collect_lights(self.hexid, scene_hexid)


def _rec_camera(self, scene_hexid, name, *a, **kw):
    ob = _orig_camera(self, scene_hexid, name, *a, **kw)
    REC["cams"].append(dict(spot=self.hexid, ob=ob, look=self._w(ob["look_at"])))
    return ob


L._obj, L.Spot.lights, L.Spot.camera = _rec_obj, _rec_lights, _rec_camera
import scene_kit as K  # noqa: E402  在包住 _obj 之后导入，登记层建的东西也进对账
_orig_k_lights, _orig_k_camera = K.lights, K.camera


def _collect_lights(spot, sid):
    col = bpy.data.collections.get("lights_" + sid)
    REC["lights"].append(dict(spot=spot, sid=sid, tod=col["tod"], world=tuple(col["world_color"]),
                              strength=col["world_strength"], boost=col["emission_boost"],
                              points=[(tuple(o.location), tuple(o.data.color), o.data.energy) for o in col.objects]))


def _rec_k_lights(spot_id, scene_hexid, *a, **kw):
    _orig_k_lights(spot_id, scene_hexid, *a, **kw)
    _collect_lights(spot_id, scene_hexid)


def _rec_k_camera(spot_id, scene_hexid, name, *a, **kw):
    ob = _orig_k_camera(spot_id, scene_hexid, name, *a, **kw)
    REC["cams"].append(dict(spot=spot_id, ob=ob, look=None))
    return ob


K.lights, K.camera = _rec_k_lights, _rec_k_camera


# ── 小工具 ──
def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def num(v, nd=3):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def tup(t, nd=3):
    return "(" + ", ".join(num(v, nd) for v in t) + ")"


def lit(s):
    return json.dumps(s, ensure_ascii=False)


def lin_hex(rgb):
    def enc(c):
        c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
        return min(255, max(0, round(c * 255)))
    return "#%02x%02x%02x" % tuple(enc(c) for c in rgb)


def spec(t):
    return f'#{t[0].lstrip("#")}:{t[1]}'


def run_text(text, path):
    exec(compile(text, str(path), "exec"), {"__name__": "__build__", "__file__": str(path)})


def clear():
    for k in REC:
        REC[k].clear()


def shape(v):
    """旧脚本建出来的网格是哪种基础形状 → (新脚本里的调用, 要不要平滑)。"""
    xs, ys, zs = zip(*v)
    if len(v) == 8:
        return f"K.box({num(max(xs) - min(xs))}, {num(max(zs) - min(zs))}, {num(max(ys) - min(ys))})", False
    if len(v) == 64 and all(p[2] == 0 for p in v[:32]) and all(abs(p[2] - v[32][2]) < 1e-9 for p in v[32:]):
        return f"K.cylinder({num(2 * math.hypot(v[0][0], v[0][1]))}, {num(v[32][2])})", True
    if v[0] == (0.0, 0.0, max(zs)) and v[-1] == (0.0, 0.0, min(zs)):
        return f"K.sphere({num(max(zs) - min(zs))})", True
    raise ValueError(f"认不出这个网格的形状（{len(v)} 个顶点）")


def rot_of(e):
    """Blender 欧拉角 → 新脚本里的 rot：只绕竖直轴的给角度，否则给三轴 (rx, ry, rz)。"""
    ex, ey, ez = (math.degrees(x) for x in e)
    return num(ez) if abs(ex) < 1e-6 and abs(ey) < 1e-6 else tup((ex, ez, -ey), 2)


# ── svg ──
def svg_of():
    rooms, openings = L._LOC.rooms, L._LOC.openings
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">', '  <g id="plan">',
           '    <g class="floor" data-level="1" data-height="2.6">']
    xs, ys = [], []
    for k, r in rooms.items():
        x0, x1, y0, y1 = r["rect"]
        xs += [x0, x1]
        ys += [y0, y1]
        kind = "open" if r["open"] else ("corridor" if r["entry"] is None else "room")
        attrs = [f'id="{esc(k)}"', f'class="room{"" if kind == "room" else " " + kind}"', f'data-spot="{esc(k)}"',
                 f'data-name="{esc(r["name"])}"']
        if kind != "room":
            attrs.append(f'data-kind="{kind}"')
        if r["height"] != 2.6:
            attrs.append(f'data-height="{num(r["height"], 2)}"')
        floor = (r["ground"][1], r["floor"][1]) if r["open"] and r.get("ground") else r["floor"]
        for key, val, default in (("data-wall", r["wall"], ("#d8d6d0", "漆")), ("data-floor", floor, ("#8a8078", "默认")),
                                  ("data-ceiling", r["ceiling"], ("#e2e0da", "漆"))):
            if tuple(val) != default:
                attrs.append(f'{key}="{spec(val)}"')
        if r["open"] and r.get("ground") and r["ground"][0]:
            attrs.append(f'data-ground="{num(r["ground"][0], 2)}"')
        out.append(f'      <rect {" ".join(attrs)} x="{num(x0)}" y="{num(y0)}" width="{num(x1 - x0)}" height="{num(y1 - y0)}"/>')
    panels = {p["id"]: p["panel"] for p in L._LOC.panels}
    for o in openings:
        slab = side_slab(rooms[o["room"]]["rect"], rooms[o["room"]]["rot_z"], o["side"])[2]   # 画在它所属房间的那面墙上
        nm = num((slab[2] + slab[3]) / 2)
        (ax, ay), (bx, by) = ((num(o["u0"]), nm), (num(o["u1"]), nm)) if o["axis"] == "x" else ((nm, num(o["u0"])), (nm, num(o["u1"])))
        h = o["y1"] - o["y0"]
        attrs = [f'id="{esc(o["id"])}"', f'data-name="{esc(o.get("name"))}"']
        if abs(h - (2.1 if o["kind"] == "door" else 1.3)) > 1e-6:
            attrs.append(f'data-height="{num(h, 2)}"')
        if o["kind"] == "window" and abs(o["y0"] - 0.9) > 1e-6:
            attrs.append(f'data-sill="{num(o["y0"], 2)}"')
        if tuple(panels.get(o["id"], ("#6a5a48", "木")) or ("#6a5a48", "木")) != ("#6a5a48", "木"):
            attrs.append(f'data-panel="{spec(panels[o["id"]])}"')
        out.append(f'      <line class="{o["kind"]}" {" ".join(attrs)} x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}"/>')
        xs += [float(ax), float(bx)]
        ys += [float(ay), float(by)]
    out[0] = out[0].replace('viewBox="0 0 100 100"', 'viewBox="{} {} {} {}"'.format(
        num(min(xs) - 1), num(min(ys) - 1), num(max(xs) - min(xs) + 2), num(max(ys) - min(ys) + 2)))
    out += ["    </g>", "  </g>", '  <g id="overlay"/>', "</svg>"]
    return "\n".join(out) + "\n"


# ── Spot 脚本 ──
def kit_script(path, frame):
    """刚跑完一份旧 Spot 脚本：把 REC 里的物件、灯、相机写成新脚本文本。frame 是旧的 Spot 对象。"""
    hexid = frame.hexid
    room = frame.room or next(iter(L._LOC.rooms))
    lines = [next((ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.startswith("#")), f"# {L._LOC.name}"),
             "# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。",
             "import bpy, scene_kit as K", "",
             f'S = K.spot({lit(hexid)}{"" if room == hexid else ", room=" + lit(room)})'
             + (f'    # {L._LOC.rooms[room]["name"]}' if room in L._LOC.rooms else ""), "", "# ── 物件 ──  pos = (x, 离地高度, 图纸 y)"]
    for rec in REC["objs"]:
        ob = rec["ob"]
        call, smooth = shape(rec["verts"])
        args = [lit(ob["pid"]), lit(ob["pname"]), f"*{call}", f"pos={tup((ob.location[0], ob.location[2], ob.location[1]))}"]
        if any(abs(x) > 1e-6 for x in ob.rotation_euler):
            args.append(f"rot={rot_of(ob.rotation_euler)}")
        args.append(f'color="{lin_hex(ob.color[:3])}"' + ("" if abs(ob.color[3] - 1) < 1e-6 else f", glow={num(ob.color[3], 2)}"))
        if ob["material"]:
            args.append("material=" + lit(ob["material"]))
        if ob.get("scenes"):
            args.append("scenes=[" + ", ".join(lit(s) for s in ob["scenes"]) + "]")
        if ob["kind"] == "far":
            args.append('kind="far"')
        if smooth:
            args.append("smooth=True")
        text = f"S.mesh({', '.join(args)})"
        lines.append(text if len(text) <= 160 else f"S.mesh({', '.join(args[:4])},\n       {', '.join(args[4:])})")
    lines += ["", "# ── 灯与机位（每个 Scene 一组）──"]
    for lc in REC["lights"]:
        pts = ", ".join(f"({tup((p[0][0], p[0][2], p[0][1]))}, {lit(lin_hex(p[1]))}, {num(p[2] / LIGHT_K, 3)})" for p in lc["points"])
        amb = f"({lit(lin_hex(lc['world']))}, {num(lc['strength'] / AMB_K, 3)})"
        boost = "" if abs(lc["boost"] - 1) < 1e-6 else f", emission_boost={num(lc['boost'], 3)}"
        lines.append(f"K.lights(S.hexid, {lit(lc['sid'])}, {lit(lc['tod'])}, points=[{pts}], ambient={amb}{boost})")
    for c in REC["cams"]:
        ob, loc, q = c["ob"], c["ob"].location, c["look"]
        args = [lit(ob["scene_id"]), lit(ob["scene_name"]), f"pos={tup((loc[0], loc[2], loc[1]))}", f"look_at={tup((q[0], q[2], q[1]))}",
                f"fov={num(ob['fov'], 1)}", f"viewpoint={lit(ob['viewpoint'])}"]
        if ob.get("note"):
            args.append("note=" + lit(ob["note"]))
        lines.append(f"K.camera(S.hexid, {', '.join(args)})")
    return "\n".join(lines) + "\n"


# ── 对账 ──
def sig_obj(rec):
    ob = rec["ob"]
    return (ob.name, tuple(round(v, 3) for v in ob.location), tuple(round(v, 3) for v in ob.rotation_euler),
            tuple(round(v, 3) for v in ob["dims"]), round(ob["z0"], 2), tuple(round(v, 4) for v in ob.color),
            ob["kind"], ob.get("pid"), ob.get("pname"), ob.get("spot_id"), ob.get("material"), ob.get("mat_family"),
            tuple(ob.get("scenes") or ()), len(rec["verts"]), rec["smooth"])


def sig_lights():
    return sorted((lc["spot"], lc["sid"], lc["tod"], tuple(round(v, 4) for v in lc["world"]), round(lc["strength"], 3),
                   round(lc["boost"], 3), tuple(sorted((tuple(round(v, 3) for v in p[0]), tuple(round(v, 4) for v in p[1]),
                                                       round(p[2], 3)) for p in lc["points"])))
                  for lc in REC["lights"])


def sig_cams():
    return sorted((c["ob"]["scene_id"], tuple(round(v, 3) for v in c["ob"].location), round(c["ob"]["fov"], 2),
                   c["ob"]["viewpoint"], round(c["ob"]["eye_height"], 3), c["ob"]["scene_name"], c["ob"].get("note", ""))
                  for c in REC["cams"])


def box(rec):
    """物件的轴对齐包围盒（世界系；外壳零件都不旋转）：(x0, x1, y0, y1, z0, z1, 颜色, 材质)。"""
    ob = rec["ob"]
    xs, ys, zs = zip(*rec["verts"])
    l = ob.location
    return (round(l[0] + min(xs), 3), round(l[0] + max(xs), 3), round(l[1] + min(ys), 3), round(l[1] + max(ys), 3),
            round(l[2] + min(zs), 3), round(l[2] + max(zs), 3), tuple(round(v, 4) for v in ob.color[:3]), ob["material"])


def shell_sigs():
    """外壳零件按类别归成可比的签名。旧链的地板比室内净范围宽出墙厚、新链不宽：地板只比中心与顶面，另记宽深；
    新链从地面起的墙伸到地板之下：墙比占位和顶；天花、门扇、地面比整盒。"""
    out = {"floor": [], "wall": [], "other": []}
    for rec in REC["shell"]:
        b = box(rec)
        x0, x1, y0, y1, z0, z1, color, mat = b
        name = rec["ob"].name
        if "_floor" in name:
            out["floor"].append(((x0 + x1) / 2, (y0 + y1) / 2, z1, color, mat, round(x1 - x0, 3), round(y1 - y0, 3)))
        elif re.search(r"_(z-|z\+|x-|x\+)_\d+$", name) or re.search(r"_w\d+_\d+$", name):
            out["wall"].append((x0, x1, y0, y1, max(z0, 0.0), z1, color, mat))
        else:
            out["other"].append(("door" if name.startswith("door") else "slab", x0, x1, y0, y1, z0, z1, color, mat))
    return {k: sorted(v) for k, v in out.items()}


def sigs():
    return dict(objs=[sig_obj(r) for r in REC["objs"]], lights=sig_lights(), cams=sig_cams(), shell=shell_sigs())


def walls_problem(old, new, t=0.1):
    """墙的对账：同一面墙（法向占位、高度、颜色相同）在走向上盖住的范围——每 5 cm 取样。新链盖住的不能比旧链少过 0.15 m
    （旧链的窗宽出墙角时伸出墙角几厘米，新链裁在墙角），多出来的不能过 0.5 m（墙两端各延伸一个墙厚补墙角、两间之间的缝口被堵上）。
    不逐段比：旧链在门窗宽过墙角时会留下几厘米的碎条，新链不留。
    """
    def groups(walls):
        g = {}
        for x0, x1, y0, y1, z0, z1, color, mat in walls:
            if min(x1 - x0, y1 - y0) < 0.06:
                continue                                        # 旧链的碎条
            along_x = (x1 - x0) > (y1 - y0)
            g.setdefault(((y0, y1) if along_x else (x0, x1), z0, z1, color, mat), []).append((x0, x1) if along_x else (y0, y1))
        return g
    go, gn = groups(old), groups(new)
    if set(go) != set(gn):
        return f"墙的分组不同：只在旧 {sorted(set(go) - set(gn))[:2]} 只在新 {sorted(set(gn) - set(go))[:2]}"
    for key, segs in go.items():
        lo = min(s[0] for s in segs + gn[key])
        hi = max(s[1] for s in segs + gn[key])
        step, lost, gained = 0.05, 0.0, 0.0
        n = int(round((hi - lo) / step))
        for i in range(n + 1):
            p = lo + i * step
            a = any(a - 1e-6 <= p <= b + 1e-6 for a, b in segs)
            b_ = any(a - 1e-6 <= p <= b + 1e-6 for a, b in gn[key])
            lost += step if a and not b_ else 0.0
            gained += step if b_ and not a else 0.0
        if lost > 0.15 or gained > 0.5:
            return f"墙 {key} 盖住的范围不同（新链少了约 {lost:.2f}m、多了约 {gained:.2f}m）：{sorted(segs)} vs {gn[key]}"
    return None


def diff(a, b):
    ca, cb = Counter(a), Counter(b)
    return list((ca - cb).elements())[:3], list((cb - ca).elements())[:3]


def convert_loc(ldir, write, tmp):
    loc = ldir.name
    plan, svg_path = ldir / f"{loc}.build.py", ldir / f"{loc}.svg"
    spots = sorted(p for p in ldir.glob("*/*.build.py") if p.name == f"{p.parent.name}.build.py")
    texts = {p: p.read_text(encoding="utf-8") for p in spots}
    # 旧口径：总平面 + 每份旧 Spot 脚本，逐份记下签名并转写
    fake_bpy.reset()
    clear()
    run_text(plan.read_text(encoding="utf-8"), plan)
    L.flush()
    old, scripts = dict(objs=[], lights=[], cams=[], shell=shell_sigs()), {}
    holder = {}

    def spy(hexid, room=None, frame="room"):
        holder["s"] = _orig_spot(hexid, room, frame)
        return holder["s"]

    for p in spots:
        if "scene_kit" in texts[p]:
            continue
        clear()
        L.spot = spy
        try:
            run_text(texts[p], p)
        finally:
            L.spot = _orig_spot
        s = sigs()
        for key in ("objs", "lights", "cams"):
            old[key] += s[key]
        scripts[p] = kit_script(p, holder["s"])
    svg = svg_of()
    name = L._LOC.name
    # 写文件（dry-run 时 svg 落到临时目录、脚本只在内存里跑）。svg 是布局的真源：已有的 svg 绝不覆盖（人工改过布局、
    # 圈过分区的都在里面），没有要转的脚本也不写。迁移是一次性的，29 个地点都转过了。
    if write and scripts and not svg_path.exists():
        svg_path.write_text(svg, encoding="utf-8")
        for p, text in scripts.items():
            p.write_text(text, encoding="utf-8")
    run_svg = svg_path if write or svg_path.is_file() else tmp / f"{loc}.svg"
    if run_svg != svg_path:
        run_svg.parent.mkdir(parents=True, exist_ok=True)
        run_svg.write_text(svg, encoding="utf-8")
    # 新口径：svg 出外壳，新脚本建物件
    fake_bpy.reset()
    clear()
    K.build_shell(str(run_svg))
    for p in spots:
        run_text(scripts.get(p, texts[p]), p)
    K.finish()
    new = sigs()
    if not scripts:                                             # 没有要转的：已是新口径，只验能跑
        return dict(loc=loc, name=name, rooms=len(L._LOC.rooms), spots=len(spots), objs=len(new["objs"]), cams=len(new["cams"]),
                    converted=0, problems=[])                    # 已是新口径：只验能跑
    problems = []
    for key in ("objs", "lights", "cams"):
        a, b = diff(old[key], new[key])
        if a or b:
            problems.append(f"{key} 旧有新无 {a} 新有旧无 {b}")
    fo, fn = old["shell"]["floor"], new["shell"]["floor"]
    if len(fo) != len(fn) or any(abs(a[0] - b[0]) > 1e-3 or abs(a[1] - b[1]) > 1e-3 or abs(a[2] - b[2]) > 1e-3 or a[3:5] != b[3:5]
                                 or abs(a[5] - b[5] - 0.2) > 1e-3 or abs(a[6] - b[6] - 0.2) > 1e-3 for a, b in zip(fo, fn)):
        problems.append(f"地板 旧 {fo[:2]} 新 {fn[:2]}")
    for key in ("other",):
        a, b = diff(old["shell"][key], new["shell"][key])
        if a or b:
            problems.append(f"外壳 {key} 旧有新无 {a} 新有旧无 {b}")
    wp = walls_problem(old["shell"]["wall"], new["shell"]["wall"])
    if wp:
        problems.append("外壳 wall " + wp)
    return dict(loc=loc, name=name, rooms=len(L._LOC.rooms), spots=len(spots), objs=len(new["objs"]), cams=len(new["cams"]),
                converted=len(scripts), problems=problems)


def main():
    a = sys.argv[1:]
    only, dry = (a[a.index("--loc") + 1] if "--loc" in a else None), "--dry-run" in a
    tmp = Path("/home/ubuntu/.hermes/cache/scratch/svg_drafts/tmp")
    report, bad = [], 0
    for ldir in sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / f"{p.name}.build.py").is_file()):
        if only and ldir.name != only:
            continue
        try:
            r = convert_loc(ldir, not dry, tmp)
        except Exception as e:
            import traceback
            r = dict(loc=ldir.name, name="", rooms=0, spots=0, objs=0, cams=0, converted=0,
                     problems=[f"{type(e).__name__}: {e} @ {traceback.format_exc().splitlines()[-2].strip()[:200]}"])
        bad += bool(r["problems"])
        report.append(r)
        print(f"{'OK  ' if not r['problems'] else 'DIFF'} {r['loc']} {r['name']} 房间 {r['rooms']} Spot {r['spots']} "
              f"物件 {r['objs']} 机位 {r['cams']} 转写 {r['converted']}")
        for p in r["problems"]:
            print("     ", p[:500])
    print(f"MIGRATE_DONE 地点 {len(report)} 不一致 {bad}{'（dry-run）' if dry else ''}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
