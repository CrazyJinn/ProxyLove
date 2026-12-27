# 林梦家 / 林梦家-客厅  (Blender 5.2 LTS)
import bpy, scene_kit as K

# 家具口径：别墅客厅——矮扶手的布艺沙发（暖灰、低饱和），三人长沙发正对电视、双人短沙发与它垂直绕电视成 L 形会客组；深木台面与柜体，黑金属脚架与灯杆；点缀色跟氛围走
S = K.spot("053bc9e51bc00001")    # 林梦家-客厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
# 三人布艺沙发：东西向横在电视正前方（大屏挂南墙 x=0.95），坐面朝南正对大屏
S.mesh("sofa_seat", "三人布艺沙发", *K.box(2.4, 0.42, 0.85), pos=(0.95, 0.21, -0.35), color="#9a938a", material="布艺")
S.mesh("sofa_back", "三人布艺沙发", *K.box(2.4, 0.42, 0.25), pos=(0.95, 0.63, -0.9), color="#9a938a", material="布艺")
S.mesh("sofa_arm_l", "三人布艺沙发", *K.box(0.2, 0.62, 1.1), pos=(-0.35, 0.31, -0.475), color="#9a938a", material="布艺")
S.mesh("sofa_arm_r", "三人布艺沙发", *K.box(0.2, 0.62, 1.1), pos=(2.25, 0.31, -0.475), color="#9a938a", material="布艺")
# 双人布艺沙发：南北向摆在长沙发西侧、与它垂直，坐面朝东，绕电视成 L 形
S.mesh("short_seat", "双人布艺沙发", *K.box(0.85, 0.42, 1.5), pos=(-1.1, 0.21, 0.45), color="#8a847a", material="布艺")
S.mesh("short_back", "双人布艺沙发", *K.box(0.25, 0.42, 1.5), pos=(-1.65, 0.63, 0.45), color="#8a847a", material="布艺")
S.mesh("short_arm_n", "双人布艺沙发", *K.box(1.1, 0.62, 0.2), pos=(-1.225, 0.31, -0.4), color="#8a847a", material="布艺")
S.mesh("short_arm_s", "双人布艺沙发", *K.box(1.1, 0.62, 0.2), pos=(-1.225, 0.31, 1.3), color="#8a847a", material="布艺")
# 低矮长茶几：长沙发与电视矮柜之间，与长沙发、大屏同一条中线
S.mesh("coffee_table", "低矮长茶几", *K.box(1.5, 0.34, 0.7), pos=(0.95, 0.17, 1.0), color="#5e564c", material="木")
# 落地灯：长沙发西端与短沙发北端之间的外角
S.mesh("floor_lamp", "落地灯", *K.cylinder(0.04, 1.5), pos=(-0.95, 0, -1.0), color="#3a3d42", material="金属", smooth=True)
S.mesh("floor_lamp_shade", "落地灯", *K.cylinder(0.36, 0.26), pos=(-0.95, 1.5, -1.0), color="#d9d2c6", material="布艺", smooth=True)
# 深木边几与台灯：短沙发南端外侧、厨房敞口前
S.mesh("side_table", "深木边几", *K.box(0.4, 0.5, 0.4), pos=(-1.1, 0.25, 1.75), color="#5e564c", material="木")
S.mesh("table_lamp_base", "台灯", *K.cylinder(0.14, 0.03), pos=(-1.1, 0.5, 1.75), color="#3a3d42", material="金属", smooth=True)
S.mesh("table_lamp_stem", "台灯", *K.cylinder(0.02, 0.35), pos=(-1.1, 0.53, 1.75), color="#3a3d42", material="金属", smooth=True)
S.mesh("table_lamp_shade", "台灯", *K.cylinder(0.24, 0.2), pos=(-1.1, 0.86, 1.75), color="#e6ddcc", material="布艺", smooth=True)
# 两只布艺坐墩：西墙落地窗下、短沙发背后的窗边加座
S.mesh("pouf_1", "布艺坐墩", *K.cylinder(0.5, 0.45), pos=(-2.7, 0, -0.4), color="#6f6a62", material="布艺", smooth=True)
S.mesh("pouf_2", "布艺坐墩", *K.cylinder(0.5, 0.45), pos=(-2.7, 0, 0.7), color="#6f6a62", material="布艺", smooth=True)
# 大屏挂在南墙厨房敞口与客卫门之间那段实墙上（宽 2.3 m），所以屏宽取 2 m
S.mesh("low_board", "电视矮柜", *K.box(1.8, 0.5, 0.6), pos=(0.95, 0.25, 2.45), color="#57504a", material="木")
S.mesh("tv", "壁挂大屏电视", *K.box(2, 1.8, 0.02), pos=(0.95, 1.55, 2.73), color="#5d7fa8", glow=0.7, material="发光")
# 吊灯落在图上那盏暖顶灯的位置：会客组中心、茶几上方
S.mesh("pendant_rod", "黑铁吊灯架", *K.cylinder(0.03, 0.3), pos=(0.95, 2.2, 0.5), color="#3a3d42", material="金属", smooth=True)
S.mesh("pendant_frame", "黑铁吊灯架", *K.box(1.2, 0.05, 1.2), pos=(0.95, 2.2, 0.5), color="#3a3d42", material="金属")
S.mesh("pendant_globe_1", "玻璃吊灯罩", *K.sphere(0.22), pos=(0.45, 2.09, 0.0), color="#fff1d6", glow=0.5, material="发光")
S.mesh("pendant_globe_2", "玻璃吊灯罩", *K.sphere(0.22), pos=(1.45, 2.09, 0.0), color="#fff1d6", glow=0.5, material="发光")
S.mesh("pendant_globe_3", "玻璃吊灯罩", *K.sphere(0.22), pos=(0.45, 2.09, 1.0), color="#fff1d6", glow=0.5, material="发光")
S.mesh("pendant_globe_4", "玻璃吊灯罩", *K.sphere(0.22), pos=(1.45, 2.09, 1.0), color="#fff1d6", glow=0.5, material="发光")
# 南墙客卫门与家政间门之间那段实墙（宽 1 m）：矮柜在上、挂画在柜顶上方
S.mesh("cab_e", "深木展示矮柜", *K.box(0.9, 0.9, 0.35), pos=(3.4, 0.45, 2.56), color="#4a423a", material="木")
S.mesh("cab_plant_pot", "小盆绿植", *K.cylinder(0.2, 0.22), pos=(3.4, 0.9, 2.56), color="#b8b0a2", material="瓷", smooth=True)
S.mesh("cab_plant", "小盆绿植", *K.sphere(0.45), pos=(3.4, 1.33, 2.56), color="#4a6b45", material="毯")
S.mesh("art_e", "布面挂画", *K.box(0.9, 1.4, 0.03), pos=(3.4, 1.75, 2.73), color="#6b7480", material="漆")
# 西南角：高绿植一盆，柜画墙面留给它身后的挂画
S.mesh("plant_pot", "陶盆绿植", *K.cylinder(0.45, 0.5), pos=(-2.8, 0, 2.05), color="#8a6f5d", material="陶", smooth=True)
S.mesh("plant_stem", "陶盆绿植", *K.cylinder(0.06, 0.65), pos=(-2.8, 0.45, 2.05), color="#5a4634", material="木", smooth=True)
S.mesh("plant_crown", "陶盆绿植", *K.sphere(1.3), pos=(-2.8, 1.55, 2.05), color="#4f6b4a", material="毯")
S.mesh("art_w", "布面挂画", *K.box(0.9, 1.4, 0.03), pos=(-2.65, 2.15, 2.73), color="#7a6a5c", material="漆")
S.mesh("curtain_n", "遮光窗帘(北)", *K.box(0.8, 2.8, 0.02), pos=(-3.47, 1.7, 2.35), rot=90, color="#5a5650", material="布艺")
S.mesh("curtain_s", "遮光窗帘(南)", *K.box(0.8, 2.8, 0.02), pos=(-3.47, 1.7, -2.35), rot=90, color="#5a5650", material="布艺")
S.mesh("sky_w1_白天", "窗外天光", *K.box(5.1, 3, 0.02), pos=(-3.7, 1.7, 0), rot=90, color="#dfe8f0", glow=0.7, material="发光", scenes=["053bc9e51bc00003"], kind="far")
S.mesh("sky_w1_夜晚", "深夜窗外", *K.box(5.1, 3, 0.02), pos=(-3.7, 1.7, 0), rot=90, color="#0d1420", glow=0.6, material="发光", scenes=["0575549291000001"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053bc9e51bc00003", "白天", points=[((-2.8, 2.2, 0), "#d8e6f2", 1.4), ((0.95, 2.0, 0.5), "#ffe2b8", 1), ((4.2, 2.3, -3), "#e8f0f6", 1), ((-1.5, 2.3, -3), "#e8f0f6", 0.8), ((-1.3, 2.2, 5.95), "#e8ecf0", 1), ((3.15, 2.2, 6.2), "#e8ecf0", 1)], ambient=("#3a3f46", 0.75))
K.lights(S.hexid, "0575549291000001", "夜晚", points=[((-2.8, 2.2, 0), "#a8c4e0", 0.55), ((0.95, 2.0, 0.5), "#ffe2b8", 1.12), ((0.95, 1.5, 2.6), "#8fb4e0", 1), ((-1.3, 1.2, 5.95), "#a8c4e0", 0.5), ((3.15, 2.2, 6.2), "#ffd9a0", 0.3)], ambient=("#1a1e28", 0.3))
K.camera(S.hexid, "053bc9e51bc00003", "林梦家-客厅", pos=(4.4, 1.55, -2.2), look_at=(-1.0, 0.75, 1.0), fov=60, viewpoint="standing", note="站在客厅东北部斜看西南：落地窗在左，窗前两只布艺坐墩；三人布艺沙发横在中部、坐面朝南正对南墙上的大屏，双人布艺沙发在它左侧、与它垂直朝东，落地灯在两沙发之间的外角、边几台灯在短沙发南端；长茶几在长沙发与电视矮柜之间，吊灯在会客组上方，大屏与矮柜在中右、厨房敞口在大屏左侧，南墙东段的矮柜与客卫门只在画面最右露边")
K.camera(S.hexid, "0575549291000001", "林梦家-客厅", pos=(4.4, 1.55, -2.2), look_at=(-1.0, 0.75, 1.0), fov=60, viewpoint="standing", note="站在客厅东北部斜看西南：落地窗在左，窗前两只布艺坐墩；三人布艺沙发横在中部、坐面朝南正对南墙上的大屏，双人布艺沙发在它左侧、与它垂直朝东，落地灯在两沙发之间的外角、边几台灯在短沙发南端；长茶几在长沙发与电视矮柜之间，吊灯在会客组上方，大屏与矮柜在中右、厨房敞口在大屏左侧，南墙东段的矮柜与客卫门只在画面最右露边")
