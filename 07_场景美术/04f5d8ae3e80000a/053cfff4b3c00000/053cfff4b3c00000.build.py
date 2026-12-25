# 林梦家 / 林梦家-门外  (Blender 5.2 LTS)
# 别墅院墙外的巷道（敞开外景，不带墙）：黑色铁艺院门两扇，东扇虚掩；石材门柱顶各一盏门柱灯，院墙外两侧各一座绿篱花坛；
# 门内石板步道通向两层别墅主立面与深色檐口，墙后两株庭院树冠，天边一道晚霞。机位站在巷道上，隔着院门看别墅。
import blend_lib as L

S = L.spot("053cfff4b3c00000", room="053cfff4b3c00000")

# ── 固定大件 ──
S.plane("villa_facade", "两层别墅主立面", pos=(0.0, 4.2, -8.5), size=(13.0, 8.4), color="#8d877d", material="石材", desc="两层独栋别墅立面，米白石材，零星几扇窗亮着暖灯")
S.box("villa_eave", "深色坡屋顶檐口", pos=(0.0, 8.62, -8.4), size=(13.8, 0.45, 1.2), color="#3a3632", material="漆", desc="主立面顶上的深色坡屋顶檐口")
S.plane("gate_iron", "黑色铁艺院门", pos=(-0.8, 0.95, -2.2), size=(1.6, 1.9), color="#2e3238", material="金属", desc="黑色铁艺院门，西扇合拢")
S.plane("gate_leaf", "黑色铁艺院门", pos=(1.086, 0.95, -2.813), size=(1.6, 1.9), rot=-50, color="#2e3238", material="金属", desc="黑色铁艺院门，东扇朝院内虚掩")
S.box("gate_post_l", "石材门柱(左)", pos=(-1.85, 1.2, -2.2), size=(0.5, 2.4, 0.5), color="#6e6a62", material="石材", desc="石材门柱")
S.box("gate_post_r", "石材门柱(右)", pos=(1.85, 1.2, -2.2), size=(0.5, 2.4, 0.5), color="#6e6a62", material="石材", desc="石材门柱")
S.box("post_lamp_l", "门柱灯(左)", pos=(-1.85, 2.58, -2.2), size=(0.28, 0.36, 0.28), color="#ffd9a0", material="发光", glow=1.0, desc="左门柱顶的暖光门柱灯")
S.box("post_lamp_r", "门柱灯(右)", pos=(1.85, 2.58, -2.2), size=(0.28, 0.36, 0.28), color="#ffd9a0", material="发光", glow=1.0, desc="右门柱顶的暖光门柱灯")
S.box("wall_l", "院墙(左)", pos=(-5.0, 1.1, -2.2), size=(6.0, 2.2, 0.35), color="#7d786e", material="石材", desc="石材院墙，压顶石下爬着稀疏藤蔓")
S.box("wall_r", "院墙(右)", pos=(5.0, 1.1, -2.2), size=(6.0, 2.2, 0.35), color="#7d786e", material="石材", desc="石材院墙，压顶石下爬着稀疏藤蔓")
S.box("planter", "花坛(东)", pos=(3.05, 0.2, -1.6), size=(1.6, 0.4, 0.7), color="#6e6a62", material="石材", desc="院墙外的石材花坛")
S.box("hedge", "修剪绿篱(东)", pos=(3.05, 0.625, -1.6), size=(1.5, 0.45, 0.6), color="#3f5a3a", material="毯", desc="花坛里修剪齐整的绿篱")
S.box("planter_l", "花坛(西)", pos=(-3.05, 0.2, -1.6), size=(1.6, 0.4, 0.7), color="#6e6a62", material="石材", desc="院墙外的石材花坛")
S.box("hedge_l", "修剪绿篱(西)", pos=(-3.05, 0.625, -1.6), size=(1.5, 0.45, 0.6), color="#3f5a3a", material="毯", desc="花坛里修剪齐整的绿篱")
S.box("walkway", "院内石板步道", pos=(0.0, 0.03, -5.3), size=(2.2, 0.06, 6.2), color="#9a958c", material="花岗岩", desc="铁艺门通向别墅正门的浅色石板步道")
S.sphere("tree_w", "庭院树冠(西)", pos=(-4.6, 4.2, -5.2), dia=3.6, color="#2f4a34", material="毯", desc="院墙后的庭院树冠")
S.sphere("tree_e", "庭院树冠(东)", pos=(4.8, 4.6, -6.0), dia=4.0, color="#2f4a34", material="毯", desc="院墙后的庭院树冠")
S.silhouette("sunset", "晚霞天色", pos=(0.0, 8.0, -30.0), size=(120.0, 20.0), rot=0, color="#e39a76", glow=0.8)

# ── 灯与机位（每个 Scene 一组）──
S.lights("053cfff4b3c00001", tod="黄昏", points=[((0.0, 2.3, -2.0), "#ffd9a0", 1.2), ((-1.85, 2.7, -1.9), "#ffd9a0", 0.8), ((1.85, 2.7, -1.9), "#ffd9a0", 0.8), ((-3.0, 3.6, -8.0), "#ffcf96", 0.98), ((7.0, 4.5, 3.5), "#bcd4e8", 0.84)], ambient=("#7d7690", 0.45))
S.camera("053cfff4b3c00001", "林梦家-院门口", viewpoint="standing", zone="free", pos=(1.2, 1.6, 5.6), look_at=(-0.6, 1.6, -4.0), fov=60.0, note="站在院门外的巷道上，隔着一扇虚掩的铁艺院门看门柱灯、绿篱花坛与院内别墅立面")
