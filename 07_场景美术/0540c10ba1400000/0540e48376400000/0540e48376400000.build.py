# 美术馆 / 美术馆-门厅  (Blender 5.2 LTS)
# 门厅：8 × 6，z+ 是临街玻璃门与两扇落地窗；z- 墙正中是开展厅的入口（真开口，能看见展厅尽头的主画），
# 入口两侧贴着特展海报与两根结构柱；东墙售票服务台，西墙寄存柜、导览图立牌，左海报下入口长凳、右海报下一盆绿植。
import blend_lib as L

S = L.spot("0540e48376400000", room="0540e48376400000")

# ── 固定大件 ──
S.box("ticket_counter", "售票服务台", pos=(3.5, 0.55, 1.2), size=(1.0, 1.1, 1.6), color="#a89f92", material="原木",
      desc="贴东墙的实木售票台，台面电脑与扫码立牌，背景板挂着票价与开放时间")
S.box("coat_lockers", "寄存柜", pos=(-3.6, 1.0, 0.8), size=(0.8, 2.0, 2.4), color="#9aa39e", material="金属",
      desc="贴西墙的灰绿色寄存柜，两列格口贴编号钥匙牌，柜顶放着雨伞套机")
S.plane("poster_wall", "展览海报墙", pos=(2.2, 2.1, -2.99), size=(1.8, 2.2), color="#b8ae9c", material="布艺",
        desc="展厅入口右侧的特展海报，低饱和莫兰迪底色上一幅静物画局部")
S.plane("poster_wall_l", "展览海报墙", pos=(-2.2, 2.1, -2.99), size=(1.8, 2.2), color="#b8ae9c", material="布艺",
        desc="展厅入口左侧的特展海报，与右侧对称")
S.stool("bench_entry", "入口长凳", pos=(-2.2, 0.0, -2.6), size=(1.6, 0.45, 0.5), color="#8f7a5e", material="原木",
        desc="左海报下的实木长凳，凳面被磨得温润")
S.cylinder("column_left", "结构柱·左", pos=(-3.6, 0.0, -1.8), dia=0.5, h=4.2, color="#ddd9d2", material="混凝土",
           desc="门厅左侧通高方柱，柱脚包着石材护角")
S.cylinder("column_right", "结构柱·右", pos=(3.6, 0.0, -1.8), dia=0.5, h=4.2, color="#ddd9d2", material="混凝土",
           desc="门厅右侧通高方柱，与左柱对称")
S.box("guide_stand", "导览图立牌", pos=(-2.6, 0.8, 1.6), size=(0.6, 1.6, 0.08), color="#3a3a3a", material="金属",
      desc="寄存柜前的立式导览图立牌")
S.cylinder("plant_pot", "绿植盆栽", pos=(3.2, 0.0, -2.5), dia=0.4, h=0.4, color="#8a8078", material="陶",
           desc="右海报下的陶盆")
S.sphere("plant_foliage", "绿植盆栽", pos=(3.2, 0.95, -2.5), dia=0.8, color="#4a6a3a", material="布",
         desc="修剪齐整的绿植")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_win_left_白天", "窗外天光", pos=(-2.65, 2.1, 3.2), size=(3.4, 3.4), rot=0, color="#dfe8f0", glow=0.7)
S.silhouette("sky_win_right_白天", "窗外天光", pos=(2.65, 2.1, 3.2), size=(3.4, 3.4), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("0540e48376400002", tod="白天", points=[((0.0, 3.8, 0.0), "#f4f2ec", 1.68), ((0.0, 3.6, -2.0), "#eef0ea", 0.98)],
         ambient=("#57534d", 0.3))
S.camera("0540e48376400002", "美术馆-门厅", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.2), look_at=(0.0, 1.35, -2.0),
         fov=62.0, note="站在临街玻璃门内，越过门厅看开展厅的入口与两侧海报")
