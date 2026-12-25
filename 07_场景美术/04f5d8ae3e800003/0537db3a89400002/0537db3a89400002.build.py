# 星耀电竞基地 / 星耀电竞基地-大厅  (Blender 5.2 LTS)
# 入门大厅（12 m × 8 m，挑高 3.2 m，吸音板墙、抛光瓷砖地）：南墙正中入户玻璃门通楼前广场，西墙南段开门通训练馆，
# 北墙东段开门通经理办公室。北墙正中是悬空发光的荣誉墙板——灯带下一队历年金杯成排，右侧二队只有一排空白铭牌，
# 墙下深色展示底座；东北角前台接待台（队标蓝灯带勾边）与背景灯板，西北角双位等候布艺沙发与茶几，西墙访客导视牌。
import blend_lib as L

S = L.spot("0537db3a89400002", room="0537db3a89400002")

# ── 固定大件 ──
# 北墙：荣誉墙板、灯带、展示底座；一队金杯成排，二队一排空白铭牌
S.plane("honor_wall", "荣誉墙板", pos=(0.0, 2.2, -3.99), size=(5.6, 2.0), color="#20303e", material="亚克力灯板",
        desc="北墙悬空发光荣誉墙板")
S.box("honor_strip", "荣誉墙灯带", pos=(0.0, 1.15, -3.9), size=(5.6, 0.06, 0.12), color="#bfe0ff", material="发光",
      desc="荣誉墙板下沿的灯带")
S.box("trophy_base", "展示底座", pos=(0.0, 0.325, -3.75), size=(5.2, 0.65, 0.5), color="#2c3138", material="金属",
      desc="荣誉墙下深色展示底座，承托灯带")
for k in range(7):
    x = -2.4 + 0.4 * k
    S.cylinder(f"trophy_{k + 1}", "金杯", pos=(x, 0.65, -3.75), dia=0.12, h=0.24, color="#d8b24a", material="金属",
               desc="一队历年金杯成排")
    S.sphere(f"trophy_{k + 1}_cup", "金杯", pos=(x, 1.02, -3.75), dia=0.22, color="#e0bc52", material="金属")
for k in range(5):
    S.box(f"blank_plate_{k + 1}", "空白铭牌", pos=(0.6 + 0.45 * k, 0.76, -3.9), size=(0.3, 0.22, 0.03),
          color="#c9d2dc", material="金属", desc="二队位置的一排空白铭牌")

# 东北角：前台接待台（灯带勾边）与背景灯板
S.box("reception", "前台接待台", pos=(5.6, 0.55, -3.1), size=(0.8, 1.1, 1.8), color="#3a4148", material="金属",
      desc="东北角前台接待台，队标蓝灯带勾边")
S.box("reception_strip", "前台灯带", pos=(5.19, 0.9, -3.1), size=(0.04, 0.06, 1.8), color="#4aa8ff", material="发光",
      desc="前台接待台正面的队标蓝灯带")
S.plane("reception_back", "前台背景灯板", pos=(5.99, 1.5, -3.1), size=(1.6, 2.0), color="#1d4f9c", material="发光",
        glow=0.7, rot=90.0, desc="前台身后东墙上的队标灯板")

# 西北角：双位等候布艺沙发与茶几
S.box("lounge_sofa_seat", "等候沙发", pos=(-5.35, 0.21, -3.2), size=(0.9, 0.42, 1.4), color="#46505c", material="布艺",
      desc="西北角双位等候沙发的座面")
S.box("lounge_sofa_back", "等候沙发", pos=(-5.9, 0.5, -3.2), size=(0.2, 1.0, 1.6), color="#46505c", material="布艺",
      desc="等候沙发的靠背")
S.box("lounge_sofa_arm_n", "等候沙发", pos=(-5.35, 0.29, -3.95), size=(0.9, 0.58, 0.1), color="#46505c", material="布艺",
      desc="等候沙发的扶手")
S.box("lounge_sofa_arm_s", "等候沙发", pos=(-5.35, 0.29, -2.45), size=(0.9, 0.58, 0.1), color="#46505c", material="布艺")
S.stool("coffee_table", "茶几", pos=(-4.45, 0.0, -3.2), size=(0.6, 0.42, 1.0), color="#6b5a46", material="原木",
        desc="等候沙发前的木面茶几")

# 西墙：访客导视牌
S.box("guide_board", "访客导视牌", pos=(-5.96, 1.6, -1.6), size=(0.06, 1.0, 1.4), color="#22303f", material="亚克力",
      desc="西墙访客导视牌，标注各功能区")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0537db3a89400003", tod="白天",
         points=[((0.0, 2.9, 0.0), "#eaf2ff", 1.75), ((0.0, 2.7, 2.4), "#fff4e0", 1.3)], ambient=("#3a4150", 0.3))
S.camera("0537db3a89400003", "星耀电竞基地-荣誉墙", viewpoint="standing", zone="free", pos=(0.0, 1.55, 3.04),
         look_at=(0.0, 1.5, -3.68), fov=60.0,
         note="站在大厅中轴线上、入户门内侧几步，正对北墙荣誉墙：灯带下一队金杯成排、二队一排空白铭牌，右侧前台，左侧等候沙发")
