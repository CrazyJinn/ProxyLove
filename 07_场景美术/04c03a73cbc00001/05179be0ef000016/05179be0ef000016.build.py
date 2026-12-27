# 街角咖啡店 / 街角咖啡店-点餐台  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("05179be0ef000016")    # 街角咖啡店-点餐台

# 家具口径（与座位区同一句）：独立咖啡店——弯木椅配原木小方桌，黑铁脚皮革面吧凳，皮革卡座；
# 原木 #7a5c3e 主材，深木 #5e4a34 / #4a3d32 做架与台面，黑金属脚 #3a3a3c，暗棕皮革 #6b4a3a，黄铜吊灯 #c8a070，暖色浅布 #d8d0c0。

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("counter_a", "吧台横段", *K.box(2.2, 1.1, 0.7), pos=(-8.1, 0.55, 2.65), color="#7a5c3e", material="原木")
S.mesh("counter_b", "吧台侧段", *K.box(0.7, 1.1, 0.9), pos=(-15.35, 0.55, 1.61), color="#7a5c3e", material="原木")
S.mesh("back_cabinet", "后柜", *K.box(0.9, 0.9, 0.7), pos=(-5.15, 0.45, 2.65), color="#5e4a34", material="原木")
S.mesh("display_case", "蛋糕展示柜", *K.box(1, 1.3, 0.6), pos=(-9.7, 0.65, 2.7), color="#c9c4bc", material="玻璃")
S.mesh("espresso_machine", "意式咖啡机", *K.box(0.75, 0.5, 0.5), pos=(-7.7, 1.35, 2.7), color="#b8bcc4", material="金属")
S.mesh("grinder", "磨豆机", *K.cylinder(0.2, 0.5), pos=(-5.35, 0.9, 2.65), color="#2a2a2a", material="金属", smooth=True)
S.mesh("milk_fridge", "牛奶冰箱", *K.box(0.6, 1.2, 0.6), pos=(-6.15, 0.6, 2.65), color="#c8ccd0", material="金属")
S.mesh("menu_board", "黑板菜单", *K.box(1.3, 1, 0.02), pos=(-6.3, 2.1, 2.98), color="#26262a", material="漆")
S.mesh("wall_shelf", "墙上置物架", *K.box(0.3, 0.04, 0.9), pos=(-15.55, 1.55, 1.61), color="#7a5c3e", material="原木")
S.mesh("sky_w1_清晨", "窗外天光", *K.box(2.8, 2.1, 0.02), pos=(-8.7, 1.6, 3.2), color="#e6eef7", glow=0.7, material="发光", kind="far")

# ── 补充家具：北墙西段、东墙开口北侧、排队区西侧与吧台上空，离机位 3.5 米以上；座位区机位的视场不含开口，看不到这里 ──
def _chair(pre, x, y, face):
    """弯木椅，几何同座位区；face 是椅背所在的一侧（n/s/e/w），人面朝另一侧。"""
    bx, by = {"n": (0, 0.2), "s": (0, -0.2), "e": (0.2, 0), "w": (-0.2, 0)}[face]
    sx, sy = (0, 0.19) if face in "ew" else (0.19, 0)
    for i, (a, b) in enumerate(((0.19, 0.19), (-0.19, -0.19), (-0.19, 0.19), (0.19, -0.19))):
        S.mesh(f"{pre}_leg{i}", "弯木椅", *K.box(0.04, 0.45, 0.04), pos=(x + a, 0.225, y + b), color="#7a5c3e", material="原木")
    S.mesh(f"{pre}_seat", "弯木椅", *K.box(0.44, 0.05, 0.44), pos=(x, 0.475, y), color="#7a5c3e", material="原木")
    for i, s in enumerate((-1, 1)):
        S.mesh(f"{pre}_upright{i}", "弯木椅", *K.box(0.04, 0.42, 0.04), pos=(x + bx + s * sx, 0.71, y + by + s * sy),
               color="#7a5c3e", material="原木")
    S.mesh(f"{pre}_back", "弯木椅", *K.box(0.44, 0.2, 0.035), pos=(x + bx, 0.86, y + by), rot=90 if face in "ew" else 0,
           color="#7a5c3e", material="原木")

# 北墙西段（展示柜以西）：咖啡豆零售架，深木背板、原木侧板与层板，三层麻布豆袋；架顶上方一幅挂画
S.mesh("retail_back", "咖啡豆零售架", *K.box(1.3, 1.9, 0.03), pos=(-10.95, 0.95, 2.985), color="#5e4a34", material="原木")
S.mesh("retail_side_w", "咖啡豆零售架", *K.box(0.04, 1.9, 0.3), pos=(-11.58, 0.95, 2.85), color="#7a5c3e", material="原木")
S.mesh("retail_side_e", "咖啡豆零售架", *K.box(0.04, 1.9, 0.3), pos=(-10.32, 0.95, 2.85), color="#7a5c3e", material="原木")
for i, h in enumerate((0.25, 0.72, 1.19, 1.66)):
    S.mesh(f"retail_shelf_{i}", "咖啡豆零售架", *K.box(1.22, 0.04, 0.3), pos=(-10.95, h, 2.85), color="#7a5c3e", material="原木")
for lv, h in enumerate((0.27, 0.74, 1.21)):
    for i, bx in enumerate((-11.38, -11.08, -10.78, -10.48)):
        S.mesh(f"retail_bag_{lv}_{i}", "麻布咖啡豆袋", *K.box(0.2, 0.28, 0.1), pos=(bx, h + 0.14, 2.865),
               color="#c8b090" if (lv + i) % 2 == 0 else "#8a5a3a", material="布")
S.mesh("art_retail_frame", "挂画", *K.box(0.7, 0.5, 0.03), pos=(-10.95, 2.38, 2.975), color="#4a3d32", material="原木")
S.mesh("art_retail_face", "挂画", *K.box(0.62, 0.42, 0.02), pos=(-10.95, 2.38, 2.955), color="#b8a080", material="漆")
# 窗东与黑板之间：咖啡产地海报；窗上方：木质店招匾
S.mesh("art_origin_frame", "咖啡产地海报", *K.box(0.5, 0.7, 0.02), pos=(-7.28, 1.95, 2.98), color="#4a3d32", material="原木")
S.mesh("art_origin_face", "咖啡产地海报", *K.box(0.44, 0.64, 0.02), pos=(-7.28, 1.95, 2.965), color="#4a6a3a", material="漆")
S.mesh("shop_sign", "木质店招匾", *K.box(2.1, 0.28, 0.04), pos=(-8.6, 2.64, 2.975), color="#5e4a34", material="原木")
# 后柜上方：两层原木杯架，白瓷杯
for i, h in enumerate((1.45, 1.9)):
    S.mesh(f"cup_shelf_{i}", "墙上杯架", *K.box(0.8, 0.04, 0.22), pos=(-5.15, h, 2.88), color="#7a5c3e", material="原木")
    for j, cx in enumerate((-5.42, -5.24, -5.06, -4.88)):
        S.mesh(f"cup_{i}_{j}", "白瓷咖啡杯", *K.cylinder(0.07, 0.09), pos=(cx, h + 0.02, 2.88), color="#e8e4dc", material="瓷")
# 吧台面上：一摞外带纸杯、一块价目立牌
for i, h in enumerate((1.1, 1.22, 1.34)):
    S.mesh(f"cup_take_{i}", "外带纸杯", *K.cylinder(0.09, 0.12), pos=(-8.65, h, 2.5), color="#f0ece4", material="漆")
S.mesh("price_stand", "价目立牌", *K.box(0.14, 0.2, 0.01), pos=(-8.35, 1.2, 2.45), color="#2a2a2e", material="漆")
# 东墙开口北侧的实墙：自助调味台（深木台面，上台糖浆瓶、纸巾盒、吸管罐），上方一幅挂图
S.mesh("condo_table", "自助调味台", *K.box(0.5, 0.9, 1.0), pos=(-4.95, 0.45, 1.75), color="#7a5c3e", material="原木")
S.mesh("condo_top", "自助调味台", *K.box(0.55, 0.03, 1.05), pos=(-4.95, 0.915, 1.75), color="#4a3d32", material="木")
for i, sy in enumerate((1.45, 1.6, 1.75)):
    S.mesh(f"syrup_{i}", "糖浆瓶", *K.cylinder(0.06, 0.22), pos=(-4.9, 0.93, sy), color="#6b3a2a", material="漆")
S.mesh("napkin_box", "纸巾盒", *K.box(0.2, 0.1, 0.12), pos=(-4.95, 0.98, 1.95), color="#e8e4dc", material="布")
S.mesh("straw_holder", "吸管罐", *K.cylinder(0.08, 0.18), pos=(-4.9, 0.93, 2.1), color="#c8d0d8", material="玻璃")
S.mesh("art_condo_frame", "挂画", *K.box(0.03, 0.5, 0.6), pos=(-4.685, 1.9, 1.75), color="#4a3d32", material="原木")
S.mesh("art_condo_face", "挂画", *K.box(0.02, 0.42, 0.52), pos=(-4.665, 1.9, 1.75), color="#d8d0c0", material="漆")
# 排队区西侧：等候小方桌配两把弯木椅，桌上一盏压低的吊灯
S.mesh("wait_table", "等候小方桌", *K.box(0.8, 0.74, 0.7), pos=(-10.7, 0.37, 1.7), color="#7a5c3e", material="原木")
_chair("wait_chair_s", -10.7, 1.0, "s")
_chair("wait_chair_n", -10.7, 2.4, "n")
# 吧台东南、开口西北：一盆绿植
S.mesh("plant_bar_pot", "绿植", *K.cylinder(0.28, 0.36), pos=(-6.6, 0, 1.3), color="#8a6a4a", material="陶", smooth=True)
S.mesh("plant_bar_leaf", "绿植", *K.sphere(0.5), pos=(-6.6, 0.62, 1.3), color="#4a6a3a", material="布")
# 吧台上方三盏、等候桌上方一盏压低的黄铜吊灯（同座位区）
for i, px in enumerate((-8.6, -8.1, -7.6)):
    S.mesh(f"pendant_bar_{i}", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(px, 1.9, 2.5), color="#c8a070", material="金属", smooth=True)
S.mesh("pendant_wait", "吊灯灯罩", *K.cylinder(0.32, 0.3), pos=(-10.7, 1.9, 1.7), color="#c8a070", material="金属", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04c03a73cbc00004", "清晨", points=[((-8.1, 2.2, 0.75), "#ffd9a0", 1.54), ((-10.2, 2.3, -1.6), "#ffd9a0", 0.7), ((-1.5, 2.2, 1.5), "#cfe0ea", 0.8)], ambient=("#4a4238", 0.3))
K.camera(S.hexid, "04c03a73cbc00004", "街角咖啡店-点餐台", pos=(-9.5, 1.6, -2.91), look_at=(-7.7, 0.8, 1.88), fov=60, viewpoint="standing", note="站在吧台西南侧的墙边，斜看北墙吧台上的意式咖啡机、蛋糕柜与黑板菜单，右侧东墙的开口通座位区")
