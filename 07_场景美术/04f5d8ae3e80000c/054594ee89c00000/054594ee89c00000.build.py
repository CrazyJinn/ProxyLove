# 康复中心 / 康复中心-花园  (Blender 5.2 LTS)
# 户外康复花园（外景，12 m × 10 m），贴主楼东侧展开。西缘是米白主楼立面与横向窗带，玻璃双开门通训练大厅；
# 门前一张患者长椅，南北各一座抬高花坛，花坛边停一辆折叠轮椅，西北角一棵乔木遮出树荫，楼体两头外侧各有旁侧乔木。
# 草坪上散落的积木、活动垫与软坐垫是可移动小物，不建几何。
import blend_lib as L

S = L.spot("054594ee89c00000", room="054594ee89c00000")

# ── 固定大件 ──
S.box("facade_back", "康复中心主体立面", pos=(-2.25, 3.0, -4.8), size=(7.5, 6.0, 0.5), color="#e2e5df", material="混凝土",
      desc="建筑主体两层高的米白外墙与横向窗带，花园贴其东侧展开；玻璃门以南的一段")
S.box("facade_back_r", "康复中心主体立面", pos=(4.85, 3.0, -4.8), size=(2.3, 6.0, 0.5), color="#e2e5df", material="混凝土",
      desc="玻璃门以北的一段主楼立面")
S.box("facade_lintel", "康复中心主体立面", pos=(2.6, 4.15, -4.8), size=(2.2, 3.7, 0.5), color="#e2e5df", material="混凝土",
      desc="玻璃门上方的主楼外墙")
S.box("win_band_l", "横向窗带", pos=(-2.25, 3.3, -4.5), size=(6.6, 0.8, 0.12), color="#5b7a8c", material="镜面",
      desc="主楼一层横向窗带")
S.box("win_band_r", "横向窗带", pos=(4.85, 3.3, -4.5), size=(1.7, 0.8, 0.12), color="#5b7a8c", material="镜面")
S.box("door_back", "花园玻璃门", pos=(2.6, 1.15, -4.5), size=(2.2, 2.3, 0.15), color="#a8c8d4", material="玻璃",
      desc="通往训练大厅的玻璃双开门，门里透出大厅白光")
S.box("door_jamb_l", "玻璃门框", pos=(1.54, 1.15, -4.5), size=(0.08, 2.3, 0.18), color="#8a949c", material="金属")
S.box("door_jamb_r", "玻璃门框", pos=(3.66, 1.15, -4.5), size=(0.08, 2.3, 0.18), color="#8a949c", material="金属")
S.box("door_head", "玻璃门框", pos=(2.6, 2.26, -4.5), size=(2.2, 0.08, 0.18), color="#8a949c", material="金属")
S.box("door_mullion", "玻璃门框", pos=(2.6, 1.11, -4.5), size=(0.06, 2.22, 0.18), color="#8a949c", material="金属")
S.box("planter_l", "抬高花坛(左)", pos=(-4.8, 0.25, -2.2), size=(1.6, 0.5, 1.1), color="#7f9484", desc="木质抬高花坛，种薰衣草与鼠尾草")
S.box("planter_r", "抬高花坛(右)", pos=(4.8, 0.25, -2.2), size=(1.6, 0.5, 1.1), color="#7f9484", desc="木质抬高花坛，种矮牵牛与迷迭香")
S.box("planter_l_herb", "花坛草木", pos=(-4.8, 0.675, -2.2), size=(1.5, 0.35, 1.0), color="#8e86a8", desc="左花坛里的薰衣草与鼠尾草")
S.box("planter_r_herb", "花坛草木", pos=(4.8, 0.675, -2.2), size=(1.5, 0.35, 1.0), color="#b9899c", desc="右花坛里的矮牵牛")
S.box("bench_garden", "患者长椅", pos=(2.0, 0.44, -3.3), size=(1.8, 0.06, 0.5), color="#9a7b52", material="原木",
      desc="玻璃门前靠楼的原木长椅，患者户外歇脚用")
S.box("bench_garden_back", "患者长椅", pos=(2.0, 0.72, -3.52), size=(1.8, 0.4, 0.05), color="#9a7b52", material="原木")
S.box("bench_garden_leg1", "患者长椅", pos=(1.2, 0.22, -3.3), size=(0.06, 0.44, 0.46), color="#5a5f66", material="金属")
S.box("bench_garden_leg2", "患者长椅", pos=(2.0, 0.22, -3.3), size=(0.06, 0.44, 0.46), color="#5a5f66", material="金属")
S.box("bench_garden_leg3", "患者长椅", pos=(2.8, 0.22, -3.3), size=(0.06, 0.44, 0.46), color="#5a5f66", material="金属")
S.cylinder("tree_trunk", "乔木树干", pos=(-3.6, 0.0, -3.4), dia=0.34, h=2.6, color="#7a5c44", material="原木", desc="花园乔木，树干粗糙")
S.sphere("tree_crown", "乔木树冠", pos=(-3.6, 3.5, -3.4), dia=2.6, color="#6f8f5f", desc="浓绿树冠，上午阳光从叶隙落下")
S.cylinder("wheel_1", "折叠轮椅", pos=(3.55, 0.28, -2.05), dia=0.56, h=0.04, rot=(0, 0, -90), color="#2f3338", material="塑",
           desc="右花坛边停着的折叠轮椅，轮子")
S.cylinder("wheel_2", "折叠轮椅", pos=(3.85, 0.28, -2.05), dia=0.56, h=0.04, rot=(0, 0, -90), color="#2f3338", material="塑")
S.box("wheel_frame", "折叠轮椅", pos=(3.72, 0.78, -2.1), size=(0.4, 0.5, 0.35), color="#8a9298", material="金属",
      desc="折叠轮椅收起的座面与骨架")
S.cylinder("tree2_l_trunk", "旁侧乔木", pos=(-7.6, 0.0, -5.2), dia=0.3, h=2.6, color="#7a5c44", material="原木",
           desc="主楼南头外侧的乔木")
S.sphere("tree2_l_crown", "旁侧乔木", pos=(-7.6, 3.4, -5.2), dia=2.8, color="#6f8f5f")
S.cylinder("tree2_r_trunk", "旁侧乔木", pos=(7.6, 0.0, -5.4), dia=0.3, h=2.6, color="#7a5c44", material="原木",
           desc="主楼北头外侧的乔木")
S.sphere("tree2_r_crown", "旁侧乔木", pos=(7.6, 3.4, -5.4), dia=2.8, color="#6f8f5f")

# ── 灯与机位（每个 Scene 一组）──
S.lights("054594ee89c00001", tod="白天", points=[((4.0, 6.0, 2.5), "#fff3d8", 1.75)], ambient=("#dfe8ef", 0.5))
S.camera("054594ee89c00001", "康复中心-花园", viewpoint="standing", zone="free", pos=(0.0, 1.55, 3.8),
         look_at=(0.0, 0.56, -1.8), fov=60.0, note="站在花园东侧草坪边缘、略俯视朝主楼看：脚下草坪与活动场地在前，玻璃双开门与门前长椅在右，两座抬高花坛分列左右，左侧乔木遮出树荫")
