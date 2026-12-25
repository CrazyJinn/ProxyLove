# 康复中心 / 康复中心-前台  (Blender 5.2 LTS)
# 前厅接待区（8 m × 6.5 m），进门与训练大厅之间的缓冲空间。北墙偏左是前台接待台与台后机构形象墙，台后一张接待转椅；
# 北墙右段的门洞通训练大厅；东墙候诊凳与饮水机，西墙立式资料架与一扇落地窗；南墙的玻璃主门通门口。
import blend_lib as L

S = L.spot("053c967372800000", room="053c967372800000")

# ── 固定大件 ──
S.box("reception_counter", "前台接待台", pos=(-1.6, 0.45, -2.2), size=(3.2, 0.9, 0.85), color="#b0a494", material="木饰面",
      desc="接待台离北墙半米，台面预约登记本与会员卡架")
S.chair("recep_chair", "接待转椅", kind="office", pos=(-1.6, 0, -2.92), rot=0, color="#3a4048", desc="接待台后的转椅")
S.plane("logo_wall", "机构形象墙", pos=(0.5, 1.8, -3.24), size=(3.4, 1.4), color="#4a7086", material="金属",
        desc="接待台后北墙形象墙，蓝底机构标识与柔和灯带")
S.box("bench", "候诊凳", pos=(3.7, 0.42, 1.8), size=(0.5, 0.06, 2.0), color="#9c8f7f", material="原木",
      desc="东墙候诊凳，靠背贴墙，凳上摞过刊杂志")
S.box("bench_back", "候诊凳", pos=(3.96, 0.68, 1.8), size=(0.06, 0.4, 2.0), color="#9c8f7f", material="原木")
S.box("bench_leg1", "候诊凳", pos=(3.7, 0.21, 0.95), size=(0.46, 0.42, 0.05), color="#7d7266", material="金属")
S.box("bench_leg2", "候诊凳", pos=(3.7, 0.21, 1.8), size=(0.46, 0.42, 0.05), color="#7d7266", material="金属")
S.box("bench_leg3", "候诊凳", pos=(3.7, 0.21, 2.65), size=(0.46, 0.42, 0.05), color="#7d7266", material="金属")
S.box("leaflet_stand", "宣传资料架", pos=(-3.8, 0.75, -1.0), size=(0.4, 1.5, 0.5), color="#6f7d8c", material="金属",
      desc="西墙立式资料架，康复科普折页扇形插放")
S.box("water_dispenser", "饮水机", pos=(3.6, 0.55, -2.6), size=(0.45, 1.1, 0.45), color="#d8dce0", material="金属",
      desc="东墙后段饮水机，纸杯筒与接水盘")
S.cylinder("water_bottle", "桶装水桶", pos=(3.6, 1.1, -2.6), dia=0.3, h=0.38, color="#9fc4dc", material="亚克力")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w_hall_白天", "窗外天光", pos=(-4.3, 1.1, -2.4), size=(2.0, 2.6), rot=90, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("053c967372800001", tod="白天", points=[((0.0, 2.85, 0.0), "#ffffff", 1.68), ((0.0, 2.85, -2.6), "#fdfbf4", 1.12)],
         ambient=("#57534d", 0.3))
S.camera("053c967372800001", "康复中心-前台", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.9),
         look_at=(0.2, 1.3, -3.0), fov=75.0, note="站在玻璃主门内侧，往前厅里正看接待台与台后形象墙；右侧北墙的门洞通训练大厅，左侧西墙是资料架与落地窗")
