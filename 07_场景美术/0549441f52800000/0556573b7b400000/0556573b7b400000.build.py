# 苏晓禾家 / 门厅  (Blender 5.2 LTS)
# 进门门厅：入户门西侧贴墙矮鞋柜，东墙挂钩上挂着帆布袋与折叠伞，北墙上是通向客厅的敞口。
# 坐标跟随房间（原点 = 房间地面中心，+z 朝入户门）。
import blend_lib as L

HALL_DAY = "0556573b81400000"    # 进门处（白天）

S = L.spot("0556573b7b400000", room="0556573b7b400000")

# ── 固定大件 ──
S.box("shoe_cabinet", "鞋柜", pos=(-0.62, 0.4, 1.0), size=(0.85, 0.8, 0.38), color="#a08668", material="原木",
      desc="入户门旁贴墙的矮鞋柜，台面搁钥匙碟")
S.plane("hook_rail", "挂钩隔板", pos=(1.088, 1.75, 0.2), size=(0.7, 0.06), rot=90, color="#8a6f55", material="原木")
S.box("tote_bag", "帆布袋", pos=(1.03, 1.5, 0.05), size=(0.1, 0.38, 0.3), color="#7a8a6a", material="布")
S.cylinder("umbrella", "折叠伞", pos=(1.04, 1.3, 0.42), dia=0.06, h=0.32, color="#2a2d33", material="布")
S.cylinder("ceiling_light", "玄关筒灯", pos=(0.0, 2.76, 0.0), dia=0.14, h=0.03, color="#f2f0ea", material="瓷")

# ── 灯与机位（每个 Scene 一组）──
S.lights(HALL_DAY, tod="白天", points=[((0.0, 2.45, 0.1), "#fff4e0", 1.12), ((-0.1, 1.8, -1.0), "#eaf4ff", 0.98)],
         ambient=("#57534d", 0.3))
S.camera(HALL_DAY, "苏晓禾家-进门处", zone="reverse", pos=(-0.55, 1.55, -0.95), look_at=(0.35, 1.12, 1.2), fov=58,
         note="站在客厅敞口边回看入户门，鞋柜在门西侧")
