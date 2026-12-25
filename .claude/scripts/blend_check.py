# -*- coding: utf-8 -*-
"""blend_check.py —— 标量门禁：无头载入 blend，全部相机一次跑完；每相机一段标量 + 一行指纹。

在 Blender 内运行（经 blend_run.py 拉起）：
    blender -b <loc>.blend --python blend_check.py -- --loc <hexid> [--root <数据根>]
读 <loc>/<loc>.scenes.json（图上 Scene 的 time_of_day 等）与场景属性 plan（房间与开口），写 <loc>/check.json。
stdout 里 CHECK_ 开头的行给 agent 读：FAIL 挡该 Scene 出图，WARN 可带病放行由主审裁，INFO 只供人看。
全部相机一次跑完，因为相机共享几何：挪一件家具影响所有机位。门禁按相机独立，一个相机 FAIL 只挡它那一个 Scene。
标量只拦确定性的错；立绘安全区 R1 / R2 / R3 与对话线是 WARN。数值都在 blend_rules。
"""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blend_rules import (  # noqa: E402
    CENTER_IMG_H, FAR, FOV_RANGE, GRID, HORIZON, IMG_H_MIN, LOW_HEIGHT, NEAR_R1, NEAR_R2, OPP, OVERLAP_MAX, PITCH_MAX,
    PORTRAIT_DEPTH, PORTRAIT_X, AREA_MAX, FOOT_Y, SLOT_DEPTH_MAX, SLOT_XY, YAW_MAX, ZONES, ZONE_DIST, Cam, cli_arg,
    dialogue_hits, default_root, fingerprint, framing, horizon_pct, rot_xz, visible,
)


def corners(ob):
    """物件世界系包围盒 8 角（按物件自己的整矩阵转）。"""
    dx, dh, dy = ob["dims"]
    z0 = ob["z0"]
    m = ob.matrix_world
    return [m @ Vector((sx * dx / 2, sy * dy / 2, z)) for z in (z0, z0 + dh) for sy in (-1, 1) for sx in (-1, 1)]


def near_dist(ob, pos):
    """相机到物件包围盒的最近距离（m）。"""
    dx, dh, dy = ob["dims"]
    li = ob.matrix_world.inverted() @ Vector(pos)
    d2 = math.hypot(max(abs(li.x) - dx / 2, 0.0), max(abs(li.y) - dy / 2, 0.0))
    return math.hypot(d2, max(ob["z0"] - li.z, 0.0, li.z - (ob["z0"] + dh)))


def visible_frac(scene, dg, cam, ob, bbox):
    """包围盒盖住的画幅里，有多大比例的像素真是这个物件：视锥里的物件还可能被墙或大件挡住。"""
    x, y, w, h = bbox
    hits = 0
    origin = Vector(cam.pos)
    for i in range(GRID):
        for j in range(GRID):
            xp, yp = x + (i + 0.5) * w / GRID, y + (j + 0.5) * h / GRID
            hit = scene.ray_cast(dg, origin, Vector(cam.ray_dir(min(max(xp, 0.0), 100.0), min(max(yp, 0.0), 100.0))),
                                 distance=FAR)
            hits += bool(hit[0]) and hit[4] == ob
    return hits / (GRID * GRID)


def op_center(o):
    u, n, y = (o["u0"] + o["u1"]) / 2, (o["n0"] + o["n1"]) / 2, (o["y0"] + o["y1"]) / 2
    return Vector((u, n, y)) if o["axis"] == "x" else Vector((n, u, y))


def op_corners(o):
    """开口四角（取通道法向范围的中点面）。"""
    n = (o["n0"] + o["n1"]) / 2
    return [Vector((u, n, y)) if o["axis"] == "x" else Vector((n, u, y))
            for u in (o["u0"], o["u1"]) for y in (o["y0"], o["y1"])]


def check_scene(scene, cam_ob, props, plan, fact, viewpoints):
    sid = cam_ob["scene_id"]
    pos = cam_ob.matrix_world.translation
    q = cam_ob.matrix_world.to_quaternion()
    f = (q @ Vector((0, 0, -1))).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    cam = Cam(pos, f, r, r.cross(f), math.degrees(cam_ob.data.angle_y))
    fails, warns, info, items = [], [], {}, []
    x, y, z = cam_ob["lpos"]
    pitch = -math.degrees(math.asin(max(-1.0, min(1.0, cam.f[2]))))      # 俯角为正
    horizon = horizon_pct(pitch, cam.fov)
    half_h = cam.half_h

    # ── 相机契约 ──
    vp = cam_ob.get("viewpoint")
    if vp not in viewpoints:
        fails.append(f"viewpoint 缺省或非法：{vp!r}")
    elif not viewpoints[vp][1] <= y <= viewpoints[vp][2]:
        fails.append(f"眼高 {y:.2f} 越出 {vp} {viewpoints[vp][1]}–{viewpoints[vp][2]}")
    if pitch < -0.05 or pitch > PITCH_MAX:
        fails.append(f"俯仰 {pitch:.1f}° 越出 0…-{PITCH_MAX:.0f}°")
    if not HORIZON[0] <= horizon <= HORIZON[1]:
        fails.append(f"视平线 {horizon:.1f}% 越出 {HORIZON[0]:.0f}–{HORIZON[1]:.0f}%")
    if not FOV_RANGE[0] <= cam.fov <= FOV_RANGE[1]:
        fails.append(f"fov {cam.fov:.0f} 越出 {FOV_RANGE[0]:.0f}–{FOV_RANGE[1]:.0f}")
    zone = cam_ob.get("zone")
    info.update(pitch=round(pitch, 1), horizon=round(horizon, 1), fov=round(cam.fov, 1), viewpoint=vp, zone=zone,
                eye=round(y, 2))

    # ── 房间类规则：敞开外壳（外景）没有墙，不查 ──
    room = plan["rooms"].get(cam_ob.get("room") or "")
    open_shell = bool(room and room.get("open"))
    ops = [o for o in plan["openings"] if room and not open_shell and o["room"] == room["key"]]
    info["open"] = open_shell
    if room and not open_shell:
        w, d, h, rz = room["size"][0], room["size"][1], room["height"], room["rot_z"]
        dist = {"x+": w / 2 - x, "x-": x + w / 2, "z+": d / 2 - z, "z-": z + d / 2}
        fl = rot_xz(cam.f[0], -cam.f[1], -rz)                       # 前向的房间系水平分量
        az = -1.0 if zone == "entry" else 1.0                      # entry 朝 -z 看进房间，reverse 朝 +z 回看入口
        yaw = math.degrees(math.atan2(abs(fl[0] * az), fl[1] * az))
        info["dist"] = {k: round(v, 2) for k, v in dist.items()}
        if min(dist.values()) < -0.05 or not 0 <= y <= h + 0.05:
            fails.append(f"相机出房 房间系({x:.2f}, {y:.2f}, {z:.2f})")
        if zone not in ZONES:
            warns.append(f"zone 非约定值：{zone}")
        elif zone != "free" and room.get("entry"):
            side = room["entry"] if zone == "entry" else OPP[room["entry"]]
            dw = dist[side]
            if not ZONE_DIST[0] <= dw <= ZONE_DIST[1]:
                fails.append(f"zone={zone} 离{side}墙 {dw:.2f}m 越出 {ZONE_DIST[0]}–{ZONE_DIST[1]}m")
        if abs(yaw) > YAW_MAX and not cam_ob.get("note"):
            warns.append(f"偏航 {yaw:.1f}° > {YAW_MAX}° 且无 note")
        ts = [((w / 2 if fl[0] > 0 else -w / 2) - x) / fl[0] for _ in (0,) if abs(fl[0]) > 1e-9]
        ts += [((d / 2 if fl[1] > 0 else -d / 2) - z) / fl[1] for _ in (0,) if abs(fl[1]) > 1e-9]
        info["sight"] = round(min(t for t in ts if t > 0), 2) if ts else None
        la = cam_ob["look_at"]
        info["focus_w"] = round(2 * math.dist(cam_ob["lpos"], la) * cam.thv * cam.aspect, 2)
        info["yaw"] = round(yaw, 1)
        entry_door = [o for o in ops if o["kind"] == "door" and o["side"] == room.get("entry")]
        if zone == "reverse":
            if not entry_door:
                warns.append("reverse 但总平面里没有这个房间的入口门")
            elif abs(cam.angle(op_center(entry_door[0]))) > half_h:
                fails.append(f"reverse 但入口门 {entry_door[0]['id']} 不在画内")
        info["openings"] = [dict(id=o["id"], kind=o["kind"], name=o.get("name") or ("门" if o["kind"] == "door" else "窗"),
                                 angle=round(cam.angle(op_center(o)), 1),
                                 bbox=None if cam.culled(op_corners(o)) else cam.bbox(op_corners(o))) for o in ops]
        info["half_hfov"] = round(half_h, 1)

    # ── 物件：投影 bbox、立绘安全区、立绘平面 ──
    in_frame, hidden, plane_hit, r_hits = 0, [], [], {}
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in props:
        pts = corners(ob)
        if cam.culled(pts):
            continue
        bbox = cam.bbox(pts)
        frac = visible_frac(scene, dg, cam, ob, bbox)
        if frac <= 0:
            hidden.append(ob["pid"])
            continue
        in_frame += 1
        it = dict(id=ob["pid"], name=ob["pname"], kind=ob["kind"], bbox=bbox,
                  depth=round(math.dist(ob.matrix_world.translation, cam.pos), 2),
                  area=round(frac * bbox[2] * bbox[3] / 100, 2))     # 真露出来的面积，占画幅的百分比
        items.append(it)
        if ob["kind"] != "prop" or ob["dims"][1] < LOW_HEIGHT:
            continue
        if near_dist(ob, cam.pos) < PORTRAIT_DEPTH and it["bbox"][0] < PORTRAIT_X[1] and it["bbox"][0] + it["bbox"][2] > PORTRAIT_X[0]:
            plane_hit.append(it["id"])
        rs = framing(it)
        if rs:
            r_hits[it["id"]] = rs
    if plane_hit:
        fails.append(f"立绘平面 近于{PORTRAIT_DEPTH}m 的物件落在槽带：{plane_hit}")
    if r_hits:                                            # 构图取舍，不拦出图：主审看渲染图裁
        warns.append("立绘安全区 " + "；".join(f"{k} {'/'.join(v)}" for k, v in r_hits.items()))
    behind = dialogue_hits(items)
    if behind:                                            # 游戏里被对话框盖住：换眼高或加大俯仰
        warns.append(f"对话线 整个在对话框后面：{behind}")
    info.update(in_frame=in_frame, occluded=len(hidden), out_of_frame=len(props) - in_frame - len(hidden), items=items)

    # ── 射线：槽后深、穿开口视线（敞开外壳不查，一望无际是正常的）──
    origin = Vector(cam.pos)
    slots = {k: scene.ray_cast(dg, origin, Vector(cam.ray_dir(*xy)), distance=FAR) for k, xy in SLOT_XY.items()}
    depth = {k: round(math.dist(hit[1], cam.pos), 2) if hit[0] else None for k, hit in slots.items()}
    info["slot_depth"] = depth
    if not open_shell:
        if any(v is None for v in depth.values()):
            warns.append(f"槽射线落空：{depth}")
        elif max(depth.values()) - min(depth.values()) > SLOT_DEPTH_MAX:
            warns.append(f"槽后深差 {max(depth.values()) - min(depth.values()):.1f}m > {SLOT_DEPTH_MAX}m：{depth}")
        for o in ops:
            c = op_center(o)
            if abs(cam.angle(c)) <= half_h and not scene.ray_cast(dg, origin, (c - pos).normalized(), distance=FAR)[0]:
                warns.append(f"穿开口视线落到无几何空间：{o['id']}")

    # ── 灯与材质 ──
    col = bpy.data.collections.get("lights_" + sid)
    tod = col.get("tod") if col else None
    if col is None:
        warns.append("没有 lights collection")
    elif fact and fact.get("tod") and fact["tod"] != tod:
        warns.append(f"文字-灯光不一致：脚本 tod={tod} 图 time_of_day={fact['tod']}")
    if tod == "夜晚" and col and any(o.data.type == "SUN" for o in col.objects if o.type == "LIGHT"):
        warns.append("tod=夜晚 却有 SUN")
    info["tod"] = tod
    unmapped = sorted({ob["material"] for ob in props if ob["material"] and ob["mat_family"] == "默认"})
    if unmapped:
        warns.append(f"未映射材质：{unmapped}")

    return dict(scene_id=sid, name=cam_ob.get("scene_name", ""), spot_id=cam_ob.get("spot_id", ""), tod=tod,
                status="FAIL" if fails else "WARN" if warns else "PASS", fails=fails, warns=warns, info=info,
                fingerprint=fingerprint(cam_ob["lpos"], pitch, cam.f[2], cam.fov, items, depth.values()))


def main():
    loc = cli_arg("--loc")
    root = Path(cli_arg("--root") or default_root()).resolve()
    from blend_rules import VIEWPOINTS

    scene = bpy.context.scene
    plan = json.loads(scene["plan"])
    facts = json.loads((root / loc / f"{loc}.scenes.json").read_text(encoding="utf-8"))
    props = [o for o in bpy.data.objects if o.get("kind") in ("prop", "far")]
    cams = sorted((o for o in bpy.data.objects if o.get("kind") == "cam"), key=lambda o: o["scene_id"])
    res = []
    for cam in cams:
        sid = cam["scene_id"]
        try:
            for ob in props:
                ob.hide_set(not visible(ob.get("scenes"), sid))
            bpy.context.view_layer.update()
            r = check_scene(scene, cam, [o for o in props if visible(o.get("scenes"), sid)], plan, facts.get(sid),
                            VIEWPOINTS)
        except Exception as e:                                  # 单相机出错不拖垮整批
            import traceback
            r = dict(scene_id=sid, status="FAIL", fails=[f"{type(e).__name__}: {e}"], warns=[], info={},
                     fingerprint="", traceback=traceback.format_exc())
        finally:
            for ob in props:
                ob.hide_set(False)
        res.append(r)
        i = r["info"]
        print(f"CHECK_SCENE {sid} {r.get('name', '')} → {r['status']}")
        if r.get("traceback"):
            print(f"CHECK_ERROR {sid} {r['fails'][0]} @ {r['traceback'].strip().splitlines()[-3].strip()}")
        if i:
            print(f"CHECK_ 相机 {i.get('viewpoint')} 眼高{i.get('eye', 0):.2f} 俯仰-{i.get('pitch', 0):.1f}° "
                  f"视平线{i.get('horizon', 0):.1f}% 站位{i.get('zone')} 偏航{i.get('yaw', 0)}° fov{i.get('fov', 0):.0f} "
                  f"槽深{i.get('slot_depth')}{' 外景' if i.get('open') else ''}")
            ops_s = ", ".join(f"{o['name']}{o['angle']:+.0f}°" for o in i.get("openings") or [])
            print(f"CHECK_ 画内 {i.get('in_frame')} 被遮挡 {i.get('occluded')} 画外 {i.get('out_of_frame')} "
                  f"开口 [{ops_s}] tod={i.get('tod')}")
        for f_ in r["fails"]:
            print(f"CHECK_ FAIL {f_}")
        for w_ in r["warns"]:
            print(f"CHECK_ WARN {w_}")
        print(f"CHECK_ 指纹 {r['fingerprint'][:12]}")
    out = dict(loc=loc, scenes=res)
    (root / loc / "check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    n = {s: sum(r["status"] == s for r in res) for s in ("PASS", "WARN", "FAIL")}
    print(f"CHECK_DONE 相机 {len(res)} PASS {n['PASS']} WARN {n['WARN']} FAIL {n['FAIL']}")


main()
