# 林梦家 / 林梦家-卧室  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("053bc9e51bc00000")    # 林梦家-卧室

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("bed", "低床架双人床", *K.box(2, 0.46, 1.5), pos=(3.2, 0.23, 8.5), color="#b8b2a8", material="布艺")
S.mesh("mattress", "浅灰床垫", *K.box(1.9, 0.2, 1.4), pos=(3.2, 0.56, 8.55), color="#c9c7c3", material="布艺")
S.mesh("bedside_l", "床头柜(左)", *K.box(0.5, 0.5, 0.5), pos=(1.9, 0.25, 8.9), color="#6b635b", material="木")
S.mesh("bedside_r", "床头柜(右)", *K.box(0.5, 0.5, 0.5), pos=(4.5, 0.25, 8.9), color="#6b635b", material="木")
S.mesh("bed_lamp_night", "床头灯", *K.cylinder(0.32, 0.42), pos=(1.9, 0.5, 8.9),
       color="#ffd9a0", glow=0.7, material="发光", scenes=["0575549291000000"], smooth=True)
S.mesh("bed_lamp_day", "床头灯", *K.cylinder(0.32, 0.42), pos=(1.9, 0.5, 8.9), color="#d9d2c6", material="布艺", scenes=["053bc9e51bc00002"], smooth=True)
S.mesh("bed_bench_top", "床尾长凳", *K.box(1.3, 0.045, 0.45), pos=(3.2, 0.427, 7.45), color="#8a857f", material="布艺")
S.mesh("bed_bench_leg0", "床尾长凳", *K.box(0.04, 0.405, 0.04), pos=(2.585, 0.203, 7.64), color="#8a857f", material="布艺")
S.mesh("bed_bench_leg1", "床尾长凳", *K.box(0.04, 0.405, 0.04), pos=(3.815, 0.203, 7.64), color="#8a857f", material="布艺")
S.mesh("bed_bench_leg2", "床尾长凳", *K.box(0.04, 0.405, 0.04), pos=(3.815, 0.203, 7.26), color="#8a857f", material="布艺")
S.mesh("bed_bench_leg3", "床尾长凳", *K.box(0.04, 0.405, 0.04), pos=(2.585, 0.203, 7.26), color="#8a857f", material="布艺")
S.mesh("wardrobe", "通顶衣柜", *K.box(0.6, 2.4, 1.3), pos=(1.5, 1.2, 7.95), color="#6b635b", material="木")
S.mesh("dresser", "梳妆台", *K.box(0.5, 0.75, 1.2), pos=(4.95, 0.375, 7.9), color="#6b635b", material="木")
S.mesh("mirror", "梳妆镜", *K.box(0.9, 0.9, 0.02), pos=(5.17, 1.35, 7.9), rot=90, color="#aeb8c0", material="镜面")
S.mesh("chair_leg0", "靠背椅", *K.box(0.04, 0.45, 0.04), pos=(4.453, 0.225, 7.135), rot=125, color="#7a7268", material="原木")
S.mesh("chair_leg1", "靠背椅", *K.box(0.04, 0.45, 0.04), pos=(4.235, 0.225, 7.447), rot=125, color="#7a7268", material="原木")
S.mesh("chair_leg2", "靠背椅", *K.box(0.04, 0.45, 0.04), pos=(4.547, 0.225, 7.665), rot=125, color="#7a7268", material="原木")
S.mesh("chair_leg3", "靠背椅", *K.box(0.04, 0.45, 0.04), pos=(4.765, 0.225, 7.353), rot=125, color="#7a7268", material="原木")
S.mesh("chair_seat", "靠背椅", *K.box(0.44, 0.05, 0.44), pos=(4.5, 0.475, 7.4), rot=125, color="#7a7268", material="皮革")
S.mesh("chair_upright_l", "靠背椅", *K.box(0.04, 0.42, 0.04), pos=(4.445, 0.71, 7.13), rot=125, color="#7a7268", material="原木")
S.mesh("chair_upright_r", "靠背椅", *K.box(0.04, 0.42, 0.04), pos=(4.227, 0.71, 7.441), rot=125, color="#7a7268", material="原木")
S.mesh("chair_back", "靠背椅", *K.box(0.44, 0.2, 0.035), pos=(4.336, 0.86, 7.285), rot=125, color="#7a7268", material="皮革")
S.mesh("sky_w1_清晨", "窗外天光", *K.box(3.2, 2.6, 0.02), pos=(3.2, 1.7, 9.65), color="#e6eef7", glow=0.7, material="发光", scenes=["053bc9e51bc00002"], kind="far")
S.mesh("sky_w1_夜晚", "深夜窗外", *K.box(3.2, 2.6, 0.02), pos=(3.2, 1.7, 9.65), color="#0d1420", glow=0.6, material="发光", scenes=["0575549291000000"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053bc9e51bc00002", "清晨", points=[((3.2, 1.9, 9), "#dceafa", 1.54)], ambient=("#3a3f46", 0.3))
K.lights(S.hexid, "0575549291000000", "夜晚", points=[((3.2, 1.9, 9), "#a8c4e0", 0.21), ((1.9, 1.02, 8.9), "#ffd9a0", 1.3), ((2.8, 0.25, 3), "#9fb6d8", 0.84)], ambient=("#1e2230", 0.18))
K.camera(S.hexid, "053bc9e51bc00002", "林梦家-卧室", pos=(3.2, 1.55, 3.3), look_at=(3.2, 0.45, 8.8), fov=60, viewpoint="standing", note="站在通客厅的卧室门口，正对北墙大窗与床")
K.camera(S.hexid, "0575549291000000", "林梦家-卧室", pos=(3.2, 1.55, 3.3), look_at=(3.2, 0.45, 8.8), fov=60, viewpoint="standing", note="站在通客厅的卧室门口，正对北墙大窗与床")
