# 电影院 / 电影院-门口  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("0556573b87800000")    # 电影院-门口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
# 门厅北墙 y=0.15，墙上是影厅通道口（x -1.6~1.6），通道另一头是闭合的影厅入口双开门
# 三台闸机一字排开，中间留出两条 1 m 宽的通道；离身后的影厅通道口 0.35 m，不堵在洞里
for i, gx in enumerate((-1.4, 0, 1.4)):
    S.mesh(f"ticket_gate_{i}", "检票闸机", *K.box(0.4, 1, 0.4), pos=(gx, 0.5, -0.4), color="#2b2b33", material="金属")
    S.mesh(f"gate_indicator_{i}", "闸机感应灯", *K.box(0.3, 0.08, 0.3), pos=(gx, 1.04, -0.4), color="#5ce0a0", glow=0.8, material="发光")
# 西侧：卖品柜台、取票机、引导牌与等候长凳沿北墙排开
S.mesh("concession_counter", "卖品柜台", *K.box(0.7, 1.1, 1.6), pos=(-3.65, 0.55, -0.9), color="#7a2e35", material="原木")
S.mesh("popcorn_machine", "爆米花机", *K.box(0.6, 0.7, 0.5), pos=(-3.65, 1.45, -0.4), color="#f0c860", material="玻璃")
S.mesh("popcorn_machine_top", "爆米花机", *K.box(0.64, 0.12, 0.54), pos=(-3.65, 1.86, -0.4), color="#c8322b", material="金属")
S.mesh("soda_fountain", "饮料机", *K.box(0.55, 0.6, 0.45), pos=(-3.65, 1.4, -0.95), color="#b0b4bc", material="金属")
S.mesh("counter_vitrine", "柜台玻璃陈列柜", *K.box(0.65, 0.4, 0.5), pos=(-3.65, 1.3, -1.45), color="#d0d8e0", material="玻璃")
S.mesh("ticket_kiosk", "自助取票机", *K.box(0.7, 1.9, 1.1), pos=(-5.3, 0.95, -0.65), color="#1f1f26", material="金属")
S.mesh("guide_sign", "立式引导牌", *K.box(0.5, 1.8, 0.06), pos=(-5.3, 0.9, -1.75), color="#2b2b33", material="金属")
S.mesh("lobby_bench_top", "等候长凳", *K.box(1.4, 0.045, 0.45), pos=(-2.55, 0.427, -0.25), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg0", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-3.215, 0.203, -0.06), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg1", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-1.885, 0.203, -0.06), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg2", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-1.885, 0.203, -0.44), color="#8f7a5e", material="原木")
S.mesh("lobby_bench_leg3", "等候长凳", *K.box(0.04, 0.405, 0.04), pos=(-3.215, 0.203, -0.44), color="#8f7a5e", material="原木")
# 北墙海报灯箱：通道口两侧各一，再沿墙向东西两端成排
S.mesh("poster_left", "海报灯箱·左", *K.box(1.5, 2.4, 0.02), pos=(-2.75, 1.7, 0.14), color="#c9d4e0", material="玻璃")
S.mesh("poster_right", "海报灯箱·右", *K.box(1.5, 2.4, 0.02), pos=(2.75, 1.7, 0.14), color="#c9d4e0", material="玻璃")
for i, px in enumerate((-16.0, -13.0, -9.1, 9.1, 13.0, 16.0)):
    S.mesh(f"poster_wall_{i}", "海报灯箱", *K.box(1.5, 2.4, 0.02), pos=(px, 1.7, 0.14), color="#c9d4e0", material="玻璃")
S.mesh("passage_lightbox", "通道口上方灯箱", *K.box(1.6, 0.5, 0.02), pos=(0, 3.15, 0.14), color="#f4f6fa", glow=0.8, material="发光")
# 排队导流栏：两条纵列，夹出通向闸机的队伍
S.mesh("queue_post_l1", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(-1.6, 0, -1.1), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_post_l2", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(-1.6, 0, -2.6), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_belt_l", "排队导流栏", *K.box(0.05, 0.05, 1.5), pos=(-1.6, 0.88, -1.85), color="#c8322b", material="布")
S.mesh("queue_post_r1", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(1.6, 0, -1.1), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_post_r2", "排队导流栏", *K.cylinder(0.06, 0.95), pos=(1.6, 0, -2.6), color="#c8ccd0", material="镀铬", smooth=True)
S.mesh("queue_belt_r", "排队导流栏", *K.box(0.05, 0.05, 1.5), pos=(1.6, 0.88, -1.85), color="#c8322b", material="布")
# 天花灯箱成排沿东西向铺开，向远处收
for i, lx in enumerate((-12.5, -7.5, -2.5, 2.5, 7.5, 12.5)):
    S.mesh(f"ceiling_lightbox_{i}", "门厅灯箱吊顶", *K.box(4.4, 0.12, 1.4), pos=(lx, 3.5, -1.1), color="#f4f6fa", glow=0.6, material="发光")

# ── 灯与机位（每个 Scene 一组）──
# 末两盏在影厅通道里：通道没有 Spot，机位正对通道口，从这侧补灯
K.lights(S.hexid, "0556573b8d800000", "白天", points=[((0, 3.3, -2.6), "#ffffff", 1.68), ((0, 3.1, -0.4), "#eaf2ff", 1.12), ((-7, 3.3, -2.5), "#ffffff", 1.1), ((-0.8, 2.4, 1.3), "#eaf2ff", 0.6), ((0.8, 2.4, 1.3), "#eaf2ff", 0.6)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0556573b8d800000", "电影院-门口", pos=(1.0, 1.55, -4.7), look_at=(-1.7, 1.25, 0.9), fov=58, viewpoint="standing", note="站在入口玻璃门内东侧，斜向西北越过排队导流栏与检票闸机看向影厅通道口，通道尽头是闭合的影厅入口双开门；左侧卖品柜台、取票机与等候长凳沿北墙排开，天花灯箱成排向远处收")
