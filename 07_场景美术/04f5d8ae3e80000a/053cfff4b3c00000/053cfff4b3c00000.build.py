# 林梦家 / 林梦家-门外  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("053cfff4b3c00000")    # 林梦家-门外

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)；院子的场地比室内地面低 0.02（平面图 data-ground），院里的东西都落在场地上
S.mesh("gate_iron", "黑色铁艺院门", *K.box(1.6, 1.9, 0.02), pos=(1.8, 0.93, -8.6), color="#2e3238", material="金属")
S.mesh("gate_leaf", "黑色铁艺院门", *K.box(1.6, 1.9, 0.02), pos=(3.686, 0.93, -7.987), rot=-50, color="#2e3238", material="金属")
S.mesh("gate_post_l", "石材门柱(左)", *K.box(0.5, 2.4, 0.5), pos=(0.75, 1.18, -8.6), color="#6e6a62", material="石材")
S.mesh("gate_post_r", "石材门柱(右)", *K.box(0.5, 2.4, 0.5), pos=(4.45, 1.18, -8.6), color="#6e6a62", material="石材")
S.mesh("post_lamp_l", "门柱灯(左)", *K.box(0.28, 0.36, 0.28), pos=(0.75, 2.56, -8.6), color="#ffd9a0", material="发光")
S.mesh("post_lamp_r", "门柱灯(右)", *K.box(0.28, 0.36, 0.28), pos=(4.45, 2.56, -8.6), color="#ffd9a0", material="发光")
S.mesh("wall_l", "院墙(左)", *K.box(6, 2.2, 0.35), pos=(-2.4, 1.08, -8.6), color="#7d786e", material="石材")
S.mesh("wall_r", "院墙(右)", *K.box(6, 2.2, 0.35), pos=(7.6, 1.08, -8.6), color="#7d786e", material="石材")
S.mesh("planter", "花坛(东)", *K.box(2.4, 0.4, 0.7), pos=(6.1, 0.18, -9.2), color="#6e6a62", material="石材")
S.mesh("hedge", "修剪绿篱(东)", *K.box(2.3, 0.45, 0.6), pos=(6.1, 0.605, -9.2), color="#3f5a3a", material="毯")
S.mesh("planter_l", "花坛(西)", *K.box(2.4, 0.4, 0.7), pos=(-0.9, 0.18, -9.2), color="#6e6a62", material="石材")
S.mesh("hedge_l", "修剪绿篱(西)", *K.box(2.3, 0.45, 0.6), pos=(-0.9, 0.605, -9.2), color="#3f5a3a", material="毯")
S.mesh("walkway", "院内石板步道", *K.box(2.2, 0.06, 3.65), pos=(2.6, 0.01, -6.775), color="#9a958c", material="花岗岩")
S.mesh("tree_w", "庭院树冠(西)", *K.sphere(3.0), pos=(-1.6, 3.8, -6.5), color="#2f4a34", material="毯", smooth=True)
S.mesh("tree_e", "庭院树冠(东)", *K.sphere(3.2), pos=(6.4, 3.7, -6.5), color="#2f4a34", material="毯", smooth=True)
S.mesh("sunset", "晚霞天色", *K.box(120, 20, 0.02), pos=(2.6, 8, 23.05), color="#e39a76", glow=0.8, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053cfff4b3c00001", "黄昏", points=[((2.6, 2.3, -8.6), "#ffd9a0", 1.2), ((0.75, 2.7, -8.7), "#ffd9a0", 0.8), ((4.45, 2.7, -8.7), "#ffd9a0", 0.8), ((-0.4, 3.6, -6.7), "#ffcf96", 0.98), ((2.6, 2.3, -5.3), "#ffd9a0", 0.9), ((9.6, 4.5, -10.45), "#bcd4e8", 0.84)], ambient=("#7d7690", 0.45))
K.camera(S.hexid, "053cfff4b3c00001", "林梦家-院门口", pos=(2.6, 2.8, -15.3), look_at=(2.6, 0.84, -4.75), fov=54, viewpoint="high", note="站在巷道对面北缘、略高处，正对院门与入户门中线俯看：虚掩的铁艺院门、门柱灯、沿墙的绿篱花坛与两侧院墙整个在画面里，越过院门看院内石板步道与两层别墅立面，楼顶上留一条晚霞")
