# 康复中心 / 康复中心-训练大厅  (Blender 5.2 LTS)
# 功能训练大厅（12 m × 8 m）。北墙从西到东：北窗（窗下瑜伽垫架）、PT 治疗床、整面训练镜、器械重墙架，东北角饮水机；
# 西墙南段治疗器械柜；南墙入口一侧是前台接待台与候诊长凳，南墙的大厅门通前台，东墙的花园玻璃门通户外花园。
import blend_lib as L

S = L.spot("052b10c082800000", room="052b10c082800000")

# ── 固定大件 ──
S.plane("mirror_wall", "训练区整面镜", pos=(0.51, 1.35, -3.99), size=(4.2, 1.9), color="#cfd8dc", material="镜面玻璃",
        desc="北墙中段整面训练镜,扶姿与步态矫正对照用")
S.box("pt_bed", "PT治疗床", pos=(-2.6, 0.45, -3.5), size=(2.0, 0.9, 0.9), color="#8fa8b8", material="皮革",
      desc="北窗与训练镜之间顺墙摆的理疗床,皮革垫面,手法治疗与腿部按摩用")
S.box("equip_rack", "器械重墙架", pos=(4.3, 0.1, -3.55), size=(2.2, 0.2, 0.8), color="#5a6672", material="金属",
      desc="北墙东段靠墙的重型器械架,底座")
S.box("equip_rack_l", "器械重墙架", pos=(3.23, 1.05, -3.55), size=(0.06, 2.1, 0.8), color="#6f7d8c", material="金属")
S.box("equip_rack_r", "器械重墙架", pos=(5.37, 1.05, -3.55), size=(0.06, 2.1, 0.8), color="#6f7d8c", material="金属")
S.box("equip_rack_s1", "器械重墙架", pos=(4.3, 0.9, -3.6), size=(2.2, 0.05, 0.7), color="#8a96a2", material="金属")
S.box("equip_rack_s2", "器械重墙架", pos=(4.3, 1.5, -3.6), size=(2.2, 0.05, 0.7), color="#8a96a2", material="金属")
S.box("equip_rack_s3", "器械重墙架", pos=(4.3, 2.08, -3.6), size=(2.2, 0.05, 0.8), color="#6f7d8c", material="金属")
S.cylinder("plate1", "铃片", pos=(3.6, 1.135, -3.6), dia=0.42, h=0.06, rot=(0, 0, -90), color="#2f3338", material="金属",
           desc="器械架中层立着的配重铃片")
S.cylinder("plate2", "铃片", pos=(3.75, 1.135, -3.6), dia=0.42, h=0.06, rot=(0, 0, -90), color="#2f3338", material="金属")
S.cylinder("plate3", "铃片", pos=(3.9, 1.135, -3.6), dia=0.42, h=0.06, rot=(0, 0, -90), color="#2f3338", material="金属")
S.box("band1", "悬挂弹力带", pos=(4.55, 1.55, -3.22), size=(0.07, 1.0, 0.02), color="#3a7bd0", material="塑",
      desc="器械架顶层垂下的训练弹力带")
S.box("band2", "悬挂弹力带", pos=(4.8, 1.55, -3.22), size=(0.07, 1.0, 0.02), color="#d94f4f", material="塑")
S.box("band3", "悬挂弹力带", pos=(5.05, 1.55, -3.22), size=(0.07, 1.0, 0.02), color="#3fae7a", material="塑")
S.box("cab", "治疗器械柜", pos=(-5.65, 0.95, 2.4), size=(0.7, 1.9, 1.6), color="#a89a86", material="原木",
      desc="西墙南段器械柜,收纳理疗耗材")
S.box("desk", "前台接待台", pos=(5.1, 0.5, 3.55), size=(1.8, 1.0, 0.9), color="#b0a494", material="木饰面",
      desc="门侧前台,预约登记本与会员卡架")
S.box("bench", "候诊长凳", pos=(-3.94, 0.42, 3.72), size=(1.6, 0.06, 0.5), color="#9c8f7f", material="原木",
      desc="门侧候诊长凳,靠背贴南墙")
S.box("bench_back", "候诊长凳", pos=(-3.94, 0.68, 3.96), size=(1.6, 0.4, 0.06), color="#9c8f7f", material="原木")
S.box("bench_leg1", "候诊长凳", pos=(-4.6, 0.21, 3.72), size=(0.05, 0.42, 0.46), color="#7d7266", material="金属")
S.box("bench_leg2", "候诊长凳", pos=(-3.94, 0.21, 3.72), size=(0.05, 0.42, 0.46), color="#7d7266", material="金属")
S.box("bench_leg3", "候诊长凳", pos=(-3.28, 0.21, 3.72), size=(0.05, 0.42, 0.46), color="#7d7266", material="金属")
S.box("mat_rack", "瑜伽垫架", pos=(-4.7, 0.15, -3.8), size=(1.2, 0.3, 0.3), color="#6f7d8c", material="金属",
      desc="北窗窗下的移动垫架,立插卷起的瑜伽垫")
S.cylinder("mat_roll1", "卷立瑜伽垫", pos=(-5.15, 0.1, -3.8), dia=0.14, h=0.55, color="#7a5fa0", material="塑")
S.cylinder("mat_roll2", "卷立瑜伽垫", pos=(-4.9, 0.1, -3.8), dia=0.14, h=0.55, color="#4f7fb0", material="塑")
S.cylinder("mat_roll3", "卷立瑜伽垫", pos=(-4.65, 0.1, -3.8), dia=0.14, h=0.55, color="#4f9a8a", material="塑")
S.cylinder("mat_roll4", "卷立瑜伽垫", pos=(-4.4, 0.1, -3.8), dia=0.14, h=0.55, color="#c97a9a", material="塑")
S.box("water_dispenser", "饮水机", pos=(5.725, 0.55, -3.725), size=(0.45, 1.1, 0.45), color="#d8dce0", material="金属",
      desc="东北角饮水机,旁挂一排纸杯")
S.cylinder("water_bottle", "桶装水桶", pos=(5.725, 1.1, -3.725), dia=0.3, h=0.38, color="#9fc4dc", material="亚克力")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-4.6, 1.6, -4.3), size=(2.4, 2.4), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("052b065a95c00001", tod="白天", points=[((0.0, 2.7, 0.0), "#ffffff", 1.68), ((-1.5, 2.6, -2.4), "#f1f6fa", 1.4)],
         ambient=("#57534d", 0.3))
S.camera("052b065a95c00001", "康复中心-训练大厅", viewpoint="standing", zone="free", pos=(0.0, 1.55, 3.04),
         look_at=(0.0, 1.2, -2.4), fov=60.0, note="站在大厅南侧入口通道的中线上，朝北正看训练镜墙与北窗，PT 治疗床在左、器械重墙架在右")
