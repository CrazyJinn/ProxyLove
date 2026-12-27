# 沈暮雪家 / 玄关  (Blender 5.2 LTS)
# 家具口径：高层公寓、冷调克制——柜体与脚架用深炭灰木，把手用哑金金属，软面用深酒红皮革；跟客厅的岩板台面、哑金落地灯、酒红盖毯同一套
import bpy, scene_kit as K

S = K.spot("05753625ad400000")    # 沈暮雪家-玄关

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
# 深木色开门鞋柜：通高后背板与两端落地侧板之间坐柜体，下部留开放鞋格；前脸三扇柜门各一枚哑金把手
CAB = "深木色开门鞋柜"
S.mesh("shoe_cabinet_back", CAB, *K.box(0.03, 1.05, 1.8), pos=(0.415, 0.525, -3.35), color="#3a3d42", material="木")
S.mesh("shoe_cabinet_side_n", CAB, *K.box(0.32, 1.05, 0.04), pos=(0.59, 0.525, -4.23), color="#3a3d42", material="木")
S.mesh("shoe_cabinet_side_s", CAB, *K.box(0.32, 1.05, 0.04), pos=(0.59, 0.525, -2.47), color="#3a3d42", material="木")
S.mesh("shoe_cabinet_doors", CAB, *K.box(0.32, 0.8, 1.72), pos=(0.59, 0.65, -3.35), color="#3a3d42", material="木")
for i, hy in enumerate((-3.93, -3.35, -2.77), 1):
    S.mesh(f"shoe_cabinet_handle_{i}", CAB, *K.box(0.02, 0.02, 0.12), pos=(0.755, 0.98, hy), color="#b08d4f", material="金属")
S.mesh("mirror", "玄关穿衣镜", *K.box(0.02, 1.2, 0.6), pos=(2.79, 1.6, -3.5), color="#8fa3b8", material="镜面")
BENCH = "酒红皮面换鞋凳"
S.mesh("bench_top", BENCH, *K.box(0.5, 0.045, 0.35), pos=(2.45, 0.397, -3.5), color="#8a2f3a", material="皮革")
S.mesh("bench_leg0", BENCH, *K.box(0.04, 0.375, 0.04), pos=(2.235, 0.188, -3.36), color="#3a3d42", material="木")
S.mesh("bench_leg1", BENCH, *K.box(0.04, 0.375, 0.04), pos=(2.665, 0.188, -3.36), color="#3a3d42", material="木")
S.mesh("bench_leg2", BENCH, *K.box(0.04, 0.375, 0.04), pos=(2.665, 0.188, -3.64), color="#3a3d42", material="木")
S.mesh("bench_leg3", BENCH, *K.box(0.04, 0.375, 0.04), pos=(2.235, 0.188, -3.64), color="#3a3d42", material="木")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05753625ad400001", "夜晚", points=[((1.6, 2.7, -3.3), "#e8d9b8", 1.4)], ambient=("#1a2230", 0.22))
K.camera(S.hexid, "05753625ad400001", "沈暮雪家-玄关", pos=(2.55, 1.55, -2.55), look_at=(0.9, 1.15, -4.1), fov=60, viewpoint="standing", note="站在客厅敞口东侧回看入户门：门在左前，西墙的深木色开门鞋柜在右前，下层开放格里是客用拖鞋")
