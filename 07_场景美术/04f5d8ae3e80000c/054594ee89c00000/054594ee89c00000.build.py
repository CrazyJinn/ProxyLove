# 康复中心 / 康复中心-花园  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("054594ee89c00000")    # 康复中心-花园

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("facade_back", "康复中心主体立面", *K.box(7.5, 6, 0.5), pos=(6.4, 3, -2.25), rot=90, color="#e2e5df", material="混凝土")
S.mesh("facade_back_r", "康复中心主体立面", *K.box(2.3, 6, 0.5), pos=(6.4, 3, 4.85), rot=90, color="#e2e5df", material="混凝土")
S.mesh("facade_lintel", "康复中心主体立面", *K.box(2.2, 3.7, 0.5), pos=(6.4, 4.15, 2.6), rot=90, color="#e2e5df", material="混凝土")
S.mesh("win_band_l", "横向窗带", *K.box(6.6, 0.8, 0.12), pos=(6.7, 3.3, -2.25), rot=90, color="#5b7a8c", material="镜面")
S.mesh("win_band_r", "横向窗带", *K.box(1.7, 0.8, 0.12), pos=(6.7, 3.3, 4.85), rot=90, color="#5b7a8c", material="镜面")
S.mesh("door_back", "花园玻璃门", *K.box(2.2, 2.3, 0.15), pos=(6.7, 1.15, 2.6), rot=90, color="#a8c8d4", material="玻璃")
S.mesh("door_jamb_l", "玻璃门框", *K.box(0.08, 2.3, 0.18), pos=(6.7, 1.15, 1.54), rot=90, color="#8a949c", material="金属")
S.mesh("door_jamb_r", "玻璃门框", *K.box(0.08, 2.3, 0.18), pos=(6.7, 1.15, 3.66), rot=90, color="#8a949c", material="金属")
S.mesh("door_head", "玻璃门框", *K.box(2.2, 0.08, 0.18), pos=(6.7, 2.26, 2.6), rot=90, color="#8a949c", material="金属")
S.mesh("door_mullion", "玻璃门框", *K.box(0.06, 2.22, 0.18), pos=(6.7, 1.11, 2.6), rot=90, color="#8a949c", material="金属")
S.mesh("planter_l", "抬高花坛(左)", *K.box(1.6, 0.5, 1.1), pos=(9, 0.25, -4.8), rot=90, color="#7f9484")
S.mesh("planter_r", "抬高花坛(右)", *K.box(1.6, 0.5, 1.1), pos=(9, 0.25, 4.8), rot=90, color="#7f9484")
S.mesh("planter_l_herb", "花坛草木", *K.box(1.5, 0.35, 1), pos=(9, 0.675, -4.8), rot=90, color="#8e86a8")
S.mesh("planter_r_herb", "花坛草木", *K.box(1.5, 0.35, 1), pos=(9, 0.675, 4.8), rot=90, color="#b9899c")
S.mesh("bench_garden", "患者长椅", *K.box(1.8, 0.06, 0.5), pos=(7.9, 0.44, 2), rot=90, color="#9a7b52", material="原木")
S.mesh("bench_garden_back", "患者长椅", *K.box(1.8, 0.4, 0.05), pos=(7.68, 0.72, 2), rot=90, color="#9a7b52", material="原木")
S.mesh("bench_garden_leg1", "患者长椅", *K.box(0.06, 0.44, 0.46), pos=(7.9, 0.22, 1.2), rot=90, color="#5a5f66", material="金属")
S.mesh("bench_garden_leg2", "患者长椅", *K.box(0.06, 0.44, 0.46), pos=(7.9, 0.22, 2), rot=90, color="#5a5f66", material="金属")
S.mesh("bench_garden_leg3", "患者长椅", *K.box(0.06, 0.44, 0.46), pos=(7.9, 0.22, 2.8), rot=90, color="#5a5f66", material="金属")
S.mesh("tree_trunk", "乔木树干", *K.cylinder(0.34, 2.6), pos=(7.8, 0, -3.6), rot=90, color="#7a5c44", material="原木", smooth=True)
S.mesh("tree_crown", "乔木树冠", *K.sphere(2.6), pos=(7.8, 3.5, -3.6), rot=90, color="#6f8f5f", smooth=True)
S.mesh("wheel_1", "折叠轮椅", *K.cylinder(0.56, 0.04), pos=(9.15, 0.28, 3.55), rot=(0, 90, -90), color="#2f3338", material="塑", smooth=True)
S.mesh("wheel_2", "折叠轮椅", *K.cylinder(0.56, 0.04), pos=(9.15, 0.28, 3.85), rot=(0, 90, -90), color="#2f3338", material="塑", smooth=True)
S.mesh("wheel_frame", "折叠轮椅", *K.box(0.4, 0.5, 0.35), pos=(9.1, 0.78, 3.72), rot=90, color="#8a9298", material="金属")
S.mesh("tree2_l_trunk", "旁侧乔木", *K.cylinder(0.3, 2.6), pos=(6, 0, -7.6), rot=90, color="#7a5c44", material="原木", smooth=True)
S.mesh("tree2_l_crown", "旁侧乔木", *K.sphere(2.8), pos=(6, 3.4, -7.6), rot=90, color="#6f8f5f", smooth=True)
S.mesh("tree2_r_trunk", "旁侧乔木", *K.cylinder(0.3, 2.6), pos=(5.8, 0, 7.6), rot=90, color="#7a5c44", material="原木", smooth=True)
S.mesh("tree2_r_crown", "旁侧乔木", *K.sphere(2.8), pos=(5.8, 3.4, 7.6), rot=90, color="#6f8f5f", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "054594ee89c00001", "白天", points=[((13.7, 6, 4), "#fff3d8", 1.75)], ambient=("#dfe8ef", 0.5))
K.camera(S.hexid, "054594ee89c00001", "康复中心-花园", pos=(15, 1.55, 0), look_at=(9.4, 0.56, 0), fov=60, viewpoint="standing", note="站在花园东侧草坪边缘、略俯视朝主楼看：脚下草坪与活动场地在前，玻璃双开门与门前长椅在右，两座抬高花坛分列左右，左侧乔木遮出树荫")
