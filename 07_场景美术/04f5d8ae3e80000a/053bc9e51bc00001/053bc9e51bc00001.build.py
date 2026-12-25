# 林梦家 / 林梦家-客厅  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("053bc9e51bc00001")    # 林梦家-客厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("sofa_seat", "布艺沙发", *K.box(1.9, 0.42, 0.85), pos=(-2.27, 0.21, -0.075), color="#9a938a", material="布艺")
S.mesh("sofa_back", "布艺沙发", *K.box(1.9, 0.42, 0.25), pos=(-2.27, 0.63, -0.625), color="#9a938a", material="布艺")
S.mesh("sofa_arm_l", "布艺沙发", *K.box(0.2, 0.62, 1.1), pos=(-3.32, 0.31, -0.2), color="#9a938a", material="布艺")
S.mesh("sofa_arm_r", "布艺沙发", *K.box(0.2, 0.62, 1.1), pos=(-1.22, 0.31, -0.2), color="#9a938a", material="布艺")
S.mesh("coffee_table", "低矮长茶几", *K.box(1.5, 0.34, 0.7), pos=(-2.27, 0.17, 1.1), color="#5e564c", material="木")
S.mesh("floor_lamp", "落地灯", *K.cylinder(0.04, 1.5), pos=(-0.85, 0, -0.55), color="#3a3d42", material="金属", smooth=True)
S.mesh("floor_lamp_shade", "落地灯", *K.cylinder(0.36, 0.26), pos=(-0.85, 1.5, -0.55), color="#d9d2c6", material="布艺", smooth=True)
S.mesh("armchair_seat", "单人沙发", *K.box(0.7, 0.42, 0.8), pos=(2.95, 0.21, 0.35), color="#7d766c", material="布艺")
S.mesh("armchair_back", "单人沙发", *K.box(0.2, 0.84, 0.9), pos=(3.4, 0.42, 0.35), color="#7d766c", material="布艺")
S.mesh("armchair_arm_n", "单人沙发", *K.box(0.8, 0.6, 0.2), pos=(3, 0.3, 0.7), color="#7d766c", material="布艺")
S.mesh("armchair_arm_s", "单人沙发", *K.box(0.8, 0.6, 0.2), pos=(3, 0.3, 0), color="#7d766c", material="布艺")
S.mesh("low_board", "电视矮柜", *K.box(2.4, 0.5, 0.6), pos=(0.5, 0.25, 2.45), color="#57504a", material="木")
S.mesh("tv", "壁挂大屏电视", *K.box(3.2, 1.8, 0.02), pos=(0.5, 1.55, 2.73), color="#5d7fa8", glow=0.7, material="发光")
S.mesh("curtain_n", "遮光窗帘(北)", *K.box(0.45, 2.8, 0.02), pos=(-3.47, 1.7, 2.48), rot=90, color="#5a5650", material="布艺")
S.mesh("curtain_s", "遮光窗帘(南)", *K.box(0.45, 2.8, 0.02), pos=(-3.47, 1.7, -2.48), rot=90, color="#5a5650", material="布艺")
S.mesh("sky_w1_白天", "窗外天光", *K.box(5.1, 3, 0.02), pos=(-3.7, 1.7, 0), rot=90, color="#dfe8f0", glow=0.7, material="发光", scenes=["053bc9e51bc00003"], kind="far")
S.mesh("sky_w1_夜晚", "深夜窗外", *K.box(5.1, 3, 0.02), pos=(-3.7, 1.7, 0), rot=90, color="#0d1420", glow=0.6, material="发光", scenes=["0575549291000001"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053bc9e51bc00003", "白天", points=[((-2.8, 2.2, 0), "#d8e6f2", 1.12), ((0.5, 2.6, 1), "#ffe2b8", 0.7), ((-1.3, 2.2, 5.95), "#e8ecf0", 1), ((3.15, 2.2, 6.2), "#e8ecf0", 1)], ambient=("#3a3f46", 0.3))
K.lights(S.hexid, "0575549291000001", "夜晚", points=[((-2.8, 2.2, 0), "#a8c4e0", 0.21), ((0.5, 2.6, 1), "#ffe2b8", 1.12), ((0.5, 1.5, 2.6), "#8fb4e0", 0.84), ((-1.3, 1.2, 5.95), "#a8c4e0", 0.5), ((3.15, 2.2, 6.2), "#ffd9a0", 0.3)], ambient=("#1a1e28", 0.15))
K.camera(S.hexid, "053bc9e51bc00003", "林梦家-客厅", pos=(0.5, 1.55, -2.3), look_at=(0.5, 1, 2.4), fov=60, viewpoint="standing", note="站在入户门边，正对电视墙与两侧内门，落地窗、布艺沙发与长茶几在左前")
K.camera(S.hexid, "0575549291000001", "林梦家-客厅", pos=(0.5, 1.55, -2.3), look_at=(0.5, 1, 2.4), fov=60, viewpoint="standing", note="站在入户门边，正对电视墙与两侧内门，落地窗、布艺沙发与长茶几在左前")
