# -*- coding: utf-8 -*-
"""blend_lib —— build 脚本的唯一依赖：数据 + 库函数调用，bpy 细节都收在这里。

坐标约定（米）
  - 脚本坐标：x 右、y 上、z 朝房间入口，同 room.yml；pos 为物件中心（cylinder 为底面中心），size 为全尺寸。
  - rot 是绕竖直轴的角度（度），也可以给三轴 (rx, ry, rz)；组合家具 rot=0 时人面朝 +z。
  - Spot 坐标跟随所在房间，原点 = 房间地面中心；Location 总平面用 (x, z) 摆房间，rot_z 绕竖直轴（90° 的倍数）。
  - 房间 size 是室内净尺寸，墙 / 地板 / 天花贴在净尺寸之外；相邻两间的净尺寸之间留 2 × WALL_T。
  - 敞开外壳（外景）没有墙与天花，只有一块比房间范围四周宽出 OPEN_APRON 的地面。
  - blend 内部是 Blender 的 z-up 系，换算只在本库做。

命名
  - collection：shell / landmarks / spot_<spot> / farfield_<spot> / lights_<scene>
  - 相机对象 cam_<scene>，物件对象 <spot>_<id>，组合家具的部件是 <spot>_<id>_<部件>，部件的 pname 同为家具名
  - 物件、相机、灯光 collection 上的自定义属性是 check 与 render 读的全部信息。

速查与契约：scene-designer/references/blend-build-v1.md。
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blend_rules import (  # noqa: E402
    AMB_K, LIGHT_K, MATERIALS, OPEN_APRON, RES, TODS, VIEWPOINTS, WALL_T, family, hex_lin, room_rect, rot_xz,
    side_slab, wall_segments,
)

__all__ = ["Location", "Spot", "location", "spot", "flush", "scene_setup"]


def _rot_euler(rot):
    """脚本系的 rot（绕竖直轴的角度，或三轴 (rx, ry, rz)，先 x 后 y 再 z）→ Blender 的欧拉角。"""
    if isinstance(rot, (tuple, list)):
        rx, ry, rz = (math.radians(v) for v in rot)
        return (rx, -rz, ry)
    return (0.0, 0.0, math.radians(rot))


def _col(name):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(col)
    return col


def _material(fam):
    """一个词族一份材质；Base Color 接 Object Info → Color，发光体色与强度也取物件色。"""
    name = "mat_" + fam
    mat = bpy.data.materials.get(name)
    if mat:
        return mat
    mat = bpy.data.materials.new(name)
    nt = mat.node_tree
    info = nt.nodes.new("ShaderNodeObjectInfo")
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    if fam == "发光":
        em = nt.nodes.new("ShaderNodeEmission")
        boost = nt.nodes.new("ShaderNodeValue")
        boost.name, boost.label, boost.outputs[0].default_value = "boost", "boost", 1.0
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(info.outputs["Color"], em.inputs["Color"])
        nt.links.new(info.outputs["Alpha"], mul.inputs[0])
        nt.links.new(boost.outputs[0], mul.inputs[1])
        nt.links.new(mul.outputs[0], em.inputs["Strength"])
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    else:
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        metal, rough, extra = MATERIALS[fam]
        bsdf.inputs["Metallic"].default_value = metal
        bsdf.inputs["Roughness"].default_value = rough
        for k, v in extra.items():
            if k in bsdf.inputs:
                bsdf.inputs[k].default_value = v
        nt.links.new(info.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def _box_data(sx, sy, sz):
    """脚本系全尺寸 → (verts, faces)，法线朝外。"""
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    v = [(x, y, z) for z in (-hz, hz) for y in (-hy, hy) for x in (-hx, hx)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    return [(x, z_, y) for x, y, z_ in v], f      # Blender：x、y=进深、z=高


def _cyl_data(dia, h, seg=32):
    r = dia / 2
    v = [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)
         for z in (0.0, h) for i in range(seg)]
    f = [tuple(reversed(range(seg))), tuple(range(seg, 2 * seg))]
    f += [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)]
    return v, f


def _sphere_data(dia, seg=24, rings=12):
    """球心在原点：两个极点加中间各圈，面法线朝外。"""
    r = dia / 2
    v = [(0.0, 0.0, r)]
    v += [(r * math.sin(math.pi * j / rings) * math.cos(2 * math.pi * i / seg),
           r * math.sin(math.pi * j / rings) * math.sin(2 * math.pi * i / seg),
           r * math.cos(math.pi * j / rings)) for j in range(1, rings) for i in range(seg)]
    v.append((0.0, 0.0, -r))
    top, bottom = 0, len(v) - 1

    def ring(j, i):
        return 1 + (j - 1) * seg + i % seg

    f = [(top, ring(1, i), ring(1, i + 1)) for i in range(seg)]
    f += [(ring(j, i), ring(j + 1, i), ring(j + 1, i + 1), ring(j, i + 1)) for j in range(1, rings - 1) for i in range(seg)]
    f += [(bottom, ring(rings - 1, i + 1), ring(rings - 1, i)) for i in range(seg)]
    return v, f


def _obj(col, name, verts, faces, loc, color, material, kind, rot=0.0, scenes=None, glow=1.0, dims=None, z0=0.0,
         smooth=False):
    fam = family(material) or "默认"
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    if smooth:
        for p in me.polygons:
            p.use_smooth = len(p.vertices) == 4
    me.materials.append(_material(fam))
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = _rot_euler(rot)
    ob.color = hex_lin(color, glow)
    ob["kind"] = kind
    ob["material"] = material or ""
    ob["mat_family"] = fam
    if scenes:
        ob["scenes"] = sorted(set(scenes))
    if dims:
        ob["dims"] = [float(d) for d in dims]
        ob["srot"] = float(rot[1]) if isinstance(rot, (tuple, list)) else float(rot)
        ob["z0"] = float(z0)                 # 包围盒底相对物件原点的高度（cylinder 原点在底面）
    return ob


class Location:
    """总平面：房间摆放、门窗、地标。墙在 flush() 时按全部开口一次生成。"""

    def __init__(self, hexid, name):
        self.hexid, self.name = hexid, name
        self.rooms = {}
        self.openings = []   # dict(id, kind, axis, u0, u1, y0, y1, n0, n1, room, side, open_, name)
        self.panels = []     # 闭合门扇
        self.col = _col("shell")

    def room(self, key, name, at, size, height=2.6, rot_z=0, wall=("#d8d6d0", "漆"),
             floor=("#8a8078", "默认"), ceiling=("#e2e0da", "漆"), entry="z+", shell="closed", ground=None):
        """key = Spot hexid；size = (宽 x, 深 z) 室内净尺寸；entry = 入口所在墙。

        外景用 shell="open"：没有墙与天花，只有一块地面；ground = (高度, 颜色)，不给就在 0 高度用地板色。
        """
        if shell not in ("closed", "open"):
            raise ValueError(f"房间 {key}：shell 只能是 closed 或 open")
        self.rooms[key] = dict(key=key, name=name, at=at, rot_z=rot_z, size=size, height=height, wall=wall,
                               floor=floor, ceiling=ceiling, entry=(None if shell == "open" else entry),
                               rect=room_rect(at, size, rot_z), open=(shell == "open"), ground=ground)

    def corridor(self, key, at, size, height=2.6, rot_z=0, wall=("#d8d6d0", "漆"), floor=("#8a8078", "默认")):
        self.room(key, key, at, size, height, rot_z, wall, floor, entry=None)

    def _center(self, r, side, pos):
        """墙上一点（房间系 pos = 沿墙坐标）→ Blender 地面系 (X, Y)。"""
        lx, lz = (pos, r["size"][1] / 2) if side == "z+" else \
                 (pos, -r["size"][1] / 2) if side == "z-" else \
                 (r["size"][0] / 2, pos) if side == "x+" else (-r["size"][0] / 2, pos)
        x, z = rot_xz(lx, lz, r["rot_z"])
        return Vector((r["at"][0] + x, -(r["at"][1] + z)))

    def _opening(self, oid, kind, at, pos, size, y0, between=(), name=None):
        rkey, side = at.split(".")
        if rkey not in self.rooms:
            raise ValueError(f"{oid}：房间 {rkey} 未定义")
        r = self.rooms[rkey]
        if r.get("open"):
            raise ValueError(f"{oid}：房间 {rkey} 是敞开外壳，没有墙，开不了门窗")
        axis, n, slab = side_slab(r["rect"], r["rot_z"], side)
        c = self._center(r, side, pos)
        ni = 1 if axis == "x" else 0                      # 法向分量下标
        n0, n1 = c[ni], c[ni] + n[ni] * WALL_T
        reach = 0.0
        for k in between:                                   # 另一端已建模：通道打通到它的室内
            rb = self.rooms.get(k)
            if k == rkey or rb is None:
                continue
            bx0, bx1, by0, by1 = rb["rect"]
            step = 0.02
            for i in range(1, int(8.0 / step)):
                p = c + Vector(n) * (i * step)
                if bx0 < p.x < bx1 and by0 < p.y < by1:
                    reach = max(reach, i * step)
                    break
        if reach:
            n1 = c[ni] + n[ni] * reach
        op = dict(id=oid, kind=kind, axis=axis, u0=c[0 if axis == "x" else 1] - size[0] / 2,
                  u1=c[0 if axis == "x" else 1] + size[0] / 2, y0=y0, y1=y0 + size[1],
                  n0=min(n0, n1), n1=max(n0, n1), room=rkey, side=side, open_=bool(reach),
                  name=name or ("门" if kind == "door" else "窗"))
        self.openings.append(op)
        return op, slab, (n0 + n1) / 2

    def door(self, oid, between, at, pos, size, panel=("#6a5a48", "木"), name=None):
        """between 两端都建模 → 真开口；只到未建模区域 → 开口内放闭合门扇。size = (宽, 高)。"""
        op, slab, _ = self._opening(oid, "door", at, pos, size, 0.0, between, name)
        if not op["open_"]:
            self.panels.append(dict(id=oid, axis=op["axis"], u=(op["u0"] + op["u1"]) / 2,
                                    n=(slab[2] + slab[3]) / 2, w=size[0], h=size[1], panel=panel))

    def window(self, oid, on, side, pos, size, sill=0.9, name=None):
        """on = 房间 key；pos = 沿墙坐标（房间系）；size = (宽, 高)。"""
        self._opening(oid, "window", f"{on}.{side}", pos, size, sill, name=name)

    def landmark(self, lid, name, pos, kind=None, color="#2b2f3a", size=(20.0, 10.0)):
        """远景剪影卡，Location 坐标。"""
        v, f = _box_data(size[0], size[1], 0.05)
        _obj(_col("landmarks"), f"landmark_{lid}", v, f, Vector((pos[0], -pos[2], pos[1] + size[1] / 2)),
             color, "默认", "far", dims=(size[0], size[1], 0.05), z0=-size[1] / 2)

    def flush(self):
        """按全部房间与开口生成墙；组装脚本在所有 build 脚本跑完后调一次。"""
        t = WALL_T
        for r in self.rooms.values():
            x0, x1, y0, y1 = r["rect"]
            if r.get("open"):
                gy, gc = r.get("ground") or (0.0, r["floor"][0])
                v, f = _box_data(x1 - x0 + 2 * OPEN_APRON, t, y1 - y0 + 2 * OPEN_APRON)
                _obj(self.col, f"shell_{r['key']}_ground", v, f,
                     Vector(((x0 + x1) / 2, (y0 + y1) / 2, gy - t / 2)), gc, r["floor"][1], "shell")
                continue
            for nm, z, spec in (("floor", -t / 2, r["floor"]), ("ceiling", r["height"] + t / 2, r["ceiling"])):
                v, f = _box_data(x1 - x0 + 2 * t, t, y1 - y0 + 2 * t)
                _obj(self.col, f"shell_{r['key']}_{nm}", v, f, Vector(((x0 + x1) / 2, (y0 + y1) / 2, z)),
                     spec[0], spec[1], "shell")
            for side in ("z-", "z+", "x-", "x+"):
                axis, _, slab = side_slab(r["rect"], r["rot_z"], side)
                ops = [o for o in self.openings if o["axis"] == axis and o["u1"] > slab[0] + 1e-6
                       and o["u0"] < slab[1] - 1e-6 and o["n1"] > slab[2] + 1e-6 and o["n0"] < slab[3] - 1e-6]
                self._wall(r, side, axis, slab, ops)
        for p in self.panels:
            v, f = _box_data(p["w"], p["h"], 0.04) if p["axis"] == "x" else _box_data(0.04, p["h"], p["w"])
            loc = (p["u"], p["n"], p["h"] / 2) if p["axis"] == "x" else (p["n"], p["u"], p["h"] / 2)
            _obj(self.col, f"door_{p['id']}", v, f, Vector(loc), p["panel"][0], p["panel"][1], "opening")
        rooms = {k: dict(r, poly=[[r["rect"][0], r["rect"][1]], [r["rect"][2], r["rect"][1]], [r["rect"][2], r["rect"][3]],
                                 [r["rect"][0], r["rect"][3]]], base=0.0, level=0) for k, r in self.rooms.items()}
        bpy.context.scene["plan"] = json.dumps({"rooms": rooms, "openings": self.openings, "spot_rooms": _SPOT_ROOMS},
                                               ensure_ascii=False)   # check 读；poly / base / spot_rooms 同 scene_kit 的口径

    def _wall(self, r, side, axis, slab, ops):
        """带洞的墙 = 开口之间的整段 + 开口下方 / 上方的条，不用布尔。分段算法在 blend_rules.wall_segments。"""
        for i, (a, b, z0, z1) in enumerate(wall_segments(slab[0], slab[1], r["height"], [(o["u0"], o["u1"], o["y0"], o["y1"]) for o in ops])):
            if axis == "x":
                v, f = _box_data(b - a, z1 - z0, slab[3] - slab[2])
                loc = Vector(((a + b) / 2, (slab[2] + slab[3]) / 2, (z0 + z1) / 2))
            else:
                v, f = _box_data(slab[3] - slab[2], z1 - z0, b - a)
                loc = Vector(((slab[2] + slab[3]) / 2, (a + b) / 2, (z0 + z1) / 2))
            _obj(self.col, f"shell_{r['key']}_{side}_{i}", v, f, loc, r["wall"][0], r["wall"][1], "shell")


class Spot:
    """内容与机位：坐标默认跟随所在房间。"""

    def __init__(self, hexid, room=None, frame="room"):
        self.hexid, self.room, self.frame = hexid, room, frame
        self.col = _col("spot_" + hexid)
        self.far = _col("farfield_" + hexid)

    def _w(self, p):
        """脚本坐标 → Blender 世界坐标。"""
        if self.room is None or self.frame == "location":
            return Vector((p[0], -p[2], p[1]))
        r = _LOC.rooms[self.room]
        x, z = rot_xz(p[0], p[2], r["rot_z"])
        return Vector((r["at"][0] + x, -(r["at"][1] + z), p[1]))

    def _rr(self):
        return _LOC.rooms[self.room]["rot_z"] if self.room and self.frame == "room" else 0.0

    def _local(self, p):
        """脚本坐标 → 房间系坐标。"""
        if self.room is None or self.frame == "room":
            return [float(p[0]), float(p[1]), float(p[2])]
        r = _LOC.rooms[self.room]
        x, z = rot_xz(p[0] - r["at"][0], p[2] - r["at"][1], -r["rot_z"])
        return [x, float(p[1]), z]

    def _put(self, col, oid, name, verts, faces, pos, color, material, kind, rot, scenes, glow, dims, z0, smooth=False):
        rr = self._rr()
        rot = (rot[0], rot[1] + rr, rot[2]) if isinstance(rot, (tuple, list)) else rot + rr
        ob = _obj(col, f"{self.hexid}_{oid}", verts, faces, self._w(pos), color, material, kind,
                  rot, scenes, glow, dims, z0, smooth)
        ob["pid"], ob["pname"] = oid, name
        ob["spot_id"] = self.hexid
        return ob

    def box(self, oid, name, pos, size, color="#808080", material=None, desc=None, rot=0.0, scenes=None, glow=1.0):
        v, f = _box_data(*size)
        return self._put(self.col, oid, name, v, f, pos, color, material, "prop", rot, scenes, glow, size, -size[1] / 2)

    def cylinder(self, oid, name, pos, dia, h, color="#808080", material=None, desc=None, rot=0.0,
                 scenes=None, glow=1.0):
        return self._put(self.col, oid, name, *_cyl_data(dia, h), pos=pos, color=color, material=material,
                         kind="prop", rot=rot, scenes=scenes, glow=glow, dims=(dia, h, dia), z0=0.0, smooth=True)

    def plane(self, oid, name, pos, size, color="#808080", material=None, desc=None, rot=0.0, scenes=None, glow=1.0):
        """贴墙薄板，size = (宽, 高)。"""
        v, f = _box_data(size[0], size[1], 0.02)
        return self._put(self.col, oid, name, v, f, pos, color, material, "prop", rot, scenes, glow,
                         (size[0], size[1], 0.02), -size[1] / 2)

    def sphere(self, oid, name, pos, dia, color="#808080", material=None, desc=None, rot=0.0, scenes=None, glow=1.0):
        return self._put(self.col, oid, name, *_sphere_data(dia), pos=pos, color=color, material=material,
                         kind="prop", rot=rot, scenes=scenes, glow=glow, dims=(dia, dia, dia), z0=-dia / 2, smooth=True)

    def bevel(self, oid, width=0.02, segments=2):
        m = bpy.data.objects[f"{self.hexid}_{oid}"].modifiers.new("bevel", "BEVEL")
        m.width, m.segments, m.limit_method = width, segments, "ANGLE"

    def silhouette(self, oid, name, pos, size, color="#2b2f3a", rot=0.0, scenes=None, material="发光", glow=1.0):
        """剪影卡（远场 / 窗外天色），size = (宽, 高)。"""
        v, f = _box_data(size[0], size[1], 0.02)
        return self._put(self.far, oid, name, v, f, pos, color, material, "far", rot, scenes, glow,
                         (size[0], size[1], 0.02), -size[1] / 2)

    def _furniture(self, oid, name, parts, pos, rot, scenes, glow):
        """把一件组合家具的部件摆出去：部件的偏移先跟着家具转，再落到房间系。"""
        obs = []
        for p in parts:
            x, z = rot_xz(p["off"][0], p["off"][2], rot)
            at = (pos[0] + x, pos[1] + p["off"][1], pos[2] + z)
            pr = (p.get("tilt", 0.0), rot + p.get("yaw", 0.0), 0.0)
            if p["shape"] == "cyl":
                ob = self._put(self.col, f"{oid}_{p['id']}", name, *_cyl_data(p["size"][0], p["size"][1]), pos=at,
                               color=p["color"], material=p["mat"], kind="prop", rot=pr, scenes=scenes, glow=glow,
                               dims=(p["size"][0], p["size"][1], p["size"][0]), z0=0.0, smooth=True)
            else:
                ob = self._put(self.col, f"{oid}_{p['id']}", name, *_box_data(*p["size"]), pos=at, color=p["color"],
                               material=p["mat"], kind="prop", rot=pr, scenes=scenes, glow=glow, dims=p["size"],
                               z0=-p["size"][1] / 2)
            obs.append(ob)
        return obs

    def chair(self, oid, name, kind="gaming", pos=(0, 0, 0), rot=0.0, color="#2a2d33", accent=None, material="皮革",
              scenes=None, glow=1.0, desc=None):
        """组合家具·椅子：若干同名部件拼成一件。pos 是座面中心下方的地面点；rot=0 时人面朝 +z。

        kind：gaming 电竞椅（五爪底座、高靠背、头枕、腰靠、扶手）/ office 转椅 / dining 四腿靠背椅。
        color 是主色，accent 是撞色（不给就同主色）。
        """
        if kind not in ("gaming", "office", "dining"):
            raise ValueError(f"chair {oid}：kind 须为 gaming / office / dining")
        accent, frame = accent or color, "#3a3d42"
        P = []

        def box(pid, off, size, color_=None, mat=None, yaw=0.0, tilt=0.0):
            P.append(dict(id=pid, shape="box", off=off, size=size, color=color_ or color, mat=mat or material, yaw=yaw, tilt=tilt))

        if kind == "dining":
            for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
                box(f"leg{i}", (sx * 0.19, 0.225, sz * 0.19), (0.04, 0.45, 0.04), color, "原木")
            box("seat", (0.0, 0.475, 0.0), (0.44, 0.05, 0.44))
            box("upright_l", (-0.19, 0.71, -0.20), (0.04, 0.42, 0.04), color, "原木")
            box("upright_r", (0.19, 0.71, -0.20), (0.04, 0.42, 0.04), color, "原木")
            box("back", (0.0, 0.86, -0.20), (0.44, 0.20, 0.035))
        else:
            for i in range(5):                               # 五爪底座与脚轮
                a = i * 72.0
                dx, dz = math.sin(math.radians(a)), math.cos(math.radians(a))
                box(f"arm{i}", (0.15 * dx, 0.075, 0.15 * dz), (0.05, 0.045, 0.27), frame, "金属", yaw=a)
                P.append(dict(id=f"caster{i}", shape="cyl", off=(0.285 * dx, 0.0, 0.285 * dz), size=(0.055, 0.06),
                              color="#1c1e22", mat="塑"))
            P.append(dict(id="lift", shape="cyl", off=(0.0, 0.09, 0.0), size=(0.05, 0.17), color=frame, mat="金属"))
            P.append(dict(id="sleeve", shape="cyl", off=(0.0, 0.09, 0.0), size=(0.07, 0.08), color="#1c1e22", mat="塑"))
            if kind == "gaming":
                box("seat", (0.0, 0.47, 0.0), (0.52, 0.10, 0.52))
                box("bolster_l", (-0.245, 0.545, 0.0), (0.07, 0.06, 0.46), accent)
                box("bolster_r", (0.245, 0.545, 0.0), (0.07, 0.06, 0.46), accent)
                box("back", (0.0, 0.92, -0.26), (0.50, 0.80, 0.09), tilt=-10.0)
                box("stripe_l", (-0.13, 0.94, -0.207), (0.07, 0.66, 0.015), accent, tilt=-10.0)
                box("stripe_r", (0.13, 0.94, -0.207), (0.07, 0.66, 0.015), accent, tilt=-10.0)
                box("wing_l", (-0.28, 1.02, -0.22), (0.10, 0.40, 0.16), tilt=-10.0)
                box("wing_r", (0.28, 1.02, -0.22), (0.10, 0.40, 0.16), tilt=-10.0)
                box("headrest", (0.0, 1.20, -0.19), (0.30, 0.14, 0.12), accent)
                box("lumbar", (0.0, 0.80, -0.17), (0.34, 0.18, 0.10), accent)
            else:
                box("seat", (0.0, 0.47, 0.0), (0.50, 0.09, 0.50))
                box("back", (0.0, 0.82, -0.25), (0.48, 0.62, 0.08), tilt=-6.0)
            box("armpost_l", (-0.305, 0.58, -0.02), (0.05, 0.20, 0.06), frame, "金属")
            box("armpost_r", (0.305, 0.58, -0.02), (0.05, 0.20, 0.06), frame, "金属")
            box("armpad_l", (-0.305, 0.70, -0.01), (0.08, 0.04, 0.27), "#1c1e22", "塑")
            box("armpad_r", (0.305, 0.70, -0.01), (0.08, 0.04, 0.27), "#1c1e22", "塑")
        return self._furniture(oid, name, P, pos, rot, scenes, glow)

    def stool(self, oid, name, pos=(0, 0, 0), size=(0.34, 0.45, 0.34), color="#7a6a52", material="原木", rot=0.0,
              scenes=None, glow=1.0, desc=None):
        """组合家具·板凳：面板加四条腿。pos 是落地中心；size = (宽, 高, 深)。"""
        w, h, d = size
        P = [dict(id="top", shape="box", off=(0.0, h - 0.0225, 0.0), size=(w, 0.045, d), color=color, mat=material)]
        for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            P.append(dict(id=f"leg{i}", shape="box", off=(sx * (w / 2 - 0.035), (h - 0.045) / 2, sz * (d / 2 - 0.035)),
                          size=(0.04, h - 0.045, 0.04), color=color, mat=material))
        return self._furniture(oid, name, P, pos, rot, scenes, glow)

    def lights(self, scene_hexid, tod="夜晚", points=(), ambient=("#3a4450", 0.3), emission_boost=1.0):
        """每个 Scene 一个 lights_<hexid> collection；points 每项 (pos, 颜色, intensity)。"""
        if tod not in TODS:
            raise ValueError(f"lights {scene_hexid}：tod 须为 {TODS} 之一，与图 Scene.time_of_day 一致")
        col = _col("lights_" + scene_hexid)
        col["tod"], col["scene_id"] = tod, scene_hexid
        col["world_color"] = hex_lin(ambient[0])[:3]
        col["world_strength"] = ambient[1] * AMB_K
        col["emission_boost"] = float(emission_boost)
        for i, item in enumerate(points):
            pos, color, inten = item[:3]
            li = bpy.data.lights.new(f"light_{scene_hexid}_{i}", "POINT")
            li.energy, li.color, li.shadow_soft_size = inten * LIGHT_K, hex_lin(color)[:3], 0.08
            ob = bpy.data.objects.new(li.name, li)
            col.objects.link(ob)
            ob.location = self._w(pos)
            ob["kind"] = "light"

    def camera(self, scene_hexid, name, viewpoint="standing", zone="entry", pos=None, look_at=None,
               fov=60, note=""):
        """相机自定义属性承载 viewpoint / eye_height / zone / note，check 读它。fov 为竖直视场。

        zone：entry 在入口墙边往里看，reverse 在入口对面的墙边回看入口门，free 不查离墙距离（外景一律 free）。
        """
        if viewpoint not in VIEWPOINTS:
            raise ValueError(f"camera {scene_hexid}：viewpoint 须为 {tuple(VIEWPOINTS)} 之一")
        cam = bpy.data.cameras.new("cam_" + scene_hexid)
        cam.sensor_fit, cam.angle_y = "VERTICAL", math.radians(fov)
        cam.clip_start, cam.clip_end = 0.05, 300.0
        cam.dof.use_dof = False
        ob = bpy.data.objects.new("cam_" + scene_hexid, cam)
        self.col.objects.link(ob)
        p, q = self._w(pos), self._w(look_at)
        ob.location = p
        ob.rotation_euler = (q - p).to_track_quat("-Z", "Y").to_euler()
        ob["kind"], ob["scene_id"], ob["scene_name"], ob["spot_id"] = "cam", scene_hexid, name, self.hexid
        ob["viewpoint"], ob["eye_height"], ob["zone"], ob["note"] = viewpoint, float(pos[1]), zone, note
        ob["fov"] = float(fov)
        ob["lpos"], ob["look_at"] = self._local(pos), self._local(look_at)
        ob["room"] = self.room or ""
        return ob


_LOC = None
_SPOT_ROOMS = {}                                   # Spot hexid → 所在房间 key，写进场景属性 plan


def location(hexid, name=None, origin_note=None):
    """开始一个 Location 的总平面；返回 H。"""
    global _LOC
    _LOC = Location(hexid, name or hexid)
    _SPOT_ROOMS.clear()
    scene_setup()
    return _LOC


def spot(hexid, room=None, frame="room"):
    """开始一个 Spot；frame="location" 时坐标用总平面系。"""
    _SPOT_ROOMS[hexid] = room or ""
    return Spot(hexid, room, frame)


def flush():
    """按全部房间与开口生成墙；组装脚本在所有 build 脚本跑完后调一次。"""
    if _LOC is not None:
        _LOC.flush()


def scene_setup():
    """中性渲染设置（渲染图是底图不是成品）。"""
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.render.resolution_x, s.render.resolution_y = RES
    s.render.resolution_percentage = 100
    s.render.use_motion_blur = False
    s.render.film_transparent = False
    s.view_settings.view_transform, s.view_settings.look = "Standard", "None"
    s.view_settings.exposure, s.view_settings.gamma = 0.0, 1.0
    for k, v in (("taa_render_samples", 64), ("use_raytracing", False), ("use_fast_gi", False),
                 ("shadow_ray_count", 4), ("shadow_step_count", 8)):
        if hasattr(s.eevee, k):
            setattr(s.eevee, k, v)
    if s.world is None:
        s.world = bpy.data.worlds.new("World")
