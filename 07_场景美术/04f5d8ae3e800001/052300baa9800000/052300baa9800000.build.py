# 八楼出租屋 / 卧室  (Blender 5.2 LTS)
import bpy, math, scene_kit as K

S = K.spot("052300baa9800000")    # 卧室
# 家具口径：出租屋的旧货——床品是冷灰布艺，床头小板凳与电脑桌是旧原木；电竞椅是屋里唯一像样的东西，
#           黑皮面配红色头枕腰靠与一圈红边，脚是金属五爪

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("bed", "单人床", *K.box(1, 0.5, 2), pos=(-1.3, 0.25, 2.2), color="#3d4854", material="布艺")
S.mesh("duvet", "深色薄被", *K.box(0.96, 0.12, 1.35), pos=(-1.3, 0.56, 1.9), color="#56606c", material="布艺")
S.mesh("pillow", "枕头", *K.box(0.62, 0.14, 0.38), pos=(-1.3, 0.57, 2.95), color="#b9bcc2", material="布艺")
S.mesh("stool_top", "床头小板凳", *K.box(0.34, 0.045, 0.32), pos=(-0.68, 0.378, 3.02), color="#7a6a52", material="原木")
S.mesh("stool_leg0", "床头小板凳", *K.box(0.04, 0.355, 0.04), pos=(-0.815, 0.178, 3.145), color="#7a6a52", material="原木")
S.mesh("stool_leg1", "床头小板凳", *K.box(0.04, 0.355, 0.04), pos=(-0.545, 0.178, 3.145), color="#7a6a52", material="原木")
S.mesh("stool_leg2", "床头小板凳", *K.box(0.04, 0.355, 0.04), pos=(-0.545, 0.178, 2.895), color="#7a6a52", material="原木")
S.mesh("stool_leg3", "床头小板凳", *K.box(0.04, 0.355, 0.04), pos=(-0.815, 0.178, 2.895), color="#7a6a52", material="原木")
S.mesh("desk", "旧电脑桌", *K.box(1.2, 0.75, 0.6), pos=(1.2, 0.375, 2.9), color="#7a5c3e", material="原木")


# ── 电竞椅：五爪脚轮、桶形座面、向前包的护翼、盾形高靠背、红边、头枕、腰靠。软包件加倒角，轮廓不走方角 ──
_CX, _CY, _TH = 1.12, 2.2, 180                      # 五爪轴心的图纸坐标与椅子朝向（正对显示器）
_CT, _ST = math.cos(math.radians(_TH)), math.sin(math.radians(_TH))
_BLACK, _RED, _METAL, _PLASTIC = "#2a2d33", "#c8322b", "#3a3d42", "#1c1e22"
_TILT = -12                                         # 靠背、头枕、腰靠的后倾角


def _cp(lx, h, lz):
    """椅内坐标（右 lx、离地高 h、后 lz）→ 图纸 pos。"""
    return (_CX + lx * _CT - lz * _ST, h, _CY + lx * _ST + lz * _CT)


def _plate(poly, t):
    """逆时针轮廓 poly=[(x, y)]（物件自己的 x 右、y 进深）沿高度方向拉伸厚 t，中心在原点。"""
    n = len(poly)
    return ([(x, y, z) for z in (-t / 2, t / 2) for x, y in poly],
            [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
            + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])


def _oval(a, b, n=3.4, k=48, widen=0.0):
    """超椭圆轮廓：n=2 是椭圆，越大越方；widen 让 +y 一端按这个比例变宽。"""
    out = []
    for i in range(k):
        c, s = math.cos(2 * math.pi * i / k), math.sin(2 * math.pi * i / k)
        out.append((a * math.copysign(abs(c) ** (2 / n), c) * (1 + widen * s),
                    b * math.copysign(abs(s) ** (2 / n), s)))
    return out


def _shield(h, a_top, a_bot, n=3.2, k=64):
    """靠背轮廓：肩宽、腰收、顶收圆的盾形（x 右、y 上，逆时针）。"""
    out = []
    for i in range(k):
        c, s = math.cos(2 * math.pi * i / k), math.sin(2 * math.pi * i / k)
        y = math.copysign(abs(s) ** (2 / n), s)
        a = a_bot + (a_top - a_bot) * (0.5 + 0.5 * math.tanh(y / 0.25))
        out.append((a * math.copysign(abs(c) ** (2 / n), c), h * y))
    return out


def _round(poly, r, k=6):
    """把逆时针多边形的每个角用半径 r 的圆弧替掉。"""
    out = []
    for i, p in enumerate(poly):
        qa, qb = poly[i - 1], poly[(i + 1) % len(poly)]
        ua, ub = (qa[0] - p[0], qa[1] - p[1]), (qb[0] - p[0], qb[1] - p[1])
        la, lb = math.hypot(*ua), math.hypot(*ub)
        ua, ub = (ua[0] / la, ua[1] / la), (ub[0] / lb, ub[1] / lb)
        ang = math.acos(max(-1.0, min(1.0, ua[0] * ub[0] + ua[1] * ub[1])))
        if ang < 1e-6 or math.pi - ang < 1e-4:
            out.append(p)
            continue
        d = min(r / math.tan(ang / 2), 0.45 * la, 0.45 * lb)
        rr = d * math.tan(ang / 2)
        t1 = (p[0] + ua[0] * d, p[1] + ua[1] * d)
        t2 = (p[0] + ub[0] * d, p[1] + ub[1] * d)
        m = (ua[0] + ub[0], ua[1] + ub[1])
        lm = math.hypot(*m)
        c = (p[0] + m[0] / lm * rr / math.sin(ang / 2), p[1] + m[1] / lm * rr / math.sin(ang / 2))
        a1 = math.atan2(t1[1] - c[1], t1[0] - c[0])
        da = (math.atan2(t2[1] - c[1], t2[0] - c[0]) - a1 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + rr * math.cos(a1 + da * j / k), c[1] + rr * math.sin(a1 + da * j / k)) for j in range(k + 1)]
    return out


for _j in range(5):                                 # 五爪与脚轮
    _a = math.radians(72 * _j)
    S.mesh(f"chair_arm{_j}", "电竞椅", *K.box(0.05, 0.045, 0.27),
           pos=_cp(0.15 * math.sin(_a), 0.075, -0.15 * math.cos(_a)), rot=_TH + 72 * _j, color=_METAL, material="金属")
    S.mesh(f"chair_caster{_j}", "电竞椅", *K.cylinder(0.055, 0.06),
           pos=_cp(0.285 * math.sin(_a), 0, -0.285 * math.cos(_a)), color=_PLASTIC, material="塑", smooth=True)
    S.bevel(f"chair_arm{_j}", 0.008, 2)
S.mesh("chair_lift", "电竞椅", *K.cylinder(0.05, 0.17), pos=_cp(0, 0.09, 0), color=_METAL, material="金属", smooth=True)
S.mesh("chair_sleeve", "电竞椅", *K.cylinder(0.07, 0.08), pos=_cp(0, 0.09, 0), color=_PLASTIC, material="塑", smooth=True)
S.mesh("chair_mech", "电竞椅", *K.box(0.26, 0.14, 0.26), pos=_cp(0, 0.345, 0), rot=_TH, color=_PLASTIC, material="塑")
S.bevel("chair_mech", 0.02, 2)
S.mesh("chair_seat", "电竞椅", *_plate(_oval(0.25, 0.26, 3.6, widen=0.06), 0.10), pos=_cp(0, 0.47, 0), rot=_TH,
       color=_BLACK, material="皮革")                # 座面：前窄后宽的圆角座
S.bevel("chair_seat", 0.03, 4)
_poly = _shield(0.41, 0.26, 0.215)
S.mesh("chair_back_rim", "电竞椅", *_plate([(x * 1.14, y * 1.08) for x, y in _poly], 0.025),
       pos=_cp(0, 0.9196, 0.3089), rot=(90 + _TILT, _TH, 0), color=_RED, material="皮革")      # 红色夹层：四周露出一圈红边
S.bevel("chair_back_rim", 0.012, 2)
S.mesh("chair_back", "电竞椅", *_plate(_poly, 0.075), pos=_cp(0, 0.93, 0.26), rot=(90 + _TILT, _TH, 0),
       color=_BLACK, material="皮革")                # 盾形高靠背，后倾 12°
S.bevel("chair_back", 0.03, 4)
S.mesh("chair_back_rear", "电竞椅", *_plate(_poly, 0.012), pos=_cp(0, 0.9158, 0.3270), rot=(90 + _TILT, _TH, 0),
       color=_BLACK, material="皮革")                # 背面的黑皮面：盖住红夹层的中间，只留红边
S.bevel("chair_back_rear", 0.005, 2)
S.mesh("chair_back_logo", "电竞椅", *_plate(_oval(0.06, 0.045, 3.0, k=32), 0.008), pos=_cp(0, 1.0628, 0.3580),
       rot=(90 + _TILT, _TH, 0), color=_RED, material="皮革")    # 背面正中的红色标块
_WING = _round([(-0.12, -0.18), (-0.165, 0.03), (-0.075, 0.27), (0.135, 0.32), (0.02, -0.32)], 0.05)
_OV, _OF = K.sphere(1.0)
for _tag, _sx in (("l", 1), ("r", -1)):
    S.mesh(f"chair_bolster_{_tag}", "电竞椅", *K.box(0.07, 0.06, 0.46), pos=_cp(_sx * 0.222, 0.545, 0.104), rot=_TH,
           color=_RED, material="皮革")              # 座面两侧的红色侧翼
    S.bevel(f"chair_bolster_{_tag}", 0.02, 3)
    S.mesh(f"chair_wing_{_tag}", "电竞椅", *_plate(_WING, 0.09), pos=_cp(_sx * 0.30, 0.92, 0.15), rot=(90, _TH + 90, 0),
           color=_BLACK, material="皮革")            # 靠背两侧向前包的护翼：前缘带弧，顶到肩高
    S.mesh(f"chair_stripe_{_tag}", "电竞椅", *K.box(0.07, 0.66, 0.015), pos=_cp(_sx * 0.13, 0.97, 0.228), rot=(_TILT, _TH, 0),
           color=_RED, material="皮革")
    S.bevel(f"chair_stripe_{_tag}", 0.005, 2)
    S.mesh(f"chair_armpost_{_tag}", "电竞椅", *K.box(0.05, 0.2, 0.06), pos=_cp(_sx * 0.305, 0.58, 0.02), rot=_TH,
           color=_METAL, material="金属")
    S.mesh(f"chair_armpad_{_tag}", "电竞椅", *K.box(0.08, 0.04, 0.27), pos=_cp(_sx * 0.305, 0.70, 0.02), rot=_TH,
           color=_PLASTIC, material="塑")
    S.bevel(f"chair_armpad_{_tag}", 0.015, 3)
def _pillow(sx, sy, sz):
    """把单位球压成枕头：半轴 sx 右、sy 深、sz 高。"""
    return [(x * sx, y * sy, z * sz) for x, y, z in _OV]


S.mesh("chair_headrest", "电竞椅", _pillow(0.18, 0.075, 0.10), _OF,
       pos=_cp(0, 1.31, 0.27), rot=(_TILT, _TH, 0), color=_RED, material="皮革", smooth=True)   # 头枕：高出靠背顶
S.mesh("chair_lumbar", "电竞椅", _pillow(0.17, 0.055, 0.08), _OF,
       pos=_cp(0, 0.80, 0.16), rot=(_TILT, _TH, 0), color=_RED, material="皮革", smooth=True)   # 腰靠

S.mesh("curtain", "半拉旧窗帘", *K.box(0.55, 1.7, 0.05), pos=(-0.62, 1.4, 3.15), color="#b8b4a8", material="布")
S.mesh("poster_1", "卷边游戏海报", *K.box(0.42, 0.55, 0.02), pos=(-1.15, 1.85, 3.18), color="#8c93b5")
S.mesh("poster_2", "卷边游戏海报", *K.box(0.5, 0.68, 0.02), pos=(1.2, 1.75, 3.18), color="#b39a7a")
S.mesh("ceiling_lamp", "天花白炽灯", *K.cylinder(0.26, 0.1), pos=(0, 2.5, 2), color="#e8e4d8", material="瓷", smooth=True)
S.mesh("monitor_old", "旧显示器", *K.box(0.55, 0.34, 0.03), pos=(1.2, 1, 3.12), color="#9fc4ea", glow=1.5, material="发光", scenes=["04fb56fa62800000"])
S.mesh("monitor_old_stand", "旧显示器", *K.box(0.2, 0.08, 0.16), pos=(1.2, 0.79, 3.12), color="#9fc4ea", glow=1.5, material="发光", scenes=["04fb56fa62800000"])
S.mesh("tower_old", "旧主机", *K.box(0.2, 0.38, 0.44), pos=(1.66, 0.94, 3.02), color="#3a3d42", material="金属", scenes=["04fb56fa62800000"])
S.mesh("monitor_new", "新显示器", *K.box(0.62, 0.37, 0.03), pos=(1.12, 1.02, 3.12), color="#cfe6ff", glow=2.2, material="发光", scenes=["05141b8c24c00000"])
S.mesh("monitor_new_stand", "新显示器", *K.box(0.2, 0.085, 0.16), pos=(1.12, 0.7925, 3.12), color="#cfe6ff", glow=2.2, material="发光", scenes=["05141b8c24c00000"])
S.mesh("monitor_new_2", "竖屏副屏", *K.box(0.34, 0.6, 0.03), pos=(1.64, 1.08, 3.08), color="#cfe6ff", glow=2.2, material="发光", scenes=["05141b8c24c00000"])
S.mesh("monitor_new_2_stand", "竖屏副屏", *K.box(0.2, 0.03, 0.16), pos=(1.64, 0.765, 3.08), color="#cfe6ff", glow=2.2, material="发光", scenes=["05141b8c24c00000"])
S.mesh("tower_new", "新主机", *K.box(0.22, 0.4, 0.42), pos=(1.66, 0.95, 2.98), color="#c9cdd3", material="金属", scenes=["05141b8c24c00000"])
S.mesh("sky_night", "深夜窗外", *K.box(1.8, 2, 0.02), pos=(0, 1.4, 3.5),
       color="#0d1420", glow=0.6, material="发光", scenes=["04fb56fa62800000", "04fb56fa62800002", "05141b8c24c00000"], kind="far")
S.mesh("sky_morning", "清晨天光", *K.box(1.8, 2, 0.02), pos=(0, 1.4, 3.5), color="#e6eef7", glow=0.9, material="发光", scenes=["0568767428400000"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb56fa62800000", "夜晚", points=[((1.15, 1, 2.8), "#bcd4f0", 1.6)], ambient=("#3a4450", 0.25))
K.lights(S.hexid, "05141b8c24c00000", "夜晚", points=[((1.15, 1, 2.85), "#dff0ff", 2.2)], ambient=("#3a4450", 0.25))
K.lights(S.hexid, "04fb56fa62800002", "夜晚", points=[((0, 2.45, 1.9), "#e8d9b0", 0.8)], ambient=("#4a4f58", 0.2))
K.lights(S.hexid, "0568767428400000", "清晨", points=[((0, 1.45, 2.95), "#fff6e4", 1.2), ((-0.2, 1.9, 2.1), "#e8f2ff", 0.6)], ambient=("#6b727a", 0.3))
K.camera(S.hexid, "04fb56fa62800000", "八楼出租屋-电脑桌直播位-更新设备前", pos=(-0.75, 1.6, 0.32), look_at=(1.5, 1.15, 2.9), fov=60, viewpoint="standing", note="站卧室内门左侧的墙前，斜看窗右电脑桌；床整个留在左缘画外")
K.camera(S.hexid, "05141b8c24c00000", "八楼出租屋-电脑桌直播位-更新设备后", pos=(-0.75, 1.6, 0.32), look_at=(1.5, 1.15, 2.9), fov=60, viewpoint="standing", note="站卧室内门左侧的墙前，斜看窗右电脑桌；床整个留在左缘画外")
K.camera(S.hexid, "04fb56fa62800002", "八楼出租屋-床铺区", pos=(0.85, 1.6, 0.35), look_at=(-1.55, 1, 2.6), fov=52, viewpoint="standing", note="站门口斜看沿西墙的单人床")
K.camera(S.hexid, "0568767428400000", "八楼出租屋-床铺区-清晨", pos=(1, 1.55, 0.35), look_at=(-1.4, 0.72, 3.05), fov=50, viewpoint="standing", note="站门口斜看床与窗前晨光；俯 13°，把床、枕头与床头小板凳抬到对话线以上")
