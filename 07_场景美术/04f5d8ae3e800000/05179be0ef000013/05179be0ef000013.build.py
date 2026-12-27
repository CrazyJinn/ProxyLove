# 长江大桥 / 长江大桥-护栏段  (Blender 5.2 LTS)
# 开放大场景：近景（桥面、护栏、路灯）是色块；桥塔、斜拉索、对岸楼群、江上货船摆在真实距离上，都是登记件——越远越淡。
# 机位脚下的地面、护栏、江面、斜拉索在它自己的画面平行线处截开：包围盒跨过机位的物件整幅算画内，还会误报立绘安全区。
import math

import bpy, scene_kit as K
from mathutils import Vector

S = K.spot("05179be0ef000013")    # 长江大桥-护栏段
NIGHT, MORNING = "04fb568006c00000", "056ca25e5b400002"

# ── 尺度（米）──  pos = (x, 离地高度, 图纸 y)；x 向东，图纸 y 向下 = 向南；桥面顶是 0，江面在 −30
RIV, LAND = -30.0, -26.0          # 江面、东岸的地面
WALK = 0.15                       # 人行道比车行道高
RAIL, EDGE = 14.5, 15.1           # 人行道护栏、桥面外沿；两者之间是护栏外的检修窄沿
T1, T2 = 56.0, 576.0              # 西桥塔、东桥塔（主跨 520 m）
BANK_E = 836.0                    # 东岸的水线（边跨 260 m）
X_FAR = 46.0                      # 两个机位的画面之前：从这里往东的桥面两个时段共用
CAMS = {NIGHT: ((30.0, 1.65, 13.6), 20.0), MORNING: ((33.0, 3.2, 6.0), -8.0)}     # 站位、朝向偏东向的角度（往 +y 偏是往左）
FWD = {s: (math.cos(math.radians(a)), math.sin(math.radians(a))) for s, (_, a) in CAMS.items()}
ASPHALT, PAVE, IRON = ("#3c4046", "沥青"), ("#a3a19b", "混凝土"), ("#5b6168", "金属")


def ahead_x(sid, y, margin=0.6):
    """这个机位的画面平行线（离机位 margin 米）与「y 处沿桥向的那条线」相交的 x：从这往东，才在这个机位的画面之前。"""
    (cx, _, cy), (fx, fy) = CAMS[sid][0], FWD[sid]
    return cx + (cy - y) * fy / fx + margin / fx


def clip(sid, a, b, margin=0.3):
    """线段 a→b 在这个机位画面之前的那一段（世界坐标）；整段在画面之后返回 None。"""
    (cx, _, cy), (fx, fy) = CAMS[sid][0], FWD[sid]
    da = fx * (a[0] - cx) + fy * (a[2] - cy) - margin
    db = fx * (b[0] - cx) + fy * (b[2] - cy) - margin
    if db <= 0:
        return None
    if da > 0:
        return a, b
    t = da / (da - db)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3)), b


def wb(oid, name, x0, x1, y0, y1, z0, z1, **kw):
    """世界范围的一个盒子 (x0, x1, y0, y1, z0, z1)；高度是离桥面的绝对高度。"""
    return S.mesh(oid, name, *K.box(x1 - x0, z1 - z0, y1 - y0), pos=((x0 + x1) / 2, (z0 + z1) / 2, (y0 + y1) / 2), **kw)


def slab(oid, name, x0, x1, y0, y1, za, zb, t, **kw):
    """一段桥面：顶面在 x0 处高 za、x1 处高 zb（顺着竖曲线走），厚 t。"""
    c = ((x0 + x1) / 2, (za + zb) / 2 - t / 2, (y0 + y1) / 2)
    top = [(x - c[0], y - c[2], h - c[1]) for y in (y0, y1) for x, h in ((x0, za), (x1, zb))]   # (x, y, 高)：Blender 的世界系
    faces = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    return S.mesh(oid, name, [(p[0], p[1], p[2] - t) for p in top] + top, faces, pos=c, **kw)


def deck_z(x):
    """桥面的竖曲线：边跨平，主跨从桥塔处的 0 升到跨中的 +6 再落回。"""
    if x <= T1 or x >= T2:
        return 0.0
    return 6.0 * (1.0 - ((x - (T1 + T2) / 2) / ((T2 - T1) / 2)) ** 2)


def band(y):
    """y 在桥面的哪一块：名字、颜色、材质、顶面高度。"""
    a = abs(y)
    if a > RAIL:
        return "检修窄沿", "#8d8f92", "混凝土", WALK
    if a > 11.5:
        return "桥面人行道", PAVE[0], PAVE[1], WALK
    if a < 0.5:
        return "中央分隔带", "#7d8286", "混凝土", 0.0
    return "六车道桥面", ASPHALT[0], ASPHALT[1], 0.0


def steps(a, b, s):
    """a 到 b 均分成每段不超过 s 的几段，返回全部分点。"""
    n = max(1, math.ceil((b - a) / s - 1e-6))
    return [a + (b - a) * i / n for i in range(n + 1)]


# ── 桥面：双向六车道（每向 3 × 3.5 m）+ 中央分隔带 1 m + 两侧人行道各 3 m，共 29 m 宽 ──
EDGES = sorted(set(steps(-15.1, -14.5, 1.0) + steps(-14.5, -11.5, 0.8) + steps(-11.5, -0.5, 1.0) + [-0.5, 0.5]
                 + steps(0.5, 11.5, 1.0) + steps(11.5, 14.5, 0.8) + steps(14.5, 15.1, 1.0)))     # 每条不到 1 m 宽
for sid, tag in ((NIGHT, "n"), (MORNING, "m")):
    for k, (y0, y1) in enumerate(zip(EDGES, EDGES[1:])):           # 机位脚下的一条条：从它的画面平行线起，只给这个时段
        near_y = min((y0, y1), key=lambda y: FWD[sid][1] * (y - CAMS[sid][0][2]))
        x0 = ahead_x(sid, near_y, 1.1)                             # 1.1 m 外才起：更近的画面里没有，立绘平面的读数也不报
        if x0 < X_FAR - 0.5:
            n, c, m, top = band((y0 + y1) / 2)
            wb(f"near_{tag}{k}", n, x0, X_FAR, y0, y1, -0.3, top, color=c, material=m, scenes=[sid])
SEGS = [(X_FAR, T1), (T1, 196.0), (196.0, 316.0), (316.0, 436.0), (436.0, T2), (T2, BANK_E), (BANK_E, 1000.0)]
BANDS = [(-EDGE, -RAIL), (-RAIL, -11.5), (-11.5, -0.5), (-0.5, 0.5), (0.5, 11.5), (11.5, RAIL), (RAIL, EDGE)]
for j, (xa, xb) in enumerate(SEGS):
    za, zb = deck_z(xa), deck_z(xb)
    if xb <= 196.0:
        for k, (y0, y1) in enumerate(BANDS):
            n, c, m, top = band((y0 + y1) / 2)
            slab(f"deck{j}_{k}", n, xa, xb, y0, y1, za + top, zb + top, 0.3, color=c, material=m)
    else:                                                            # 再远整幅桥面在画面里只是一条带
        slab(f"deck{j}", "六车道桥面", xa, xb, -EDGE, EDGE, za, zb, 0.3, color=ASPHALT[0], material=ASPHALT[1])


def lane_line(oid, x0, x1, y, **kw):
    """车道线：贴着桥面的薄带；离桥面 1.5 cm，远了它和桥面的前后两面也不打架。"""
    slab(oid, "车道分隔线", x0, x1, y - 0.08, y + 0.08, deck_z(x0) + 0.04, deck_z(x1) + 0.04, 0.025, color="#d9d9d2", material="漆", **kw)


LINES = (-11.0, -7.5, -4.0, -0.75, 0.75, 4.0, 7.5, 11.0)
for sid, tag in ((NIGHT, "n"), (MORNING, "m")):
    for k, y in enumerate(LINES):
        lane_line(f"line_near_{tag}{k}", ahead_x(sid, y), X_FAR, y, scenes=[sid])
for j in (0, 1):
    for k, y in enumerate(LINES):
        lane_line(f"line{j}_{k}", *SEGS[j], y)


def median(oid, xa, xb, **kw):
    """中央分隔带：混凝土防撞护栏，上面一道防眩板。"""
    slab(f"{oid}_b", "中央防撞护栏", xa, xb, -0.5, 0.5, deck_z(xa) + 0.95, deck_z(xb) + 0.95, 0.95, color="#9a9c9a", material="混凝土", **kw)
    slab(f"{oid}_g", "防眩板", xa, xb, -0.03, 0.03, deck_z(xa) + 1.75, deck_z(xb) + 1.75, 0.8, color="#3f6b4f", material="塑", **kw)


for sid, tag in ((NIGHT, "n"), (MORNING, "m")):
    median(f"median_near_{tag}", ahead_x(sid, 0.0), X_FAR, scenes=[sid])
for j in range(6):
    median(f"median{j}", *SEGS[j])


# ── 人行道护栏：立柱 + 扶手管 + 两道横杆。透空——站在这边看得见护栏外脚下的江面，桥有多高才看得出来 ──
def rail_bay(oid, x0, x1, y, post=True, **kw):
    """post=False 的一跨只有横杆：机位脚边四米内不立柱，否则立柱粗粗一根正压在立绘站的地方。"""
    if post:
        wb(f"{oid}_p", "人行道护栏", x0 - 0.06, x0 + 0.06, y - 0.06, y + 0.06, WALK, WALK + 1.25, color=IRON[0], material=IRON[1], **kw)
    wb(f"{oid}_t", "人行道护栏", x0, x1, y - 0.07, y + 0.07, WALK + 1.17, WALK + 1.25, color=IRON[0], material=IRON[1], **kw)
    for n, h in enumerate((0.45, 0.85)):
        wb(f"{oid}_r{n}", "人行道护栏", x0, x1, y - 0.025, y + 0.025, WALK + h, WALK + h + 0.05, color=IRON[0], material=IRON[1], **kw)


for sid, tag in ((NIGHT, "n"), (MORNING, "m")):
    (cx, _, cy), (fx, fy) = CAMS[sid][0], FWD[sid]
    for s, y in (("s", RAIL), ("n", -RAIL)):
        x, k = ahead_x(sid, y, 0.8), 0
        while x < X_FAR - 0.3:
            depth = fx * (x - cx) + fy * (y - cy)
            rail_bay(f"rail_{tag}{s}{k}", x, min(x + 2.4, X_FAR), y, post=depth >= 5.0, scenes=[sid])
            x, k = x + 2.4, k + 1
for s, y in (("s", RAIL), ("n", -RAIL)):
    for j, (xa, xb) in enumerate(((X_FAR, T1), (T1, 150.0), (150.0, 260.0))):
        for n, (h, t, w) in enumerate(((1.17, 0.08, 0.14), (0.85, 0.05, 0.05), (0.45, 0.05, 0.05))):
            slab(f"rail_{s}{j}_{n}", "人行道护栏", xa, xb, y - w / 2, y + w / 2, deck_z(xa) + WALK + h + t, deck_z(xb) + WALK + h + t, t,
                 color=IRON[0], material=IRON[1])
        wb(f"rail_{s}{j}_p", "人行道护栏", xa - 0.06, xa + 0.06, y - 0.06, y + 0.06, deck_z(xa) + WALK, deck_z(xa) + WALK + 1.25,
           color=IRON[0], material=IRON[1])


# ── 桥面路灯：12 m 灯杆立在人行道内侧，挑臂伸向车行道；两侧交错，每 36 m 一根 ──
LAMPS = [(x, -12.2) for x in (20.0, 56.0, 92.0, 128.0, 164.0, 200.0, 236.0)] + \
        [(x, 12.2) for x in (38.0, 74.0, 110.0, 146.0, 182.0, 218.0, 254.0)]
for k, (x, y) in enumerate(LAMPS):
    z0, a = deck_z(x) + WALK, (-1.0 if y > 0 else 1.0)             # 挑臂朝桥的中线
    wb(f"lamp{k}_p", "桥面路灯", x - 0.15, x + 0.15, y - 0.15, y + 0.15, z0, z0 + 12.0, color="#454a50", material="金属")
    wb(f"lamp{k}_a", "桥面路灯", x - 0.06, x + 0.06, min(y, y + a * 2.6), max(y, y + a * 2.6), z0 + 11.75, z0 + 11.9,
       color="#454a50", material="金属")
    wb(f"lamp{k}_h", "路灯灯头", x - 0.45, x + 0.45, y + a * 2.6 - 0.25, y + a * 2.6 + 0.25, z0 + 11.5, z0 + 11.78,
       color="#c9d2da", material="金属")
    wb(f"lamp{k}_l", "路灯灯头", x - 0.5, x + 0.5, y + a * 2.6 - 0.3, y + a * 2.6 + 0.3, z0 + 11.4, z0 + 11.8,
       color="#e6eef6", material="发光", glow=1.8, scenes=[NIGHT])


# ── 桥塔与斜拉索：H 形桥塔，塔柱在桥面两侧，索从塔顶附近扇形收向桥面两侧的锚固点 ──
TOWER = {NIGHT: ("#45505f", "发光", 1.0), MORNING: ("#a9adb2", "混凝土", 1.0)}     # 夜里泛光，清晨是混凝土
CABLE = {NIGHT: ("#c9d6e4", "发光", 0.7), MORNING: ("#d5d9dd", "金属", 1.0)}       # 夜里索上的灯亮着


def tower(tx, tag, name):
    for sy, side in ((-1, "n"), (1, "s")):
        for sid, (c, m, g) in TOWER.items():
            wb(f"tower_{tag}_{side}_{sid[-4:]}", name, tx - 1.8, tx + 1.8, sy * 16.8 - 2.0, sy * 16.8 + 2.0, RIV, 102.0,
               color=c, material=m, glow=g, scenes=[sid])
    for k, (z0, z1) in enumerate(((-12.0, -8.0), (22.0, 25.0), (95.0, 98.0))):
        for sid, (c, m, g) in TOWER.items():
            wb(f"beam_{tag}_{k}_{sid[-4:]}", name + "横梁", tx - 1.5, tx + 1.5, -18.8, 18.8, z0, z1, color=c, material=m, glow=g, scenes=[sid])


def stay(oid, a, b, sid, color, material, glow=1.0, dia=0.14):
    """斜拉索 a→b 的细圆柱，端点写成 (x, 离地高度, 图纸 y)。它绕任意方向倾斜，登记层的 rot 只能绕竖直轴，所以用 bpy 建再登记。"""
    seg = clip(sid, a, b)
    if seg is None:
        return
    a, b = (Vector((p[0], p[2], p[1])) for p in seg)                 # bpy 的接口吃世界坐标 (x, 图纸 y, 高度)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=dia / 2, depth=d.length, location=(a + b) / 2)
    ob = bpy.context.active_object
    ob.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    K.register(ob, "斜拉索", oid=oid, spot_id=S.hexid, color=color, material=material, scenes=[sid], glow=glow)


def stays(tx, tag, n_e, n_w, dia):
    for sy, side in ((-1, "n"), (1, "s")):
        for sgn, hand, n in ((1, "e", n_e), (-1, "w", n_w)):
            for i in range(1, n + 1):
                for sid, (c, m, g) in CABLE.items():
                    stay(f"stay_{tag}_{side}{hand}{i}", (tx + sgn * 20.0 * i, 0.6, 14.85 * sy), (tx, 26.0 + 5.4 * i, 16.0 * sy),
                         sid, c, m, g, dia)


tower(T1, "w", "桥塔")
stays(T1, "w", 11, 9, 0.3)      # 索画粗一点：细了露出面积不到色块对照的门槛，提示词里就点不到它
tower(T2, "e", "远处桥塔")
stays(T2, "e", 9, 9, 0.7)


# ── 江面：脚下的一条 + 画面里左右各一大块（近边平行于画面）。夜里黑沉沉，清晨浮着染成淡金的雾 ──
RIVER = {NIGHT: ("#0c1724", 1.0), MORNING: ("#c2b49a", 0.9)}
for sid, (c, g) in RIVER.items():
    wb(f"river_near_{sid[-4:]}", "江面", 31.0, 150.0 if sid == NIGHT else 76.0, EDGE, 430.0, RIV + 0.02, RIV + 0.04,
       color=c, material="发光", glow=g, scenes=[sid])
    (cx, _, cy), (fx, fy), d = CAMS[sid][0], FWD[sid], 60.0 + 1700.0
    for hand, u in (("r", 1250.0), ("l", -1250.0)):
        S.mesh(f"river_far_{hand}_{sid[-4:]}", "江面", *K.box(2500.0, 0.02, 3400.0),
               pos=(cx + fx * d - fy * u, RIV + 0.05, cy + fy * d + fx * u), rot=90.0 + CAMS[sid][1],
               color=c, material="发光", glow=g, scenes=[sid])


# ── 对岸：东岸水线在 836 m 外，楼群 60–260 m 高——隔着一公里看只剩一道剪影；夜里江边一线暗红的灯火 ──
SKYLINE = [(-1150, 140, 70), (-990, 120, 150), (-850, 170, 90), (-700, 130, 230), (-560, 160, 120), (-420, 190, 70),
           (-290, 130, 180), (-150, 150, 260), (-75, 90, 110), (75, 90, 140), (160, 140, 210), (300, 170, 95),
           (450, 130, 170), (590, 160, 60), (740, 180, 200), (900, 140, 130), (1050, 160, 80), (1200, 130, 150)]   # (y 中心, 宽, 高)
BANK = {NIGHT: ("#141c28", 1.0), MORNING: ("#b9c4cd", 1.0)}
for k, (yc, w, h) in enumerate(SKYLINE):
    for sid, (c, g) in BANK.items():
        wb(f"bank{k}_{sid[-4:]}", "对岸楼群", BANK_E, BANK_E + 90.0, yc - w / 2, yc + w / 2, LAND, LAND + h,
           color=c, material="发光", glow=g, scenes=[sid])
    if k % 2 == 0:
        wb(f"win{k}", "对岸楼群窗灯", BANK_E - 1.0, BANK_E + 1.0, yc - w * 0.35, yc + w * 0.35, LAND + h * 0.35, LAND + h * 0.6,
           color="#e0a878", material="发光", glow=1.0, scenes=[NIGHT])
for k, (y0, y1) in enumerate(((-1250.0, -30.0), (30.0, 1300.0))):
    wb(f"quay{k}", "对岸城市灯火", BANK_E - 3.0, BANK_E + 1.0, y0, y1, LAND - 4.0, LAND + 10.0,
       color="#c8503a", material="发光", glow=1.3, scenes=[NIGHT])
    wb(f"mist{k}", "江面晨雾", BANK_E - 40.0, BANK_E + 5.0, y0, y1, RIV, RIV + 20.0,
       color="#d9dad3", material="发光", glow=0.9, scenes=[MORNING])
wb("hill_s", "远处江雾里的山影", 20.0, 3600.0, 3180.0, 3300.0, RIV, 150.0, color="#c4cdd4", material="发光", glow=0.9, scenes=[MORNING])
wb("hill_n", "远处江雾里的山影", 1700.0, 3800.0, -3300.0, -3180.0, RIV, 150.0, color="#c4cdd4", material="发光", glow=0.9, scenes=[MORNING])

# 江上的货船：百米长的船在几百米外只是小小的一条，江面有多宽靠它量出来
HULL = {NIGHT: ("#0a0f16", 1.0), MORNING: ("#6f7378", 1.0)}
for k, (x, y) in enumerate(((520.0, 560.0), (1150.0, 900.0), (1500.0, -900.0))):
    for sid, (c, g) in HULL.items():
        wb(f"ship{k}_hull_{sid[-4:]}", "江上货船", x - 60.0, x + 60.0, y - 8.0, y + 8.0, RIV, RIV + 6.0, color=c, material="发光", glow=g, scenes=[sid])
        wb(f"ship{k}_cab_{sid[-4:]}", "江上货船", x + 30.0, x + 55.0, y - 6.5, y + 6.5, RIV + 6.0, RIV + 20.0,
           color=c, material="发光", glow=g, scenes=[sid])
    wb(f"ship{k}_lit", "货船灯火", x + 32.0, x + 53.0, y - 6.6, y - 6.0, RIV + 8.0, RIV + 18.0, color="#f0c070", material="发光", glow=1.5, scenes=[NIGHT])


# ── 马拉松（只有清晨）：隔离铁马与橙白彩旗顺着赛道两侧排开，远处是成片的跑者小剪影 ──
def fence_bay(oid, x0, x1, y, **kw):
    """一跨隔离铁马：立柱 + 两道横管。"""
    wb(f"{oid}_p", "隔离铁马", x0 - 0.04, x0 + 0.04, y - 0.04, y + 0.04, 0.0, 1.1, color="#8a9096", material="金属", **kw)
    for n, h in enumerate((0.55, 1.05)):
        wb(f"{oid}_r{n}", "隔离铁马", x0, x1, y - 0.025, y + 0.025, h, h + 0.05, color="#8a9096", material="金属", **kw)


for s, y in (("s", 11.2), ("n", -11.2)):
    x, k = ahead_x(MORNING, y, 0.8), 0
    while x < 70.0:
        fence_bay(f"fence_{s}{k}", x, min(x + 2.5, 70.0), y, scenes=[MORNING])
        x, k = x + 2.5, k + 1
    for n, h in enumerate((0.55, 1.05)):
        slab(f"fence_{s}_far{n}", "隔离铁马", 70.0, 250.0, y - 0.03, y + 0.03, deck_z(70.0) + h, deck_z(250.0) + h, 0.05,
             color="#8a9096", material="金属", scenes=[MORNING])
    wb(f"flag_{s}", "橙白彩旗", ahead_x(MORNING, y, 1.0), 70.0, y - 0.02, y + 0.02, 2.3, 2.6, color="#e8702a", material="布", scenes=[MORNING])
    slab(f"flag_{s}_far", "橙白彩旗", 70.0, 250.0, y - 0.02, y + 0.02, deck_z(70.0) + 2.3, deck_z(250.0) + 2.3, 0.3,
         color="#e8702a", material="布", scenes=[MORNING])
wb("sign_p", "里程牌", 109.9, 110.1, 9.9, 10.1, 0.0, 3.2, color="#8a9096", material="金属", scenes=[MORNING])
wb("sign_b", "里程牌", 109.9, 110.1, 8.8, 11.4, 1.8, 3.2, color="#2f5fa8", material="漆", scenes=[MORNING])
# 跑者只在 130 m 外、散成小点：近了成排的方块会被画成柱子，人还会落进立绘站的地方
RUNNERS = [(130.0 + 6.0 * k, (-1.0) ** k * (1.5 + 2.2 * ((k * 7) % 5))) for k in range(21)]
for k, (x, y) in enumerate(RUNNERS):
    wb(f"runner{k}", "远处跑者剪影", x - 0.25, x + 0.25, y - 0.15, y + 0.15, deck_z(x), deck_z(x) + 1.7, color="#5f6873", material="布", scenes=[MORNING])


# ── 灯与机位（每个 Scene 一组）──
lamp_pts = [((x, deck_z(x) + WALK + 11.2, y + (-2.3 if y > 0 else 2.3)), "#dfe9f2", 55.0) for x, y in LAMPS if x <= 130.0]
K.lights(S.hexid, NIGHT, "夜晚", points=lamp_pts, ambient=("#1c2735", 0.42))
K.lights(S.hexid, MORNING, "清晨", points=[((60.0, 16.0, 6.0), "#ffe4c0", 45.0), ((120.0, 18.0, -4.0), "#ffe4c0", 55.0),
                                          ((200.0, 22.0, 0.0), "#ffe9c8", 70.0), ((T1, 30.0, 0.0), "#ffe9c8", 160.0)],
         ambient=("#cfd0c6", 0.4))
NOTE = {NIGHT: "站在南侧人行道、护栏里侧不到一米，朝东偏南斜看：左手是透空的护栏和护栏外的检修窄沿，栏外是三十米下的宽阔江面，"
               "对岸灯火压在地平线上；右手是空着的六车道桥面，桥塔在前方二十几米拔起，斜拉索从画面顶上收下来",
        MORNING: "高视点站在赛道上，斜望桥面最高点：双向六车道宽的赛道从脚下铺向远处，两侧隔离铁马与橙白彩旗一路排开，"
                 "前方二十几米的桥塔两根塔柱分在画面两侧，斜拉索从头顶收向远方，更远处是东岸的桥塔；两侧护栏外是浮着金雾的江面，对岸楼群远成一道剪影"}
for sid, name, pitch in ((NIGHT, "长江大桥-护栏段", 11.0), (MORNING, "长江大桥-护栏段-清晨", 7.0)):
    (cx, cz, cy), (fx, fy) = CAMS[sid][0], FWD[sid]
    K.camera(S.hexid, sid, name, pos=(cx, cz, cy),
             look_at=(cx + 30.0 * fx, cz - 30.0 * math.tan(math.radians(pitch)), cy + 30.0 * fy), fov=60,
             viewpoint="high" if cz > 1.7 else "standing", note=NOTE[sid])
