# 林梦家 / 林梦家-客厅  (Blender 5.2 LTS)
# 挑高空旷的客厅：西墙整面落地窗（两端遮光窗帘）；北墙电视矮柜上是壁挂大屏，大屏两侧各一扇内门（西通电竞房、东通卧室）；
# 西南角浅灰布艺沙发贴着窗墙、面向大屏，前有低矮长茶几，东端一盏落地灯；东墙下一把单人沙发。入户门在南墙东侧。
# 机位站在入户门边正对电视墙。
import blend_lib as L

S = L.spot("053bc9e51bc00001", room="053bc9e51bc00001")

# ── 固定大件 ──
# 布艺沙发：同名部件（座面、靠背、左右扶手），面向北墙大屏
S.box("sofa_seat", "布艺沙发", pos=(-2.27, 0.21, 0.075), size=(1.9, 0.42, 0.85), color="#9a938a", material="布艺", desc="浅灰布艺沙发的座面")
S.box("sofa_back", "布艺沙发", pos=(-2.27, 0.63, 0.625), size=(1.9, 0.42, 0.25), color="#9a938a", material="布艺", desc="浅灰布艺沙发的靠背")
S.box("sofa_arm_l", "布艺沙发", pos=(-3.32, 0.31, 0.2), size=(0.2, 0.62, 1.1), color="#9a938a", material="布艺", desc="浅灰布艺沙发的西扶手")
S.box("sofa_arm_r", "布艺沙发", pos=(-1.22, 0.31, 0.2), size=(0.2, 0.62, 1.1), color="#9a938a", material="布艺", desc="浅灰布艺沙发的东扶手")
S.box("coffee_table", "低矮长茶几", pos=(-2.27, 0.17, -1.1), size=(1.5, 0.34, 0.7), color="#5e564c", material="木", desc="沙发前低矮长茶几,摊着切片方案与温水")
S.cylinder("floor_lamp", "落地灯", pos=(-0.85, 0.0, 0.55), dia=0.04, h=1.5, color="#3a3d42", material="金属", desc="沙发东端的落地灯灯杆")
S.cylinder("floor_lamp_shade", "落地灯", pos=(-0.85, 1.5, 0.55), dia=0.36, h=0.26, color="#d9d2c6", material="布艺", desc="沙发东端的落地灯灯罩")
# 单人沙发：同名部件（座面、靠背、南北扶手），靠东墙、面向西侧的布艺沙发
S.box("armchair_seat", "单人沙发", pos=(2.95, 0.21, -0.35), size=(0.7, 0.42, 0.8), color="#7d766c", material="布艺", desc="东墙下单人沙发的座面")
S.box("armchair_back", "单人沙发", pos=(3.4, 0.42, -0.35), size=(0.2, 0.84, 0.9), color="#7d766c", material="布艺", desc="东墙下单人沙发的靠背")
S.box("armchair_arm_n", "单人沙发", pos=(3.0, 0.3, -0.7), size=(0.8, 0.6, 0.2), color="#7d766c", material="布艺", desc="单人沙发的北扶手")
S.box("armchair_arm_s", "单人沙发", pos=(3.0, 0.3, 0.0), size=(0.8, 0.6, 0.2), color="#7d766c", material="布艺", desc="单人沙发的南扶手")
S.box("low_board", "电视矮柜", pos=(0.5, 0.25, -2.45), size=(2.4, 0.5, 0.6), color="#57504a", material="木", desc="贴北墙电视矮柜")
S.plane("tv", "壁挂大屏电视", pos=(0.5, 1.55, -2.73), size=(3.2, 1.8), color="#5d7fa8", material="发光", glow=0.7, desc="壁挂大屏电视,循环播放直播切片")
S.plane("curtain_n", "遮光窗帘(北)", pos=(-3.47, 1.7, -2.48), size=(0.45, 2.8), rot=90, color="#5a5650", material="布艺", desc="落地窗北端遮光窗帘")
S.plane("curtain_s", "遮光窗帘(南)", pos=(-3.47, 1.7, 2.48), size=(0.45, 2.8), rot=90, color="#5a5650", material="布艺", desc="落地窗南端遮光窗帘")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-3.7, 1.7, 0.0), size=(5.1, 3.0), rot=90, color="#dfe8f0", glow=0.7, scenes={"053bc9e51bc00003"})
S.silhouette("sky_w1_夜晚", "深夜窗外", pos=(-3.7, 1.7, 0.0), size=(5.1, 3.0), rot=90, color="#0d1420", glow=0.6, scenes={"0575549291000001"})

# ── 灯与机位（每个 Scene 一组）──
# 后两盏在内门外的电竞房、卧室里（总平面坐标），让门洞里看得出隔壁房间而不是黑洞
S.lights("053bc9e51bc00003", tod="白天", points=[((-2.8, 2.2, 0.0), "#d8e6f2", 1.12), ((0.5, 2.6, -1.0), "#ffe2b8", 0.7), ((-1.3, 2.2, -5.95), "#e8ecf0", 1.0), ((3.15, 2.2, -6.2), "#e8ecf0", 1.0)], ambient=("#3a3f46", 0.3))
S.camera("053bc9e51bc00003", "林梦家-客厅", viewpoint="standing", zone="entry", pos=(0.5, 1.55, 2.3), look_at=(0.5, 1.0, -2.4), fov=60.0, note="站在入户门边，正对电视墙与两侧内门，落地窗、布艺沙发与长茶几在左前")

S.lights("0575549291000001", tod="夜晚", points=[((-2.8, 2.2, 0.0), "#a8c4e0", 0.21), ((0.5, 2.6, -1.0), "#ffe2b8", 1.12), ((0.5, 1.5, -2.6), "#8fb4e0", 0.84), ((-1.3, 1.2, -5.95), "#a8c4e0", 0.5), ((3.15, 2.2, -6.2), "#ffd9a0", 0.3)], ambient=("#1a1e28", 0.15))
S.camera("0575549291000001", "林梦家-客厅", viewpoint="standing", zone="entry", pos=(0.5, 1.55, 2.3), look_at=(0.5, 1.0, -2.4), fov=60.0, note="站在入户门边，正对电视墙与两侧内门，落地窗、布艺沙发与长茶几在左前")
