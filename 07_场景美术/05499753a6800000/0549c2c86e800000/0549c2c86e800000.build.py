# 书店 / 书店-二楼书区  (Blender 5.2 LTS)
# 家具口径：临街小书店的二楼书区——书架一律原木色，通顶分类书架贴墙、护理专区矮架上加壁挂书格，台面原木；
#           坐具是原木阅读矮凳；标牌与通道吊牌用深蓝漆面，绿植陶盆；跟分类书架同一套，不用金属脚。
import bpy, scene_kit as K

S = K.spot("0549c2c86e800000")    # 书店-二楼书区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)；盒中心 / 圆柱底面 / 球心
S.mesh("shelf_main", "分类书架墙", *K.box(0.35, 2.3, 2.8), pos=(-2.83, 1.15, 1.6), color="#8a6f52", material="原木")
S.mesh("shelf_med", "分类书架", *K.box(0.4, 2.2, 2.6), pos=(7.3, 1.1, 1.7), color="#7d6549", material="原木")
S.mesh("shelf_nursing", "护理专区矮书架", *K.box(2.2, 1, 0.4), pos=(1.55, 0.5, 2.8), color="#6f5a42", material="原木")
S.mesh("sign_nursing", "护理专区标牌", *K.box(1.2, 0.35, 0.02), pos=(1.55, 1.175, 2.9), color="#2f5d8a", material="漆")
S.mesh("bench_low", "窗下矮书台", *K.box(2.6, 0.34, 0.35), pos=(4, 0.17, 2.83), color="#9c8b72", material="原木")
S.mesh("table_rec", "结账收银台", *K.box(1.2, 0.9, 0.6), pos=(6.5, 0.45, 2.4), color="#b0a494", material="原木")
S.mesh("island_left", "新书展示台", *K.box(1.8, 0.72, 0.6), pos=(2, 0.36, 1.7), color="#a08f76", material="原木")
S.mesh("island_right", "畅销推荐台", *K.box(1.8, 0.72, 0.6), pos=(6, 0.36, 1.7), color="#a08f76", material="原木")
S.mesh("stool_read_1_top", "阅读木凳", *K.box(0.34, 0.045, 0.32), pos=(3, 0.397, 2.4), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg0", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(2.865, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg1", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(3.135, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg2", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(3.135, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg3", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(2.865, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_2_top", "阅读木凳", *K.box(0.34, 0.045, 0.32), pos=(5, 0.397, 2.4), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg0", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(4.865, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg1", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(5.135, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg2", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(5.135, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg3", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(4.865, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("sky_w1_黄昏", "窗外暮色", *K.box(3, 1.9, 0.02), pos=(4, 1.7, 3.2), color="#e8b98a", glow=0.7, material="发光", kind="far")

# 北墙左段：通顶分类书架，西端接分类书架墙，东端留 15 cm 给护理专区
S.mesh("shelf_north_wall", "通顶分类书架", *K.box(2.95, 2.5, 0.3), pos=(-1.175, 1.25, 2.85), color="#8a6f52", material="原木")
# 护理专区矮架上方：壁挂护理书格（标牌立在矮架顶上）
S.mesh("shelf_nursing_wall", "壁挂护理书格", *K.box(2.0, 0.95, 0.25), pos=(1.55, 1.925, 2.875), color="#7d6549", material="原木")
# 收银台背后、东墙分类书架左：收银台后书柜
S.mesh("shelf_rec_back", "收银台后书柜", *K.box(1.75, 2.2, 0.3), pos=(6.225, 1.1, 2.85), color="#8a6f52", material="原木")
# 通道上方：两块分类吊牌（深蓝漆面，吊杆到顶）
S.mesh("aisle_sign_1_board", "通道分类吊牌", *K.box(1.2, 0.35, 0.03), pos=(4.0, 2.425, 1.0), color="#2f5d8a", material="漆")
S.mesh("aisle_sign_1_rod", "通道分类吊牌", *K.cylinder(0.04, 0.2), pos=(4.0, 2.6, 1.0), color="#1c1c1e", material="金属", smooth=True)
S.mesh("aisle_sign_2_board", "通道分类吊牌", *K.box(1.2, 0.35, 0.03), pos=(2.8, 2.425, 1.9), color="#2f5d8a", material="漆")
S.mesh("aisle_sign_2_rod", "通道分类吊牌", *K.cylinder(0.04, 0.2), pos=(2.8, 2.6, 1.9), color="#1c1c1e", material="金属", smooth=True)
# 窗右与收银台之间：一盆绿植
S.mesh("plant_window_pot", "绿植", *K.cylinder(0.35, 0.4), pos=(5.45, 0, 2.35), color="#8a6a4a", material="陶", smooth=True)
S.mesh("plant_window_leaf", "绿植", *K.sphere(0.7), pos=(5.45, 0.85, 2.35), color="#4a6a3a", material="布")
# 天花：沿通道两盏吸顶灯（对着灯位点）
for i, y in enumerate((-0.6, 1.6), 1):
    S.mesh(f"ceiling_lamp_{i}", "吸顶灯", *K.cylinder(0.45, 0.08), pos=(4.0, 2.72, y), color="#fff1dc", material="发光", glow=0.8, smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0549c2c86e800001", "黄昏", points=[((4, 2.65, -0.6), "#ffffff", 1.3), ((4, 2.65, 1.6), "#fff1dc", 1.2), ((4, 1.5, 2.5), "#e8b98a", 0.6)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0549c2c86e800001", "书店-二楼书区", pos=(4, 1.55, -2.74), look_at=(4, 1.2, 2.06), fov=60, viewpoint="standing", note="站中央通道中段沿通道往里看：尽头是临街窗与窗下矮书台，左后护理专区矮书架、右后收银台，两侧通顶分类书架")
