# 苏晓禾家 / 门厅  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("0556573b7b400000")    # 苏晓禾家-门厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("shoe_cabinet", "鞋柜", *K.box(0.58, 0.8, 0.38), pos=(-0.44, 0.4, -4.15), color="#a08668", material="原木")
S.mesh("hook_rail", "挂钩隔板", *K.box(0.7, 0.06, 0.02), pos=(1.438, 1.75, -3.35), rot=90, color="#8a6f55", material="原木")
S.mesh("tote_bag", "帆布袋", *K.box(0.1, 0.38, 0.3), pos=(1.38, 1.5, -3.2), color="#7a8a6a", material="布")
S.mesh("umbrella", "折叠伞", *K.cylinder(0.06, 0.32), pos=(1.39, 1.3, -3.57), color="#2a2d33", material="布", smooth=True)
S.mesh("ceiling_light", "玄关筒灯", *K.cylinder(0.14, 0.03), pos=(0.35, 2.76, -3.15), color="#f2f0ea", material="瓷", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0556573b81400000", "白天", points=[((0.35, 2.45, -3.25), "#fff4e0", 1.12), ((0.25, 1.8, -2.15), "#eaf4ff", 0.98)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0556573b81400000", "苏晓禾家-进门处", pos=(-0.1, 1.55, -2.1), look_at=(0.8, 1.1, -3.9), fov=60, viewpoint="standing", note="站在客厅敞口边回看入户门，鞋柜在门西侧，东墙挂钩上的帆布袋与折叠伞在左")
