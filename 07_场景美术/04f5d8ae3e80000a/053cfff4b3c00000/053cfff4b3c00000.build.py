# 林梦家 / 林梦家-门外  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("053cfff4b3c00000")    # 林梦家-门外

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("villa_facade", "两层别墅主立面", *K.box(13, 8.4, 0.02), pos=(2.6, 4.2, 1.55), color="#8d877d", material="石材")
S.mesh("villa_eave", "深色坡屋顶檐口", *K.box(13.8, 0.45, 1.2), pos=(2.6, 8.62, 1.45), color="#3a3632", material="漆")
S.mesh("gate_iron", "黑色铁艺院门", *K.box(1.6, 1.9, 0.02), pos=(1.8, 0.95, -4.75), color="#2e3238", material="金属")
S.mesh("gate_leaf", "黑色铁艺院门", *K.box(1.6, 1.9, 0.02), pos=(3.686, 0.95, -4.137), rot=-50, color="#2e3238", material="金属")
S.mesh("gate_post_l", "石材门柱(左)", *K.box(0.5, 2.4, 0.5), pos=(0.75, 1.2, -4.75), color="#6e6a62", material="石材")
S.mesh("gate_post_r", "石材门柱(右)", *K.box(0.5, 2.4, 0.5), pos=(4.45, 1.2, -4.75), color="#6e6a62", material="石材")
S.mesh("post_lamp_l", "门柱灯(左)", *K.box(0.28, 0.36, 0.28), pos=(0.75, 2.58, -4.75), color="#ffd9a0", material="发光")
S.mesh("post_lamp_r", "门柱灯(右)", *K.box(0.28, 0.36, 0.28), pos=(4.45, 2.58, -4.75), color="#ffd9a0", material="发光")
S.mesh("wall_l", "院墙(左)", *K.box(6, 2.2, 0.35), pos=(-2.4, 1.1, -4.75), color="#7d786e", material="石材")
S.mesh("wall_r", "院墙(右)", *K.box(6, 2.2, 0.35), pos=(7.6, 1.1, -4.75), color="#7d786e", material="石材")
S.mesh("planter", "花坛(东)", *K.box(1.6, 0.4, 0.7), pos=(5.65, 0.2, -5.35), color="#6e6a62", material="石材")
S.mesh("hedge", "修剪绿篱(东)", *K.box(1.5, 0.45, 0.6), pos=(5.65, 0.625, -5.35), color="#3f5a3a", material="毯")
S.mesh("planter_l", "花坛(西)", *K.box(1.6, 0.4, 0.7), pos=(-0.45, 0.2, -5.35), color="#6e6a62", material="石材")
S.mesh("hedge_l", "修剪绿篱(西)", *K.box(1.5, 0.45, 0.6), pos=(-0.45, 0.625, -5.35), color="#3f5a3a", material="毯")
S.mesh("walkway", "院内石板步道", *K.box(2.2, 0.06, 6.2), pos=(2.6, 0.03, -1.65), color="#9a958c", material="花岗岩")
S.mesh("tree_w", "庭院树冠(西)", *K.sphere(3.6), pos=(-2, 4.2, -1.75), color="#2f4a34", material="毯", smooth=True)
S.mesh("tree_e", "庭院树冠(东)", *K.sphere(4), pos=(7.4, 4.6, -0.95), color="#2f4a34", material="毯", smooth=True)
S.mesh("sunset", "晚霞天色", *K.box(120, 20, 0.02), pos=(2.6, 8, 23.05), color="#e39a76", glow=0.8, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053cfff4b3c00001", "黄昏", points=[((2.6, 2.3, -4.95), "#ffd9a0", 1.2), ((0.75, 2.7, -5.05), "#ffd9a0", 0.8), ((4.45, 2.7, -5.05), "#ffd9a0", 0.8), ((-0.4, 3.6, 1.05), "#ffcf96", 0.98), ((9.6, 4.5, -10.45), "#bcd4e8", 0.84)], ambient=("#7d7690", 0.45))
K.camera(S.hexid, "053cfff4b3c00001", "林梦家-院门口", pos=(3.8, 1.6, -12.55), look_at=(2, 1.6, -2.95), fov=60, viewpoint="standing", note="站在院门外的巷道上，隔着一扇虚掩的铁艺院门看门柱灯、绿篱花坛与院内别墅立面")
