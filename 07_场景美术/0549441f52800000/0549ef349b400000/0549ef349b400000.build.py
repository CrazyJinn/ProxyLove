# 苏晓禾家 / 客厅  (Blender 5.2 LTS)
# 客厅兼日常用餐区：西墙下低背双人沙发与矮茶几，北墙一扇窗，东北角窗下小方餐桌，东墙矮电视柜。
# 坐标跟随房间（原点 = 房间地面中心，+z 朝门厅敞口）。
import blend_lib as L

LIVING_DAY = "0549ef349b400001"    # 客厅（白天）

S = L.spot("0549ef349b400000", room="0549ef349b400000")

# ── 固定大件 ──
# 双人沙发：座面、靠背、两只扶手同名，靠西墙面朝客厅
S.box("sofa", "双人沙发", pos=(-1.875, 0.2, -0.85), size=(0.65, 0.4, 1.8), color="#b8bcc2", material="布艺",
      desc="西墙低背布艺沙发，浅灰罩面")
S.box("sofa_back", "双人沙发", pos=(-2.12, 0.56, -0.85), size=(0.16, 0.32, 1.8), color="#b8bcc2", material="布艺")
S.box("sofa_arm_n", "双人沙发", pos=(-1.875, 0.48, -1.7), size=(0.65, 0.16, 0.1), color="#b8bcc2", material="布艺")
S.box("sofa_arm_s", "双人沙发", pos=(-1.875, 0.48, 0.0), size=(0.65, 0.16, 0.1), color="#b8bcc2", material="布艺")
S.box("cushion", "抱枕", pos=(-1.875, 0.52, -1.35), size=(0.4, 0.24, 0.4), color="#d8c6a8", material="布艺")
S.box("throw", "薄毯", pos=(-1.875, 0.57, -0.2), size=(0.5, 0.04, 0.4), color="#a8b49a", material="布")
S.box("coffee_table", "茶几", pos=(-1.55, 0.17, -0.8), size=(0.8, 0.34, 0.45), color="#c9a87c", material="原木",
      desc="沙发旁日式矮茶几")
S.box("dining_table", "小方餐桌", pos=(1.85, 0.38, -1.25), size=(0.8, 0.76, 0.8), color="#c9a87c", material="原木",
      desc="东北角窗下小方餐桌")
S.chair("dining_chair_w", "木餐椅", kind="dining", pos=(1.25, 0.0, -1.25), rot=270, color="#a08668", material="原木",
        desc="收在桌边，面朝桌子")
S.chair("dining_chair_s", "木餐椅", kind="dining", pos=(1.85, 0.0, -0.5), rot=180, color="#a08668", material="原木",
        desc="收在桌边，面朝桌子")
S.cylinder("thermos", "不锈钢保温桶", pos=(1.85, 0.76, -1.25), dia=0.16, h=0.26, color="#c9cdd3", material="不锈钢")
S.cylinder("bowl_1", "白瓷碗", pos=(1.58, 0.76, -1.1), dia=0.12, h=0.06, color="#f2f0ea", material="瓷")
S.cylinder("bowl_2", "白瓷碗", pos=(2.1, 0.76, -1.1), dia=0.12, h=0.06, color="#f2f0ea", material="瓷")
S.box("tv_stand", "电视柜", pos=(2.1, 0.3, 0.4), size=(0.4, 0.6, 1.4), color="#8a6f55", material="原木",
      desc="东墙南段矮电视柜")
S.box("tv", "轻薄电视", pos=(2.14, 0.9, 0.4), size=(0.05, 0.55, 1.0), color="#1a1c20", material="镜面")
S.cylinder("plant_pot", "绿萝盆栽", pos=(-0.3, 0.8, -1.68), dia=0.14, h=0.12, color="#b5654a", material="瓷")
S.sphere("plant_leaf", "绿萝盆栽", pos=(-0.3, 1.0, -1.68), dia=0.3, color="#4e8a4e", material="布")
S.cylinder("ceiling_lamp", "吸顶灯", pos=(0.0, 2.76, -0.3), dia=0.4, h=0.04, color="#f2f0ea", material="瓷")

# ── 窗外天色 ──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-0.3, 1.6, -1.95), size=(2.4, 2.0), color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights(LIVING_DAY, tod="白天", points=[((0.0, 2.4, -0.3), "#fff4e0", 1.54), ((-0.3, 1.8, -1.5), "#eaf4ff", 0.84)],
         ambient=("#57534d", 0.3))
S.camera(LIVING_DAY, "苏晓禾家-客厅", pos=(-0.2, 1.55, 1.45), look_at=(0.75, 1.0, -1.2), fov=50,
         note="站在门厅敞口前斜看东北角的小方餐桌，北窗在左，沙发在西墙画外")
