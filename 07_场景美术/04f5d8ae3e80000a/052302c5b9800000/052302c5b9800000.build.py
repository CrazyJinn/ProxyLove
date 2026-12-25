# 林梦家 / 林梦家-电竞房  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("052302c5b9800000")    # 林梦家-电竞房

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("game_desk", "电竞长桌", *K.box(2.4, 0.72, 0.8), pos=(-0.95, 0.36, 8.55), color="#2e3138", material="金属")
S.mesh("pc_tower", "RGB主机箱", *K.box(0.3, 0.5, 0.55), pos=(0.5, 0.25, 8.67), color="#1c1f26", material="玻璃")
S.mesh("monitor_l", "电竞显示器(左)", *K.box(0.62, 0.44, 0.04), pos=(-1.61, 0.94, 8.88), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("monitor_c", "电竞显示器(中)", *K.box(0.62, 0.44, 0.04), pos=(-0.95, 0.94, 8.88), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("monitor_r", "电竞显示器(右)", *K.box(0.62, 0.44, 0.04), pos=(-0.29, 0.94, 8.88), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("wall_shelf", "壁挂搁板", *K.box(0.3, 0.08, 2.2), pos=(0.83, 1.55, 6.75), color="#55585f", material="木")
S.mesh("low_bench", "布艺矮榻", *K.box(0.7, 0.34, 1.7), pos=(0.6, 0.17, 6.75), color="#4d5158", material="布艺")
S.mesh("curtain_l", "遮光窗帘(左)", *K.box(0.4, 2.8, 0.02), pos=(-2.77, 1.55, 8.9), color="#3d434d", material="布艺")
S.mesh("curtain_r", "遮光窗帘(右)", *K.box(0.4, 2.8, 0.02), pos=(0.27, 1.55, 8.9), color="#3d434d", material="布艺")
S.mesh("game_chair_arm0", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.559, 0.075, 7.619), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster0", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.432, 0, 7.573),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm1", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.608, 0.075, 7.788), rot=142, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster1", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.525, 0, 7.895),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm2", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.784, 0.075, 7.794), rot=214, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster2", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.859, 0, 7.906),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm3", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.844, 0.075, 7.629), rot=286, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster3", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.974, 0, 7.591),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm4", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.705, 0.075, 7.52), rot=358, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster4", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.71, 0, 7.385),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_lift", "电竞椅", *K.cylinder(0.05, 0.17), pos=(-1.7, 0.09, 7.67),
       rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_sleeve", "电竞椅", *K.cylinder(0.07, 0.08), pos=(-1.7, 0.09, 7.67),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_seat", "电竞椅", *K.box(0.52, 0.1, 0.52), pos=(-1.7, 0.47, 7.67), rot=70, color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_bolster_l", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.784, 0.545, 7.44), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_bolster_r", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.616, 0.545, 7.9), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_back", "电竞椅", *K.box(0.5, 0.8, 0.09), pos=(-1.944, 0.92, 7.759),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_stripe_l", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.939, 0.94, 7.619),
       rot=(-10, 70, 0), color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_stripe_r", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.85, 0.94, 7.863),
       rot=(-10, 70, 0), color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_wing_l", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-2.002, 1.02, 7.482),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_wing_r", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-1.811, 1.02, 8.008),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_headrest", "电竞椅", *K.box(0.3, 0.14, 0.12), pos=(-1.879, 1.2, 7.735), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_lumbar", "电竞椅", *K.box(0.34, 0.18, 0.1), pos=(-1.86, 0.8, 7.728), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpost_l", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.823, 0.58, 7.39), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpost_r", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.614, 0.58, 7.963), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpad_l", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.814, 0.7, 7.387), rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpad_r", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.605, 0.7, 7.96), rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"])
S.mesh("game_chair_day_arm0", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.95, 0.075, 7.82), rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster0", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.95, 0, 7.955),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm1", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.093, 0.075, 7.716),
       rot=252, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster1", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.221, 0, 7.758),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm2", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.038, 0.075, 7.549),
       rot=324, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster2", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.118, 0, 7.439),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm3", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.862, 0.075, 7.549),
       rot=396, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster3", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.782, 0, 7.439),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm4", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.807, 0.075, 7.716),
       rot=468, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster4", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.679, 0, 7.758),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_lift", "电竞椅", *K.cylinder(0.05, 0.17), pos=(-0.95, 0.09, 7.67),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_sleeve", "电竞椅", *K.cylinder(0.07, 0.08), pos=(-0.95, 0.09, 7.67),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_seat", "电竞椅", *K.box(0.52, 0.1, 0.52), pos=(-0.95, 0.47, 7.67), rot=180, color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_bolster_l", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-0.705, 0.545, 7.67),
       rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_bolster_r", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.195, 0.545, 7.67),
       rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_back", "电竞椅", *K.box(0.5, 0.8, 0.09), pos=(-0.95, 0.92, 7.41),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_stripe_l", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-0.82, 0.94, 7.463),
       rot=(-10, 180, 0), color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_stripe_r", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.08, 0.94, 7.463),
       rot=(-10, 180, 0), color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_wing_l", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-0.67, 1.02, 7.45),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_wing_r", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-1.23, 1.02, 7.45),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_headrest", "电竞椅", *K.box(0.3, 0.14, 0.12), pos=(-0.95, 1.2, 7.48), rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_lumbar", "电竞椅", *K.box(0.34, 0.18, 0.1), pos=(-0.95, 0.8, 7.5), rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpost_l", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-0.645, 0.58, 7.65),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpost_r", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.255, 0.58, 7.65),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpad_l", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-0.645, 0.7, 7.66), rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpad_r", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.255, 0.7, 7.66), rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"])
S.mesh("sky_w1_夜晚", "深夜窗外", *K.box(3.2, 2.6, 0.02), pos=(-1.25, 1.7, 9.15), color="#0d1420", glow=0.6, material="发光", scenes=["052302c5b9800001"], kind="far")
S.mesh("sky_w1_白天", "窗外天光", *K.box(3.2, 2.6, 0.02), pos=(-1.25, 1.7, 9.15), color="#dfe8f0", glow=0.7, material="发光", scenes=["053c67eddec00000"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "052302c5b9800001", "夜晚", points=[((-0.95, 1.25, 8.25), "#a8c4e0", 1.68), ((0.5, 0.7, 8.55), "#8f6fe8", 0.98), ((-1.25, 1.8, 8.65), "#5f7290", 0.84)], ambient=("#2e3440", 0.3))
K.lights(S.hexid, "053c67eddec00000", "白天", points=[((-1.25, 1.9, 8.55), "#ffe9c4", 1.4), ((-0.95, 1.25, 8.25), "#a8c4e0", 0.98)], ambient=("#4a4f58", 0.35))
K.camera(S.hexid, "052302c5b9800001", "林梦家-电竞房", pos=(-0.95, 1.55, 3.25), look_at=(0.8, 0.95, 8.35), fov=60, viewpoint="standing", note="站在通客厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")
K.camera(S.hexid, "053c67eddec00000", "林梦家-电竞房-白天", pos=(-0.95, 1.55, 3.25), look_at=(0.8, 0.95, 8.35), fov=60, viewpoint="standing", note="站在通客厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")
