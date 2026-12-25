# 星耀电竞基地 / 星耀电竞基地-门口  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("052343e5c0000000")    # 星耀电竞基地-门口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("facade_wall", "玻璃幕墙立面", *K.box(20, 5.2, 0.02), pos=(0, 2.3, -3.04), color="#b7c6d2", material="镜面")
S.mesh("entrance_door", "入口玻璃门组", *K.box(3.6, 2.6, 0.02), pos=(0, 1.3, -3.1), color="#9fb2c4", material="玻璃")
S.mesh("canopy", "门头悬挑雨棚", *K.box(4.4, 0.3, 1.4), pos=(0, 2.9, -3.7), color="#37404c", material="金属")
S.mesh("canopy_strip", "门头悬挑雨棚", *K.box(4.4, 0.08, 0.06), pos=(0, 2.9, -4.38), color="#4aa8ff", material="发光")
S.mesh("roof_sign_a", "楼顶发光大字", *K.box(1.5, 1.1, 0.25), pos=(-0.9, 5.5, -3.04), color="#8fd0ff", glow=1.5, material="发光")
S.mesh("roof_sign_b", "楼顶发光大字", *K.box(1.5, 1.1, 0.25), pos=(0.9, 5.5, -3.04), color="#8fd0ff", glow=1.5, material="发光")
S.mesh("pillar_l", "幕墙结构柱", *K.cylinder(0.38, 4.9), pos=(-2.7, 0, -3.2), color="#4a525c", material="金属", smooth=True)
S.mesh("pillar_r", "幕墙结构柱", *K.cylinder(0.38, 4.9), pos=(2.7, 0, -3.2), color="#4a525c", material="金属", smooth=True)
S.mesh("name_plaque", "门侧金属铭牌", *K.box(0.6, 0.9, 0.02), pos=(2.2, 1.5, -3.08), color="#a9b2bc", material="金属")
S.mesh("entry_plat", "门前两级平台", *K.box(6, 0.22, 2), pos=(0, -0.09, -4.2), color="#7d838c", material="花岗岩")
S.mesh("entry_step", "门前两级平台", *K.box(6, 0.11, 0.4), pos=(0, -0.145, -5.4), color="#868c94", material="花岗岩")
S.mesh("planter_l", "门前花坛", *K.box(2.2, 0.6, 0.9), pos=(-4.2, -0.1, -5.3), color="#5a6455", material="石材")
S.mesh("planter_r", "门前花坛", *K.box(2.2, 0.6, 0.9), pos=(4.2, -0.1, -5.3), color="#5a6455", material="石材")
S.mesh("hedge_l", "花坛绿篱", *K.box(2, 0.5, 0.7), pos=(-4.2, 0.65, -5.3), color="#4f7a48")
S.mesh("hedge_r", "花坛绿篱", *K.box(2, 0.5, 0.7), pos=(4.2, 0.65, -5.3), color="#4f7a48")
S.mesh("guide_totem", "访客指示牌立牌", *K.box(0.5, 1.8, 0.12), pos=(3.5, 0.7, -4.3), color="#22303f", material="亚克力")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "052343e5c0000001", "白天", points=[((7, 6, -10.2), "#fff1d6", 1.96)], ambient=("#bccfe2", 0.45))
K.camera(S.hexid, "052343e5c0000001", "星耀电竞基地-门口", pos=(0.6, 1.6, -11.8), look_at=(-0.4, 1.6, -3.6), fov=60, viewpoint="standing", note="站在楼前广场上、正对入口偏右，望向玻璃幕墙主立面：入口玻璃门组与门头雨棚居中，楼顶发光大字，两侧花坛绿篱；略偏西")
