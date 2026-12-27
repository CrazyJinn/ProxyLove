# 南滨路 / 南滨路-江边树下  (Blender 5.2 LTS)
# 家具口径：江边树下的市政歇脚点——坐具只有树下一张木条铁脚长椅（防腐木条的座面与靠背、黑铁侧架带扶手），
#           树根围一圈树池石沿；主材是木条、黑铁、石，跟滨江步道的岸边长椅同一套。
import bpy, scene_kit as K

S = K.spot("05756117b2000000")    # 南滨路-江边树下

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("tree_trunk", "临江大树树干", *K.cylinder(0.6, 3.2), pos=(149.6, 0, 3.6), color="#5a4a3c", material="原木", smooth=True)
S.mesh("tree_planter", "树池石沿", *K.cylinder(2.6, 0.42), pos=(149.6, 0, 3.6), color="#8f8a82", material="石", smooth=True)
S.mesh("tree_canopy", "临江大树树冠", *K.sphere(7.2), pos=(149.6, 5.5, 3.6), color="#4e6b45", smooth=True)
S.mesh("tree_canopy_b", "临江大树树冠", *K.sphere(5.2), pos=(152, 5, 0.8), color="#53704a", smooth=True)
S.mesh("tree_canopy_c", "临江大树树冠", *K.sphere(5), pos=(147.4, 5.2, 2.2), color="#4a6643", smooth=True)


def bench(tag, cx, cy, facing):
    """木条铁脚长椅：座板 1.8×0.5、顶面 0.45，靠背顶 0.83，两端黑铁侧架（前腿通到扶手、后腿托着靠背）。
    facing 是人坐下后面朝的方向（'+y' / '-y' / '+x' / '-x'），靠背在背后；部件全部同名，check 按一件算。"""
    L, D = 1.8, 0.5
    along_x = facing in ("+y", "-y")           # 面朝 ±y 时长边沿 x，否则沿 y
    sign = 1 if facing in ("+y", "+x") else -1
    wood, iron = ("#7d5f43", "原木"), ("#4d5154", "金属")

    def P(d_along, d_front, h):                # d_along 沿长边；d_front 以面朝方向为正
        return (cx + d_along, h, cy + sign * d_front) if along_x else (cx + sign * d_front, h, cy + d_along)

    def sz(w_along, h, d_front):
        return K.box(w_along, h, d_front) if along_x else K.box(d_front, h, w_along)

    S.mesh(f"{tag}_seat", "木条铁脚长椅", *sz(L, 0.045, D), pos=P(0, 0, 0.4275), color=wood[0], material=wood[1])
    S.mesh(f"{tag}_back", "木条铁脚长椅", *sz(L, 0.40, 0.05), pos=P(0, -(D / 2 - 0.02), 0.63), color=wood[0], material=wood[1])
    for i, s in enumerate((-1, 1)):
        e = s * (L / 2 - 0.08)
        S.mesh(f"{tag}_leg_front{i}", "木条铁脚长椅", *sz(0.05, 0.68, 0.05), pos=P(e, D / 2 - 0.06, 0.34), color=iron[0], material=iron[1])
        S.mesh(f"{tag}_leg_back{i}", "木条铁脚长椅", *sz(0.05, 0.86, 0.05), pos=P(e, -(D / 2 - 0.06), 0.43), color=iron[0], material=iron[1])
        S.mesh(f"{tag}_arm{i}", "木条铁脚长椅", *sz(0.05, 0.04, D - 0.1), pos=P(e, 0, 0.66), color=iron[0], material=iron[1])


bench("bench_tree", 150.8, 1.9, "+y")          # 树下唯一一条长椅：紧挨树池、面朝江面
S.mesh("railing_near", "临江护栏·左段", *K.box(8.2, 1.1, 0.18), pos=(144.6, 0.55, 5.4), color="#4d5154", material="金属")
S.mesh("railing_mid", "临江护栏·中段", *K.box(4.6, 1.1, 0.18), pos=(151, 0.55, 5.4), color="#4d5154", material="金属")
S.mesh("railing_far", "临江护栏·右段", *K.box(8.2, 1.1, 0.18), pos=(157.4, 0.55, 5.4), color="#4d5154", material="金属")
S.mesh("river", "江面", *K.box(140, 0.08, 56.45), pos=(151, 0.04, 33.775), color="#8fa6b4", material="塑")
S.mesh("far_bank_a", "对岸楼群", *K.box(30, 5, 8), pos=(111, 2.5, 68), color="#b7c4ce", material="漆")
S.mesh("far_bank_b", "对岸楼群", *K.box(32, 6, 8), pos=(145, 3, 68), color="#b0bfca", material="漆")
S.mesh("far_bank_c", "对岸楼群", *K.box(38, 4, 8), pos=(182, 2, 68), color="#bcc8d1", material="漆")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05756117b2000001", "白天", points=[((155.5, 7.5, -2.5), "#fff4dc", 6), ((151.6, 2.5, 7), "#d8e6f2", 2)], ambient=("#cfe4f6", 0.42))
K.camera(S.hexid, "05756117b2000001", "南滨路-江边树下", pos=(151.6, 1.5, -4.2), look_at=(151.6, 1, 1.5), fov=60, viewpoint="standing", note="站在步道一侧望向江面：大树在正前方偏左，树池前一条木条铁脚长椅面朝江面，树冠罩到画面正中，护栏外是江面与对岸")
