# 酒店 / 酒店-客房  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef000017")    # 酒店-客房

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("bed", "双人床", *K.box(1.8, 0.6, 2), pos=(0.9, 0.3, 0.75), color="#d8cfc4", material="布艺")
S.mesh("nightstand", "床头柜", *K.box(0.4, 0.4, 0.35), pos=(2.02, 0.2, 1.575), color="#6b5a48", material="木饰面")
S.mesh("art", "床头装饰画", *K.box(0.9, 0.5, 0.02), pos=(0.65, 1.9, 1.74), color="#b7a48c", material="漆")
S.mesh("curtain_r", "窗帘", *K.box(0.65, 2.5, 0.12), pos=(3.025, 1.45, 1.68), color="#8a7c6e", material="布")
S.mesh("tv_console", "电视矮柜", *K.box(0.6, 0.5, 1.8), pos=(4.2, 0.25, 0), color="#5a4f42", material="木饰面")
S.mesh("tv", "壁挂电视", *K.box(0.08, 0.75, 1.3), pos=(4.45, 1.35, 0), color="#111111", material="玻璃")
S.mesh("desk", "工作桌", *K.box(0.5, 0.75, 0.9), pos=(4.25, 0.375, 1.3), color="#6b5f50", material="原木")
S.mesh("desk_chair_arm0", "客房转椅", *K.box(0.05, 0.045, 0.27), pos=(3.82, 0.075, 1.3), rot=90, color="#3a3d42", material="金属")
S.mesh("desk_chair_caster0", "客房转椅", *K.cylinder(0.055, 0.06), pos=(3.955, 0, 1.3), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_arm1", "客房转椅", *K.box(0.05, 0.045, 0.27), pos=(3.716, 0.075, 1.443), rot=162, color="#3a3d42", material="金属")
S.mesh("desk_chair_caster1", "客房转椅", *K.cylinder(0.055, 0.06), pos=(3.758, 0, 1.571), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_arm2", "客房转椅", *K.box(0.05, 0.045, 0.27), pos=(3.549, 0.075, 1.388), rot=234, color="#3a3d42", material="金属")
S.mesh("desk_chair_caster2", "客房转椅", *K.cylinder(0.055, 0.06), pos=(3.439, 0, 1.468), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_arm3", "客房转椅", *K.box(0.05, 0.045, 0.27), pos=(3.549, 0.075, 1.212), rot=306, color="#3a3d42", material="金属")
S.mesh("desk_chair_caster3", "客房转椅", *K.cylinder(0.055, 0.06), pos=(3.439, 0, 1.132), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_arm4", "客房转椅", *K.box(0.05, 0.045, 0.27), pos=(3.716, 0.075, 1.157), rot=378, color="#3a3d42", material="金属")
S.mesh("desk_chair_caster4", "客房转椅", *K.cylinder(0.055, 0.06), pos=(3.758, 0, 1.029), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_lift", "客房转椅", *K.cylinder(0.05, 0.17), pos=(3.67, 0.09, 1.3), rot=90, color="#3a3d42", material="金属", smooth=True)
S.mesh("desk_chair_sleeve", "客房转椅", *K.cylinder(0.07, 0.08), pos=(3.67, 0.09, 1.3), rot=90, color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_seat", "客房转椅", *K.box(0.5, 0.09, 0.5), pos=(3.67, 0.47, 1.3), rot=90, color="#4a4238", material="皮革")
S.mesh("desk_chair_back", "客房转椅", *K.box(0.48, 0.62, 0.08), pos=(3.42, 0.82, 1.3), rot=(-6, 90, 0), color="#4a4238", material="皮革")
S.mesh("desk_chair_armpost_l", "客房转椅", *K.box(0.05, 0.2, 0.06), pos=(3.65, 0.58, 0.995), rot=90, color="#3a3d42", material="金属")
S.mesh("desk_chair_armpost_r", "客房转椅", *K.box(0.05, 0.2, 0.06), pos=(3.65, 0.58, 1.605), rot=90, color="#3a3d42", material="金属")
S.mesh("desk_chair_armpad_l", "客房转椅", *K.box(0.08, 0.04, 0.27), pos=(3.66, 0.7, 0.995), rot=90, color="#1c1e22", material="塑")
S.mesh("desk_chair_armpad_r", "客房转椅", *K.box(0.08, 0.04, 0.27), pos=(3.66, 0.7, 1.605), rot=90, color="#1c1e22", material="塑")
S.mesh("wardrobe", "行李衣柜", *K.box(0.55, 2.2, 1.3), pos=(0.275, 1.1, -1.1), color="#6b5f50", material="木饰面")
S.mesh("mirror", "衣柜穿衣镜", *K.box(1.1, 1.7, 0.02), pos=(0.555, 1.1, -1.1), rot=90, color="#d4dce0", material="镜面")
S.mesh("sky_w1_清晨", "窗外天光", *K.box(2.5, 2.1, 0.02), pos=(2.25, 1.5, 1.95), color="#e6eef7", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04a4d0ca64800000", "清晨", points=[((1.75, 1.9, 1.5), "#f2e2c4", 1.4)], ambient=("#4a4440", 0.3))
K.camera(S.hexid, "04a4d0ca64800000", "酒店-客房", pos=(2.75, 1.6, -1.6), look_at=(1.25, 1.3, 0.9), fov=60, viewpoint="standing", note="站在门口朝西北斜看窗下的双人床：床头靠窗在画面中间偏左，晨光从右侧的窗进来，床头柜在床右侧")
