# 康复中心 / 康复中心-门口  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05369c274b000000")    # 康复中心-门口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("facade", "临街主立面", *K.box(5.7, 6, 0.5), pos=(-4.15, 3, -11.1), color="#e2e5df", material="混凝土")
S.mesh("facade_r", "临街主立面", *K.box(5.7, 6, 0.5), pos=(4.15, 3, -11.1), color="#e2e5df", material="混凝土")
S.mesh("facade_top", "临街主立面", *K.box(2.6, 3.7, 0.5), pos=(0, 4.15, -11.1), color="#e2e5df", material="混凝土")
S.mesh("band_l", "横向窗带", *K.box(4.6, 0.8, 0.12), pos=(-4.15, 3.7, -11.4), color="#5b7a8c", material="镜面")
S.mesh("band_r", "横向窗带", *K.box(4.6, 0.8, 0.12), pos=(4.15, 3.7, -11.4), color="#5b7a8c", material="镜面")
S.mesh("door_glass", "玻璃主门", *K.box(2.6, 2.3, 0.15), pos=(0, 1.15, -11.4), color="#a8c8d4", material="玻璃")
S.mesh("sign_board", "门楣招牌", *K.box(3.4, 0.75, 0.2), pos=(0, 2.95, -11.45), color="#4a7086", material="金属")
S.mesh("sidewalk", "门前人行道", *K.box(24, 0.06, 4.75), pos=(0, -0.03, -13.225), color="#b9b4ac", material="混凝土")
S.mesh("entry_apron", "门前平台", *K.box(3.6, 0.12, 1.45), pos=(0, 0.06, -12.1), color="#c4beb4", material="混凝土")
S.mesh("ramp", "无障碍坡道", *K.box(2.8, 0.12, 1.45), pos=(-3.2, 0, -12.1), rot=(0, 0, 2.45), color="#c9c4bb", material="混凝土")
S.mesh("rail_n", "坡道扶手", *K.box(2.8, 0.05, 0.05), pos=(-3.2, 0.96, -11.42), rot=(0, 0, 2.45), color="#8a9298", material="金属")
S.mesh("rail_s", "坡道扶手", *K.box(2.8, 0.05, 0.05), pos=(-3.2, 0.96, -12.78), rot=(0, 0, 2.45), color="#8a9298", material="金属")
S.mesh("post_1", "坡道扶手", *K.box(0.05, 0.9, 0.05), pos=(-1.95, 0.56, -11.42), color="#8a9298", material="金属")
S.mesh("post_2", "坡道扶手", *K.box(0.05, 0.9, 0.05), pos=(-1.95, 0.56, -12.78), color="#8a9298", material="金属")
S.mesh("post_3", "坡道扶手", *K.box(0.05, 0.9, 0.05), pos=(-4.45, 0.46, -11.42), color="#8a9298", material="金属")
S.mesh("post_4", "坡道扶手", *K.box(0.05, 0.9, 0.05), pos=(-4.45, 0.46, -12.78), color="#8a9298", material="金属")
S.mesh("planter", "门口绿植箱", *K.box(0.9, 0.8, 0.9), pos=(3.1, 0.4, -12.3), color="#7f9484")
S.mesh("planter_plant", "龟背竹", *K.sphere(1), pos=(3.1, 1.15, -12.3), color="#4f7d4c", smooth=True)
S.mesh("planter_plant2", "龟背竹", *K.sphere(0.7), pos=(2.75, 1.3, -12.4), color="#5f9058", smooth=True)
S.mesh("sign_stand", "导诊立牌", *K.box(0.6, 1.1, 0.08), pos=(2.05, 0.63, -12.5), color="#eef3f5", material="亚克力")
S.mesh("sign_stand_base", "导诊立牌", *K.box(0.6, 0.08, 0.3), pos=(2.05, 0.04, -12.5), color="#8a9298", material="金属")
S.mesh("lamp_post", "人行道灯柱", *K.box(0.16, 3.8, 0.16), pos=(4.6, 1.9, -15.3), color="#6a7480", material="金属")
S.mesh("neighbor_l", "邻楼立面", *K.box(12, 7, 0.5), pos=(-13, 3.5, -11.1), color="#cfc8bc", material="混凝土")
S.mesh("neighbor_r", "邻楼立面", *K.box(12, 7, 0.5), pos=(13, 3.5, -11.1), color="#c5c9c6", material="混凝土")
S.mesh("street_tree_trunk", "人行道树", *K.cylinder(0.2, 2.4), pos=(-5.6, 0, -13.9), color="#7a5c44", material="原木", smooth=True)
S.mesh("street_tree_crown", "人行道树", *K.sphere(2.6), pos=(-5.6, 3.4, -13.9), color="#6f8f5f", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05369c274b000001", "白天", points=[((3, 5.5, -18.9), "#fff1d6", 1.68)], ambient=("#dfe8ef", 0.55))
K.camera(S.hexid, "05369c274b000001", "康复中心-门口", pos=(0, 1.55, -21.5), look_at=(0, 1.35, -11.7), fov=60, viewpoint="standing", note="站在街对面的人行道上正对临街入口：玻璃主门与门楣招牌居中，左侧无障碍坡道，右侧绿植箱、导诊立牌与灯柱")
