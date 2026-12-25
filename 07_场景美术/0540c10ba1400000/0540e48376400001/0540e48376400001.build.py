# 美术馆 / 美术馆-展厅  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0540e48376400001")    # 美术馆-展厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("painting_main", "主画墙大画", *K.box(3.2, 2.2, 0.02), pos=(0, 2.2, 13.19), color="#7d8a96", material="布艺")
S.mesh("painting_wall_left", "侧墙挂画组·左", *K.box(0.1, 1.8, 4), pos=(-6.95, 2, 9.2), color="#93867a", material="布艺")
S.mesh("painting_wall_right", "侧墙挂画组·右", *K.box(0.1, 1.8, 4), pos=(6.95, 2, 9.2), color="#93867a", material="布艺")
S.mesh("partition_wall", "自由展墙", *K.box(0.3, 3, 5), pos=(4.8, 1.5, 8.7), color="#e3e0d8", material="金属")
S.mesh("bench_mid_top", "观展长凳", *K.box(1.8, 0.045, 0.6), pos=(-3.5, 0.427, 10.7), color="#8f7a5e", material="原木")
S.mesh("bench_mid_leg0", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(-4.365, 0.203, 10.965), color="#8f7a5e", material="原木")
S.mesh("bench_mid_leg1", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.635, 0.203, 10.965), color="#8f7a5e", material="原木")
S.mesh("bench_mid_leg2", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.635, 0.203, 10.435), color="#8f7a5e", material="原木")
S.mesh("bench_mid_leg3", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(-4.365, 0.203, 10.435), color="#8f7a5e", material="原木")
S.mesh("bench_partition_top", "观展长凳", *K.box(1.8, 0.045, 0.6), pos=(3, 0.427, 8.7), color="#8f7a5e", material="原木")
S.mesh("bench_partition_leg0", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(2.135, 0.203, 8.965), color="#8f7a5e", material="原木")
S.mesh("bench_partition_leg1", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(3.865, 0.203, 8.965), color="#8f7a5e", material="原木")
S.mesh("bench_partition_leg2", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(3.865, 0.203, 8.435), color="#8f7a5e", material="原木")
S.mesh("bench_partition_leg3", "观展长凳", *K.box(0.04, 0.405, 0.04), pos=(2.135, 0.203, 8.435), color="#8f7a5e", material="原木")
S.mesh("pedestal_corner", "雕塑基座", *K.cylinder(0.8, 1.2), pos=(5.8, 0, 12.2), color="#d8d4cb", material="混凝土", smooth=True)
S.mesh("sculpture_corner", "石膏雕塑", *K.sphere(0.7), pos=(5.8, 1.55, 12.2), color="#e8e4dc", material="瓷", smooth=True)
S.mesh("painting_partition_w1", "展墙挂画", *K.box(1.4, 1.1, 0.02), pos=(4.64, 1.9, 10), rot=90, color="#93867a", material="布艺")
S.mesh("painting_partition_w2", "展墙挂画", *K.box(1.4, 1.1, 0.02), pos=(4.64, 1.9, 7.8), rot=90, color="#93867a", material="布艺")
S.mesh("painting_partition_e1", "展墙挂画", *K.box(1.4, 1.1, 0.02), pos=(4.96, 1.9, 10), rot=90, color="#93867a", material="布艺")
S.mesh("painting_partition_e2", "展墙挂画", *K.box(1.4, 1.1, 0.02), pos=(4.96, 1.9, 7.8), rot=90, color="#93867a", material="布艺")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0540e48376400003", "白天", points=[((0, 3.9, 11.7), "#f5f3ea", 1.82), ((0, 4, 6.7), "#eef0ea", 1.12)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0540e48376400003", "美术馆-展厅", pos=(0, 1.55, 4.4), look_at=(0, 1.4, 11.7), fov=66, viewpoint="standing", note="站在展厅入口内侧，沿中轴看向尽头的主画与两侧挂画")
