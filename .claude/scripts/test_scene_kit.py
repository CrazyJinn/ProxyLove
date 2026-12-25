"""test_scene_kit.py — scene_kit.py 单测：用假的 bpy / mathutils（fake_bpy.py）顶替，只验结构（命名、属性、坐标换算、场景属性 plan）。

不代替 Blender 实跑：材质节点、渲染、真实 API 行为这里都没验。真实验证在生成机：blend_run.py build,check,plan --loc <hexid>。
用 dashboard venv 跑：python -m pytest .claude/scripts/test_scene_kit.py -q
"""

from __future__ import annotations

import json
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fake_bpy  # noqa: E402
import test_svg_plan as T  # noqa: E402


@pytest.fixture()
def kit(tmp_path):
    bpy = fake_bpy.reset()
    import scene_kit as K
    svg = tmp_path / "loc.svg"
    svg.write_text(T._svg(T.F1), encoding="utf-8")
    K.build_shell(str(svg))
    return K, bpy


def test_shell_objects(kit):
    K, bpy = kit
    objs = {o.name: o for o in bpy.data.objects.all}
    fl = objs["shell_S1_floor_0"]
    assert fl["kind"] == "shell" and fl["level"] == 1 and fl["room"] == "S1"
    assert tuple(fl.location) == (3.0, 4.0, -0.05)                      # 客厅地板中心：图纸坐标，顶面在 0
    assert tuple(objs["shell_S3_floor_0"].location) == (6.0, 4.0, 2.95)   # 二层地面 = 一层层高
    assert objs["shell_S3_floor_0"]["level"] == 2
    assert all(o in bpy.data.collections.get("shell").objects for n, o in objs.items() if n.startswith("shell_"))
    assert "shell_L2R2_ceiling_0" in objs and "shell_L1R3_floor_0" in objs
    assert not any(n.startswith("shell_L2R2_floor") or n.startswith("shell_L1R3_ceiling") for n in objs)


def test_spot_mesh_camera_lights_register(kit):
    K, bpy = kit
    S = K.spot("S3")
    assert S.base == 3.0 and S.z(1.2) == 4.2 and K.spot("S3", room="S3").room.name == "卧室"
    with pytest.raises(ValueError):
        K.spot("nope")
    with pytest.raises(ValueError):
        K.spot("S3", room="nope")
    bed = S.mesh("bed", "单人床", *K.box(2.0, 0.5, 1.0), pos=(6, 0, 1), color="#5a6a8a", material="布")
    assert bed.name == "S3_bed" and tuple(bed.location) == (6.0, 1.0, 3.0)
    assert bed["kind"] == "prop" and (bed["pid"], bed["pname"], bed["spot_id"]) == ("bed", "单人床", "S3")
    assert bed["dims"] == [2.0, 0.5, 1.0] and bed["z0"] == -0.25 and bed["lcenter"] == [0.0, 0.0, 0.0]
    assert bed["mat_family"] == "布" and bed in bpy.data.collections.get("spot_S3").objects
    sky = S.mesh("sky", "深夜窗外", *K.box(1.8, 2.0, 0.02), pos=(6, 1.4, 8), color="#0d1420", material="发光",
                 kind="far", glow=0.6)
    assert sky["kind"] == "far" and sky["mat_family"] == "发光"
    with pytest.raises(ValueError):
        S.mesh("x", "y", *K.box(1, 1, 1), kind="shell")
    S.bevel("bed", width=0.02)
    assert [(m.type, m.width, m.segments) for m in bpy.data.objects["S3_bed"].modifiers] == [("BEVEL", 0.02, 2)]

    cube = bpy.data.objects.new("Cube", bpy.data.meshes.new("Cube"))
    cube.data.from_pydata(*K.box(1.8, 0.8, 0.9)[:1], [], K.box(1.8, 0.8, 0.9)[1])
    tmp = fake_bpy.Col("Collection")
    tmp.objects.link(cube)
    bpy.data.collections.all.append(tmp)
    K.register(cube, "沙发", spot_id="S1", material="布", color="#556677", scenes=["sc2", "sc1"])
    assert cube.name == "S1_Cube" and cube["pname"] == "沙发" and cube["scenes"] == ["sc1", "sc2"]
    assert cube["dims"] == [1.8, 0.8, 0.9] and cube.users_collection == [bpy.data.collections.get("spot_S1")]
    with pytest.raises(ValueError):
        K.register(bpy.data.objects.new("Loose", bpy.data.meshes.new("Loose")), "没归属")

    cam = K.camera("S3", "sc1", "卧室-白天", pos=(6, 1.55, 7), look_at=(6, 1.2, 0), fov=55, note="自门口向里")
    assert cam.name == "cam_sc1" and tuple(cam.location) == (6.0, 7.0, 4.55)
    assert cam["lpos"] == [6.0, 1.55, -7.0] and cam["look_at"][:2] == [6.0, 1.2] and abs(cam["look_at"][2]) < 1e-9
    assert (cam["room"], cam["level"], cam["eye_height"], cam["zone"], cam["fov"]) == ("S3", 2, 1.55, "free", 55.0)
    assert math.isclose(cam.data.angle_y, math.radians(55))
    with pytest.raises(ValueError):
        K.camera("S3", "sc9", "x", (0, 1.5, 0), (0, 1.2, 1), viewpoint="kneeling")

    K.lights("S3", "sc1", "夜晚", points=[((6, 2.2, 4), "#ffe9c8", 0.8)], ambient=("#3a4450", 0.3))
    lc = bpy.data.collections.get("lights_sc1")
    assert lc["tod"] == "夜晚" and lc["world_strength"] == 0.3 * 2.5
    assert tuple(lc.objects[0].location) == (6.0, 4.0, 5.2) and lc.objects[0].data.energy == 0.8 * 40.0
    with pytest.raises(ValueError):
        K.lights("S3", "sc1", "午夜")


def test_finish_writes_plan(kit):
    K, bpy = kit
    with pytest.raises(RuntimeError):
        import scene_kit
        saved, scene_kit._PLAN = scene_kit._PLAN, None
        try:
            scene_kit.finish()
        finally:
            scene_kit._PLAN = saved
    K.finish()
    plan = json.loads(bpy.context.scene["plan"])
    assert set(map(tuple, plan["rooms"]["S1"]["poly"])) == {(0, 0), (6, 0), (6, 8), (0, 8)}
    assert (plan["rooms"]["S3"]["base"], plan["rooms"]["S3"]["level"], plan["rooms"]["S3"]["height"]) == (3.0, 2, 2.8)
    assert plan["spot_rooms"] == {"S1": "S1", "S2": "S2", "S3": "S3"}
    assert {(o["kind"], o["room"]) for o in plan["openings"] if o["level"] == 1} == {("door", "S1"), ("door", "S2"), ("window", "S1")}


def test_shell_zone_parts(tmp_path):
    bpy = fake_bpy.reset()
    import scene_kit as K
    svg = tmp_path / "loc.svg"
    svg.write_text(T._svg(T.Z1_CLEAN), encoding="utf-8")
    K.build_shell(str(svg))
    objs = {o.name: o for o in bpy.data.objects.all}
    assert objs["zone_z_ride"]["kind"] == "shell" and tuple(objs["zone_z_ride"].location) == (10.0, 25.0, 1.8)   # 圆柱：圆心 + 半高
    assert tuple(objs["zone_z_plaza_0"].location) == (12.0, 7.0, 0.01) and objs["zone_z_plaza_0"]["room"] == "site"
    assert not any(n.startswith("zone_z_track") for n in objs)
    S = K.spot("P1")
    K.camera(S.hexid, "sc1", "游乐园", pos=(5, 1.5, 5), look_at=(5, 1.2, 30), fov=60)
    K.finish()
    plan = json.loads(bpy.context.scene["plan"])
    assert [z["name"] for z in plan["zones"]] == ["入园广场", "旋转木马", "售票亭", "停车场", "过山车轨道", "入园闸机"]
    assert len(plan["zones"][1]["poly"]) == 24 and plan["zones"][1]["h"] == 3.6
