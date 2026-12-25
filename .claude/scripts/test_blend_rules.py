"""test_blend_rules.py — blend_rules.py 单测（纯逻辑，不进 Blender、不连图库）。

覆盖：材质词族匹配（存量 room.yml 用到的词全覆盖）、带洞墙的分段、房间包围盒与墙的走向、九宫格、投影与视锥剔除、
对话线、色块对照、指纹稳定性、槽位图形状、机位归一（合成用例 + 存量 room.yml 的全部机位落在契约内）、
与 check_framing.py 的阈值同值。用到 07_场景美术/ 下 room.yml 的用例在文件不在时跳过。
用 dashboard venv 跑：python -m pytest .claude/scripts/test_blend_rules.py -q
"""

from __future__ import annotations

import glob
import importlib.util
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blend_rules as R  # noqa: E402

ASSET = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOM_YML = sorted(glob.glob(os.path.join(ASSET, R.DATA_DIRNAME, "*", "*", "*.yml")))


# ── 材质 ──
def test_family_longest_first():
    assert R.family("") == "默认"
    assert R.family(None) == "默认"
    assert R.family("不锈钢") == "金属"
    assert R.family("镜面玻璃") == "镜面"          # 长词优先，不被「玻璃」抢走
    assert R.family("玻璃屏") == "玻璃"
    assert R.family("金属镀铬") == "镀铬"
    assert R.family("原木茅草") == "原木"
    assert R.family("亚克力灯板") == "塑"
    assert R.family("花岗岩") == "石"
    assert R.family("陶盆绿植") == "瓷"
    assert R.family("芦苇") == "毯"
    assert R.family("不存在的材质") is None
    assert all(fam in R.MATERIALS for fam in dict(R._WORDS).values())


@pytest.mark.skipif(not ROOM_YML, reason="没有存量 room.yml")
def test_family_covers_existing_room_yml():
    import yaml

    words = set()
    for f in ROOM_YML:
        for o in (yaml.safe_load(open(f, encoding="utf-8")) or {}).get("objects") or []:
            if isinstance(o, dict) and o.get("material"):
                words.add(o["material"])
    missing = sorted(w for w in words if R.family(w) is None)
    assert words and not missing, f"未映射材质：{missing}"


# ── 墙与房间 ──
def test_wall_segments_no_opening():
    assert R.wall_segments(0.0, 4.0, 2.6, []) == [(0.0, 4.0, 0.0, 2.6)]


def test_wall_segments_door_and_window():
    door = [(1.0, 1.9, 0.0, 1.95)]
    assert R.wall_segments(0.0, 4.0, 2.6, door) == [(0.0, 1.0, 0.0, 2.6), (1.0, 1.9, 1.95, 2.6), (1.9, 4.0, 0.0, 2.6)]
    window = [(1.0, 2.2, 0.9, 2.1)]
    assert R.wall_segments(0.0, 4.0, 2.6, window) == [
        (0.0, 1.0, 0.0, 2.6), (1.0, 2.2, 0.0, 0.9), (1.0, 2.2, 2.1, 2.6), (2.2, 4.0, 0.0, 2.6)]


def test_wall_segments_sorted_clipped_and_area_kept():
    ops = [(2.5, 3.2, 0.9, 2.1), (0.4, 1.4, 0.0, 2.0), (3.8, 5.0, 0.9, 2.1)]   # 乱序、最后一个伸出墙外
    segs = R.wall_segments(0.0, 4.0, 2.6, ops)
    assert segs == [(0.0, 0.4, 0.0, 2.6), (0.4, 1.4, 2.0, 2.6), (1.4, 2.5, 0.0, 2.6), (2.5, 3.2, 0.0, 0.9),
                    (2.5, 3.2, 2.1, 2.6), (3.2, 3.8, 0.0, 2.6), (3.8, 4.0, 0.0, 0.9), (3.8, 4.0, 2.1, 2.6)]
    wall = sum((b - a) * (z1 - z0) for a, b, z0, z1 in segs)
    holes = sum((min(b, 4.0) - a) * (y1 - y0) for a, b, y0, y1 in ops)
    assert wall + holes == pytest.approx(4.0 * 2.6)


def test_room_rect_and_side_slab():
    assert R.room_rect((0, 0), (4, 3), 0) == (-2, 2, -1.5, 1.5)
    assert R.room_rect((10, 20), (4, 3), 90) == (8.5, 11.5, -22.0, -18.0)   # 90° 后宽深互换；Blender 的 y = -(脚本 z + 摆放 z)
    with pytest.raises(ValueError):
        R.room_rect((0, 0), (4, 3), 45)
    for side, n, span in (("z+", (0, -1), (-1.6, -1.5)), ("z-", (0, 1), (1.5, 1.6)),   # 脚本 +z 是 Blender 的 -y
                          ("x+", (1, 0), (2.0, 2.1)), ("x-", (-1, 0), (-2.1, -2.0))):
        axis, normal, slab = R.side_slab((-2, 2, -1.5, 1.5), 0, side)
        assert (axis, normal) == ("x" if side[0] == "z" else "y", n) and tuple(slab[2:]) == span, side   # 墙贴在净尺寸之外
    assert R.side_slab((-2, 2, -1.5, 1.5), 90, "z+")[0] == "y"                            # 房间转 90°，墙的走向跟着转


# ── 九宫格与色块对照 ──
def test_pos_word():
    assert R.pos_word([0, 0, 10, 10]) == "左上"
    assert R.pos_word([45, 45, 10, 10]) == "中中"
    assert R.pos_word([90, 90, 10, 10]) == "右下"
    assert R.pos_word([28, 0, 10, 10]) == "左上" and R.pos_word([29, 0, 10, 10]) == "中上"


def test_mapping_line_filters_and_dedups():
    res = {"info": {"items": [
        {"kind": "prop", "name": "椅子", "bbox": [50, 60, 10, 10], "area": 3.0},
        {"kind": "prop", "name": "椅子", "bbox": [52, 64, 6, 6], "area": 1.0},      # 同名只写一次
        {"kind": "prop", "name": "门缝里的柜子", "bbox": [80, 60, 2, 2], "area": 0.1},   # 露出太少，不列
        {"kind": "far", "name": "深夜窗外", "bbox": [0, 0, 40, 40], "area": 9.0},   # 剪影卡不列
        {"kind": "prop", "name": "单人床", "bbox": [5, 70, 20, 20], "area": 4.0},
    ], "openings": [{"name": "卧室旧窗", "bbox": [20, 20, 30, 30]}, {"name": "画外的门", "bbox": None}]}}
    line = R.mapping_line(res)
    assert line.startswith("参考图是色块布局图，各色块是什么（位置按画面方向）：")
    assert "左下：单人床" in line and "中中：卧室旧窗、椅子" in line and "中下：椅子" in line
    assert "柜子" not in line and "窗外" not in line and "画外的门" not in line
    assert R.mapping_line({"info": {}}) == ""


# ── 投影（Blender 系：x、y、z 向上；朝 -y 看时右手边是 -x）──
def test_cam_look_basis_and_bbox():
    cam = R.Cam.look((0, 3, 1.6), (0, 0, 1.6), 60)
    assert cam.f == (0, -1, 0) and cam.r == (-1, 0, 0) and cam.u == (0, 0, 1)
    assert cam.basis((0, 0, 1.6)) == (3, 0, 0)
    assert cam.bbox([(0, 0, 1.6)]) == [50, 50, 0, 0]
    right = cam.bbox([(-1, 0, 1.6)])
    assert right[0] > 50 and right[0] + right[2] <= 100
    up = cam.bbox([(0, 0, 2.6)])
    assert up[1] < 50                                        # y 从顶往下量
    quad = [(dx, 0, 1.6 + dz) for dx in (-1, 1) for dz in (-1, 1)]      # 3 m 外 2 × 2 的立面
    assert cam.bbox(quad) == [31, 21, 38, 58]
    assert cam.bbox(corners_of((0, 0, 1.6), (2, 2, 2))) == [21, 7, 58, 87]   # 立方体：近处的角撑大投影框
    assert cam.ray_dir(50, 50) == pytest.approx(cam.f)
    assert sum(a * b for a, b in zip(cam.ray_dir(100, 50), cam.r)) > 0
    assert sum(a * b for a, b in zip(cam.ray_dir(50, 0), cam.u)) > 0
    assert cam.angle((-2, 0, 1.6)) == pytest.approx(math.degrees(math.atan2(2, 3)))
    assert cam.angle((2, 0, 1.6)) < 0
    assert cam.half_h == pytest.approx(math.degrees(math.atan(cam.thh)))


def test_cam_culled():
    cam = R.Cam.look((0, 3, 1.6), (0, 0, 1.6), 60)

    def cube(c, s=0.2):
        return corners_of(c, (2 * s, 2 * s, 2 * s))

    assert not cam.culled(cube((0, 0, 1.6)))
    assert cam.culled(cube((0, 6, 1.6)))                     # 相机身后
    assert cam.culled(cube((0, -100, 1.6)))                  # 远于 FAR
    assert cam.culled(cube((60, 0, 1.6))) and cam.culled(cube((0, 0, 60))) and cam.culled(cube((0, -60, 1.6)))
    assert cam.bbox(cube((0, 3, 1.6))) == [0, 0, 100, 100]   # 跨到相机身后按整幅算


def corners_of(c, s):
    return [(c[0] + dx * s[0] / 2, c[1] + dy * s[1] / 2, c[2] + dz * s[2] / 2)
            for dx in (-1, 1) for dy in (-1, 1) for dz in (-1, 1)]


def test_horizon_and_pitch_max():
    assert R.horizon_pct(0, 60) == pytest.approx(50)
    assert R.pitch_max(50) == pytest.approx(15)             # 视场 50° 时俯仰的上限起作用
    assert R.horizon_pct(R.pitch_max(40), 40) == pytest.approx(20)   # 视场 40° 时视平线的下限起作用
    assert R.pitch_max(40) < 15 == R.pitch_max(75)          # 视场再宽，俯仰也至多 15°
    assert R.horizon_pct(R.pitch_max(75), 75) >= 20


# ── 对话线 ──
def test_behind_dialogue():
    assert R.behind_dialogue([10, 77, 20, 20])
    assert not R.behind_dialogue([10, 76, 20, 20])
    assert not R.behind_dialogue([10, 70, 20, 20])


def test_dialogue_hits_merges_same_name_parts():
    items = [
        {"kind": "prop", "name": "电竞椅", "bbox": [40, 60, 10, 14], "area": 2.0},      # 靠背露在对话线以上
        {"kind": "prop", "name": "电竞椅", "bbox": [42, 80, 6, 15], "area": 1.0},      # 底座在对话框后面
        {"kind": "prop", "name": "床头小板凳", "bbox": [56, 79, 10, 20], "area": 1.0},
        {"kind": "prop", "name": "门缝里的柜子", "bbox": [80, 80, 2, 2], "area": 0.1},  # 不进提示词
        {"kind": "far", "name": "深夜窗外", "bbox": [0, 80, 40, 20], "area": 5.0},
    ]
    assert R.dialogue_hits(items) == ["床头小板凳"]


# ── 指纹 ──
def _fp(items, slot=(2.5, 2.4, 2.6), pos=(1.0, 1.55, 1.2), pitch=8.0, fov=60.0):
    return R.fingerprint(pos, pitch, -0.13917310096, fov, items, slot)


def test_fingerprint_ignores_names_and_lights_only_tracks_geometry():
    a = [{"id": "chair_back", "bbox": [40, 50, 12, 30], "depth": 2.5, "name": "椅子"},
         {"id": "desk", "bbox": [60, 55, 30, 40], "depth": 3.1, "name": "旧电脑桌"}]
    b = [dict(a[0], name="电竞椅"), dict(a[1], name="桌子", area=9.9)]      # 改名、改露出面积：指纹不变
    assert _fp(a) == _fp(b)
    moved = [a[0], dict(a[1], bbox=[58, 55, 30, 40])]
    assert _fp(a) != _fp(moved)                                         # 挪了桌子：看得见它的机位才变
    assert _fp(a) != _fp(a, slot=(2.5, 2.4, 2.7))
    assert _fp(a, pitch=9.0) != _fp(a) and _fp(a, pos=(1.0, 1.55, 1.2004)) == _fp(a)   # 毫米级不算变


# ── 槽位图 ──
def test_slot_shapes_1536():
    s = R.slot_shapes(1536, 1024)
    t = 3
    assert s[-2] == (0, 784, 1536, 1024, "ff4fd8", 0.22)                 # 对话框盖住底部 240 px
    assert s[-1] == (0, 784 - t, 1536, 784 + t, "ff4fd8", 0.85)
    cyan = [r for r in s if r[4] == "39d0ff"]
    thick = [r for r in cyan if r[2] - r[0] == 2 * t]                    # 中位大小立绘的竖线：三槽各两条
    assert len(cyan) == 18 and len(thick) == 6
    xs = sorted(r[0] + t for r in thick)
    assert xs[0] == 154 and xs[-1] == 1382                               # 左槽左缘在画宽 10%，右槽右缘在 90%
    assert xs[2] + 372 == xs[3]                                          # 中槽居中
    assert all(r[1] == 293 and r[3] == 784 for r in thick)               # 顶边 293，侧边画到对话框顶边为止
    assert all(0 <= r[0] <= r[2] <= 1536 and 0 <= r[1] <= r[3] <= 1024 for r in s)
    thin = [r for r in cyan if r[2] - r[0] == 2]
    assert len(thin) == 6 and all(r[1] == 262 for r in thin)             # 偏大的立绘顶边更高


def test_slot_shapes_scales_with_width():
    s = R.slot_shapes(768, 512)
    assert s[-2] == (0, 392, 768, 512, "ff4fd8", 0.22)
    assert s[-1][2] == 768 and all(0 <= r[3] <= 512 for r in s)


# ── 与 check_framing.py 同阈值 ──
def test_same_thresholds_as_check_framing():
    path = os.path.join(ASSET, ".claude", "skills", "scene-designer", "scripts", "check_framing.py")
    spec = importlib.util.spec_from_file_location("check_framing", path)
    cf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cf)
    for name in ("PORTRAIT_X", "FOOT_Y", "OVERLAP_MAX", "NEAR_R1", "NEAR_R2", "AREA_MAX", "CENTER_IMG_H", "LOW_HEIGHT",
                 "IMG_H_MIN", "ASPECT"):
        assert getattr(R, name) == getattr(cf, name), name


# ── 机位归一 ──
ROOM = dict(size=(4.0, 3.0), entry="z+", door=(0.4, 1.49), open=False)


def _pitch_horizon(n, fov):
    dy = n["pos"][1] - n["look_at"][1]
    hz = math.hypot(n["look_at"][0] - n["pos"][0], n["look_at"][2] - n["pos"][2])
    p = math.degrees(math.atan2(dy, hz))
    return p, R.horizon_pct(p, fov)


def test_normalize_camera_eye_height():
    n = R.normalize_camera((0, 2.45, 1.0), (0, 1.0, -1.0), 60, ROOM)
    assert n["viewpoint"] == "standing" and n["pos"][1] == 1.70 and "眼高 2.45→1.70" in n["notes"][0]
    assert R.normalize_camera((0, 1.2, 1.0), (0, 1.0, -1.0), 60, ROOM)["viewpoint"] == "seated"
    assert R.normalize_camera((0, 1.33, 1.0), (0, 1.0, -1.0), 60, ROOM)["pos"][1] == 1.30
    assert R.normalize_camera((0, 1.36, 1.0), (0, 1.0, -1.0), 60, ROOM)["pos"][1] == 1.40
    assert R.normalize_camera((0, 0.7, 1.0), (0, 0.5, -1.0), 60, ROOM)["viewpoint"] == "lying"


def test_normalize_camera_pitch_into_contract():
    up = R.normalize_camera((0, 1.6, 1.0), (0, 1.9, -1.0), 50, ROOM)           # 略仰：收到水平
    p, h = _pitch_horizon(up, 50)
    assert p == pytest.approx(0) and h == pytest.approx(50) and any("俯仰" in x for x in up["notes"])
    down = R.normalize_camera((0, 1.6, 1.0), (0, -3.0, -1.0), 50, ROOM)        # 俯得太狠：收到契约内
    p, h = _pitch_horizon(down, 50)
    assert p == pytest.approx(15) and h >= 20
    down40 = R.normalize_camera((0, 1.6, 1.0), (0, -3.0, -1.0), 40, ROOM)
    assert _pitch_horizon(down40, 40)[1] == pytest.approx(20)
    keep = R.normalize_camera((0, 1.6, 1.0), (0, 1.15, -1.0), 60, ROOM)        # 本来就在契约内：不动
    assert keep["look_at"] == pytest.approx((0, 1.15, -1.0)) and keep["notes"] == []


def test_normalize_camera_zone():
    entry = R.normalize_camera((0, 1.6, 1.0), (0, 1.4, -1.0), 60, ROOM)        # 离入口墙 0.5 m
    assert entry["zone"] == "entry"
    rev = R.normalize_camera((-0.6, 1.6, -1.0), (0.4, 1.2, 1.49), 60, ROOM)    # 贴对墙回看，门在画内
    assert rev["zone"] == "reverse"
    mid = R.normalize_camera((0, 1.6, 0.0), (0, 1.4, -1.0), 60, ROOM)          # 站在房间中间
    assert mid["zone"] == "free"
    away = R.normalize_camera((0.0, 1.6, -1.0), (0, 1.4, -1.49), 30, ROOM)    # 贴对墙但背对着门
    assert away["zone"] == "free"
    outside = R.normalize_camera((0, 1.6, 0.0), (0, 1.4, -1.0), 60, dict(ROOM, open=True))
    assert outside["zone"] == "free"
    nodoor = R.normalize_camera((0, 1.6, 1.0), (0, 1.4, -1.0), 60, dict(size=(4.0, 3.0)))
    assert nodoor["zone"] == "free"


@pytest.mark.skipif(not ROOM_YML, reason="没有存量 room.yml")
def test_normalize_camera_on_existing_room_yml():
    import yaml

    n_cam, changed = 0, 0
    for f in ROOM_YML:
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        room, door = d.get("room") or {}, (d.get("room") or {}).get("door") or None
        open_shell = (room.get("shell") == "open")
        entry = door.get("side") if door and not open_shell else None
        dpos = (door["pos"][0], door["pos"][2]) if door else None
        for s in d.get("scenes") or []:
            c = s["camera"]
            n = R.normalize_camera(c["pos"], c["look_at"], c["fov"],
                                   dict(size=tuple(room["floor"]), entry=entry, door=dpos, open=open_shell))
            lo, hi = R.VIEWPOINTS[n["viewpoint"]][1:]
            p, h = _pitch_horizon(n, c["fov"])
            assert lo <= n["pos"][1] <= hi, (f, s["scene_id"], n)
            assert -1e-9 <= p <= R.pitch_max(c["fov"]) + 1e-9, (f, s["scene_id"], p)
            assert R.HORIZON[0] - 1e-9 <= h <= R.HORIZON[1], (f, s["scene_id"], h)
            assert n["zone"] in R.ZONES
            assert n["pos"][0] == c["pos"][0] and n["pos"][2] == c["pos"][2]      # 站位的平面位置不动
            n_cam += 1
            changed += bool(n["notes"])
    assert n_cam >= 60
    print(f"\n存量机位 {n_cam} 个，归一改动了 {changed} 个")
