# 八楼出租屋 / 门厅  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("052300baa9800001")    # 门厅
# 家具口径：出租屋的便宜旧货——折叠小方桌是旧木纹贴面配金属管脚，坐具是掉色的旧木椅，窄鞋柜是旧木；
#           冰箱是发黄的旧白；墙上只有旧挂历与一面落地玄关镜，点缀只有顶灯的暖白

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("fridge", "冰箱", *K.box(0.7, 1.7, 0.6), pos=(1.4, 0.85, -2.25), color="#c9c4b8", material="金属喷涂")
S.mesh("dining_table", "折叠小方桌", *K.box(0.8, 0.04, 0.8), pos=(-1.4, 0.75, -1), color="#8a7a60", material="原木")
for _i, (_dx, _dy) in enumerate([(-0.33, -0.33), (0.33, -0.33), (0.33, 0.33), (-0.33, 0.33)], 1):
    S.mesh(f"dining_table_leg{_i}", "折叠小方桌", *K.box(0.04, 0.73, 0.04), pos=(-1.4 + _dx, 0.365, -1 + _dy), color="#5a5d62", material="金属")
S.mesh("dining_table_brace_n", "折叠小方桌", *K.box(0.66, 0.03, 0.03), pos=(-1.4, 0.2, -1.33), color="#5a5d62", material="金属")
S.mesh("dining_table_brace_s", "折叠小方桌", *K.box(0.66, 0.03, 0.03), pos=(-1.4, 0.2, -0.67), color="#5a5d62", material="金属")
S.mesh("chair_a_leg0", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -1.91), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_leg1", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -1.91), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_leg2", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -1.53), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_leg3", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -1.53), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_seat", "旧木椅", *K.box(0.44, 0.05, 0.44), pos=(-1.4, 0.475, -1.72), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_upright_l", "旧木椅", *K.box(0.04, 0.42, 0.04), pos=(-1.21, 0.71, -1.92), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_upright_r", "旧木椅", *K.box(0.04, 0.42, 0.04), pos=(-1.59, 0.71, -1.92), rot=180, color="#6e6455", material="木")
S.mesh("chair_a_back", "旧木椅", *K.box(0.44, 0.2, 0.035), pos=(-1.4, 0.86, -1.92), rot=180, color="#6e6455", material="木")
S.mesh("chair_b_leg0", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -0.09), color="#6e6455", material="木")
S.mesh("chair_b_leg1", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -0.09), color="#6e6455", material="木")
S.mesh("chair_b_leg2", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.21, 0.225, -0.47), color="#6e6455", material="木")
S.mesh("chair_b_leg3", "旧木椅", *K.box(0.04, 0.45, 0.04), pos=(-1.59, 0.225, -0.47), color="#6e6455", material="木")
S.mesh("chair_b_seat", "旧木椅", *K.box(0.44, 0.05, 0.44), pos=(-1.4, 0.475, -0.28), color="#6e6455", material="木")
S.mesh("chair_b_upright_l", "旧木椅", *K.box(0.04, 0.42, 0.04), pos=(-1.59, 0.71, -0.08), color="#6e6455", material="木")
S.mesh("chair_b_upright_r", "旧木椅", *K.box(0.04, 0.42, 0.04), pos=(-1.21, 0.71, -0.08), color="#6e6455", material="木")
S.mesh("chair_b_back", "旧木椅", *K.box(0.44, 0.2, 0.035), pos=(-1.4, 0.86, -0.08), color="#6e6455", material="木")
S.mesh("shoe_cabinet", "窄鞋柜", *K.box(0.5, 0.8, 0.35), pos=(-0.35, 0.4, -2.42), color="#6e6455", material="原木")
S.mesh("ceiling_lamp", "天花白炽灯", *K.cylinder(0.26, 0.1), pos=(0, 2.5, -1.3), color="#e8e4d8", material="瓷", smooth=True)
S.mesh("sky_day", "白天窗外天色", *K.box(1, 0.9, 0.02), pos=(1.98, 1.6, -0.8), rot=90, color="#dfe8f0", glow=2.5, material="发光", kind="far")

# ── 常规家具 ── 出租屋门厅：落地的玄关镜贴上方墙西段，旧挂历、置物搁板与旧挂钟贴西墙
S.mesh("mirror_frame", "玄关全身镜", *K.box(0.56, 1.56, 0.02), pos=(-1.2, 0.78, -2.59), color="#4a4038", material="木")
S.mesh("mirror_glass", "玄关全身镜", *K.box(0.5, 1.5, 0.02), pos=(-1.2, 0.78, -2.575), color="#b9c6cc", material="镜面")
S.mesh("calendar", "旧挂历", *K.box(0.01, 0.56, 0.42), pos=(-1.795, 1.6, -2.15), color="#e6dfd0")
S.mesh("shelf_board", "墙上置物搁板", *K.box(0.22, 0.03, 0.9), pos=(-1.69, 1.45, -1.0), color="#7a6a52", material="原木")
S.mesh("shelf_bracket_n", "墙上置物搁板", *K.box(0.18, 0.12, 0.02), pos=(-1.71, 1.375, -1.4), color="#5a5d62", material="金属")
S.mesh("shelf_bracket_s", "墙上置物搁板", *K.box(0.18, 0.12, 0.02), pos=(-1.71, 1.375, -0.6), color="#5a5d62", material="金属")
S.mesh("crate_a", "塑料收纳箱", *K.box(0.16, 0.12, 0.3), pos=(-1.69, 1.525, -1.24), color="#9fb0b8", material="塑")
S.mesh("crate_b", "塑料收纳箱", *K.box(0.16, 0.12, 0.3), pos=(-1.69, 1.525, -0.8), color="#c9b58a", material="塑")
S.mesh("wall_clock", "旧挂钟", *K.cylinder(0.3, 0.03), pos=(-1.77, 1.95, -0.45), rot=(0, 0, 90), color="#d8d2c4", material="塑", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb56fa62800001", "白天", points=[((0, 2.45, -1.3), "#f2ead8", 1.2), ((1.6, 1.7, -0.8), "#dfe8f0", 0.6)], ambient=("#8a919c", 0.3))
K.lights(S.hexid, "04fb56fa62800003", "白天", points=[((0.4, 2.45, -1.8), "#e8d9b0", 1.2)], ambient=("#8a919c", 0.3))
K.camera(S.hexid, "04fb56fa62800001", "八楼出租屋-餐区", pos=(1.2, 1.55, -0.5), look_at=(-1.45, 0.95, -1.1), fov=60, viewpoint="standing", note="站卧室门前右侧、离卧室墙半步斜看贴西墙的折叠小方桌与旧木椅；餐桌上方的墙上是置物搁板，左上是玄关镜，右缘是卧室内门的一角")
K.camera(S.hexid, "04fb56fa62800003", "八楼出租屋-进门处", pos=(0.5, 1.55, -0.3), look_at=(-0.15, 1.35, -2.6), fov=60, viewpoint="standing", note="站卧室门前回看入户门：画面左是冰箱，右是鞋柜与靠墙角的玄关镜")
