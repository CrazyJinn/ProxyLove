# 游乐园 / 游乐园-游乐园  (Blender 5.2 LTS)
# 园区总览的近场物件与机位。入园广场：灯杆、气球束、彩色三角旗串、棉花糖推车；步道两侧：旋转木马、套圈游戏摊、
# 小吃摊；步道尽头：摩天轮；北侧：过山车入口拱门、排队区遮阳棚与折返栏杆、过山车站台、环形轨道与支架；
# 东南侧：树荫下的公园长椅、花坛、分类垃圾桶。
import blend_lib as L

S = L.spot("0548a32ad9000000", room="0548a32ad9000000")

# ── 入园广场 ──
S.cylinder("lamp_post_l", "灯杆", pos=(-4.6, 0.0, 0.5), dia=0.16, h=4.2, color="#5a5f66", material="金属", desc="入园步道口的街灯，灯杆顶束着一捆气球")
S.cylinder("lamp_post_r", "灯杆", pos=(4.6, 0.0, 0.5), dia=0.16, h=4.2, color="#5a5f66", material="金属", desc="入园步道口的街灯，灯杆顶束着一捆气球")
S.sphere("balloons_l", "气球束", pos=(-4.6, 4.6, 0.5), dia=1.0, color="#e8506a", material="塑", desc="系在灯杆顶的一束粉色气球")
S.sphere("balloons_r", "气球束", pos=(4.6, 4.6, 0.5), dia=1.0, color="#f4c542", material="塑", desc="系在灯杆顶的一束黄色气球")
S.box("bunting_mid", "彩色三角旗串", pos=(0.0, 3.9, 0.5), size=(9.2, 0.22, 0.04), color="#f06a8a", material="布", desc="两根灯杆之间拉起的三角旗串")
S.box("candy_cart", "棉花糖推车", pos=(-2.6, 0.55, -0.6), size=(1.3, 1.1, 0.8), color="#f48fb1", material="金属", desc="步道西侧的手推棉花糖车，粉色车身")
S.cylinder("candy_cart_post", "棉花糖推车", pos=(-2.6, 1.1, -0.6), dia=0.06, h=0.86, color="#8a8f96", material="金属", desc="推车撑伞的立杆")
S.box("candy_cart_top", "棉花糖推车", pos=(-2.6, 2.0, -0.6), size=(1.7, 0.08, 1.2), color="#ffffff", material="布", desc="推车顶上的白色小伞棚")

# ── 步道两侧的游乐设施与摊位 ──
S.cylinder("carousel", "旋转木马", pos=(-6.5, 0.0, -3.5), dia=7.0, h=3.6, color="#e8b7c8", material="金属", desc="步道西侧的奶油粉旋转木马圆亭")
S.cylinder("carousel_roof", "旋转木马", pos=(-6.5, 3.6, -3.5), dia=7.8, h=0.5, color="#f3d35a", material="金属", desc="旋转木马外挑的黄色圆顶檐")
S.sphere("carousel_dome", "旋转木马", pos=(-6.5, 4.7, -3.5), dia=1.4, color="#ffffff", material="金属", desc="圆顶中央的白色小穹顶")
S.box("game_booth", "套圈游戏摊", pos=(5.5, 1.3, -2.5), size=(3.0, 2.6, 2.0), color="#e07a5f", material="金属", desc="步道东侧的套圈游戏摊，条纹篷顶，奖品架挂满玩偶")
S.box("game_booth_roof", "套圈游戏摊", pos=(5.5, 2.75, -2.5), size=(3.4, 0.3, 2.4), color="#ffffff", material="布", desc="摊位外挑的白色篷檐")
S.box("snack_booth", "小吃摊", pos=(5.8, 1.2, -5.5), size=(3.0, 2.4, 2.0), color="#f2cc8f", material="金属", desc="爆米花与棉花糖小吃摊，暖黄灯串")
S.box("snack_booth_roof", "小吃摊", pos=(5.8, 2.55, -5.5), size=(3.4, 0.3, 2.4), color="#e8506a", material="布", desc="小吃摊外挑的红色篷檐")
S.cylinder("ferris_wheel", "摩天轮", pos=(3.5, 6.0, -9.5), dia=8.4, h=0.3, color="#9fd3e8", material="金属", rot=(90, 0, 0), desc="步道尽头的摩天轮，轮面正对步道，彩色轿厢环成圆环")
S.box("ferris_leg_l", "摩天轮支架", pos=(2.2, 1.0, -9.5), size=(0.35, 2.0, 0.35), color="#d9e4ea", material="金属", desc="摩天轮左侧立柱")
S.box("ferris_leg_r", "摩天轮支架", pos=(4.8, 1.0, -9.5), size=(0.35, 2.0, 0.35), color="#d9e4ea", material="金属", desc="摩天轮右侧立柱")

# ── 北侧：过山车排队口与排队区 ──
S.box("coaster_arch_l", "过山车入口拱门", pos=(-7.5, 2.2, -18.4), size=(0.4, 4.4, 0.4), color="#d8433b", material="金属", desc="排队口红色拱门的左立柱")
S.box("coaster_arch_r", "过山车入口拱门", pos=(-2.9, 2.2, -18.4), size=(0.4, 4.4, 0.4), color="#d8433b", material="金属", desc="排队口红色拱门的右立柱")
S.box("coaster_arch_top", "过山车入口拱门", pos=(-5.2, 4.7, -18.4), size=(5.4, 1.0, 0.5), color="#f6c945", material="金属", desc="拱门顶上的黄色项目名牌横梁")
S.box("height_sign", "身高尺牌", pos=(-8.5, 1.1, -18.4), size=(0.2, 2.2, 0.6), color="#f7f3e8", material="漆", desc="排队口旁的身高限制尺牌")
S.box("queue_rail_w", "排队栏杆", pos=(-7.3, 0.5, -21.45), size=(0.08, 1.0, 5.1), color="#5b7fae", material="金属", desc="排队区西侧的蓝色栏杆")
S.box("queue_rail_e", "排队栏杆", pos=(-3.1, 0.5, -21.45), size=(0.08, 1.0, 5.1), color="#5b7fae", material="金属", desc="排队区东侧的蓝色栏杆")
S.box("queue_rail_1", "排队栏杆", pos=(-5.6, 0.5, -20.4), size=(3.4, 1.0, 0.08), color="#5b7fae", material="金属", desc="折返栏杆第一道，东端留口")
S.box("queue_rail_2", "排队栏杆", pos=(-4.8, 0.5, -22.6), size=(3.4, 1.0, 0.08), color="#5b7fae", material="金属", desc="折返栏杆第二道，西端留口")
S.box("queue_canopy", "排队区遮阳棚", pos=(-5.2, 3.3, -21.5), size=(5.0, 0.15, 5.6), color="#f6c945", material="布", desc="罩住整个排队区的黄色平顶遮阳棚")
S.cylinder("queue_post_wn", "遮阳棚立柱", pos=(-7.6, 0.0, -24.2), dia=0.14, h=3.3, color="#8a8f96", material="金属", desc="遮阳棚西北角立柱")
S.cylinder("queue_post_ws", "遮阳棚立柱", pos=(-7.6, 0.0, -18.8), dia=0.14, h=3.3, color="#8a8f96", material="金属", desc="遮阳棚西南角立柱")
S.cylinder("queue_post_en", "遮阳棚立柱", pos=(-2.8, 0.0, -24.2), dia=0.14, h=3.3, color="#8a8f96", material="金属", desc="遮阳棚东北角立柱")
S.cylinder("queue_post_es", "遮阳棚立柱", pos=(-2.8, 0.0, -18.8), dia=0.14, h=3.3, color="#8a8f96", material="金属", desc="遮阳棚东南角立柱")

# ── 北侧：过山车站台与轨道 ──
S.box("coaster_station", "过山车站台", pos=(-10.4, 0.55, -21.5), size=(3.4, 1.1, 6.0), color="#b04a55", material="金属", desc="排队区西侧的红色登车站台")
S.box("station_roof", "站台雨棚", pos=(-10.4, 4.4, -21.5), size=(3.8, 0.2, 6.4), color="#e9e2d0", material="布", desc="罩在站台上的米白雨棚")
S.box("station_post_n", "站台雨棚立柱", pos=(-8.9, 2.15, -24.3), size=(0.2, 4.3, 0.2), color="#8a8f96", material="金属", desc="雨棚靠排队区一侧的北立柱")
S.box("station_post_s", "站台雨棚立柱", pos=(-8.9, 2.15, -18.7), size=(0.2, 4.3, 0.2), color="#8a8f96", material="金属", desc="雨棚靠排队区一侧的南立柱")
S.box("coaster_lift", "过山车轨道", pos=(-10.4, 8.3, -34.5), size=(0.9, 0.6, 24.1), color="#c95450", material="金属", rot=(33.85, 0, 0), desc="从站台北端一路爬升的提升段")
S.box("coaster_drop", "过山车轨道", pos=(-15.9, 8.72, -44.5), size=(16.7, 0.6, 0.9), color="#c95450", material="金属", rot=(0, 0, 48.8), desc="提升段顶端折向西南俯冲的第一段下坡")
S.box("coaster_track_w", "过山车轨道", pos=(-28.15, 1.3, -44.5), size=(12.9, 0.6, 0.9), color="#c95450", material="金属", desc="下坡后的西侧近地轨道")
S.box("coaster_track_wside", "过山车轨道", pos=(-34.9, 1.3, -33.0), size=(0.9, 0.6, 24.1), color="#c95450", material="金属", desc="园区西北角折向南的近地轨道")
S.box("coaster_track_ret", "过山车轨道", pos=(-23.5, 1.3, -21.5), size=(23.0, 0.6, 0.9), color="#c95450", material="金属", desc="从西侧接回站台西端的进站轨道")
S.box("coaster_support_a", "过山车支架", pos=(-10.4, 4.0, -34.5), size=(0.5, 8.0, 0.5), color="#8a8f96", material="金属", desc="提升段中部的立柱")
S.box("coaster_support_b", "过山车支架", pos=(-10.4, 7.5, -44.5), size=(0.5, 15.0, 0.5), color="#8a8f96", material="金属", desc="提升段顶端的立柱")
S.box("coaster_support_c", "过山车支架", pos=(-15.9, 4.25, -44.5), size=(0.5, 8.5, 0.5), color="#8a8f96", material="金属", desc="下坡段中部的立柱")
S.box("coaster_support_d", "过山车支架", pos=(-19.5, 2.3, -44.5), size=(0.5, 4.6, 0.5), color="#8a8f96", material="金属", desc="下坡段下部的立柱")

# ── 东南侧：长椅休息区 ──
S.stool("bench_a", "公园长椅", pos=(8.95, 0.0, 2.8), size=(1.8, 0.45, 0.5), color="#9a7b52", material="原木", desc="树荫下朝南的公园长椅座面与腿")
S.box("bench_a_back", "公园长椅", pos=(8.95, 0.68, 2.57), size=(1.8, 0.42, 0.06), color="#9a7b52", material="原木", desc="树荫下朝南的公园长椅靠背")
S.stool("bench_b", "公园长椅", pos=(7.3, 0.0, 0.4), size=(1.8, 0.45, 0.5), color="#9a7b52", material="原木", rot=180, desc="花坛北侧朝北的公园长椅座面与腿")
S.box("bench_b_back", "公园长椅", pos=(7.3, 0.68, 0.63), size=(1.8, 0.42, 0.06), color="#9a7b52", material="原木", desc="花坛北侧朝北的公园长椅靠背")
S.box("flower_bed", "花坛", pos=(8.9, 0.3, 1.6), size=(3.0, 0.6, 0.8), color="#5f8a56", material="布", desc="两张长椅之间的矮花坛，种着一丛丛花")
S.cylinder("tree_l_trunk", "遮阳树", pos=(6.9, 0.0, 0.6), dia=0.3, h=2.6, color="#6b5a48", material="原木", desc="长椅左侧的行道树树干")
S.sphere("tree_l_crown", "遮阳树", pos=(6.9, 3.9, 0.6), dia=3.6, color="#5f9a55", material="布", desc="长椅左侧行道树的圆树冠")
S.cylinder("tree_r_trunk", "遮阳树", pos=(10.9, 0.0, 0.4), dia=0.3, h=2.6, color="#6b5a48", material="原木", desc="长椅右侧的行道树树干")
S.sphere("tree_r_crown", "遮阳树", pos=(10.9, 3.9, 0.4), dia=3.6, color="#6aa85e", material="布", desc="长椅右侧行道树的圆树冠")
S.cylinder("trash_bin", "分类垃圾桶", pos=(10.2, 0.0, 2.9), dia=0.42, h=0.85, color="#4f6f8f", material="塑", desc="长椅旁的蓝色分类垃圾桶")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0548a32ad9000001", tod="白天", points=[((4.0, 5.5, 2.0), "#fff2d8", 1.4)], ambient=("#b4cdea", 0.5))
S.camera("0548a32ad9000001", "游乐园", viewpoint="standing", zone="free", pos=(0.5, 1.6, 7.5), look_at=(-0.5, 1.4, -4.5), fov=60.0, note="站在入园广场的步道口往园区里看：步道尽头是摩天轮，左侧旋转木马，右侧摊位，远处左侧是过山车的提升坡")

S.lights("0577dd081fc00000", tod="白天", points=[((-5.2, 6.0, -19.0), "#fff2d8", 1.4)], ambient=("#b4cdea", 0.5))
S.camera("0577dd081fc00000", "游乐园-过山车排队口", viewpoint="standing", zone="free", pos=(-4.6, 1.55, -10.0), look_at=(-5.2, 1.0, -18.4), fov=60.0, note="站在北侧支路尽头的过山车排队口，正对红色入口拱门往站台看：棚下折返栏杆，左侧站台，轨道从站台一路爬升再向左俯冲")

S.lights("0577dd081fc00001", tod="白天", points=[((-5.2, 6.0, -21.5), "#fff2d8", 1.4)], ambient=("#b4cdea", 0.5))
S.camera("0577dd081fc00001", "游乐园-设施排队区", viewpoint="standing", zone="free", pos=(-5.2, 1.55, -29.4), look_at=(-5.2, 1.1, -19.0), fov=60.0, note="站在排队区最前端的闸口回望队伍：头顶黄色遮阳棚，棚下折返栏杆，棚外是入口拱门、旋转木马与左侧的摩天轮")

S.lights("0577dd081fc00002", tod="白天", points=[((8.9, 5.0, 2.8), "#fff2d8", 1.4)], ambient=("#b4cdea", 0.5))
S.camera("0577dd081fc00002", "游乐园-长椅休息区", viewpoint="standing", zone="free", pos=(9.2, 1.55, 7.4), look_at=(8.9, 0.79, 2.0), fov=60.0, note="站在休息区南侧的步道边，看树荫下朝南的公园长椅与花坛，远处左侧是套圈摊和摩天轮")
