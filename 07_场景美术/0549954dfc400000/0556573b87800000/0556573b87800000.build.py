# 电影院 / 电影院-门口  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0556573b87800000")    # 电影院-门口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("ticket_gate", "检票闸机", *K.box(3.2, 1, 0.4), pos=(0, 0.5, 2.45), color="#2b2b33", material="金属")
S.mesh("gate_indicator", "闸机感应灯", *K.box(3, 0.08, 0.3), pos=(0, 1.04, 2.45), color="#5ce0a0", glow=0.8, material="发光")
S.mesh("concession_counter", "卖品柜台", *K.box(0.7, 1.1, 1.6), pos=(-3.65, 0.55, 1.7), color="#7a2e35", material="原木")
S.mesh("popcorn_machine", "爆米花机", *K.box(0.6, 0.7, 0.5), pos=(-3.65, 1.45, 2.2), color="#f0c860", material="玻璃")
S.mesh("popcorn_machine_top", "爆米花机", *K.box(0.64, 0.12, 0.54), pos=(-3.65, 1.86, 2.2), color="#c8322b", material="金属")
S.mesh("soda_fountain", "饮料机", *K.box(0.55, 0.6, 0.45), pos=(-3.65, 1.4, 1.65), color="#b0b4bc", material="金属")
S.mesh("counter_vitrine", "柜台玻璃陈列柜", *K.box(0.65, 0.4, 0.5), pos=(-3.65, 1.3, 1.15), color="#d0d8e0", material="玻璃")
S.mesh("ticket_kiosk", "自助取票机", *K.box(0.7, 1.9, 1.1), pos=(3.65, 0.95, 1.95), color="#1f1f26", material="金属")
S.mesh("guide_sign", "立式引导牌", *K.box(0.5, 1.8, 0.06), pos=(3.72, 0.9, 0.9), color="#2b2b33", material="金属")
S.mesh("poster_left", "海报灯箱·左", *K.box(1.5, 2.4, 0.02), pos=(-2.75, 1.7, 2.74), color="#c9d4e0", material="玻璃")
S.mesh("poster_right", "海报灯箱·右", *K.box(1.5, 2.4, 0.02), pos=(2.75, 1.7, 2.74), color="#c9d4e0", material="玻璃")
S.mesh("lobby_bench_top", "等候长凳", *K.box(1.4, 0.045, 0.45), pos=(-2.75, 0.427, 2.35), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg0", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-3.415, 0.203, 2.54), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg1", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.085, 0.203, 2.54), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg2", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-2.085, 0.203, 2.16), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg3", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-3.415, 0.203, 2.16), color="#8f7a5e", material="原木")
S.mesh("queue_post_l1", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(-1.6, 0, 1.5), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_post_l2", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(-1.6, 0, 0), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_belt_l", "排队导流栏", *K.box(0.05, 0.05, 1.5), pos=(-1.6, 0.88, 0.75), color="#c8322b", material="布")
S.mesh("queue_post_r1", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(1.6, 0, 1.5), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_post_r2", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(1.6, 0, 0), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_belt_r", "排队导流栏", *K.box(0.05, 0.05, 1.5), pos=(1.6, 0.88, 0.75), color="#c8322b", material="布")
S.mesh("ceiling_lightbox", "门厅灯箱吊顶", *K.box(5, 0.12, 1.6), pos=(0, 3.5, 1.5), color="#f4f6fa", glow=0.6, material="发光")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0556573b8d800000", "白天", points=[((0, 3.3, 0), "#ffffff", 1.68), ((0, 3.1, 2.2), "#eaf2ff", 1.12)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0556573b8d800000", "电影院-门口", pos=(0, 1.55, -2.3), look_at=(0, 1.35, 2), fov=66, viewpoint="standing", note="站在影城入口玻璃门内，越过排队导流栏与检票闸机看向影厅通道口")
