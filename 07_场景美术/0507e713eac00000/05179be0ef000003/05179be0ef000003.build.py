# 服装店 / 服装店-未细分  (Blender 5.2 LTS)
# 平价成衣店的单间店面（8 × 6 m）：正前方向街道的橱窗与两只披围巾的模特，橱窗两侧贴北墙的多层货架与叠放成衣的展示矮台；
# 右后角是布帘半拉的试衣间，间外一张矮凳、旁边贴墙一面全身镜；左右墙各一排靠墙货架，货架前各一道纵深中岛挂杆，
# 正中走道留空；西南角贴门是收银台。
import blend_lib as L

S = L.spot("05179be0ef000003", room="05179be0ef000003")

# ── 固定大件 ──
S.box("shelf_wall_1", "靠墙货架一", pos=(-3.8, 1.0, -1.0), size=(0.4, 2.0, 2.4), color="#6b6156", material="金属镀铬", desc="贴西墙多层货架，按色码叠放的成衣")
S.box("shelf_wall_2", "靠墙货架二", pos=(3.8, 1.0, -1.0), size=(0.4, 2.0, 2.4), color="#6b6156", material="金属镀铬", desc="贴东墙多层货架，按色码叠放的成衣")
S.box("shelf_back_w", "靠墙货架三", pos=(-2.9, 1.0, -2.8), size=(2.0, 2.0, 0.4), color="#6b6156", material="金属镀铬", desc="橱窗左侧贴北墙的多层货架")
S.box("display_table", "展示矮台", pos=(0.6, 0.425, -2.6), size=(1.2, 0.85, 0.6), color="#d9d2c6", material="木", desc="橱窗与试衣间之间叠放折叠成衣的展示矮台")
S.cylinder("mannequin_1", "橱窗模特", pos=(-1.35, 0.3, -2.5), dia=0.36, h=1.3, color="#e8e2d8", material="塑", desc="橱窗里披着围巾的玻璃模特")
S.cylinder("mannequin_2", "橱窗模特", pos=(-0.55, 0.3, -2.5), dia=0.36, h=1.3, color="#e8e2d8", material="塑", desc="橱窗里披着围巾的玻璃模特")
S.box("fitting", "试衣间隔间", pos=(3.2, 1.1, -2.65), size=(1.6, 2.2, 0.7), color="#9a9288", material="布", desc="东北角试衣间,布帘半拉")
S.plane("fitting_curtain", "试衣间门帘", pos=(2.8, 1.05, -2.29), size=(0.75, 2.0), color="#c9b8a8", material="布艺", desc="试衣间开口处半拉的布帘")
S.plane("mirror", "全身镜", pos=(1.75, 1.0, -2.98), size=(0.7, 2.0), color="#c9d2d8", material="镜面玻璃", desc="试衣间旁贴北墙的全身试衣镜")
S.stool("stool_fitting", "试衣间外矮凳", pos=(1.9, 0.0, -1.6), size=(0.4, 0.45, 0.4), color="#8f8578", material="原木", desc="试衣间外给人坐着等的矮凳")
S.box("rack_mid_1", "中岛挂杆一", pos=(-2.8, 1.53, -1.2), size=(0.05, 0.05, 1.4), color="#9a9a9a", material="金属", desc="西墙货架前纵深挂衣杆的横杆")
S.box("rack_mid_1_post_a", "中岛挂杆一", pos=(-2.8, 0.775, -1.9), size=(0.05, 1.55, 0.05), color="#9a9a9a", material="金属", desc="中岛挂杆一的立柱")
S.box("rack_mid_1_post_b", "中岛挂杆一", pos=(-2.8, 0.775, -0.5), size=(0.05, 1.55, 0.05), color="#9a9a9a", material="金属", desc="中岛挂杆一的立柱")
S.box("rack_mid_1_foot_a", "中岛挂杆一", pos=(-2.8, 0.03, -1.9), size=(0.5, 0.06, 0.08), color="#9a9a9a", material="金属", desc="中岛挂杆一的底脚")
S.box("rack_mid_1_foot_b", "中岛挂杆一", pos=(-2.8, 0.03, -0.5), size=(0.5, 0.06, 0.08), color="#9a9a9a", material="金属", desc="中岛挂杆一的底脚")
S.box("rack_mid_1_clothes", "挂杆成衣", pos=(-2.8, 1.0, -1.2), size=(0.5, 1.0, 1.3), color="#5f6b7a", material="布艺", desc="中岛挂杆一上按色排开的成衣")
S.box("rack_mid_2", "中岛挂杆二", pos=(2.8, 1.53, -1.2), size=(0.05, 0.05, 1.4), color="#9a9a9a", material="金属", desc="东墙货架前纵深挂衣杆的横杆")
S.box("rack_mid_2_post_a", "中岛挂杆二", pos=(2.8, 0.775, -1.9), size=(0.05, 1.55, 0.05), color="#9a9a9a", material="金属", desc="中岛挂杆二的立柱")
S.box("rack_mid_2_post_b", "中岛挂杆二", pos=(2.8, 0.775, -0.5), size=(0.05, 1.55, 0.05), color="#9a9a9a", material="金属", desc="中岛挂杆二的立柱")
S.box("rack_mid_2_foot_a", "中岛挂杆二", pos=(2.8, 0.03, -1.9), size=(0.5, 0.06, 0.08), color="#9a9a9a", material="金属", desc="中岛挂杆二的底脚")
S.box("rack_mid_2_foot_b", "中岛挂杆二", pos=(2.8, 0.03, -0.5), size=(0.5, 0.06, 0.08), color="#9a9a9a", material="金属", desc="中岛挂杆二的底脚")
S.box("rack_mid_2_clothes", "挂杆成衣", pos=(2.8, 1.0, -1.2), size=(0.5, 1.0, 1.3), color="#7a5f6b", material="布艺", desc="中岛挂杆二上按色排开的成衣")
S.box("cashier", "收银台", pos=(-3.5, 0.5, 2.65), size=(1.0, 1.0, 0.7), color="#5e5346", material="木", desc="西南角收银台,POS 机与小票")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-0.96, 1.6, -3.2), size=(2.2, 2.2), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("0507e713eac00001", tod="白天", points=[((0.0, 2.6, 0.2), "#ffffff", 1.4), ((0.0, 2.6, -1.8), "#ffffff", 1.0), ((-0.96, 1.7, -2.4), "#e8f0f8", 0.6)], ambient=("#57534d", 0.35))
S.camera("0507e713eac00001", "服装店", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.4), look_at=(0.0, 0.95, -1.8), fov=60.0, note="站门口正中往里看：正前方是橱窗与两只模特，左后靠墙货架与中岛挂杆，右后是布帘半拉的试衣间与全身镜，两侧挂杆之间是正中走道")
