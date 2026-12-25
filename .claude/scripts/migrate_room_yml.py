# -*- coding: utf-8 -*-
"""migrate_room_yml.py —— 一次性迁移工具：把存量 room.yml 转成 build 脚本，并把图上的 Spot 切到 Blender 链。

用法（在 Asset 根下，用带 neo4j driver 的解释器，Windows 上是 D:/python/python.exe）：
    python .claude/scripts/migrate_room_yml.py plan [--loc <id>]              # 只读：各地点的 Spot、外景、会被归一的机位
    python .claude/scripts/migrate_room_yml.py convert [--loc <id>] [--force] # 写 <loc>.build.py 与 <spot>/<spot>.build.py
    python .claude/scripts/migrate_room_yml.py check [--loc <id>]             # 每个地点跑 blend_run.py build,check，汇总门禁表
    python .claude/scripts/migrate_room_yml.py apply [--loc <id>]             # 图：Spot.dsl_path 指到 build 脚本，读回核对
    python .claude/scripts/migrate_room_yml.py invalidate [--loc <id>]        # 图：这些 Spot 下的背景图层 10 / 11 → -1，读回计数

- 字段语义以 slice_scenes.py 的读法为准：pos 是物件中心（cylinder 也是），rot 只用 rot[1]，门给底边贴地高度。
- 转换是机械的：房间、门窗、原有物件、机位、灯照搬；机位过一遍 blend_rules.normalize_camera；点光强度 × POINT_K。
- 转出来的脚本首行带迁移标记：物件待补，补完由 scene-designer 删标记（scene-designer/references/blend-build-v1.md §8）。
- 已经有总平面脚本的地点不碰（手写的，如八楼出租屋），--force 才覆盖。
- room.yml 不删不改，冻结留档。图只写两处：apply 改 dsl_path，invalidate 改图层 status；都读回核对。
- 报告写 .tmp/scene-bg-migration/report.json（图层作废前的状态也记在里面）。
"""
import json
import subprocess
import sys
from pathlib import Path

import yaml

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from blend_rules import TODS, WALL_T, default_root, normalize_camera  # noqa: E402

DATA = default_root()
REPORT_DIR = SCRIPTS.parent.parent / ".tmp" / "scene-bg-migration"
MARK = "# MIGRATED_FROM_ROOM_YML"
POINT_K = 0.7                                   # 旧 room.yml 的点光 intensity 不是瓦数：换算系数
OPEN_GAP = 100.0                                # 外景的地面比房间宽 40 m：外景之间、外景与室内都隔这么远
SKY = {"清晨": ("窗外天光", "#e6eef7"), "白天": ("窗外天光", "#dfe8f0"), "黄昏": ("窗外暮色", "#e8b98a"),
       "夜晚": ("深夜窗外", "#0d1420")}         # 窗外的天色卡：库里的窗是墙上真开的洞，洞外得有东西


# ── 图：只读查询与两处写入 ──
def query(cypher):
    p = subprocess.run([sys.executable, str(SCRIPTS / "cypher_exec.py"), "--stdin", "--json"], input=cypher,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        sys.exit("查图失败：\n" + p.stdout + p.stderr)
    return json.loads(p.stdout[p.stdout.index("["):])


def write(cypher, what):
    """多语句单事务（按 ; 分隔），写完打印。"""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    f = REPORT_DIR / f"{what}.cypher"
    f.write_text(cypher, encoding="utf-8")
    p = subprocess.run([sys.executable, str(SCRIPTS / "cypher_exec.py"), "-f", str(f), "--multi"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    print(p.stdout.strip() or p.stderr.strip())
    if p.returncode:
        sys.exit(f"{what} 写入失败，图可能只改了一部分（单事务，正常应全部回滚）——读回核对后再定")


def targets(loc=None):
    """{loc_id: {name, spots: {spot_id: {name, dsl_path, scenes: {sid: {name, tod, status}}}}}}——图上所有有 dsl_path 的 Spot。"""
    rows = query(
        "MATCH (l:Location)-[:part_of]->(sp:Spot) WHERE sp.dsl_path IS NOT NULL "
        + (f"AND l.id = '{loc}' " if loc else "")
        + "OPTIONAL MATCH (sp)-[:realizes]->(sc:Scene) "
        + "RETURN l.id AS loc_id, l.name AS loc_name, sp.id AS spot_id, sp.name AS spot_name, sp.dsl_path AS dsl_path, "
        + "sc.id AS scene_id, sc.name AS scene_name, sc.time_of_day AS tod, sc.status AS scene_status LIMIT 1000")
    out = {}
    for r in rows:
        t = out.setdefault(r["loc_id"], {"name": r["loc_name"], "spots": {}})
        sp = t["spots"].setdefault(r["spot_id"], {"name": r["spot_name"], "dsl_path": r["dsl_path"], "scenes": {}})
        if r.get("scene_id"):
            sp["scenes"][r["scene_id"]] = {"name": r["scene_name"], "tod": r["tod"], "status": r["scene_status"]}
    return out


def load_yml(dsl_path):
    return yaml.safe_load((SCRIPTS.parent.parent / dsl_path).read_text(encoding="utf-8")) or {}


def yml_path(loc_id, spot_id, dsl_path):
    """Spot 的 room.yml：dsl_path 还是 .yml 就是它；已经切到 build 脚本的取同目录同名、冻结留档的那一份。没有返回 None。"""
    yml = str(dsl_path) if str(dsl_path).endswith(".yml") else f"{DATA.name}/{loc_id}/{spot_id}/{spot_id}.yml"
    return yml if (DATA.parent / yml).is_file() else None


# ── 代码片段 ──
def _lit(s):
    return json.dumps("" if s is None else str(s), ensure_ascii=False)


def _n(v):
    return repr(round(float(v), 3))


def _t(*vs):
    return "(" + ", ".join(_n(v) for v in vs) + ")"


def _args(**kw):
    return "".join(f", {k}={v}" for k, v in kw.items() if v is not None)


def door_of(room):
    d = room.get("door") or {}
    if not (d.get("pos") and d.get("size")):
        return None
    side = d.get("side") or "z+"
    x, y, z = d["pos"]
    return dict(id=d.get("id") or "door", name=d.get("name") or first_clause(d.get("desc")) or "入户门", side=side,
                along=round(x if side in ("z+", "z-") else z, 3), w=round(float(d["size"][0]), 3),
                h=round(float(d["size"][1]), 3), y0=float(y), center=(float(x), float(z)))


def first_clause(text):
    """desc 的第一个分句：room.yml 的门窗常常没有 name，desc 的头一截就是它的名字（「卧室旧窗，深夜窗外无光」→ 卧室旧窗）。"""
    for sep in ("，", ",", "；", ";", "。"):
        text = str(text or "").split(sep)[0]
    return text.strip()[:12]


def windows_of(room):
    """窗在哪面墙：rot[1] 是 0 / 180 贴 z 墙，90 / 270 贴 x 墙；落在哪一侧看坐标的正负。"""
    out = []
    for k, w in enumerate(room.get("windows") or []):
        if not (w.get("pos") and w.get("size")):
            continue
        x, y, z = [float(v) for v in w["pos"]]
        sw, sh = float(w["size"][0]), float(w["size"][1])
        if round(float((w.get("rot") or [0, 0, 0])[1] or 0)) % 180 == 0:
            side, along = ("z+" if z >= 0 else "z-"), x
        else:
            side, along = ("x+" if x >= 0 else "x-"), z
        out.append(dict(id=w.get("id") or f"window{k}", name=w.get("name") or first_clause(w.get("desc")) or "窗",
                        side=side, along=round(along, 3), w=round(sw, 3), h=round(sh, 3), sill=round(max(0.0, y - sh / 2), 3)))
    return out


def sky_lines(room, tod_of):
    """每扇窗外面按时段放一张天色卡。tod_of = {scene_id: 时段}；同一个 Spot 有几个时段就出几张卡，用 scenes= 切换。"""
    w_room, d_room = float(room["floor"][0]), float(room["floor"][1])
    by_tod = {}
    for sid, tod in tod_of.items():
        by_tod.setdefault(tod if tod in SKY else "白天", []).append(sid)
    multi = len(by_tod) > 1
    out = []
    for k, w in enumerate(windows_of(room)):
        off = w_room / 2 + 0.2 if w["side"] in ("x+", "x-") else d_room / 2 + 0.2
        along = w["along"] if w["side"] in ("z+", "z-") else w["along"]
        x = (off if w["side"] == "x+" else -off) if w["side"] in ("x+", "x-") else along
        z = (off if w["side"] == "z+" else -off) if w["side"] in ("z+", "z-") else along
        for tod, sids in by_tod.items():
            name, color = SKY[tod]
            out.append(f"S.silhouette({_lit('sky_' + w['id'] + '_' + tod)}, {_lit(name)}, pos={_t(x, w['sill'] + w['h'] / 2, z)}, "
                       f"size={_t(w['w'] + 0.6, w['h'] + 0.4)}, rot={90 if w['side'] in ('x+', 'x-') else 0}, color={_lit(color)}, "
                       f"glow={_n(0.6 if tod == '夜晚' else 0.7)}" + (f", scenes={{{', '.join(_lit(s) for s in sorted(sids))}}}" if multi else "")
                       + ")")
    return out


def layout_rooms(rooms):
    """{spot_id: 房间中心的 x}：室内沿 x 排成一排（净尺寸之间留 2 × 墙厚），外景排在其后，外景之间、外景与室内之间都隔 OPEN_GAP。"""
    xs, cur, was_open = {}, 0.0, False
    for r in [r for r in rooms if not r["open"]] + [r for r in rooms if r["open"]]:
        if r["open"] and xs and not was_open:
            cur += OPEN_GAP                               # 室内那一排到第一个外景之间
        xs[r["spot_id"]] = cur + r["size"][0] / 2
        cur += r["size"][0] + (OPEN_GAP if r["open"] else 2 * WALL_T)
        was_open = r["open"]
    return xs


def room_lines(var, spot_id, spot_name, room, x):
    """H.room 与它的门窗。"""
    open_shell = room.get("shell") == "open"
    door = None if open_shell else door_of(room)
    wall, floor = (room.get("wall_color") or "#d8d6d0", room.get("wall_material") or "漆"), \
                  (room.get("floor_color") or "#8a8078", room.get("floor_material") or "默认")
    size = (float(room["floor"][0]), float(room["floor"][1]))
    head = (f"H.room({var}, {_lit(spot_name)}, at={_t(x, 0.0)}, size={_t(*size)}, height={_n(float(room.get('height') or 2.6))}, "
            f"wall=({_lit(wall[0])}, {_lit(wall[1])}), floor=({_lit(floor[0])}, {_lit(floor[1])})")
    lines = []
    if open_shell:
        g = room.get("ground") or {}
        lines.append(head + f", shell=\"open\", ground=({_n(g.get('y') or 0.0)}, {_lit(g.get('color') or floor[0])}))")
    else:
        lines.append(head + (f", entry={_lit(door['side'])}" if door else "") + ")")
        if door:
            lines.append(f"H.door({_lit(door['id'])}, between=(), at={_lit(spot_id + '.' + door['side'])}, "
                         f"pos={_n(door['along'])}, size={_t(door['w'], door['h'])}, name={_lit(door['name'])})")
        for w in windows_of(room):
            lines.append(f"H.window({_lit(w['id'])}, on={var}, side={_lit(w['side'])}, pos={_n(w['along'])}, "
                         f"size={_t(w['w'], w['h'])}, sill={_n(w['sill'])}, name={_lit(w['name'])})")
    # 机位归一要用的房间信息
    return lines, dict(size=size, entry=(door["side"] if door else None), door=(door["center"] if door else None), open=open_shell)


def object_line(o):
    """一个 room.yml 物件 → 一行库函数调用。pos 在两种写法里都是中心，只有 cylinder 在库里以底面为原点。"""
    typ, size = o.get("type") or "box", [float(v) for v in o["size"]]
    x, y, z = [float(v) for v in o["pos"]]
    ry = float((o.get("rot") or [0, 0, 0])[1] or 0)
    name, oid = o.get("cname") or o.get("name") or o["id"], o["id"]
    extra = _args(color=_lit(o.get("color")) if o.get("color") else None, material=_lit(o.get("material")) if o.get("material") else None,
                  rot=_n(ry) if abs(ry) > 1e-9 else None, desc=_lit(o.get("desc")) if o.get("desc") else None)
    head = f"S.{{}}({_lit(oid)}, {_lit(name)}, "
    if typ == "cylinder":
        return head.format("cylinder") + f"pos={_t(x, y - size[1] / 2, z)}, dia={_n(size[0])}, h={_n(size[1])}{extra})"
    if typ == "plane":
        return head.format("plane") + f"pos={_t(x, y, z)}, size={_t(size[0], size[1])}{extra})"
    if typ == "sphere":
        return head.format("sphere") + f"pos={_t(x, y, z)}, dia={_n(size[0])}{extra})"
    return head.format("box") + f"pos={_t(x, y, z)}, size={_t(*size[:3])}{extra})"


def scene_lines(scn, fact, room_r):
    """一个 room.yml 机位 → 灯与相机两行。fact 是图上这个 Scene 的 {name, tod}。"""
    cam, lights = scn["camera"], scn.get("lights") or []
    n = normalize_camera(cam["pos"], cam["look_at"], float(cam["fov"]), room_r)
    sid, name = scn["scene_id"], (fact or {}).get("name") or scn.get("scene_name") or scn["scene_id"]
    tod = (fact or {}).get("tod")
    tod = tod if tod in TODS else "白天"
    points = ", ".join(f"({_t(*l['pos'])}, {_lit(l.get('color'))}, {_n(float(l.get('intensity') or 0) * POINT_K)})"
                       for l in lights if l.get("type", "point") != "ambient" and l.get("pos"))
    amb = next((l for l in lights if l.get("type") == "ambient"), None)
    ambient = (amb.get("color") or "#3a4450", float(amb.get("intensity") or 0.3)) if amb else ("#3a4450", 0.3)
    note = "迁移自 room.yml" + ("；" + "；".join(n["notes"]) if n["notes"] else "")
    return [
        f"S.lights({_lit(sid)}, tod={_lit(tod)}, points=[{points}], ambient=({_lit(ambient[0])}, {_n(ambient[1])}))",
        f"S.camera({_lit(sid)}, {_lit(name)}, viewpoint={_lit(n['viewpoint'])}, zone={_lit(n['zone'])}, pos={_t(*n['pos'])}, "
        f"look_at={_t(*n['look_at'])}, fov={_n(float(cam['fov']))}, note={_lit(note)})",
    ]


def convert_location(loc_id, info, force=False):
    """把一个 Location 的全部 room.yml 转成一份总平面脚本加各 Spot 脚本。返回 {loc, name, spots, scenes, open, missing, skipped}。"""
    ldir, lscript = DATA / loc_id, DATA / loc_id / f"{loc_id}.build.py"
    res = dict(loc=loc_id, name=info["name"], spots=0, scenes=0, open=0, missing=[], skipped="")
    handwritten = lscript.is_file() and not lscript.read_text(encoding="utf-8").lstrip().startswith(MARK)
    if handwritten and not force:                      # 手写的（如八楼出租屋）不碰；带迁移标记的是自己转出来的，可以重转
        res["skipped"] = "已有手写的总平面脚本"
        return res
    docs, rooms = {}, []
    for sid, sp in sorted(info["spots"].items()):
        yml = yml_path(loc_id, sid, sp["dsl_path"])
        if not yml:
            continue
        docs[sid] = (sp, load_yml(yml))
        room = docs[sid][1].get("room") or {}
        rooms.append(dict(spot_id=sid, size=(float(room["floor"][0]), float(room["floor"][1])), open=room.get("shell") == "open"))
    if not docs:
        res["skipped"] = "没有可转的 room.yml"
        return res
    xs = layout_rooms(rooms)
    head = [MARK, f"# {info['name']}  (Blender 5.2 LTS)",
            "# 总平面：迁移工具按各 Spot 的 room.yml 生成——房间沿 x 排成一排、互不连通，门通向未建模区（闭合门扇）。房间之间的真实关系待补。",
            "import blend_lib as L", ""]
    head += [f"ROOM{k} = {_lit(sid)}" for k, sid in enumerate(docs, 1)]
    head += ["", f"H = L.location({_lit(loc_id)}, name={_lit(info['name'])})", ""]
    room_rs = {}
    for k, (sid, (sp, doc)) in enumerate(docs.items(), 1):
        lines, r = room_lines(f"ROOM{k}", sid, sp["name"], doc.get("room") or {}, xs[sid])
        head += lines
        room_rs[sid] = r
        res["open"] += int(r["open"])
    lscript.write_text("\n".join(head) + "\n", encoding="utf-8")
    for sid, (sp, doc) in docs.items():
        res["spots"] += 1
        body = [MARK, f"# {info['name']} / {sp['name']}  (Blender 5.2 LTS)",
                "# 迁移工具按 room.yml 生成：房间、门窗、原有物件、机位、灯都照搬，物件待补（blend-build-v1.md §8）。",
                "import blend_lib as L", "", f"S = L.spot({_lit(sid)}, room={_lit(sid)})", "", "# ── 固定大件 ──"]
        body += [object_line(o) for o in doc.get("objects") or [] if isinstance(o, dict) and o.get("pos") and o.get("size")]
        tod_of = {scn["scene_id"]: ((sp["scenes"].get(scn["scene_id"]) or {}).get("tod") or "白天")
                  for scn in doc.get("scenes") or [] if scn.get("camera") and scn.get("scene_id")}
        sky = sky_lines(doc.get("room") or {}, tod_of)
        if sky:
            body += ["", "# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──"] + sky
        body += ["", "# ── 灯与机位（每个 Scene 一组）──"]
        seen = set()
        for scn in doc.get("scenes") or []:
            if not (scn.get("camera") and scn.get("scene_id")):
                continue
            body += scene_lines(scn, sp["scenes"].get(scn["scene_id"]), room_rs[sid]) + [""]
            seen.add(scn["scene_id"])
            res["scenes"] += 1
        res["missing"] += [f"{sid}:{x}" for x in sp["scenes"] if x not in seen]     # 图上有、room.yml 里没有的机位：留给补家具时定
        sdir = ldir / sid
        sdir.mkdir(parents=True, exist_ok=True)
        (sdir / f"{sid}.build.py").write_text("\n".join(body).rstrip("\n") + "\n", encoding="utf-8")
    return res


# ── 子命令 ──
def cmd_plan(loc):
    total = changed = 0
    for loc_id, info in sorted(targets(loc).items(), key=lambda kv: kv[1]["name"]):
        n_cam = n_open = n_yml = 0
        for sid, sp in info["spots"].items():
            yml = yml_path(loc_id, sid, sp["dsl_path"])
            if not yml:
                continue
            n_yml += 1
            doc = load_yml(yml)
            _, room_r = room_lines("R", sid, sp["name"], doc.get("room") or {}, 0.0)
            n_open += int(room_r["open"])
            for scn in doc.get("scenes") or []:
                if scn.get("camera"):
                    n_cam += 1
                    changed += bool(normalize_camera(scn["camera"]["pos"], scn["camera"]["look_at"],
                                                     float(scn["camera"]["fov"]), room_r)["notes"])
        total += n_cam
        exists = (DATA / loc_id / f"{loc_id}.build.py").is_file()
        print(f"PLAN {info['name']} {loc_id} room.yml={n_yml} 外景={n_open} 机位={n_cam} "
              f"{'已有手写脚本，convert 跳过' if exists and not (DATA / loc_id / f'{loc_id}.build.py').read_text(encoding='utf-8').lstrip().startswith(MARK) else '待转换'}")
    print(f"PLAN_DONE 机位 {total} 个，归一会改动 {changed} 个")


def cmd_convert(loc, force):
    done = []
    for loc_id, info in sorted(targets(loc).items(), key=lambda kv: kv[1]["name"]):
        r = convert_location(loc_id, info, force)
        done.append(r)
        print(f"CONVERT {r['name']} {loc_id} spots={r['spots']} scenes={r['scenes']} 外景={r['open']}"
              + (f" 跳过：{r['skipped']}" if r["skipped"] else "")
              + (f" 图上有而脚本里没有的机位：{','.join(r['missing'])}" if r["missing"] else ""))
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "convert.json").write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"CONVERT_DONE 地点 {sum(not r['skipped'] for r in done)} 脚本 {sum(r['spots'] for r in done)} 机位 {sum(r['scenes'] for r in done)}")


def cmd_check(loc):
    report = []
    for loc_id, info in sorted(targets(loc).items(), key=lambda kv: kv[1]["name"]):
        if not (DATA / loc_id / f"{loc_id}.build.py").is_file():
            continue
        p = subprocess.run([sys.executable, str(SCRIPTS / "blend_run.py"), "build,check", "--loc", loc_id],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        ck = DATA / loc_id / "check.json"
        scenes = json.loads(ck.read_text(encoding="utf-8"))["scenes"] if ck.is_file() else []
        tally = {s: sum(r["status"] == s for r in scenes) for s in ("PASS", "WARN", "FAIL")}
        fails = [dict(scene=r["scene_id"], name=r.get("name", ""), fails=r["fails"]) for r in scenes if r["status"] == "FAIL"]
        report.append(dict(loc=loc_id, name=info["name"], scenes=len(scenes), **tally, fails=fails, rc=p.returncode))
        print(f"GATE {info['name']} {loc_id} 机位={len(scenes)} PASS={tally['PASS']} WARN={tally['WARN']} FAIL={tally['FAIL']}"
              + ("（blend_run 出错，看下面的日志）" if p.returncode else ""))
        for f in fails:
            print(f"GATE_FAIL {f['scene']} {f['name']}：{'；'.join(f['fails'])[:200]}")
        if p.returncode:
            print("\n".join((p.stdout + p.stderr).splitlines()[-8:]))
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print("GATE_DONE 地点 " + " ".join(f"{s}={sum(r[s] for r in report)}" for s in ("scenes", "PASS", "WARN", "FAIL"))
          + f" 出错={sum(r['rc'] != 0 for r in report)}")


def cmd_apply(loc):
    ids, stmts = [], []
    for loc_id, info in sorted(targets(loc).items()):
        for sid, sp in info["spots"].items():
            new = f"{DATA.name}/{loc_id}/{sid}/{sid}.build.py"
            if str(sp["dsl_path"]) == new or not (DATA / loc_id / sid / f"{sid}.build.py").is_file():
                continue
            ids.append(sid)
            stmts.append(f"MATCH (sp:Spot {{id:'{sid}'}}) SET sp.dsl_path = '{new}';")
    print(f"APPLY_PLAN 待改 {len(stmts)} 个 Spot 的 dsl_path（只改磁盘上已有 build 脚本的）")
    if stmts:
        write("\n".join(stmts), "apply")
        got = query("MATCH (sp:Spot) WHERE sp.id IN [" + ", ".join(f"'{i}'" for i in ids)
                    + "] AND sp.dsl_path ENDS WITH '.build.py' RETURN count(sp) AS c")[0]["c"]
        print(f"APPLY_DONE 读回：{len(ids)} 个里有 {got} 个的 dsl_path 以 .build.py 结尾")
        if got != len(ids):
            sys.exit("读回的数量对不上：有 Spot 没改成，逐个核对")
    allc = query("MATCH (sp:Spot) WHERE sp.dsl_path IS NOT NULL "
                 "RETURN sum(CASE WHEN sp.dsl_path ENDS WITH '.build.py' THEN 1 ELSE 0 END) AS blend, count(sp) AS total")[0]
    print(f"APPLY_SUMMARY 图上有 dsl_path 的 Spot {allc['total']} 个，其中 Blender 链 {allc['blend'] or 0} 个")


def cmd_invalidate(loc):
    scope = "MATCH (sp:Spot)-[:realizes]->(s:Scene)-[:has_layer]->(sl:SceneLayer {layer_type:'background'}) " \
            "WHERE sp.dsl_path ENDS WITH '.build.py' "
    if loc:
        scope += "AND sp.id IN [" + ", ".join(f"'{x}'" for x in targets(loc).get(loc, {"spots": {}})["spots"]) + "] "
    before = query(scope + "RETURN sl.id AS lid, s.id AS sid, sl.status AS st LIMIT 1000")
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "layers_before.json").write_text(json.dumps(before, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(r["st"] in (10, 11) for r in before)
    print(f"INVALIDATE_PLAN Blender 链上的背景图层 {len(before)} 个，其中 10 / 11 的 {n} 个置 -1"
          "（原状态记在 .tmp/scene-bg-migration/layers_before.json）")
    if n:
        write(scope + "AND (sl.status = 10 OR sl.status = 11) SET sl.status = -1;", "invalidate")
    after = query(scope + "RETURN coalesce(sl.status, -99) AS st, count(sl) AS c")
    print("INVALIDATE_DONE 读回：" + " ".join(f"{r['st']}→{r['c']}" for r in sorted(after, key=lambda r: r['st'])))


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("plan", "convert", "check", "apply", "invalidate"):
        sys.exit(__doc__)
    loc = a[a.index("--loc") + 1] if "--loc" in a else None
    if a[0] == "plan":
        cmd_plan(loc)
    elif a[0] == "convert":
        cmd_convert(loc, "--force" in a)
    elif a[0] == "check":
        cmd_check(loc)
    elif a[0] == "apply":
        cmd_apply(loc)
    else:
        cmd_invalidate(loc)


if __name__ == "__main__":
    main()
