# 酒店 / 酒店-客房  (Blender 5.2 LTS)
# 客房：双人床床头靠北窗、床身贴西墙，床头装饰画在床头墙上；床右侧床头柜，北窗窗帘半拉；
# 东墙电视矮柜与壁挂电视正对床，东北角工作桌配转椅；西墙南段行李衣柜带穿衣镜。
# 床品皱褶、散落衣物、水杯等小物不建，留给 deco。
# 机位站在门口朝西北斜看窗下的双人床：床头靠窗在画面中间偏左，晨光从右侧的窗进来，床头柜在床右侧。
import blend_lib as L

S = L.spot("05179be0ef000017", room="05179be0ef000017")

# ── 固定大件 ──
S.box("bed", "双人床", pos=(-1.35, 0.3, -0.75), size=(1.8, 0.6, 2.0), color="#d8cfc4", material="布艺", desc="床头靠北窗、床身贴西墙的双人床,床品微皱")
S.box("nightstand", "床头柜", pos=(-0.23, 0.2, -1.575), size=(0.4, 0.4, 0.35), color="#6b5a48", material="木饰面", desc="床右侧的矮床头柜,台灯未关")
S.plane("art", "床头装饰画", pos=(-1.6, 1.9, -1.74), size=(0.9, 0.5), color="#b7a48c", material="漆", desc="床头墙上的装饰画")
S.box("curtain_r", "窗帘", pos=(0.775, 1.45, -1.68), size=(0.65, 2.5, 0.12), color="#8a7c6e", material="布", desc="北窗东侧半拉的窗帘")
S.box("tv_console", "电视矮柜", pos=(1.95, 0.25, 0.0), size=(0.6, 0.5, 1.8), color="#5a4f42", material="木饰面", desc="靠东墙电视矮柜")
S.box("tv", "壁挂电视", pos=(2.2, 1.35, 0.0), size=(0.08, 0.75, 1.3), color="#111111", material="玻璃", desc="东墙壁挂电视黑屏,正对床")
S.box("desk", "工作桌", pos=(2.0, 0.375, -1.3), size=(0.5, 0.75, 0.9), color="#6b5f50", material="原木", desc="东北角贴墙小工作桌")
S.chair("desk_chair", "客房转椅", kind="office", pos=(1.42, 0.0, -1.3), rot=90, color="#4a4238", material="皮革", desc="工作桌前的转椅")
S.box("wardrobe", "行李衣柜", pos=(-1.975, 1.1, 1.1), size=(0.55, 2.2, 1.3), color="#6b5f50", material="木饰面", desc="西墙南段的行李衣柜")
S.plane("mirror", "衣柜穿衣镜", pos=(-1.695, 1.1, 1.1), size=(1.1, 1.7), rot=90, color="#d4dce0", material="镜面", desc="衣柜门上的全身镜")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w1_清晨", "窗外天光", pos=(0.0, 1.5, -1.95), size=(2.5, 2.1), rot=0, color="#e6eef7", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04a4d0ca64800000", tod="清晨", points=[((-0.5, 1.9, -1.5), "#f2e2c4", 1.4)], ambient=("#4a4440", 0.3))
S.camera("04a4d0ca64800000", "酒店-客房", viewpoint="standing", zone="entry", pos=(0.5, 1.6, 1.6), look_at=(-1.0, 1.3, -0.9), fov=60.0, note="站在门口朝西北斜看窗下的双人床：床头靠窗在画面中间偏左，晨光从右侧的窗进来，床头柜在床右侧")
