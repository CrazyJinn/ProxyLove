# 网咖 / 网咖-门口  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("055632ae79400000")    # 网咖-门口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("facade_main", "网咖门面墙", *K.box(11, 5, 0.5), pos=(4, 2.5, -7.45), color="#2f333b", material="金属")
S.mesh("side_wall", "墙角侧墙", *K.box(0.5, 5, 7.4), pos=(9.75, 2.5, -11), color="#3a3f48", material="混凝土")
S.mesh("glass_door", "玻璃门", *K.box(3.4, 2.4, 0.14), pos=(3.4, 1.2, -7.78), color="#8fb8d0", material="玻璃")
S.mesh("window_glass", "落地玻璃窗", *K.box(2.8, 2.2, 0.1), pos=(7, 1.5, -7.77), color="#7fa8c4", material="玻璃")
S.mesh("sign_lightbox", "门楣灯箱", *K.box(5.2, 0.9, 0.36), pos=(3.4, 3.2, -7.88), color="#9fd6e8", material="金属")
S.mesh("ac_unit", "空调外机", *K.box(1, 0.72, 0.4), pos=(7.9, 3.3, -8), color="#cfd3d2", material="金属")
S.mesh("entry_step", "门前台阶", *K.box(4.4, 0.15, 1.2), pos=(3.4, 0.075, -8.35), color="#5a5d64", material="混凝土")
S.mesh("lamp_post", "人行道灯柱", *K.box(0.18, 5.2, 0.18), pos=(-0.2, 2.6, -10.3), color="#555b64", material="金属")
S.mesh("neighbor_wall_l", "邻铺外墙", *K.box(4.5, 5, 0.5), pos=(-3.75, 2.5, -7.45), color="#6e6a66", material="混凝土")
S.mesh("neighbor_wall_r", "邻铺外墙", *K.box(4.5, 5, 0.5), pos=(11.75, 2.5, -7.45), color="#6e6a66", material="混凝土")
S.mesh("ash_pillar", "灭烟柱", *K.cylinder(0.3, 1), pos=(9.05, 0, -8.7), color="#b8bcc2", material="不锈钢", smooth=True)
S.mesh("street_tree", "行道树", *K.cylinder(0.16, 2.6), pos=(-2, 0, -10.8), color="#5a4636", material="原木", smooth=True)
S.mesh("street_tree_crown", "行道树", *K.sphere(2.6), pos=(-2, 3.4, -10.8), color="#3f6b3a", material="原木", smooth=True)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "055632ae79400001", "夜晚", points=[((3.4, 3.2, -8.4), "#9fd6e8", 1.12), ((3.4, 1.3, -6.9), "#7fb0d8", 0.77), ((-0.2, 4.9, -10.3), "#ffe2b0", 1.05)], ambient=("#34435c", 0.55))
K.lights(S.hexid, "0577a51940400000", "白天", points=[((3.4, 4, -12.2), "#fff4e0", 0.8)], ambient=("#dfe8f0", 0.38))
K.camera(S.hexid, "055632ae79400001", "网咖-门口墙角", pos=(4.4, 1.55, -16.5), look_at=(4.9, 1.25, -9.3), fov=60, viewpoint="standing", note="站在人行道上斜看门口，玻璃门、门楣灯箱与右侧墙角")
K.camera(S.hexid, "0577a51940400000", "网咖-门口", pos=(3.4, 1.55, -17.7), look_at=(3.7, 1.35, -7.8), fov=60, viewpoint="standing", note="站在人行道上正对玻璃门，看门面、门楣灯箱与落地窗")
