# 八楼出租屋 / 门厅  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("052300baa9800001")    # 门厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("kitchen_stove", "旧单灶台与水槽", *K.box(0.5, 0.9, 1.4), pos=(1.55, 0.45, -0.95), color="#9aa0a6", material="不锈钢")
S.mesh("tile_strip", "泛黄白瓷砖墙", *K.box(1.4, 1.2, 0.02), pos=(1.79, 1.05, -0.95), rot=90, color="#d9dccf", material="瓷砖")
S.mesh("upper_cabinet", "低矮吊柜", *K.box(0.3, 0.5, 1.4), pos=(1.65, 2.05, -0.95), color="#cfd3cf", material="漆")
S.mesh("fridge", "冰箱", *K.box(0.6, 1.7, 0.7), pos=(1.5, 0.85, -2.1), color="#c9c4b8", material="金属喷涂")
S.mesh("dining_table", "折叠小方桌", *K.box(0.8, 0.75, 0.8), pos=(-1.4, 0.375, -1), color="#8a7a60", material="原木")
S.mesh("chair_a_leg0", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -1.91), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_leg1", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -1.91), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_leg2", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -1.53), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_leg3", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -1.53), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_seat", "餐椅", *K.box(0.44, 0.05, 0.44), pos=(-1.4, 0.475, -1.72), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_upright_l", "餐椅", *K.box(0.04, 0.42, 0.04), pos=(-1.21, 0.71, -1.92), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_upright_r", "餐椅", *K.box(0.04, 0.42, 0.04), pos=(-1.59, 0.71, -1.92), rot=180, color="#6e6455", material="原木")
S.mesh("chair_a_back", "餐椅", *K.box(0.44, 0.2, 0.035), pos=(-1.4, 0.86, -1.92), rot=180, color="#6e6455", material="原木")
S.mesh("chair_b_leg0", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -0.09), color="#6e6455", material="原木")
S.mesh("chair_b_leg1", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -0.09), color="#6e6455", material="原木")
S.mesh("chair_b_leg2", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -0.47), color="#6e6455", material="原木")
S.mesh("chair_b_leg3", "餐椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -0.47), color="#6e6455", material="原木")
S.mesh("chair_b_seat", "餐椅", *K.box(0.44, 0.05, 0.44), pos=(-1.4, 0.475, -0.28), color="#6e6455", material="原木")
S.mesh("chair_b_upright_l", "餐椅", *K.box(0.04, 0.42, 0.04), pos=(-1.59, 0.71, -0.08), color="#6e6455", material="原木")
S.mesh("chair_b_upright_r", "餐椅", *K.box(0.04, 0.42, 0.04), pos=(-1.21, 0.71, -0.08), color="#6e6455", material="原木")
S.mesh("chair_b_back", "餐椅", *K.box(0.44, 0.2, 0.035), pos=(-1.4, 0.86, -0.08), color="#6e6455", material="原木")
S.mesh("shoe_cabinet", "窄鞋柜", *K.box(0.5, 0.8, 0.35), pos=(-0.7, 0.4, -2.42), color="#6e6455", material="原木")
S.mesh("ceiling_lamp", "天花白炽灯", *K.cylinder(0.26, 0.1), pos=(0, 2.5, -1.3), color="#e8e4d8", material="瓷", smooth=True)
S.mesh("sky_day", "白天窗外天色", *K.box(1, 0.9, 0.02), pos=(1.98, 1.6, -0.8), rot=90, color="#dfe8f0", glow=2.5, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb56fa62800001", "白天", points=[((1, 2.3, -0.9), "#dfe8f0", 1)], ambient=("#8a919c", 0.3))
K.lights(S.hexid, "04fb56fa62800003", "白天", points=[((0.5, 2.45, -2.2), "#e8d9b0", 1.2)], ambient=("#8a919c", 0.3))
K.camera(S.hexid, "04fb56fa62800001", "八楼出租屋-厨房餐区", pos=(-1.3, 1.55, -2), look_at=(1.3, 1.33, -1), fov=60, viewpoint="standing", note="站门厅西北角斜看东墙厨房角，餐桌在身后画外")
K.camera(S.hexid, "04fb56fa62800003", "八楼出租屋-进门处", pos=(-0.2, 1.55, -0.35), look_at=(-0.35, 1.4, -2.6), fov=60, viewpoint="standing", note="贴后墙回看入户门、鞋柜与冰箱")
