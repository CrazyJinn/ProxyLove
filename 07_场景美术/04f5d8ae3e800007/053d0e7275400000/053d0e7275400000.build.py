# 登山步道 / 登山步道-山顶  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("053d0e7275400000")    # 登山步道-山顶

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("top_steps", "登顶石阶·末段", *K.box(2.6, 0.2, 2), pos=(121, 0.1, -3.2), color="#9d9587", material="混凝土")
S.mesh("summit_base", "山顶岩体", *K.box(13, 4.2, 9.7), pos=(121, -2.1, 2.65), color="#8d8a83", material="石")
S.mesh("summit_deck", "山顶平台", *K.box(8, 0.3, 6), pos=(121, 0.15, 1), color="#a89f90", material="混凝土")
S.mesh("rail_front", "护栏·前缘", *K.box(8, 0.9, 0.08), pos=(121, 0.75, 3.92), color="#6f5740", material="原木")
S.mesh("rail_side_l", "护栏·左", *K.box(0.08, 0.9, 4.8), pos=(117.04, 0.75, 1.6), color="#6f5740", material="原木")
S.mesh("rail_side_r", "护栏·右", *K.box(0.08, 0.9, 4.8), pos=(124.96, 0.75, 1.6), color="#6f5740", material="原木")
S.mesh("summit_marker", "登顶标桩", *K.box(0.4, 1.2, 0.4), pos=(123.8, 0.75, 3.2), color="#5d4a36", material="原木")
S.mesh("rock_l", "山石·左", *K.box(1.2, 0.8, 1), pos=(117.8, 0.4, 2.8), color="#8d8a83", material="石")
S.mesh("shrub_r", "低丛灌木·右", *K.box(1.4, 0.7, 1.2), pos=(124.4, 0.35, 3.2), color="#4a5d43")
S.mesh("summit_bench_top", "山顶石凳", *K.box(0.45, 0.045, 1.4), pos=(123.3, 0.698, 0.9), color="#8d8a83", material="石")
S.mesh("summit_bench_leg0", "山顶石凳", *K.box(0.04, 0.375, 0.04), pos=(123.11, 0.487, 1.565), color="#8d8a83", material="石")
S.mesh("summit_bench_leg1", "山顶石凳", *K.box(0.04, 0.375, 0.04), pos=(123.49, 0.487, 1.565), color="#8d8a83", material="石")
S.mesh("summit_bench_leg2", "山顶石凳", *K.box(0.04, 0.375, 0.04), pos=(123.49, 0.487, 0.235), color="#8d8a83", material="石")
S.mesh("summit_bench_leg3", "山顶石凳", *K.box(0.04, 0.375, 0.04), pos=(123.11, 0.487, 0.235), color="#8d8a83", material="石")
S.mesh("city_far", "远处城区", *K.box(28, 27.8, 6), pos=(129, -16.1, 62), color="#8d9aa6")
S.mesh("ridge_near", "近处山脊", *K.box(80, 29.2, 20), pos=(121, -15.4, 75), color="#aab9c6")
S.mesh("ridge_far", "远山山脊", *K.box(180, 32.5, 24), pos=(121, -13.75, 130), color="#bccbd8")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053d0e7275400001", "白天", points=[((123.5, 8, -2), "#fff3e0", 4), ((121, 3, 8), "#e4eef6", 1.5)], ambient=("#c6dcf0", 0.42))
K.camera(S.hexid, "053d0e7275400001", "登山步道-山顶平台", pos=(121, 1.7, -4.2), look_at=(121, 1.5, 4.5), fov=60, viewpoint="standing", note="站在登顶石阶的最后一级，正对山顶平台望出去：三面木护栏与右侧的登顶标桩，护栏外是层叠山脊与薄雾里的远处城区")
