# 林梦家 / 林梦家-电竞房  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("052302c5b9800000")    # 林梦家-电竞房

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("game_desk", "电竞长桌", *K.box(2.4, 0.72, 0.8), pos=(-0.95, 0.36, 10.05), color="#2e3138", material="金属")
S.mesh("pc_tower", "RGB主机箱", *K.box(0.3, 0.5, 0.55), pos=(0.5, 0.25, 10.17), color="#1c1f26", material="玻璃")
S.mesh("monitor_l", "电竞显示器(左)", *K.box(0.62, 0.44, 0.04), pos=(-1.61, 0.94, 10.38), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("monitor_c", "电竞显示器(中)", *K.box(0.62, 0.44, 0.04), pos=(-0.95, 0.94, 10.38), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("monitor_r", "电竞显示器(右)", *K.box(0.62, 0.44, 0.04), pos=(-0.29, 0.94, 10.38), color="#9cc0e8", glow=1.2, material="发光")
S.mesh("wall_shelf", "壁挂搁板", *K.box(0.3, 0.08, 2.2), pos=(2.33, 1.55, 8.25), color="#55585f", material="木")
S.mesh("low_bench", "布艺矮榻", *K.box(0.7, 0.34, 1.7), pos=(2.1, 0.17, 8.25), color="#4d5158", material="布艺")
S.mesh("curtain_l", "遮光窗帘(左)", *K.box(0.4, 2.8, 0.02), pos=(-2.77, 1.55, 10.4), color="#3d434d", material="布艺")
S.mesh("curtain_r", "遮光窗帘(右)", *K.box(0.4, 2.8, 0.02), pos=(0.27, 1.55, 10.4), color="#3d434d", material="布艺")
S.mesh("game_chair_arm0", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.559, 0.075, 9.119), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster0", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.432, 0, 9.073),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm1", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.608, 0.075, 9.288), rot=142, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster1", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.525, 0, 9.395),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm2", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.784, 0.075, 9.294), rot=214, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster2", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.859, 0, 9.406),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm3", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.844, 0.075, 9.129), rot=286, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster3", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.974, 0, 9.091),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_arm4", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.705, 0.075, 9.02), rot=358, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_caster4", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.71, 0, 8.885),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_lift", "电竞椅", *K.cylinder(0.05, 0.17), pos=(-1.7, 0.09, 9.17),
       rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_sleeve", "电竞椅", *K.cylinder(0.07, 0.08), pos=(-1.7, 0.09, 9.17),
       rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"], smooth=True)
S.mesh("game_chair_seat", "电竞椅", *K.box(0.52, 0.1, 0.52), pos=(-1.7, 0.47, 9.17), rot=70, color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_bolster_l", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.784, 0.545, 8.94), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_bolster_r", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.616, 0.545, 9.4), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_back", "电竞椅", *K.box(0.5, 0.8, 0.09), pos=(-1.944, 0.92, 9.259),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_stripe_l", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.939, 0.94, 9.119),
       rot=(-10, 70, 0), color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_stripe_r", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.85, 0.94, 9.363),
       rot=(-10, 70, 0), color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_wing_l", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-2.002, 1.02, 8.982),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_wing_r", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-1.811, 1.02, 9.508),
       rot=(-10, 70, 0), color="#23262d", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_headrest", "电竞椅", *K.box(0.3, 0.14, 0.12), pos=(-1.879, 1.2, 9.235), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_lumbar", "电竞椅", *K.box(0.34, 0.18, 0.1), pos=(-1.86, 0.8, 9.228), rot=70, color="#c8322b", material="皮革", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpost_l", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.823, 0.58, 8.89), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpost_r", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.614, 0.58, 9.463), rot=70, color="#3a3d42", material="金属", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpad_l", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.814, 0.7, 8.887), rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"])
S.mesh("game_chair_armpad_r", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.605, 0.7, 9.46), rot=70, color="#1c1e22", material="塑", scenes=["052302c5b9800001"])
S.mesh("game_chair_day_arm0", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.95, 0.075, 9.32), rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster0", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.95, 0, 9.455),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm1", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.093, 0.075, 9.216),
       rot=252, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster1", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.221, 0, 9.258),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm2", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-1.038, 0.075, 9.049),
       rot=324, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster2", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-1.118, 0, 8.939),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm3", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.862, 0.075, 9.049),
       rot=396, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster3", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.782, 0, 8.939),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_arm4", "电竞椅", *K.box(0.05, 0.045, 0.27), pos=(-0.807, 0.075, 9.216),
       rot=468, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_caster4", "电竞椅", *K.cylinder(0.055, 0.06), pos=(-0.679, 0, 9.258),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_lift", "电竞椅", *K.cylinder(0.05, 0.17), pos=(-0.95, 0.09, 9.17),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_sleeve", "电竞椅", *K.cylinder(0.07, 0.08), pos=(-0.95, 0.09, 9.17),
       rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"], smooth=True)
S.mesh("game_chair_day_seat", "电竞椅", *K.box(0.52, 0.1, 0.52), pos=(-0.95, 0.47, 9.17), rot=180, color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_bolster_l", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-0.705, 0.545, 9.17),
       rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_bolster_r", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=(-1.195, 0.545, 9.17),
       rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_back", "电竞椅", *K.box(0.5, 0.8, 0.09), pos=(-0.95, 0.92, 8.91),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_stripe_l", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-0.82, 0.94, 8.963),
       rot=(-10, 180, 0), color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_stripe_r", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=(-1.08, 0.94, 8.963),
       rot=(-10, 180, 0), color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_wing_l", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-0.67, 1.02, 8.95),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_wing_r", "电竞椅", *K.box(0.1, 0.4, 0.16), pos=(-1.23, 1.02, 8.95),
       rot=(-10, 180, 0), color="#23262d", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_headrest", "电竞椅", *K.box(0.3, 0.14, 0.12), pos=(-0.95, 1.2, 8.98), rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_lumbar", "电竞椅", *K.box(0.34, 0.18, 0.1), pos=(-0.95, 0.8, 9), rot=180, color="#c8322b", material="皮革", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpost_l", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-0.645, 0.58, 9.15),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpost_r", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=(-1.255, 0.58, 9.15),
       rot=180, color="#3a3d42", material="金属", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpad_l", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-0.645, 0.7, 9.16), rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"])
S.mesh("game_chair_day_armpad_r", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=(-1.255, 0.7, 9.16), rot=180, color="#1c1e22", material="塑", scenes=["053c67eddec00000"])
S.mesh("sky_w1_夜晚", "深夜窗外", *K.box(3.2, 2.6, 0.02), pos=(-1.25, 1.7, 10.65), color="#0d1420", glow=0.6, material="发光", scenes=["052302c5b9800001"], kind="far")
S.mesh("sky_w1_白天", "窗外天光", *K.box(3.2, 2.6, 0.02), pos=(-1.25, 1.7, 10.65), color="#dfe8f0", glow=0.7, material="发光", scenes=["053c67eddec00000"], kind="far")

# ── 常规固定配置：桌下地毯、西墙休闲角（懒人沙发 + 边几 + 落地灯）、窗帘杆、吸顶灯、
#    北墙东段（小冰箱 + 海报 + 东北角展示柜）、东墙南段（设备柜 + 海报）。全部离机位 3.5 m 以外或为贴墙薄件 ──
S.mesh("rug", "地毯", *K.box(3.0, 0.02, 2.4), pos=(-0.9, 0.01, 8.9), color="#2f3542", material="毯")
S.mesh("lounge_seat", "懒人沙发", *K.box(1.0, 0.4, 0.95), pos=(-2.9, 0.2, 7.95), color="#56496b", material="布艺")
S.mesh("lounge_back", "懒人沙发", *K.box(0.25, 0.6, 0.95), pos=(-3.33, 0.3, 7.95), color="#56496b", material="布艺")
S.mesh("cushion_a", "抱枕", *K.box(0.42, 0.12, 0.4), pos=(-2.72, 0.46, 7.75), rot=20, color="#7a6a94", material="布艺")
S.mesh("cushion_b", "抱枕", *K.box(0.42, 0.12, 0.4), pos=(-2.78, 0.46, 8.2), rot=-15, color="#3f4a5e", material="布艺")
S.mesh("side_table", "边几", *K.cylinder(0.45, 0.45), pos=(-3.15, 0, 8.95), color="#3a3d42", material="金属", smooth=True)
S.mesh("floor_lamp", "落地灯", *K.cylinder(0.04, 1.55), pos=(-3.2, 0, 9.95), color="#3a3d42", material="金属", smooth=True)
S.mesh("floor_lamp_shade", "落地灯", *K.cylinder(0.35, 0.28), pos=(-3.2, 1.55, 9.95), color="#d9d2c6", material="布艺", smooth=True)
S.mesh("curtain_rod", "窗帘杆", *K.box(3.6, 0.04, 0.04), pos=(-1.25, 2.9, 10.42), color="#2a2a2c", material="金属")
S.mesh("ceiling_lamp", "吸顶灯", *K.cylinder(0.5, 0.1), pos=(-0.5, 2.9, 7.6), color="#f2f2ec", material="瓷", smooth=True)
S.mesh("fridge", "小冰箱", *K.box(0.5, 0.7, 0.5), pos=(1.15, 0.35, 10.18), color="#c9ced3", material="金属")
S.mesh("poster_n", "电竞海报", *K.box(0.7, 0.95, 0.03), pos=(0.95, 1.875, 10.43), color="#2e5f9e", material="漆")
S.mesh("cabinet", "展示柜", *K.box(0.9, 1.9, 0.45), pos=(2.0, 0.95, 10.195), color="#4a4038", material="木")
S.mesh("cabinet_glass", "展示柜", *K.box(0.8, 1.7, 0.02), pos=(2.0, 1.0, 9.965), color="#b8d0e8", material="玻璃")
S.mesh("low_cab", "设备柜", *K.box(0.45, 0.8, 0.95), pos=(2.265, 0.4, 6.575), color="#2e3138", material="金属")
S.mesh("poster_e", "电竞海报", *K.box(0.7, 0.95, 0.03), pos=(2.47, 1.75, 6.575), rot=90, color="#e0a832", material="漆")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "052302c5b9800001", "夜晚", points=[((-0.95, 1.25, 9.75), "#a8c4e0", 1.68), ((0.5, 0.7, 10.17), "#8f6fe8", 0.98), ((-1.25, 1.8, 10.15), "#5f7290", 0.84)], ambient=("#2e3440", 0.3))
K.lights(S.hexid, "053c67eddec00000", "白天", points=[((-1.25, 1.9, 10.05), "#ffe9c4", 1.4), ((-0.95, 1.25, 9.75), "#a8c4e0", 0.98)], ambient=("#4a4f58", 0.35))
K.camera(S.hexid, "052302c5b9800001", "林梦家-电竞房", pos=(-0.95, 1.55, 3.25), look_at=(0.3, 0.95, 10), fov=60, viewpoint="standing", note="站在通二层起居厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")
K.camera(S.hexid, "053c67eddec00000", "林梦家-电竞房-白天", pos=(-0.95, 1.55, 3.25), look_at=(0.3, 0.95, 10), fov=60, viewpoint="standing", note="站在通二层起居厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")
