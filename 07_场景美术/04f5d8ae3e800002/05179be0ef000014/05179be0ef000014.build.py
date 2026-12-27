# 南滨路 / 南滨路-滨江步道  (Blender 5.2 LTS)
# 家具口径：江边步道的市政设施——坐具是木条铁脚长椅（防腐木条的座面与靠背、黑铁脚），护栏是黑铁立柱配扶手管与横杆，
#           路灯是黑铁杆的挑臂路灯；主材是木条、黑铁，跟江边树下同一套。
import bpy, scene_kit as K

S = K.spot("05179be0ef000014")    # 南滨路-滨江步道

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
IRON = ("#4d5154", "金属")


def railing(x0, x1, y):
    """江侧护栏：黑铁立柱每 2 m 一根（两端加端柱）、顶部扶手管与两道横杆按 8 m 分段；部件全部同名，check 按一件算。"""
    posts = [x0 + 2 * i for i in range(int((x1 - x0) // 2) + 1)] + [x1]
    for i, px in enumerate(posts):
        S.mesh(f"rail_post_{i}", "江侧护栏", *K.box(0.1, 1.1, 0.1), pos=(px, 0.55, y), color=IRON[0], material=IRON[1])
    seg, x, i = 8.0, x0, 0
    while x < x1 - 1e-6:
        xe = min(x + seg, x1)
        L, cx = xe - x, (x + xe) / 2
        S.mesh(f"rail_top_{i}", "江侧护栏", *K.box(L, 0.1, 0.08), pos=(cx, 1.05, y), color=IRON[0], material=IRON[1])
        S.mesh(f"rail_mid_{i}", "江侧护栏", *K.box(L, 0.04, 0.04), pos=(cx, 0.75, y), color=IRON[0], material=IRON[1])
        S.mesh(f"rail_low_{i}", "江侧护栏", *K.box(L, 0.04, 0.04), pos=(cx, 0.4, y), color=IRON[0], material=IRON[1])
        x, i = xe, i + 1


railing(-40, 25.6, 2.9)
for i, lx in enumerate((20, 10, 0, -10)):
    S.mesh(f"lamp_post_{i}", "挑臂路灯", *K.cylinder(0.2, 4.2), pos=(lx, 0, -2.7), color="#4a4d50", material="金属", smooth=True)
    S.mesh(f"lamp_arm_{i}", "挑臂路灯", *K.box(0.08, 0.08, 1.2), pos=(lx, 4.15, -2.1), color="#4a4d50", material="金属")
    S.mesh(f"lamp_head_{i}", "挑臂路灯", *K.box(0.3, 0.12, 0.6), pos=(lx, 4.08, -1.75), color="#ffe9c4", material="发光")
S.mesh("bench_near_top", "木条铁脚长椅", *K.box(1.8, 0.045, 0.5), pos=(15, 0.427, -2.55), color="#7d5f43", material="原木")
S.mesh("bench_near_leg0", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(14.135, 0.203, -2.335), color=IRON[0], material=IRON[1])
S.mesh("bench_near_leg1", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(15.865, 0.203, -2.335), color=IRON[0], material=IRON[1])
S.mesh("bench_near_leg2", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(15.865, 0.203, -2.765), color=IRON[0], material=IRON[1])
S.mesh("bench_near_leg3", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(14.135, 0.203, -2.765), color=IRON[0], material=IRON[1])
S.mesh("bench_near_back", "木条铁脚长椅", *K.box(1.8, 0.425, 0.05), pos=(15, 0.618, -2.825), color="#7d5f43", material="原木")
S.mesh("bench_far_top", "木条铁脚长椅", *K.box(1.8, 0.045, 0.5), pos=(5, 0.427, -2.55), color="#7d5f43", material="原木")
S.mesh("bench_far_leg0", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(4.135, 0.203, -2.335), color=IRON[0], material=IRON[1])
S.mesh("bench_far_leg1", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(5.865, 0.203, -2.335), color=IRON[0], material=IRON[1])
S.mesh("bench_far_leg2", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(5.865, 0.203, -2.765), color=IRON[0], material=IRON[1])
S.mesh("bench_far_leg3", "木条铁脚长椅", *K.box(0.04, 0.405, 0.04), pos=(4.135, 0.203, -2.765), color=IRON[0], material=IRON[1])
S.mesh("bench_far_back", "木条铁脚长椅", *K.box(1.8, 0.425, 0.05), pos=(5, 0.618, -2.825), color="#7d5f43", material="原木")
S.mesh("verge", "绿化带", *K.box(61, 0.6, 5.6), pos=(-9.5, 0.3, -6.2), color="#4f6a45")
S.mesh("tree_trunk_a", "行道树干", *K.cylinder(0.32, 3.2), pos=(15, 0.6, -6.2), color="#5a4a3c", material="原木", smooth=True)
S.mesh("tree_canopy_a", "行道树冠", *K.sphere(4.6), pos=(15, 5.2, -6.2), color="#577a4b", smooth=True)
S.mesh("tree_trunk_b", "行道树干", *K.cylinder(0.32, 3.2), pos=(5, 0.6, -6.4), color="#5a4a3c", material="原木", smooth=True)
S.mesh("tree_canopy_b", "行道树冠", *K.sphere(4.6), pos=(5, 5.2, -6.4), color="#577a4b", smooth=True)
S.mesh("tree_trunk_c", "行道树干", *K.cylinder(0.32, 3.2), pos=(-7, 0.6, -6), color="#5a4a3c", material="原木", smooth=True)
S.mesh("tree_canopy_c", "行道树冠", *K.sphere(4.6), pos=(-7, 5.2, -6), color="#577a4b", smooth=True)
S.mesh("supermarket", "远处超市", *K.box(18, 6.5, 10), pos=(-14, 3.25, -14), color="#d9d2c4", material="漆")
S.mesh("supermarket_sign", "超市招牌", *K.box(0.2, 1.3, 7), pos=(-4.9, 5.25, -14), color="#ff6a3d", material="发光")
S.mesh("city_block_near", "临江住宅楼·近", *K.box(8, 15, 8), pos=(-8, 7.5, -24), color="#b9b4aa", material="漆")
S.mesh("city_block_mid", "临江住宅楼·中", *K.box(12, 18, 10), pos=(-22, 9, -27), color="#aaa69e", material="漆")
S.mesh("city_block_far", "临江住宅楼·远", *K.box(14, 24, 12), pos=(-27, 12, -40), color="#9fa0a0", material="漆")
S.mesh("river_dawn", "江面", *K.box(65.6, 0.08, 62.95), pos=(-7.2, 0.04, 34.525), color="#aeb9bd", material="塑", scenes=["04fb5737eb800000"])
S.mesh("river_night", "江面", *K.box(65.6, 0.08, 62.95), pos=(-7.2, 0.04, 34.525), color="#3d4c6c", glow=1.2, material="发光", scenes=["05755bb4f1000000"])
S.mesh("far_bank_a_dawn", "对岸楼群", *K.box(25, 12, 8), pos=(-60.5, 6, 66), color="#cdc8bf", material="漆", scenes=["04fb5737eb800000"])
S.mesh("far_bank_b_dawn", "对岸楼群", *K.box(27, 18, 8), pos=(-89.5, 9, 66), color="#c8c3ba", material="漆", scenes=["04fb5737eb800000"])
S.mesh("far_bank_c_dawn", "对岸楼群", *K.box(12, 8, 8), pos=(-42, 4, 66), color="#d0cbc3", material="漆", scenes=["04fb5737eb800000"])
S.mesh("far_bank_a_night", "对岸楼群", *K.box(25, 12, 8), pos=(-60.5, 6, 66), color="#101722", material="漆", scenes=["05755bb4f1000000"])
S.mesh("far_bank_b_night", "对岸楼群", *K.box(27, 18, 8), pos=(-89.5, 9, 66), color="#0e141e", material="漆", scenes=["05755bb4f1000000"])
S.mesh("far_bank_c_night", "对岸楼群", *K.box(12, 8, 8), pos=(-42, 4, 66), color="#111826", material="漆", scenes=["05755bb4f1000000"])
S.mesh("far_lights_night", "对岸灯火", *K.box(74, 1, 0.2), pos=(-71, 1.1, 59.9), color="#ffd9a8", glow=0.9, material="发光", scenes=["05755bb4f1000000"])
S.mesh("far_haze_dawn", "远处薄雾", *K.box(90, 16, 0.02), pos=(-38, 6, 8), rot=90, color="#d6cfc3", material="发光", scenes=["04fb5737eb800000"], kind="far")
S.mesh("far_haze_night", "远处夜霭", *K.box(90, 16, 0.02), pos=(-38, 6, 8),
       rot=90, color="#5a6c96", glow=0.45, material="发光", scenes=["05755bb4f1000000"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb5737eb800000", "清晨", points=[((16, 7, 8), "#ffd9a8", 6), ((2, 6, -2), "#fff1dc", 4)], ambient=("#e4dacb", 0.42))
K.lights(S.hexid, "05755bb4f1000000", "夜晚", points=[((20, 4.0, -1.75), "#ffd9a8", 9), ((10, 4.0, -1.75), "#ffd9a8", 9), ((0, 4.0, -1.75), "#ffd9a8", 9), ((-10, 4.0, -1.75), "#ffd9a8", 9), ((16, 9, 2), "#8fa6d0", 14), ((-2, 9, 2), "#8fa6d0", 14)], ambient=("#3a4a6c", 0.4), emission_boost=1.2)
K.camera(S.hexid, "04fb5737eb800000", "南滨路-滨江步道", pos=(25.5, 1.55, -0.2), look_at=(12, 1.1, 1.2), fov=60, viewpoint="standing", note="站在跑道偏江侧，沿步道望向薄雾里的远处：右手一排临江护栏与江面，左手挑臂路灯与岸边长椅")
K.camera(S.hexid, "05755bb4f1000000", "南滨路-滨江步道", pos=(25.5, 1.55, -0.2), look_at=(12, 1.1, 1.2), fov=60, viewpoint="standing", note="夜里站在跑道偏江侧，沿步道望向对岸灯火：右手护栏被挑臂路灯照成一段段暖黄，左手路灯与空着的岸边长椅")
