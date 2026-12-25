# 街角咖啡店 / 街角咖啡店-点餐台  (Blender 5.2 LTS)
# 点餐台：8 × 6，北墙（z-）临街带窗，L 型木吧台贴北墙与西墙，台面上是不锈钢意式咖啡机，旁边玻璃蛋糕展示柜；
# 东北角后柜上放着磨豆机，后柜旁一台牛奶冰箱，北墙窗右挂黑板菜单；东墙（x+）一段 2.6 m 宽的真开口通座位区，没有门扇。
import blend_lib as L

S = L.spot("05179be0ef000016", room="05179be0ef000016")

# ── 固定大件 ──
S.box("counter_a", "吧台横段", pos=(0.6, 0.55, -2.65), size=(2.2, 1.1, 0.7), color="#7a5c3e", material="原木",
      desc="贴北墙木质吧台,台面 espresso 机与纸杯堆")
S.box("counter_b", "吧台侧段", pos=(-3.65, 0.55, -1.31), size=(0.7, 1.1, 0.9), color="#7a5c3e", material="原木",
      desc="吧台 L 型侧段,价目单夹在台面")
S.box("back_cabinet", "后柜", pos=(3.55, 0.45, -2.65), size=(0.9, 0.9, 0.7), color="#5e4a34", material="原木",
      desc="东北角后柜,豆罐与磨豆机")
S.box("display_case", "蛋糕展示柜", pos=(-1.0, 0.65, -2.7), size=(1.0, 1.3, 0.6), color="#c9c4bc", material="玻璃",
      desc="临吧台玻璃展示柜")
S.box("espresso_machine", "意式咖啡机", pos=(1.0, 1.35, -2.7), size=(0.75, 0.5, 0.5), color="#b8bcc4", material="金属",
      desc="吧台横段上的不锈钢意式咖啡机，蒸汽嘴嘶嘶作响")
S.cylinder("grinder", "磨豆机", pos=(3.35, 0.9, -2.65), dia=0.2, h=0.5, color="#2a2a2a", material="金属",
           desc="后柜上的黑色磨豆机")
S.box("milk_fridge", "牛奶冰箱", pos=(2.55, 0.6, -2.65), size=(0.6, 1.2, 0.6), color="#c8ccd0", material="金属",
      desc="后柜旁的小型不锈钢牛奶冰箱")
S.plane("menu_board", "黑板菜单", pos=(2.4, 2.1, -2.98), size=(1.3, 1.0), color="#26262a", material="漆",
        desc="北墙窗右的黑板菜单，粉笔写着价目")
S.box("wall_shelf", "墙上置物架", pos=(-3.85, 1.55, -1.31), size=(0.3, 0.04, 0.9), color="#7a5c3e", material="原木",
      desc="吧台侧段上方的木质置物架，摆着豆罐")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_清晨", "窗外天光", pos=(0.0, 1.6, -3.2), size=(2.8, 2.1), rot=0, color="#e6eef7", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04c03a73cbc00004", tod="清晨", points=[((0.6, 2.2, -0.75), "#ffd9a0", 1.54), ((-1.5, 2.3, 1.6), "#ffd9a0", 0.7)],
         ambient=("#4a4238", 0.3))
S.camera("04c03a73cbc00004", "街角咖啡店-点餐台", viewpoint="standing", zone="free", pos=(-0.8, 1.6, 2.91), look_at=(1.0, 0.8, -1.88),
         fov=60.0, note="站在吧台西南侧的墙边，斜看北墙吧台上的意式咖啡机、蛋糕柜与黑板菜单，右侧东墙的开口通座位区")
