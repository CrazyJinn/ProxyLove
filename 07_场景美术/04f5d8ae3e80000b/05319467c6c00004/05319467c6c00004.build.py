# 路边摊 / 路边摊-夜市摊区  (Blender 5.2 LTS)
# 两个机位共用一个摊区：烧烤摊（炉车、调料台、红条布遮棚、暖黄灯箱）在北面，摊前一张折叠桌配塑料方凳；
# 摊后一排拉下的卷帘门店面，东边也是卷帘门与一扇亮着的店面；人行道上路灯杆下倒着一辆共享单车。
# 烤串、签桶、啤酒瓶、纸巾、水洼是可移动小物，不建几何（留给 deco）。
import blend_lib as L

S = L.spot("05319467c6c00004", room="05319467c6c00004")

# ── 固定大件 ──
# 烧烤摊
S.box("grill_cart", "烧烤炉车", pos=(0.8, 0.53, -4.3), size=(2.4, 1.05, 0.9), color="#4a4038", material="金属", desc="主烧烤炉推车，炉排炭火正旺，烤串在架上翻动")
S.box("prep_table", "调料操作台", pos=(-1.7, 0.45, -4.4), size=(1.6, 0.9, 0.7), color="#6e5c4a", material="塑胶", desc="码放调料罐与食材盘的折叠操作台")
S.box("stall_canopy", "摊位遮棚", pos=(0.4, 2.15, -4.25), size=(3.8, 0.06, 1.8), color="#b8452f", material="布艺", desc="红条布遮棚，棚沿挂一串小灯泡")
S.box("bulb_string", "棚沿灯泡串", pos=(0.4, 2.09, -3.36), size=(3.8, 0.06, 0.06), color="#ffd9a0", material="发光", glow=1.3, desc="棚沿一串小灯泡，暖黄")
S.box("signboard", "暖黄灯箱招牌", pos=(2.35, 1.55, -4.35), size=(0.12, 0.9, 1.3), color="#ffd27a", material="发光", glow=1.1, desc="老式烧烤灯箱招牌，暖黄光映亮摊前")
# 摊前的折叠桌与塑料方凳（桌面加两端桌腿，同名部件）
S.box("folding_table_top", "折叠桌", pos=(0.9, 0.725, -1.9), size=(1.2, 0.05, 0.8), color="#9a9ca0", material="金属", desc="摊前的折叠桌，桌上插着竹签的签桶")
S.box("folding_table_leg_l", "折叠桌", pos=(0.38, 0.35, -1.9), size=(0.05, 0.7, 0.7), color="#9a9ca0", material="金属")
S.box("folding_table_leg_r", "折叠桌", pos=(1.42, 0.35, -1.9), size=(0.05, 0.7, 0.7), color="#9a9ca0", material="金属")
S.stool("stool_w", "塑料方凳", pos=(0.2, 0.0, -1.9), size=(0.3, 0.45, 0.3), color="#c8402f", material="塑", rot=-90, desc="桌西的红色塑料方凳")
S.stool("stool_e", "塑料方凳", pos=(1.6, 0.0, -1.9), size=(0.3, 0.45, 0.3), color="#3a6fb0", material="塑", rot=90, desc="桌东的蓝色塑料方凳")
S.stool("stool_s", "塑料方凳", pos=(0.9, 0.0, -1.15), size=(0.3, 0.45, 0.3), color="#c8402f", material="塑", rot=180, desc="桌南侧的红色塑料方凳")
# 店面：摊后北面一排拉下的卷帘门，东边一排卷帘门
S.box("shopfront_n", "卷帘门店面·北", pos=(0.0, 1.8, -6.6), size=(10.0, 3.6, 0.3), color="#3d4047", material="金属", desc="摊后一排拉下的卷帘门")
S.box("shop_glow_n", "亮灯店面·北", pos=(-2.8, 1.6, -6.42), size=(2.2, 1.1, 0.08), color="#e6c48c", material="发光", glow=1.2, desc="卷帘门之间还亮着的一扇店面")
S.box("shopfront_e", "卷帘门店面·东", pos=(6.7, 1.8, 2.0), size=(0.3, 3.6, 8.0), color="#3d4047", material="金属", desc="东边一排收了摊的卷帘门")
S.box("shop_glow_e", "亮灯店面·东", pos=(6.52, 1.6, -0.3), size=(0.08, 1.1, 2.2), color="#e6c48c", material="发光", glow=1.2, desc="东边一扇亮着的店面")
# 路灯与倒在杆下的共享单车（两个车轮平放，车架压在中间）
S.cylinder("lamp_post", "路灯杆", pos=(4.4, 0.0, 1.8), dia=0.25, h=4.5, color="#43464a", material="金属", desc="摊外人行道路灯杆")
S.sphere("lamp_head", "暖白路灯光", pos=(4.4, 4.62, 1.8), dia=0.55, color="#f4e9cf", material="发光", glow=1.1, desc="暖白路灯光，夜色里晕出一圈光斑")
S.cylinder("bike_wheel_a", "共享单车", pos=(3.9, 0.0, 2.6), dia=0.6, h=0.05, color="#f0d23a", material="塑", desc="路灯杆下歪倒的共享单车")
S.cylinder("bike_wheel_b", "共享单车", pos=(4.8, 0.0, 2.45), dia=0.6, h=0.05, color="#f0d23a", material="塑")
S.box("bike_frame", "共享单车", pos=(4.35, 0.12, 2.52), size=(0.95, 0.12, 0.12), rot=9.5, color="#f0d23a", material="塑")

# ── 灯与机位（每个 Scene 一组）──
S.lights("05319467c6c00005", tod="夜晚", points=[((0.8, 2.0, -3.6), "#ffd9a0", 1.54), ((0.4, 1.5, -2.8), "#ffc080", 0.9)], ambient=("#43485c", 0.6))
S.camera("05319467c6c00005", "路边摊-烧烤摊", viewpoint="standing", zone="free", pos=(0.2, 1.5, 2.8), look_at=(0.7, 0.95, -4.2), fov=60.0, note="站在摊前七米的路面上朝北看烧烤摊：炉车、调料台、红条布遮棚与暖黄灯箱，棚前一张折叠桌配塑料方凳，摊后是一排拉下的卷帘门")

S.lights("0536a8f275c00017", tod="夜晚", points=[((4.4, 4.5, 1.8), "#f4e9cf", 1.05), ((0.8, 2.0, -4.0), "#e8b06a", 0.56)], ambient=("#3d4356", 0.55))
S.camera("0536a8f275c00017", "路边摊-摊外路灯下", viewpoint="standing", zone="free", pos=(-1.2, 1.55, 4.6), look_at=(3.4, 1.5, 1.6), fov=60.0, note="站在摊外西南侧朝东北看：路灯杆下倒着的共享单车，左边是摊位的炉车与灯箱，东边一排拉下的卷帘门与一扇亮着的店面")
