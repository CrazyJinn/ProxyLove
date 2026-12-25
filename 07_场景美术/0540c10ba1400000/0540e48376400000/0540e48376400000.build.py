# 美术馆 / 美术馆-门厅  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0540e48376400000")    # 美术馆-门厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("ticket_counter", "售票服务台", *K.box(1, 1.1, 1.6), pos=(3.5, 0.55, -1.2), color="#a89f92", material="原木")
S.mesh("coat_lockers", "寄存柜", *K.box(0.8, 2, 2.4), pos=(-3.6, 1, -0.8), color="#9aa39e", material="金属")
S.mesh("poster_wall", "展览海报墙", *K.box(1.8, 2.2, 0.02), pos=(2.2, 2.1, 2.99), color="#b8ae9c", material="布艺")
S.mesh("poster_wall_l", "展览海报墙", *K.box(1.8, 2.2, 0.02), pos=(-2.2, 2.1, 2.99), color="#b8ae9c", material="布艺")
S.mesh("bench_entry_top", "入口长凳", *K.box(1.6, 0.045, 0.5), pos=(-2.2, 0.427, 2.6), color="#8f7a5e", material="原木")
S.mesh("bench_entry_leg0", "入口长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.965, 0.203, 2.815), color="#8f7a5e", material="原木")
S.mesh("bench_entry_leg1", "入口长凳", *K.box(0.04, 0.405, 0.04), pos=(-1.435, 0.203, 2.815), color="#8f7a5e", material="原木")
S.mesh("bench_entry_leg2", "入口长凳", *K.box(0.04, 0.405, 0.04), pos=(-1.435, 0.203, 2.385), color="#8f7a5e", material="原木")
S.mesh("bench_entry_leg3", "入口长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.965, 0.203, 2.385), color="#8f7a5e", material="原木")
S.mesh("column_left", "结构柱·左", *K.cylinder(0.5, 4.2), pos=(-3.6, 0, 1.8), color="#ddd9d2", material="混凝土", smooth=True)
S.mesh("column_right", "结构柱·右", *K.cylinder(0.5, 4.2), pos=(3.6, 0, 1.8), color="#ddd9d2", material="混凝土", smooth=True)
S.mesh("guide_stand", "导览图立牌", *K.box(0.6, 1.6, 0.08), pos=(-2.6, 0.8, -1.6), color="#3a3a3a", material="金属")
S.mesh("plant_pot", "绿植盆栽", *K.cylinder(0.4, 0.4), pos=(3.2, 0, 2.5), color="#8a8078", material="陶", smooth=True)
S.mesh("plant_foliage", "绿植盆栽", *K.sphere(0.8), pos=(3.2, 0.95, 2.5), color="#4a6a3a", material="布", smooth=True)
S.mesh("sky_win_left_白天", "窗外天光", *K.box(3.4, 3.4, 0.02), pos=(-2.65, 2.1, -3.2), color="#dfe8f0", glow=0.7, material="发光", kind="far")
S.mesh("sky_win_right_白天", "窗外天光", *K.box(3.4, 3.4, 0.02), pos=(2.65, 2.1, -3.2), color="#dfe8f0", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0540e48376400002", "白天", points=[((0, 3.8, 0), "#f4f2ec", 1.68), ((0, 3.6, 2), "#eef0ea", 0.98)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0540e48376400002", "美术馆-门厅", pos=(0, 1.55, -2.2), look_at=(0, 1.35, 2), fov=62, viewpoint="standing", note="站在临街玻璃门内，越过门厅看开展厅的入口与两侧海报")
