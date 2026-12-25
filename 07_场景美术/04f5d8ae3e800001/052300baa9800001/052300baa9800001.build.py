# 八楼出租屋 / 门厅  (Blender 5.2 LTS)
# 外间门厅：东墙厨房角（灶台水槽、吊柜）与冰箱，西墙折叠餐桌，入户门左侧窄鞋柜；坐标跟随房间（+z 朝入户门）。
import blend_lib as L

KITCHEN = "04fb56fa62800001"    # 厨房餐区（白天）
DOOR = "04fb56fa62800003"       # 进门处（白天）

S = L.spot("052300baa9800001", room="052300baa9800001")

# ── 固定大件 ──
S.box("kitchen_stove", "旧单灶台与水槽", pos=(1.55, 0.45, -0.35), size=(0.5, 0.9, 1.4), color="#9aa0a6",
      material="不锈钢", desc="沿东墙排开")
S.plane("tile_strip", "泛黄白瓷砖墙", pos=(1.79, 1.05, -0.35), size=(1.4, 1.2), rot=90, color="#d9dccf",
        material="瓷砖")
S.box("upper_cabinet", "低矮吊柜", pos=(1.65, 2.05, -0.35), size=(0.3, 0.5, 1.4), color="#cfd3cf", material="漆")
S.box("fridge", "冰箱", pos=(1.5, 0.85, 0.8), size=(0.6, 1.7, 0.7), color="#c9c4b8", material="金属喷涂")
S.box("dining_table", "折叠小方桌", pos=(-1.4, 0.375, -0.3), size=(0.8, 0.75, 0.8), color="#8a7a60",
      material="原木", desc="靠西墙，桌面空荡")
S.chair("chair_a", "餐椅", kind="dining", pos=(-1.4, 0.0, 0.42), rot=180, color="#6e6455", material="原木")
S.chair("chair_b", "餐椅", kind="dining", pos=(-1.4, 0.0, -1.02), rot=0, color="#6e6455", material="原木")
S.box("shoe_cabinet", "窄鞋柜", pos=(-0.7, 0.4, 1.12), size=(0.5, 0.8, 0.35), color="#6e6455", material="原木",
      desc="入户门左侧贴墙")
S.cylinder("ceiling_lamp", "天花白炽灯", pos=(0.0, 2.5, 0.0), dia=0.26, h=0.1, color="#e8e4d8", material="瓷")

# ── 窗外天色卡（厨房高处小窗外）──
S.silhouette("sky_day", "白天窗外天色", pos=(1.98, 1.6, -0.5), size=(1.0, 0.9), rot=90, color="#dfe8f0", glow=2.5)

# ── 灯与机位（每个 Scene 一组）──
S.lights(KITCHEN, tod="白天", points=[((1.0, 2.3, -0.4), "#dfe8f0", 1.0)], ambient=("#8a919c", 0.3))
S.camera(KITCHEN, "八楼出租屋-厨房餐区", pos=(-1.3, 1.55, 0.7), look_at=(1.3, 1.33, -0.3), fov=60,
         note="站门厅西北角斜看东墙厨房角，餐桌在身后画外")

S.lights(DOOR, tod="白天", points=[((0.5, 2.45, 0.9), "#e8d9b0", 1.2)], ambient=("#8a919c", 0.3))
S.camera(DOOR, "八楼出租屋-进门处", zone="reverse", pos=(-0.2, 1.55, -0.95), look_at=(-0.35, 1.4, 1.3), fov=60,
         note="贴后墙回看入户门、鞋柜与冰箱")
