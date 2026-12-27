# 康复中心 / 康复中心-训练大厅  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("052b10c082800000")    # 康复中心-训练大厅

# 家具口径：浅色好擦洗的康复训练厅——软面用 PT 床的蓝灰皮革，框架用器械架的灰金属，肋木与凳面用浅原木，布帘与挂图取浅灰蓝 / 浅绿 / 浅橙。

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("mirror_wall", "训练区整面镜", *K.box(4.2, 1.9, 0.02), pos=(0.51, 1.35, 3.99), color="#cfd8dc", material="镜面玻璃")
S.mesh("pt_bed", "PT治疗床", *K.box(2, 0.9, 0.9), pos=(-2.6, 0.45, 3.5), color="#8fa8b8", material="皮革")
S.mesh("equip_rack", "器械重墙架", *K.box(2.2, 0.2, 0.8), pos=(4.3, 0.1, 3.55), color="#5a6672", material="金属")
S.mesh("equip_rack_l", "器械重墙架", *K.box(0.06, 2.1, 0.8), pos=(3.23, 1.05, 3.55), color="#6f7d8c", material="金属")
S.mesh("equip_rack_r", "器械重墙架", *K.box(0.06, 2.1, 0.8), pos=(5.37, 1.05, 3.55), color="#6f7d8c", material="金属")
S.mesh("equip_rack_s1", "器械重墙架", *K.box(2.2, 0.05, 0.7), pos=(4.3, 0.9, 3.6), color="#8a96a2", material="金属")
S.mesh("equip_rack_s2", "器械重墙架", *K.box(2.2, 0.05, 0.7), pos=(4.3, 1.5, 3.6), color="#8a96a2", material="金属")
S.mesh("equip_rack_s3", "器械重墙架", *K.box(2.2, 0.05, 0.8), pos=(4.3, 2.08, 3.6), color="#6f7d8c", material="金属")
S.mesh("plate1", "铃片", *K.cylinder(0.42, 0.06), pos=(3.6, 1.135, 3.6), rot=(0, 0, -90), color="#2f3338", material="金属", smooth=True)
S.mesh("plate2", "铃片", *K.cylinder(0.42, 0.06), pos=(3.75, 1.135, 3.6), rot=(0, 0, -90), color="#2f3338", material="金属", smooth=True)
S.mesh("plate3", "铃片", *K.cylinder(0.42, 0.06), pos=(3.9, 1.135, 3.6), rot=(0, 0, -90), color="#2f3338", material="金属", smooth=True)
S.mesh("band1", "悬挂弹力带", *K.box(0.07, 1, 0.02), pos=(4.55, 1.55, 3.22), color="#3a7bd0", material="塑")
S.mesh("band2", "悬挂弹力带", *K.box(0.07, 1, 0.02), pos=(4.8, 1.55, 3.22), color="#d94f4f", material="塑")
S.mesh("band3", "悬挂弹力带", *K.box(0.07, 1, 0.02), pos=(5.05, 1.55, 3.22), color="#3fae7a", material="塑")
for i, (rx, rc) in enumerate([(3.28, "#3a7bd0"), (3.76, "#d94f4f"), (4.24, "#3fae7a")], 1):
    S.mesh(f"foam_roller{i}", "泡沫轴", *K.cylinder(0.15, 0.45), pos=(rx, 1.6, 3.6), rot=(0, 0, -90), color=rc, material="塑", smooth=True)
S.mesh("cab", "治疗器械柜", *K.box(0.7, 1.9, 1.6), pos=(-5.65, 0.95, -2.4), color="#a89a86", material="原木")
S.mesh("desk", "前台接待台", *K.box(1.8, 1, 0.9), pos=(5.1, 0.5, -3.55), color="#b0a494", material="木饰面")
S.mesh("bench", "候诊长凳", *K.box(1.6, 0.06, 0.5), pos=(-3.94, 0.42, -3.72), color="#9c8f7f", material="原木")
S.mesh("bench_back", "候诊长凳", *K.box(1.6, 0.4, 0.06), pos=(-3.94, 0.68, -3.96), color="#9c8f7f", material="原木")
S.mesh("bench_leg1", "候诊长凳", *K.box(0.05, 0.42, 0.46), pos=(-4.6, 0.21, -3.72), color="#7d7266", material="金属")
S.mesh("bench_leg2", "候诊长凳", *K.box(0.05, 0.42, 0.46), pos=(-3.94, 0.21, -3.72), color="#7d7266", material="金属")
S.mesh("bench_leg3", "候诊长凳", *K.box(0.05, 0.42, 0.46), pos=(-3.28, 0.21, -3.72), color="#7d7266", material="金属")
S.mesh("mat_rack", "瑜伽垫架", *K.box(1.2, 0.3, 0.3), pos=(-4.7, 0.15, 3.8), color="#6f7d8c", material="金属")
S.mesh("mat_roll1", "卷立瑜伽垫", *K.cylinder(0.14, 0.55), pos=(-5.15, 0.1, 3.8), color="#7a5fa0", material="塑", smooth=True)
S.mesh("mat_roll2", "卷立瑜伽垫", *K.cylinder(0.14, 0.55), pos=(-4.9, 0.1, 3.8), color="#4f7fb0", material="塑", smooth=True)
S.mesh("mat_roll3", "卷立瑜伽垫", *K.cylinder(0.14, 0.55), pos=(-4.65, 0.1, 3.8), color="#4f9a8a", material="塑", smooth=True)
S.mesh("mat_roll4", "卷立瑜伽垫", *K.cylinder(0.14, 0.55), pos=(-4.4, 0.1, 3.8), color="#c97a9a", material="塑", smooth=True)
S.mesh("water_dispenser", "饮水机", *K.box(0.45, 1.1, 0.45), pos=(2.9, 0.55, 3.775), color="#d8dce0", material="金属")
S.mesh("water_bottle", "桶装水桶", *K.cylinder(0.3, 0.38), pos=(2.9, 1.1, 3.775), color="#9fc4dc", material="亚克力", smooth=True)
S.mesh("sky_w1_白天", "窗外天光", *K.box(2.4, 2.4, 0.02), pos=(-4.6, 1.6, 4.3), color="#dfe8f0", glow=0.7, material="发光", kind="far")

# ── 常规家具：治疗区、镜前拉伸凳、宣教墙、肋木、窗帘与顶灯 ──
S.mesh("pt_bed2_body", "PT治疗床", *K.box(1.95, 0.75, 0.85), pos=(0.9, 0.525, 2.45), color="#8fa8b8", material="皮革")
for i, (lx, ly) in enumerate([(0.05, 2.15), (1.75, 2.15), (0.05, 2.75), (1.75, 2.75)], 1):
    S.mesh(f"pt_bed2_leg{i}", "PT治疗床", *K.box(0.08, 0.15, 0.08), pos=(lx, 0.075, ly), color="#8a9099", material="金属")
S.mesh("stool_base", "治疗师圆凳", *K.cylinder(0.45, 0.03), pos=(-0.4, 0.0, 2.45), color="#8a9099", material="金属", smooth=True)
S.mesh("stool_post", "治疗师圆凳", *K.cylinder(0.05, 0.5), pos=(-0.4, 0.03, 2.45), color="#8a9099", material="金属", smooth=True)
S.mesh("stool_seat", "治疗师圆凳", *K.cylinder(0.36, 0.06), pos=(-0.4, 0.53, 2.45), color="#8fa8b8", material="皮革", smooth=True)
S.mesh("stretch_bench_top", "镜前拉伸凳", *K.box(1.4, 0.06, 0.4), pos=(-0.8, 0.42, 3.7), color="#c9b998", material="原木")
for i, (lx, ly) in enumerate([(-1.3, 3.6), (-0.3, 3.6), (-1.3, 3.8), (-0.3, 3.8)], 1):
    S.mesh(f"stretch_bench_leg{i}", "镜前拉伸凳", *K.box(0.05, 0.39, 0.05), pos=(lx, 0.195, ly), color="#8a9099", material="金属")
S.mesh("rib_l", "原木肋木", *K.box(0.08, 1.35, 0.1), pos=(-3.51, 1.625, 3.95), color="#d9c9a8", material="原木")
S.mesh("rib_r", "原木肋木", *K.box(0.08, 1.35, 0.1), pos=(-1.79, 1.625, 3.95), color="#d9c9a8", material="原木")
for i, z in enumerate((1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2), 1):
    S.mesh(f"rib_rung{i}", "原木肋木", *K.box(1.64, 0.07, 0.06), pos=(-2.65, z, 3.93), color="#d9c9a8", material="原木")
S.mesh("poster_rib", "训练动作图解挂图", *K.box(1.0, 0.6, 0.02), pos=(-2.65, 2.65, 3.98), color="#f0dcc8", material="漆")
S.mesh("poster_mirror_w", "康复宣教挂图", *K.box(1.2, 0.6, 0.02), pos=(-0.7, 2.65, 3.98), color="#cfe3f0", material="漆")
S.mesh("poster_mirror_e", "康复宣教挂图", *K.box(1.2, 0.6, 0.02), pos=(1.7, 2.65, 3.98), color="#d6e8d4", material="漆")
S.mesh("poster_rack", "康复宣教挂图", *K.box(1.6, 0.65, 0.02), pos=(4.3, 2.625, 3.98), color="#cfe3f0", material="漆")
S.mesh("clock", "白面挂钟", *K.cylinder(0.4, 0.04), pos=(0.5, 2.65, 3.97), rot=(-90, 0, 0), color="#f4f6f7", material="漆", smooth=True)
S.mesh("curtain_rod", "金属窗帘杆", *K.box(2.7, 0.03, 0.03), pos=(-4.6, 2.8, 3.92), color="#8a9099", material="金属")
S.mesh("curtain_w", "布艺窗帘", *K.box(0.5, 2.25, 0.06), pos=(-5.6, 1.625, 3.92), color="#d6dfe6", material="布")
S.mesh("curtain_e", "布艺窗帘", *K.box(0.5, 2.25, 0.06), pos=(-3.6, 1.625, 3.92), color="#d6dfe6", material="布")
for i, lx in enumerate((-3, 0, 3), 1):
    S.mesh(f"ceiling_led{i}", "吸顶灯", *K.box(1.2, 0.06, 0.3), pos=(lx, 2.97, 1.6), color="#ffffff", glow=0.8, material="发光")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "052b065a95c00001", "白天", points=[((0, 2.7, 0), "#ffffff", 1.68), ((-1.5, 2.6, 2.4), "#f1f6fa", 1.4)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "052b065a95c00001", "康复中心-训练大厅", pos=(0, 1.55, -3.04), look_at=(0, 1.2, 2.4), fov=60, viewpoint="standing", note="站在大厅南侧入口通道的中线上，朝北正看训练镜墙与北窗，PT 治疗床在左、器械重墙架在右")
