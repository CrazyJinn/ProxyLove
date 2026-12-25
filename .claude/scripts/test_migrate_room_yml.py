"""test_migrate_room_yml.py — migrate_room_yml.py 单测（转换的纯逻辑，不连图库、不进 Blender）。

覆盖：门与窗的归一、房间的排布、总平面与 Spot 脚本的生成、物件的几种写法（cylinder 的原点在底面）、机位归一后的灯与相机、
窗外的天色卡、整个地点的转换（已有手写脚本时跳过、图上有而 room.yml 里没有的机位列出来）。
用到 07_场景美术/ 下 room.yml 的用例在文件不在时跳过。
用 dashboard venv 跑：python -m pytest .claude/scripts/test_migrate_room_yml.py -q
"""

from __future__ import annotations

import os
import sys

import pytest
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import migrate_room_yml as M  # noqa: E402

ASSET = M.SCRIPTS.parent.parent
LOC, SPOT = "04f5d8ae3e800001", "052300baa9800000"
YML = ASSET / "07_场景美术" / LOC / SPOT / f"{SPOT}.yml"
needs_yml = pytest.mark.skipif(not YML.is_file(), reason="没有样例 room.yml")


def _compile(lines_or_text, name="gen"):
    compile(lines_or_text if isinstance(lines_or_text, str) else "\n".join(lines_or_text), name, "exec")


@pytest.fixture
def doc():
    """样例：八楼出租屋·卧室的 room.yml（室内、一门一窗、四个机位）。"""
    if not YML.is_file():
        pytest.skip("没有样例 room.yml")
    return yaml.safe_load(YML.read_text(encoding="utf-8"))


# ── 门与窗 ──
@needs_yml
def test_door_and_windows(doc):
    room = doc["room"]
    d = M.door_of(room)
    assert (d["side"], d["along"], d["w"], d["h"], d["name"], d["center"]) == ("z+", 0.4, 0.85, 1.95, "入户门", (0.4, 1.49))
    (w,) = M.windows_of(room)
    assert (w["side"], w["along"], w["w"], w["h"], w["sill"], w["name"]) == ("z-", 0.0, 1.2, 1.3, 0.8, "卧室旧窗")
    assert M.door_of({"floor": [1, 1]}) is None and M.windows_of({}) == []
    on_x = M.windows_of({"windows": [{"id": "w9", "pos": [2.0, 1.4, 0.5], "size": [1.0, 1.0], "rot": [0, 90, 0]}]})
    assert (on_x[0]["side"], on_x[0]["along"], on_x[0]["sill"]) == ("x+", 0.5, 0.9)
    assert M.windows_of({"windows": [{"pos": [-3.0, 1.2, 0.0], "size": [1.0, 1.0], "rot": [0, 270, 0]}]})[0]["side"] == "x-"


# ── 排布 ──
def test_layout_rooms():
    a, b, c = dict(spot_id="a", size=(4.0, 3.0), open=False), dict(spot_id="b", size=(2.0, 2.4), open=False), \
        dict(spot_id="c", size=(10.0, 6.0), open=True)
    xs = M.layout_rooms([c, a, b])                       # 顺序乱给：室内排在前，外景在后
    assert xs["a"] == 2.0 and xs["b"] == pytest.approx(4.0 + 0.2 + 1.0)       # 净尺寸之间留 0.2 m
    assert xs["c"] > xs["b"] + 1.0 + M.OPEN_GAP                                   # 外景离室内足够远，地面不互相压


# ── 总平面 ──
@needs_yml
def test_room_lines_closed(doc):
    lines, r = M.room_lines("ROOM1", SPOT, "卧室", doc["room"], 0.0)
    _compile(lines)
    assert lines[0].startswith(f'H.room(ROOM1, "卧室", at=(0.0, 0.0), size=(3.6, 3.0), height=2.6') and lines[0].endswith('entry="z+")')
    assert lines[1] == 'H.door("door", between=(), at="052300baa9800000.z+", pos=0.4, size=(0.85, 1.95), name="入户门")'
    assert 'H.window("w1", on=ROOM1, side="z-", pos=0.0, size=(1.2, 1.3), sill=0.8, name="卧室旧窗")' in lines
    assert r == dict(size=(3.6, 3.0), entry="z+", door=(0.4, 1.49), open=False)


def test_room_lines_open_and_no_door():
    room = {"floor": [14.0, 12.0], "height": 7.0, "floor_color": "#9a958c", "shell": "open", "ground": {"y": -3.0, "color": "#7a8a94"},
            "door": {"side": "x+", "pos": [7.0, 0, 0.0], "size": [0.9, 2.0]}, "windows": [{"pos": [0, 1.4, 6.0], "size": [1, 1]}]}
    (line,), r = M.room_lines("ROOM2", "x", "江边树下", room, 151.0)
    _compile(line)
    assert line.endswith(', shell="open", ground=(-3.0, "#7a8a94"))') and "entry" not in line
    assert r["open"] and r["entry"] is None and r["door"] is None           # 外景没有门窗，也没有入口墙
    (line,), _ = M.room_lines("R", "x", "走廊", {"floor": [2.0, 4.0]}, 0.0)
    assert line.endswith('floor=("#8a8078", "默认"))') and "entry" not in line    # 没有门的房间没有入口墙


# ── 物件 ──
def test_object_line_each_type():
    base = dict(id="k", name="名", pos=[1.0, 0.5, -2.0])
    box = M.object_line(dict(base, size=[0.4, 1.0, 0.3], color="#112233", material="原木", rot=[5, 0, 7], desc="靠墙"))
    assert box == 'S.box("k", "名", pos=(1.0, 0.5, -2.0), size=(0.4, 1.0, 0.3), color="#112233", material="原木", desc="靠墙")'
    _compile(box)                                                            # rot 的 x / z 分量旧链不认，不搬
    cyl = M.object_line(dict(base, type="cylinder", size=[0.2, 4.2, 24]))
    assert cyl == 'S.cylinder("k", "名", pos=(1.0, -1.6, -2.0), dia=0.2, h=4.2)'   # room.yml 给中心，库要底面
    assert M.object_line(dict(base, type="plane", size=[1.4, 1.2], rot=[0, 90, 0])) == \
        'S.plane("k", "名", pos=(1.0, 0.5, -2.0), size=(1.4, 1.2), rot=90.0)'
    assert M.object_line(dict(base, type="sphere", size=[7.0, 7.0, 7.0], cname="树冠")) == \
        'S.sphere("k", "树冠", pos=(1.0, 0.5, -2.0), dia=7.0)'                  # 有 cname 用 cname
    for line in (cyl,):
        _compile(line)


# ── 机位 ──
@needs_yml
def test_scene_lines(doc):
    room_r = dict(size=(3.6, 3.0), entry="z+", door=(0.4, 1.49), open=False)
    lights, camera = M.scene_lines(doc["scenes"][0], {"name": "电脑桌前", "tod": "夜晚"}, room_r)
    _compile([lights, camera])
    assert lights.startswith('S.lights("04fb56fa62800000", tod="夜晚", points=[((1.15, 0.95, -1.15), "#bcd4f0", 1.54)]')
    assert lights.endswith('ambient=("#3a4450", 0.25))') and 2.2 * M.POINT_K == pytest.approx(1.54)
    assert camera.startswith('S.camera("04fb56fa62800000", "电脑桌前", viewpoint="standing", zone="entry", pos=(-0.85, 1.6, 1.38)')
    assert camera.endswith('fov=60.0, note="迁移自 room.yml")')               # 本来就在契约内：只留来源说明
    morning = doc["scenes"][3]
    assert morning["camera"]["look_at"][1] > morning["camera"]["pos"][1]      # 旧机位略仰
    camera = M.scene_lines(morning, {"tod": "清晨"}, room_r)[1]
    assert 'zone="entry"' in camera and "俯仰" in camera                      # 归一：收到水平，写进 note
    _compile(camera)
    lights = M.scene_lines(doc["scenes"][0], None, room_r)[0]
    assert 'tod="白天"' in lights                                             # 图上没有时段：退回白天


# ── 窗外的天色卡 ──
def test_sky_lines_per_window_per_tod():
    room = {"floor": [4.0, 3.0], "windows": [{"id": "w1", "pos": [0.0, 1.4, -1.5], "size": [1.6, 1.2]},
                                             {"id": "w2", "pos": [2.0, 1.4, 0.0], "size": [1.6, 1.2], "rot": [0, 90, 0]}]}
    one = M.sky_lines(room, {"s1": "白天"})
    assert one == ['S.silhouette("sky_w1_白天", "窗外天光", pos=(0.0, 1.4, -1.7), size=(2.2, 1.6), rot=0, color="#dfe8f0", glow=0.7)',
                   'S.silhouette("sky_w2_白天", "窗外天光", pos=(2.2, 1.4, 0.0), size=(2.2, 1.6), rot=90, color="#dfe8f0", glow=0.7)']
    two = M.sky_lines(room, {"s1": "夜晚", "s2": "白天", "s3": "别的值"})
    assert len(two) == 4 and all("scenes=" in x for x in two)              # 几个时段就几张卡，按 Scene 切换
    assert any('"s1"' in x and "深夜窗外" in x for x in two) and any('"s2"' in x and '"s3"' in x for x in two)
    assert M.sky_lines({"floor": [1, 1]}, {"s1": "白天"}) == []
    _compile(two)


# ── 整个地点 ──
@needs_yml
def test_convert_location(tmp_path, monkeypatch, doc):
    root = tmp_path / "07_场景美术"
    monkeypatch.setattr(M, "DATA", root)
    spot_dir = root / LOC / SPOT
    spot_dir.mkdir(parents=True)
    (spot_dir / f"{SPOT}.yml").write_text(YML.read_text(encoding="utf-8"), encoding="utf-8")
    info = {"name": "八楼出租屋", "spots": {SPOT: {"name": "卧室", "dsl_path": f"07_场景美术/{LOC}/{SPOT}/{SPOT}.yml",
                                                 "scenes": {"04fb56fa62800000": {"name": "电脑桌前", "tod": "夜晚", "status": 11},
                                                            "00000000000000ff": {"name": "图上新增的机位", "tod": "白天", "status": 0}}}}}
    res = M.convert_location(LOC, info)
    assert res["spots"] == 1 and res["scenes"] == 4 and res["open"] == 0 and not res["skipped"]
    assert res["missing"] == [f"{SPOT}:00000000000000ff"]
    lscript, sscript = root / LOC / f"{LOC}.build.py", spot_dir / f"{SPOT}.build.py"
    assert lscript.read_text(encoding="utf-8").startswith(M.MARK + "\n") and sscript.read_text(encoding="utf-8").startswith(M.MARK)
    code = sscript.read_text(encoding="utf-8")
    _compile(code)
    _compile(lscript.read_text(encoding="utf-8"))
    assert f'S = L.spot("{SPOT}", room="{SPOT}")' in code and code.count("S.camera(") == 4 and "S.silhouette(" in code
    assert 'S.camera("04fb56fa62800000", "电脑桌前"' in code                   # Scene 名取图上的
    assert M.convert_location(LOC, info)["spots"] == 1                        # 自己转出来的可以重转
    lscript.write_text("# 手写的总平面\nimport blend_lib as L\n", encoding="utf-8")
    assert M.convert_location(LOC, info)["skipped"]                           # 手写的不碰
    assert M.convert_location(LOC, info, force=True)["spots"] == 1            # --force 才覆盖


def test_yml_path_points_at_frozen_file(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "DATA", tmp_path / "07_场景美术")
    (tmp_path / "07_场景美术" / "L" / "S").mkdir(parents=True)
    (tmp_path / "07_场景美术" / "L" / "S" / "S.yml").write_text("location: {}\n", encoding="utf-8")
    assert M.yml_path("L", "S", "07_场景美术/L/S/S.build.py") == "07_场景美术/L/S/S.yml"   # 已切到 build 脚本：取同名的 room.yml
    assert M.yml_path("L", "S", "07_场景美术/L/S/S.yml") == "07_场景美术/L/S/S.yml"
    assert M.yml_path("L", "T", None) is None
    assert M.yml_path("L", "S", "") == "07_场景美术/L/S/S.yml"             # 图上没登记、磁盘上有 room.yml：也认
