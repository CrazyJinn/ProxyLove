# 美术馆 / 美术馆-展厅  (Blender 5.2 LTS)
# 展厅：14 × 10，z+ 墙正中是从门厅进来的入口（真开口）；z- 墙正中挂着沈暮雪常驻足的大幅常设油画，
# 东西墙各一排连排挂画，东侧一道自由展墙（双面各挂两幅画）分出侧向动线，右后角圆形基座上一尊石膏雕塑，两张观展长凳。
import blend_lib as L

S = L.spot("0540e48376400001", room="0540e48376400001")

# ── 固定大件 ──
S.plane("painting_main", "主画墙大画", pos=(0.0, 2.2, -4.99), size=(3.2, 2.2), color="#7d8a96", material="布艺",
        desc="后墙正中大幅常设油画，沈暮雪常驻足的那幅，画框下贴着小说明牌")
S.box("painting_wall_left", "侧墙挂画组·左", pos=(-6.95, 2.0, -1.0), size=(0.1, 1.8, 4.0), color="#93867a", material="布艺",
      desc="西墙连排三幅中小幅油画，间隔均匀，各配一盏轨道射灯")
S.box("painting_wall_right", "侧墙挂画组·右", pos=(6.95, 2.0, -1.0), size=(0.1, 1.8, 4.0), color="#93867a", material="布艺",
      desc="东墙连排三幅中小幅油画，与西墙对称挂法")
S.box("partition_wall", "自由展墙", pos=(4.8, 1.5, -0.5), size=(0.3, 3.0, 5.0), color="#e3e0d8", material="金属",
      desc="偏东侧的独立展墙，双面各挂两幅画，把展厅分出一条侧向动线")
S.stool("bench_mid", "观展长凳", pos=(-3.5, 0.0, -2.5), size=(1.8, 0.45, 0.6), color="#8f7a5e", material="原木",
        desc="主画墙前偏左的实木观展凳，供观众坐下慢看")
S.stool("bench_partition", "观展长凳", pos=(3.0, 0.0, -0.5), size=(1.8, 0.45, 0.6), color="#8f7a5e", material="原木",
        desc="自由展墙前的实木观展凳")
S.cylinder("pedestal_corner", "雕塑基座", pos=(5.8, 0.0, -4.0), dia=0.8, h=1.2, color="#d8d4cb", material="混凝土",
           desc="右后角圆形基座，罩着警示细线")
S.sphere("sculpture_corner", "石膏雕塑", pos=(5.8, 1.55, -4.0), dia=0.7, color="#e8e4dc", material="瓷",
         desc="基座上的小型石膏雕塑")
S.plane("painting_partition_w1", "展墙挂画", pos=(4.64, 1.9, -1.8), size=(1.4, 1.1), rot=90, color="#93867a", material="布艺",
        desc="自由展墙西面靠后的一幅中小幅油画")
S.plane("painting_partition_w2", "展墙挂画", pos=(4.64, 1.9, 0.4), size=(1.4, 1.1), rot=90, color="#93867a", material="布艺",
        desc="自由展墙西面靠前的一幅中小幅油画")
S.plane("painting_partition_e1", "展墙挂画", pos=(4.96, 1.9, -1.8), size=(1.4, 1.1), rot=90, color="#93867a", material="布艺",
        desc="自由展墙东面靠后的一幅中小幅油画")
S.plane("painting_partition_e2", "展墙挂画", pos=(4.96, 1.9, 0.4), size=(1.4, 1.1), rot=90, color="#93867a", material="布艺",
        desc="自由展墙东面靠前的一幅中小幅油画")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0540e48376400003", tod="白天", points=[((0.0, 3.9, -3.5), "#f5f3ea", 1.82), ((0.0, 4.0, 1.5), "#eef0ea", 1.12)],
         ambient=("#57534d", 0.3))
S.camera("0540e48376400003", "美术馆-展厅", viewpoint="standing", zone="free", pos=(0.0, 1.55, 3.8), look_at=(0.0, 1.4, -3.5),
         fov=66.0, note="站在展厅入口内侧，沿中轴看向尽头的主画与两侧挂画")
