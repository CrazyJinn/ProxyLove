# 街角咖啡店 / 街角咖啡店-座位区  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("05566046c7000000")    # 街角咖啡店-座位区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("window_banquette", "窗边卡座", *K.box(6, 0.45, 0.55), pos=(0, 0.225, 3.65), color="#7a5c3e", material="皮革")
S.mesh("window_banquette_back", "窗边卡座", *K.box(6, 0.6, 0.12), pos=(0, 0.75, 3.93), color="#7a5c3e", material="皮革")
S.mesh("seat_table", "卡座小方桌", *K.box(0.8, 0.74, 0.7), pos=(0, 0.37, 2.95), color="#7a5c3e", material="原木")
S.mesh("seat_table_w", "邻桌小方桌", *K.box(0.8, 0.74, 0.7), pos=(-2, 0.37, 2.95), color="#7a5c3e", material="原木")
S.mesh("seat_table_e", "邻桌小方桌", *K.box(0.8, 0.74, 0.7), pos=(2, 0.37, 2.95), color="#7a5c3e", material="原木")
S.mesh("chair_w_leg0", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.81, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_leg1", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-2.19, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_leg2", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-2.19, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_leg3", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.81, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_seat", "弯木椅", *K.box(0.44, 0.05, 0.44), pos=(-2, 0.475, 2.25), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_upright_l", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(-1.81, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_upright_r", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(-2.19, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_w_back", "弯木椅", *K.box(0.44, 0.2, 0.035), pos=(-2, 0.86, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_leg0", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(0.19, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_leg1", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-0.19, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_leg2", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(-0.19, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_leg3", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(0.19, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_seat", "弯木椅", *K.box(0.44, 0.05, 0.44), pos=(0, 0.475, 2.25), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_upright_l", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(0.19, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_upright_r", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(-0.19, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_c_back", "弯木椅", *K.box(0.44, 0.2, 0.035), pos=(0, 0.86, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_leg0", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(2.19, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_leg1", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(1.81, 0.225, 2.06), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_leg2", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(1.81, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_leg3", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(2.19, 0.225, 2.44), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_seat", "弯木椅", *K.box(0.44, 0.05, 0.44), pos=(2, 0.475, 2.25), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_upright_l", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(2.19, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_upright_r", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(1.81, 0.71, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("chair_e_back", "弯木椅", *K.box(0.44, 0.2, 0.035), pos=(2, 0.86, 2.05), rot=180, color="#7a5c3e", material="原木")
S.mesh("pendant_w", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(-2, 1.9, 2.95), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_c", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(0, 1.9, 2.95), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_e", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(2, 1.9, 2.95), color="#c8a070", material="金属", smooth=True)
S.mesh("sky_w_street_夜晚", "深夜窗外", *K.box(6.6, 2.4, 0.02), pos=(0, 1.65, 4.2), color="#0d1420", glow=0.6, material="发光", kind="far")

# ── 补充家具：都在点餐台机位（隔着西墙开口）看不到的地方；中段一排离座位区机位 3.9 米以上 ──
def _chair(pre, x, y, face):
    """弯木椅，几何同上面三把；face 是椅背所在的一侧（n/s/e/w），人面朝另一侧。"""
    bx, by = {"n": (0, 0.2), "s": (0, -0.2), "e": (0.2, 0), "w": (-0.2, 0)}[face]
    sx, sy = (0, 0.19) if face in "ew" else (0.19, 0)          # 两根立柱沿椅背方向错开
    for i, (a, b) in enumerate(((0.19, 0.19), (-0.19, -0.19), (-0.19, 0.19), (0.19, -0.19))):
        S.mesh(f"{pre}_leg{i}", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(x + a, 0.225, y + b), color="#7a5c3e", material="原木")
    S.mesh(f"{pre}_seat", "弯木椅", *K.box(0.44, 0.05, 0.44), pos=(x, 0.475, y), color="#7a5c3e", material="原木")
    for i, s in enumerate((-1, 1)):
        S.mesh(f"{pre}_upright{i}", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(x + bx + s * sx, 0.71, y + by + s * sy),
               color="#7a5c3e", material="原木")
    S.mesh(f"{pre}_back", "弯木椅", *K.box(0.44, 0.2, 0.035), pos=(x + bx, 0.86, y + by), rot=90 if face in "ew" else 0,
           color="#7a5c3e", material="原木")

# 中段第二排：三张小方桌各配两把弯木椅（东西两侧），桌下一块地毯
S.mesh("rug", "地毯", *K.box(3.6, 0.02, 1.8), pos=(1.8, 0.01, 1.05), color="#5a4a44", material="毯")
S.mesh("seat_table_4", "小方桌", *K.box(0.8, 0.74, 0.7), pos=(-0.8, 0.37, 1.05), color="#7a5c3e", material="原木")
S.mesh("seat_table_5", "小方桌", *K.box(0.8, 0.74, 0.7), pos=(0.7, 0.37, 1.05), color="#7a5c3e", material="原木")
S.mesh("seat_table_6", "小方桌", *K.box(0.8, 0.74, 0.7), pos=(2.7, 0.37, 1.05), color="#7a5c3e", material="原木")
_chair("chair_4w", -1.35, 1.05, "w")
_chair("chair_4e", -0.25, 1.05, "e")
_chair("chair_5w", 0.05, 1.05, "w")
_chair("chair_5e", 1.35, 1.05, "e")
_chair("chair_6w", 2.05, 1.05, "w")
_chair("chair_6e", 3.35, 1.05, "e")
# 西北角：贴北墙（卡座西端外）一张小方桌配一把弯木椅，西墙书报架、挂画，墙角绿植
S.mesh("seat_table_7", "小方桌", *K.box(0.8, 0.74, 0.7), pos=(-3.5, 0.37, 3.4), color="#7a5c3e", material="原木")
_chair("chair_7s", -3.5, 2.7, "s")
S.mesh("paper_rack", "书报架", *K.box(0.35, 1.5, 0.8), pos=(-4.32, 0.75, 2.4), color="#5e4a34", material="原木")
S.mesh("paper_rack_m1", "书报架", *K.box(0.04, 0.3, 0.6), pos=(-4.13, 0.5, 2.4), color="#d8d0c0", material="布")
S.mesh("paper_rack_m2", "书报架", *K.box(0.04, 0.3, 0.6), pos=(-4.13, 0.9, 2.4), color="#c8b090", material="布")
S.mesh("paper_rack_m3", "书报架", *K.box(0.04, 0.3, 0.6), pos=(-4.13, 1.3, 2.4), color="#d8d0c0", material="布")
S.mesh("art_w_frame", "挂画", *K.box(0.03, 0.5, 0.7), pos=(-4.48, 2.05, 2.4), color="#4a3d32", material="原木")
S.mesh("art_w_face", "挂画", *K.box(0.02, 0.42, 0.6), pos=(-4.46, 2.05, 2.4), color="#b8a080", material="漆")
S.mesh("plant_pot", "绿植", *K.cylinder(0.3, 0.4), pos=(-4.2, 0, 3.4), color="#8a6a4a", material="陶", smooth=True)
S.mesh("plant_leaf", "绿植", *K.sphere(0.5), pos=(-4.2, 0.7, 3.4), color="#4a6a3a", material="布")
# 东墙北段（卫生间门以北）：靠墙高吧台配两只吧凳，上方挂画
S.mesh("bar_counter", "高吧台", *K.box(0.4, 1.05, 1.3), pos=(4.3, 0.525, 3.25), color="#7a5c3e", material="原木")
S.mesh("bar_top", "高吧台", *K.box(0.5, 0.04, 1.4), pos=(4.25, 1.07, 3.25), color="#4a3d32", material="木")
S.mesh("stool_1_base", "吧凳", *K.cylinder(0.3, 0.03), pos=(3.8, 0, 2.85), color="#3a3a3c", material="金属", smooth=True)
S.mesh("stool_1_post", "吧凳", *K.cylinder(0.05, 0.72), pos=(3.8, 0.03, 2.85), color="#3a3a3c", material="金属", smooth=True)
S.mesh("stool_1_seat", "吧凳", *K.cylinder(0.35, 0.06), pos=(3.8, 0.72, 2.85), color="#6b4a3a", material="皮革", smooth=True)
S.mesh("stool_2_base", "吧凳", *K.cylinder(0.3, 0.03), pos=(3.8, 0, 3.45), color="#3a3a3c", material="金属", smooth=True)
S.mesh("stool_2_post", "吧凳", *K.cylinder(0.05, 0.72), pos=(3.8, 0.03, 3.45), color="#3a3a3c", material="金属", smooth=True)
S.mesh("stool_2_seat", "吧凳", *K.cylinder(0.35, 0.06), pos=(3.8, 0.72, 3.45), color="#6b4a3a", material="皮革", smooth=True)
S.mesh("art_e_frame", "挂画", *K.box(0.03, 0.6, 0.9), pos=(4.48, 1.9, 3.25), color="#4a3d32", material="原木")
S.mesh("art_e_face", "挂画", *K.box(0.02, 0.5, 0.8), pos=(4.46, 1.9, 3.25), color="#8aa0b8", material="漆")
# 每张新桌上方一盏压低的吊灯（同上面三盏）
S.mesh("pendant_4", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(-0.8, 1.9, 1.05), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_5", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(0.7, 1.9, 1.05), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_6", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(2.7, 1.9, 1.05), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_7", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(-3.5, 1.9, 3.4), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_8", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(4.15, 1.9, 3.25), color="#c8a070", material="金属", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05566046cd400000", "夜晚", points=[((-2, 1.85, 2.95), "#ffd9a0", 1.4), ((0, 1.85, 2.95), "#ffd9a0", 1.4), ((2, 1.85, 2.95), "#ffd9a0", 1.4), ((1.4, 1.6, 4.6), "#ffb46a", 0.84)], ambient=("#3b3440", 0.35))
K.camera(S.hexid, "05566046cd400000", "街角咖啡店-座位区", pos=(0, 1.45, -3.2), look_at=(0, 1.15, 1.5), fov=60, viewpoint="standing", note="站在临街入口门内，越过三张小方桌与弯木椅看向窗边卡座、桌上的吊灯与深夜街窗")
