# -*- coding: utf-8 -*-
"""blend_rules —— 场景背景出图链里不碰 bpy 的规则与算法。

常量（相机契约、立绘安全区、界面区）、材质词族、投影、带洞墙的分段、提示词的色块对照、对话线、指纹、
槽位图的形状、迁移时的机位归一。blend_lib / blend_check / blend_render（Blender 内）与 blend_run /
prompt_i2i / migrate_room_yml（系统 Python）都从这里取：门禁、渲染、提示词三步读的是同一份数值。
纯标准库，单测：python -m pytest .claude/scripts/test_blend_rules.py -q
"""
import hashlib
import json
import math
import sys
from pathlib import Path

# ── 路径约定 ──
DATA_DIRNAME = "07_场景美术"                 # build 脚本与各 Scene 产物的根（项目根相对）


def asset_root():
    """Asset 项目根。"""
    return Path(__file__).resolve().parent.parent.parent


def default_root():
    """数据根：<项目根>/07_场景美术。试跑时用 --out / --root 指到别处。"""
    return asset_root() / DATA_DIRNAME


def cli_arg(name, default=None):
    """Blender 的 `--` 之后、或系统 Python 的 sys.argv 里的一个参数值。"""
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    return a[a.index(name) + 1] if name in a and a.index(name) + 1 < len(a) else default


def cli_scenes():
    """`--scene` 给的全部机位。"""
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    return [a[i + 1] for i, x in enumerate(a) if x == "--scene" and i + 1 < len(a)]

ASPECT = 1.5                                   # 1536 × 1024
RES = (1536, 1024)
WALL_T = 0.10                                  # 墙厚（m）
LIGHT_K = 40.0                                 # 灯功率（瓦）= intensity × K
AMB_K = 2.5                                    # 环境光强度 = strength × K
OPEN_APRON = 40.0                              # 敞开外壳的地面比房间范围四周各宽出多少（m）

VIEWPOINTS = {"standing": (1.55, 1.40, 1.70), "seated": (1.15, 1.00, 1.30), "lying": (0.8, 0.50, 1.00)}
TODS = ("清晨", "白天", "黄昏", "夜晚")

# 相机契约（实施文档 4.3）。站位三档：entry 在入口墙边，reverse 在入口对面的墙边回看，free 不查离墙距离。
PITCH_MAX, HORIZON, YAW_MAX = 15.0, (20.0, 52.0), 20.0
ZONE_DIST, FOV_RANGE, SLOT_DEPTH_MAX = (0.1, 0.8), (20.0, 120.0), 3.0
ZONES = ("entry", "reverse", "free")
OPP = {"z+": "z-", "z-": "z+", "x+": "x-", "x-": "x+"}

# 立绘安全区 R1 / R2 / R3，阈值同 scene-designer 的 check_framing.py；级别 WARN
PORTRAIT_X, PORTRAIT_DEPTH = (10, 90), 1.7     # 立绘三槽带（% 画宽）、立绘平面深度
FOOT_Y, OVERLAP_MAX, IMG_H_MIN = 65, 8, 18     # R1
NEAR_R1, NEAR_R2, AREA_MAX = 7.0, 4.0, 20.0    # R1 深度、R2 / R3 深度、R2 面积
CENTER_IMG_H, LOW_HEIGHT = 20.0, 0.35          # R3 像高、低矮面物件豁免高度

SLOT_XY = {"L": (22, 70), "C": (50, 70), "R": (78, 70)}   # 三槽的取样点：各槽中心、脚的上方
GRID = 10                                      # 可见面积判定：每个画内物件的投影框里打 GRID × GRID 条射线
NEAR, FAR = 0.05, 60.0

# 界面区：照 99_game 的 PortraitLayer.gd、DialogueBox.gd，单位是设计画幅 1536×1024 的逻辑像素
PORTRAIT_INSET, PORTRAIT_DROP = 0.10, 150      # 左槽左缘、右槽右缘各距画边 10%；立绘脚下沉到画面底边之下 150 px
DIALOG_H = 240                                 # 对话框高，贴画面底边
PORTRAIT_BOXES = ((372, 293), (441, 262))      # 一张立绘的（显示宽, 顶边）：现有立绘的中位数、四分之三分位
DIALOG_TOP = 100.0 * (RES[1] - DIALOG_H) / RES[1]      # 对话线：画面高度的 76.6%，y 从顶往下量

# ── 材质：词族与匹配 ──
# 词族 → Principled 参数：(metallic, roughness, 其他输入)。“发光”单独走 Emission。
MATERIALS = {
    "金属": (1.0, 0.35, {}), "镀铬": (1.0, 0.08, {}), "镜面": (1.0, 0.02, {}),
    "玻璃": (0.0, 0.05, {"Transmission Weight": 1.0, "IOR": 1.45}),
    "原木": (0.0, 0.65, {}), "木": (0.0, 0.6, {}),
    "皮革": (0.0, 0.5, {}),
    "布": (0.0, 0.9, {"Specular IOR Level": 0.2}), "毯": (0.0, 1.0, {"Specular IOR Level": 0.1}),
    "瓷": (0.0, 0.15, {}), "石": (0.0, 0.8, {}),
    "混凝土": (0.0, 0.95, {}), "沥青": (0.0, 0.9, {}),
    "漆": (0.0, 0.4, {}), "塑": (0.0, 0.45, {}),
    "发光": None,
    "默认": (0.0, 0.7, {}),
}
# 材质词 → 词族，长词优先的子串匹配
_WORDS = sorted({
    "不锈钢": "金属", "混凝土": "混凝土", "花岗岩": "石", "亚克力": "塑",
    "镀铬": "镀铬", "镜面": "镜面", "金属": "金属", "玻璃": "玻璃", "原木": "原木", "皮革": "皮革",
    "布艺": "布", "瓷砖": "瓷", "水泥": "混凝土", "沥青": "沥青", "发光": "发光", "芦苇": "毯",
    "木": "木", "布": "布", "毯": "毯", "绒": "毯", "瓷": "瓷", "陶": "瓷", "石": "石", "漆": "漆", "塑": "塑",
}.items(), key=lambda kv: -len(kv[0]))


def family(word):
    """材质词 → 词族；未命中返回 None（check 报未映射材质）。"""
    if not word:
        return "默认"
    for w, fam in _WORDS:
        if w in word:
            return fam
    return None


def _s2l(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_lin(h, a=1.0):
    """#rrggbb（sRGB）→ 线性 RGBA。"""
    h = h.lstrip("#")
    return (_s2l(int(h[0:2], 16)), _s2l(int(h[2:4], 16)), _s2l(int(h[4:6], 16)), a)


# ── 坐标 ──
def rot_xz(x, z, deg):
    """脚本系绕竖直轴旋转，同 room.yml 的 rot[1]。"""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return c * x + s * z, -s * x + c * z


def room_rect(at, size, rot_z):
    """房间的 Blender 地面系包围盒 (x0, x1, y0, y1)；size = (宽 x, 深 z) 室内净尺寸，rot_z 是 90° 的倍数。"""
    if rot_z % 90:
        raise ValueError(f"rot_z 只支持 90° 的倍数：{rot_z}")
    xs, ys = [], []
    for lx, lz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        x, z = rot_xz(lx * size[0] / 2, lz * size[1] / 2, rot_z)
        xs.append(at[0] + x)
        ys.append(-(at[1] + z))
    return min(xs), max(xs), min(ys), max(ys)


def side_slab(rect, rot_z, side, wall_t=WALL_T):
    """side 墙的 (走向轴, 外法线, 走向范围 + 法向范围)，Blender 地面系。"""
    x0, x1, y0, y1 = rect
    t = wall_t
    ex, ez = rot_xz(1, 0, rot_z), rot_xz(0, 1, rot_z)
    n = {"z+": ez, "z-": (-ez[0], -ez[1]), "x+": ex, "x-": (-ex[0], -ex[1])}[side]
    n = (round(n[0]), -round(n[1]))
    if n[1] < 0:
        return "x", n, [x0 - t, x1 + t, y0 - t, y0]
    if n[1] > 0:
        return "x", n, [x0 - t, x1 + t, y1, y1 + t]
    if n[0] < 0:
        return "y", n, [y0, y1, x0 - t, x0]
    return "y", n, [y0, y1, x1, x1 + t]


def wall_segments(u0, u1, height, openings):
    """带洞的墙 = 开口之间的整段 + 开口下方 / 上方的条，不用布尔。

    墙的走向范围 [u0, u1]、墙高 height；openings 每项 (u0, u1, y0, y1)。返回 [(a, b, z0, z1)]。
    """
    cur, segs = u0, []
    for o in sorted(openings, key=lambda o: o[0]):
        a, b = max(o[0], u0), min(o[1], u1)
        if a > cur + 1e-6:
            segs.append((cur, a, 0.0, height))
        if o[2] > 1e-6:
            segs.append((a, b, 0.0, o[2]))
        if o[3] < height - 1e-6:
            segs.append((a, b, o[3], height))
        cur = max(cur, b)
    if cur < u1 - 1e-6:
        segs.append((cur, u1, 0.0, height))
    return segs


def point_in_poly(p, poly):
    """点是否在多边形里（射线法；poly = [(x, y), …]，凸凹都行）。"""
    inside = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


# ── 投影：相机基与画幅 ──
def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _norm(a):
    n = math.sqrt(_dot(a, a))
    return (a[0] / n, a[1] / n, a[2] / n)


class Cam:
    """相机基：位置 pos、前向 f、右 r、上 u（都是三元组），竖直视场 fov。画幅百分比 y 从顶往下量。"""

    def __init__(self, pos, f, r, u, fov, aspect=ASPECT):
        self.pos, self.f, self.r, self.u = tuple(pos), tuple(f), tuple(r), tuple(u)
        self.fov, self.aspect = fov, aspect
        self.thv = math.tan(math.radians(fov) / 2)
        self.thh = self.thv * aspect

    @classmethod
    def look(cls, pos, look_at, fov, aspect=ASPECT):
        """从站位与注视点建相机基（同 Blender 的 to_track_quat('-Z', 'Y')）。"""
        f = _norm(_sub(look_at, pos))
        r = _norm(_cross(f, (0.0, 0.0, 1.0)))
        return cls(pos, f, r, _cross(r, f), fov, aspect)

    @property
    def half_h(self):
        """水平半视场（度）。"""
        return math.degrees(math.atan(self.thh))

    def basis(self, p):
        """点 → (前向深度, 右向, 上向)。"""
        d = _sub(tuple(p), self.pos)
        return _dot(d, self.f), _dot(d, self.r), _dot(d, self.u)

    def culled(self, pts):
        """全部角点都在视锥外。"""
        cs = [self.basis(p) for p in pts]
        return (all(z <= NEAR for z, _, _ in cs) or all(z >= FAR for z, _, _ in cs)
                or all(x - z * self.thh >= 0 for z, x, _ in cs) or all(x + z * self.thh <= 0 for z, x, _ in cs)
                or all(y - z * self.thv >= 0 for z, _, y in cs) or all(y + z * self.thv <= 0 for z, _, y in cs))

    def bbox(self, pts):
        """画幅百分比 [x, y, w, h]，y 向下；跨到相机身后的物件按整幅算。"""
        cs = [self.basis(p) for p in pts]
        if any(z <= NEAR for z, _, _ in cs):
            return [0, 0, 100, 100]
        pp = [(0.5 + x / (2 * z * self.thh), 0.5 - y / (2 * z * self.thv)) for z, x, y in cs]
        xs, ys = [p[0] for p in pp], [p[1] for p in pp]
        x0, x1, y0, y1 = max(0.0, min(xs)), min(1.0, max(xs)), max(0.0, min(ys)), min(1.0, max(ys))
        return [round(x0 * 100), round(y0 * 100), round((x1 - x0) * 100), round((y1 - y0) * 100)]

    def angle(self, p):
        """水平方向偏离前向的角度（度，右为正）；p = (x, y, z)。"""
        z, x, _ = self.basis((p[0], p[1], self.pos[2]))
        return math.degrees(math.atan2(x, z))

    def ray_dir(self, xp, yp):
        """画幅点（%，y 向下）→ 世界方向。"""
        a, b = (xp / 100 - 0.5) * 2 * self.thh, (0.5 - yp / 100) * 2 * self.thv
        return _norm(tuple(self.f[i] + self.r[i] * a + self.u[i] * b for i in range(3)))


def visible(scenes, sid):
    """物件声明的 scenes 变体里有没有这个 Scene；没声明的对全部 Scene 可见。"""
    return not scenes or sid in list(scenes)


def framing(it):
    """立绘安全区 R1 / R2 / R3，返回违规原因。it = {bbox, depth}。"""
    x, y, w, h = it["bbox"]
    d, bottom, cx = it["depth"], y + h, x + w / 2
    overlap = max(0, min(x + w, PORTRAIT_X[1]) - max(x, PORTRAIT_X[0]))
    rs = []
    if d < NEAR_R1 and bottom > FOOT_Y and overlap > OVERLAP_MAX and h > IMG_H_MIN:
        rs.append(f"R1脚区(底{bottom:.0f}% 叠{overlap:.0f}% 深{d}m 像高{h:.0f}%)")
    if d < NEAR_R2 and w * h / 100.0 > AREA_MAX and 15 < cx < 85 and bottom > 45:
        rs.append(f"R2大块({w * h / 100.0:.0f}%)")
    if d < NEAR_R2 and 32 < cx < 68 and h > CENTER_IMG_H and bottom > 45:
        rs.append(f"R3中央大件(像高{h:.0f}% 深{d}m)")
    return rs


def horizon_pct(pitch, fov, aspect=ASPECT):
    """视平线在画面高度的百分之几（从顶边往下量）；pitch 是俯角，度。"""
    return 100.0 * (0.5 - 0.5 * math.tan(math.radians(pitch)) / math.tan(math.radians(fov) / 2))


def pitch_max(fov, aspect=ASPECT):
    """契约内的最大俯角：俯仰至多 15°，且视平线不低于下限。"""
    p = math.degrees(math.atan((0.5 - HORIZON[0] / 100.0) * 2 * math.tan(math.radians(fov) / 2)))
    return max(0.0, min(PITCH_MAX, p))


def eye_band(y):
    """眼高 → (viewpoint, 收进档位后的眼高)。1.30–1.40 之间离哪边近归哪档。"""
    vp = "standing" if y >= 1.35 else "seated" if y >= 1.00 else "lying"
    return vp, min(max(y, VIEWPOINTS[vp][1]), VIEWPOINTS[vp][2])


def normalize_camera(pos, look_at, fov, room=None):
    """迁移用的机位归一：眼高收进档位，俯仰收进契约，站位按离墙距离定档；朝向的偏航与水平距离不变。

    pos / look_at 是房间系 (x, y, z)；room = {size: (宽, 深), entry: 入口墙, door: 入口门中心 (x, z), open: 是否敞开外壳}。
    返回 {pos, look_at, viewpoint, zone, notes}，notes 写改了什么。
    """
    notes = []
    vp, y = eye_band(pos[1])
    if abs(y - pos[1]) > 1e-6:
        notes.append(f"眼高 {pos[1]:.2f}→{y:.2f}")
    hz = math.hypot(look_at[0] - pos[0], look_at[2] - pos[2])
    if hz < 1e-6:                                   # 原机位俯视：契约里没有俯视，改成朝房间中心看（站在中心就朝 +z）
        cx, cz = (-pos[0], -pos[2]) if math.hypot(pos[0], pos[2]) > 1e-6 else (0.0, 1.0)
        n = math.hypot(cx, cz)
        la_h, hz = (pos[0] + cx / n, look_at[1], pos[2] + cz / n), 1.0
        notes.append("原机位俯视，改成朝房间中心看")
    else:
        la_h = tuple(look_at)
    raw = math.degrees(math.atan2(y - la_h[1], hz))                # 俯角为正
    pitch = min(max(raw, 0.0), pitch_max(fov))
    if abs(pitch - raw) > 0.05:
        notes.append(f"俯仰 {raw:+.1f}°→{pitch:.1f}°")
    new = (pos[0], y, pos[2])
    la = (la_h[0], y - math.tan(math.radians(pitch)) * hz, la_h[2])
    zone = "free"
    if room and not room.get("open") and room.get("entry"):
        w, d = room["size"]
        dist = {"x+": w / 2 - pos[0], "x-": pos[0] + w / 2, "z+": d / 2 - pos[2], "z-": pos[2] + d / 2}
        d_entry, d_opp = dist[room["entry"]], dist[OPP[room["entry"]]]
        door = room.get("door")

        def to_b(p):                                             # 脚本系（y 向上）→ Blender 系（z 向上）
            return (p[0], -p[2], p[1])

        cam = Cam.look(to_b(new), to_b(la), fov)
        if ZONE_DIST[0] <= d_entry <= ZONE_DIST[1]:
            zone = "entry"
        elif ZONE_DIST[0] <= d_opp <= ZONE_DIST[1] and door and abs(cam.angle(to_b((door[0], y, door[1])))) <= cam.half_h:
            zone = "reverse"
    return dict(pos=new, look_at=la, viewpoint=vp, zone=zone, notes=notes)


# ── 提示词的色块对照与对话线 ──
MIN_AREA = 0.25                                 # 实际露出的面积不到画幅 0.25% 的不列（门缝里的一条边不算画内有它）
X3, Y3 = ("左", "中", "右"), ("上", "中", "下")


def third(v):
    """百分比 → 九宫格的下标 0 / 1 / 2。"""
    return min(2, max(0, int(v / 100 * 3)))


def pos_word(bbox):
    """包围盒中心落在画面九宫格的哪一格（y 从顶往下）。"""
    x, y, w, h = bbox
    return X3[third(x + w / 2)] + Y3[third(y + h / 2)]


def prompt_entries(res):
    """要交给出图模型的东西：(bbox, 名称, 露出面积)。物件按实际露出的面积过滤，左→右；加上在画内的门窗。"""
    out = [(it["bbox"], it["name"], it.get("area", 0)) for it in res.get("info", {}).get("items", [])
           if it["kind"] == "prop" and it.get("area", 0) >= MIN_AREA]
    out += [(o["bbox"], o["name"], 100.0) for o in res.get("info", {}).get("openings", []) if o.get("bbox")]
    return sorted(out, key=lambda e: (e[0][0], e[0][1]))


def mapping_line(res):
    """色块对照一行，按九宫格归并：左下：单人床、床头小板凳；中下：旧电脑桌……"""
    cells = {}
    for bbox, name, _ in prompt_entries(res):
        cell = cells.setdefault(pos_word(bbox), [])
        if name not in cell:
            cell.append(name)
    parts = [f"{p}：{'、'.join(cells[p])}" for p in sorted(cells, key=lambda p: (X3.index(p[0]), Y3.index(p[1])))]
    return f"参考图是色块布局图，各色块是什么（位置按画面方向）：{'；'.join(parts)}。\n" if parts else ""


def behind_dialogue(bbox):
    """投影框是不是整个在对话线以下（游戏里被对话框盖住）。"""
    return bbox[1] >= DIALOG_TOP


def dialogue_hits(items):
    """进提示词的物件里，整个落在对话框后面的名字。组合家具的几个部件同名，有一件露在对话线以上就不算。"""
    seen = {}
    for it in items:
        if it["kind"] != "prop" or it.get("area", 0) < MIN_AREA:
            continue
        seen[it["name"]] = seen.get(it["name"], True) and behind_dialogue(it["bbox"])
    return sorted(name for name, hit in seen.items() if hit)


# ── 指纹 ──
def fingerprint(lpos, pitch, f_down, fov, items, slot_depth):
    """把一个相机的标量哈希成短串：机位标量、画内物件的投影框与深度、三个槽的射线深度。不含灯光，不含物件名。"""
    key = json.dumps({"cam": [round(v, 3) for v in lpos] + [round(pitch, 2), round(f_down, 4), fov],
                      "items": [[it["id"], it["bbox"], it["depth"]] for it in items], "slot": list(slot_depth)},
                     ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(key.encode()).hexdigest()


# ── 槽位图 ──
def slot_shapes(w, h):
    """槽位图的形状表：立绘三槽（粗线 = 中位大小，细线 = 偏大）与对话框。

    返回 [(x0, y0, x1, y1, 颜色, 不透明度)]，都是实心矩形，像素坐标、顶左为原点；按顺序画，后面的压前面的。
    """
    k = w / float(RES[0])
    t = max(2, round(w / 500))
    dy = h - int(round(DIALOG_H * k))                        # 对话框顶边
    out = []
    for (sw, top), thick, alpha in ((PORTRAIT_BOXES[1], 1, 0.4), (PORTRAIT_BOXES[0], t, 0.85)):
        yt = int(round(top * k))
        for x0 in (PORTRAIT_INSET * RES[0], (RES[0] - sw) / 2.0, RES[0] - sw - PORTRAIT_INSET * RES[0]):
            xl, xr = int(round(x0 * k)), int(round((x0 + sw) * k))
            for x in (xl, xr):                               # 侧边画到对话框顶边为止，再往下被对话框盖住
                out.append((x - thick, yt, x + thick, dy, "39d0ff", alpha))
            out.append((xl, yt - thick, xr, yt + thick, "39d0ff", alpha))
    out.append((0, dy, w, h, "ff4fd8", 0.22))
    out.append((0, dy - t, w, dy + t, "ff4fd8", 0.85))
    return out
