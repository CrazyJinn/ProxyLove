# 连锁咖啡店 / 连锁咖啡店-座位区  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("05179be0ef000019")    # 连锁咖啡店-座位区

# 家具口径：连锁咖啡店——统一款式的黑铁脚皮面矮背椅（方座面、矮靠背）、深咖人造革长条卡座；
# 台面是浅胡桃木色的方桌与卡座长桌，座底黑铁；窗边深色木吧台配黑铁脚皮面吧凳；
# 墙边是咖啡豆零售架（咖啡豆袋与白瓷马克杯），不摆书报——脚黑铁、软面深咖人造革、台面原木，整齐划一。

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)；盒的 pos 是盒中心，圆柱的 pos 是底面中心


def chair(pfx, cx, cy, bx, by):
    """统一款式的黑铁脚皮面矮背椅（8 个同名部件）：方座面与矮靠背是深咖人造革，四脚与靠背立柱黑铁。椅子中心 (cx, cy)，(bx, by) 是靠背所在的方向，椅子面朝反方向。"""
    rot = {(0, 1): 0, (0, -1): 180, (-1, 0): 90, (1, 0): 270}[(bx, by)]
    px, py = -by, bx
    for i, (sx, sy) in enumerate([(1, 1), (1, -1), (-1, -1), (-1, 1)]):
        S.mesh(f"{pfx}_leg{i}", "黑铁脚皮面矮背椅", *K.box(0.04, 0.45, 0.04),
               pos=(cx + 0.19 * sx, 0.225, cy + 0.19 * sy), color="#2a2a2a", material="金属")
    S.mesh(f"{pfx}_seat", "黑铁脚皮面矮背椅", *K.box(0.46, 0.07, 0.46), pos=(cx, 0.485, cy), rot=rot, color="#6f5a44", material="皮革")
    S.mesh(f"{pfx}_upright_l", "黑铁脚皮面矮背椅", *K.box(0.04, 0.33, 0.04),
           pos=(cx + 0.20 * bx + 0.19 * px, 0.685, cy + 0.20 * by + 0.19 * py), color="#2a2a2a", material="金属")
    S.mesh(f"{pfx}_upright_r", "黑铁脚皮面矮背椅", *K.box(0.04, 0.33, 0.04),
           pos=(cx + 0.20 * bx - 0.19 * px, 0.685, cy + 0.20 * by - 0.19 * py), color="#2a2a2a", material="金属")
    S.mesh(f"{pfx}_back", "黑铁脚皮面矮背椅", *K.box(0.46, 0.17, 0.06),
           pos=(cx + 0.20 * bx, 0.765, cy + 0.20 * by), rot=rot, color="#6f5a44", material="皮革")


def stool(pfx, cx, cy):
    """黑铁脚皮面吧凳：皮面小座面加四根细高铁腿。"""
    S.mesh(f"{pfx}_top", "黑铁脚皮面吧凳", *K.box(0.4, 0.045, 0.4), pos=(cx, 0.728, cy), color="#6f5a44", material="皮革")
    for i, (sx, sy) in enumerate([(1, 1), (1, -1), (-1, -1), (-1, 1)]):
        S.mesh(f"{pfx}_leg{i}", "黑铁脚皮面吧凳", *K.box(0.04, 0.705, 0.04),
               pos=(cx + 0.165 * sx, 0.352, cy + 0.165 * sy), color="#2a2a2a", material="金属")


def table(pfx, name, cx, cy, w, d):
    """连锁店统一款式的木面桌：浅胡桃木台面架在黑铁方座底上（两个同名部件）。"""
    S.mesh(f"{pfx}_top", name, *K.box(w, 0.06, d), pos=(cx, 0.72, cy), color="#8a7154", material="原木")
    S.mesh(f"{pfx}_base", name, *K.box(w * 0.62, 0.69, d * 0.62), pos=(cx, 0.345, cy), color="#2a2a2a", material="金属")


def pendant(pfx, cx, cy):
    """每桌一盏压低的黑铁吊灯：细吊杆从天花下来，上接天花、下接灯罩。"""
    S.mesh(f"{pfx}_cord", "黑铁吊灯", *K.box(0.02, 0.72, 0.02), pos=(cx, 2.54, cy), color="#2a2a2a", material="金属")
    S.mesh(f"{pfx}_shade", "黑铁吊灯", *K.cylinder(0.32, 0.18), pos=(cx, 2.0, cy), color="#2a2a2a", material="金属", smooth=True)


# 两人方桌靠北墙、贴着窗的左侧；房间往西扩出去 3 m 之后，原来靠的那面西墙已经不在原处了
table("table_pair", "黑铁座木面方桌", -1.0, 2.55, 0.8, 0.8)
chair("pair_chair_e", -0.28, 2.55, 1, 0)
chair("pair_chair_w", -1.72, 2.55, -1, 0)
# 北墙木格栅墙面：x −2.0～0.7 通高，竖条 0.08、缝 0.04
for i in range(23):
    S.mesh(f"slat_{i}", "木格栅墙面", *K.box(0.08, 2.9, 0.03), pos=(-1.96 + 0.12 * i, 1.45, 2.985), color="#a68b6b", material="原木")
S.mesh("wall_art", "咖啡产区挂图", *K.box(1, 0.6, 0.02), pos=(-1.0, 1.6, 2.955), color="#c9b9a2", material="漆")
S.mesh("clock", "白色挂钟", *K.box(0.3, 0.3, 0.03), pos=(-1.75, 2.3, 2.955), color="#f0f0f0", material="漆")
S.mesh("wall_shelf", "壁挂搁板", *K.box(0.8, 0.03, 0.2), pos=(0.3, 1.8, 2.87), color="#8a7154", material="原木")
for i, (px_, pc) in enumerate([(0.08, "#b08968"), (0.52, "#8a8a8a")]):
    S.mesh(f"shelf_pot_{i}", "小盆栽", *K.cylinder(0.12, 0.12), pos=(px_, 1.815, 2.87), color=pc, material="陶", smooth=True)
    S.mesh(f"shelf_plant_{i}", "小盆栽", *K.cylinder(0.2, 0.2), pos=(px_, 1.935, 2.87), color="#4f6b4a", material="布", smooth=True)
for i, (bx_, bc_, bm_) in enumerate([(0.24, "#b89b72", "布"), (0.36, "#2d2d2d", "漆")]):
    S.mesh(f"shelf_bag_{i}", "咖啡豆袋", *K.box(0.1, 0.16, 0.06), pos=(bx_, 1.895, 2.87), color=bc_, material=bm_)

# 西扩条带：再一张两人方桌，椅子南北对坐，离机位 3.5 m 以外
table("table_pair_w", "黑铁座木面方桌", -1.4, 0.9, 0.8, 0.8)
chair("pair_w_chair_n", -1.4, 1.4, 0, 1)
chair("pair_w_chair_s", -1.4, 0.4, 0, -1)
# 西北角：咖啡豆零售架靠北墙，层板上立着咖啡豆袋、一层白瓷马克杯，架顶一盆绿植；西墙边（卫生间门北侧）一盆大绿植
for side, sx in (("l", -2.935), ("r", -2.065)):
    S.mesh(f"rack_side_{side}", "咖啡豆零售架", *K.box(0.03, 1.5, 0.35), pos=(sx, 0.75, 2.82), color="#a08a6e", material="原木")
for i, z in enumerate([0.30, 0.70, 1.10, 1.485]):
    S.mesh(f"rack_shelf_{i}", "咖啡豆零售架", *K.box(0.84, 0.03, 0.35), pos=(-2.5, z, 2.82), color="#a08a6e", material="原木")
for i, (bx_, bz_, bc_, bm_) in enumerate([(-2.78, 0.425, "#b89b72", "布"), (-2.5, 0.425, "#b89b72", "布"), (-2.22, 0.425, "#b89b72", "布"),
                                         (-2.78, 1.225, "#2d2d2d", "漆"), (-2.5, 1.225, "#2d2d2d", "漆"), (-2.22, 1.225, "#b89b72", "布"),
                                         (-2.86, 1.61, "#b89b72", "布"), (-2.14, 1.61, "#2d2d2d", "漆")]):
    S.mesh(f"bag_{i}", "咖啡豆袋", *K.box(0.14, 0.22, 0.07), pos=(bx_, bz_, 2.80), color=bc_, material=bm_)
for i, mx in enumerate([-2.8, -2.6, -2.4, -2.2]):
    S.mesh(f"mug_{i}", "白瓷马克杯", *K.cylinder(0.09, 0.1), pos=(mx, 0.715, 2.80), color="#f0ece6", material="瓷", smooth=True)
S.mesh("rack_pot", "架上绿植", *K.cylinder(0.22, 0.18), pos=(-2.5, 1.5, 2.82), color="#b08968", material="陶", smooth=True)
S.mesh("rack_plant", "架上绿植", *K.cylinder(0.32, 0.32), pos=(-2.5, 1.68, 2.82), color="#4f6b4a", material="布", smooth=True)
S.mesh("corner_pot", "大绿植", *K.cylinder(0.34, 0.4), pos=(-2.68, 0, 2.3), color="#b08968", material="陶", smooth=True)
S.mesh("corner_plant", "大绿植", *K.cylinder(0.6, 1.1), pos=(-2.68, 0.4, 2.3), color="#4f6b4a", material="布", smooth=True)

S.mesh("booth_seat", "人造革长条卡座", *K.box(2.6, 0.45, 0.56), pos=(2.4, 0.225, 2.72), color="#6f5a44", material="皮革")
S.mesh("booth_back", "人造革长条卡座", *K.box(2.6, 0.45, 0.12), pos=(2.4, 0.675, 2.94), color="#6f5a44", material="皮革")
table("booth_table", "黑铁座木面长桌", 2.4, 1.85, 2.2, 0.7)
chair("booth_chair_w", 1.7, 1.2, 0, -1)
chair("booth_chair_e", 3.1, 1.2, 0, -1)
table("table4_a", "黑铁座木面方桌", 2.5, 0.45, 0.9, 0.9)
chair("table4_a_chair_n", 2.5, 1.17, 0, 1)
chair("table4_a_chair_s", 2.5, -0.27, 0, -1)
chair("table4_a_chair_e", 3.22, 0.45, 1, 0)
chair("table4_a_chair_w", 1.78, 0.45, -1, 0)
table("table4_b", "黑铁座木面方桌", 5.92, 2.55, 0.9, 0.9)
chair("table4_b_chair_s", 5.92, 1.75, 0, -1)
chair("table4_b_chair_e", 6.67, 2.55, 1, 0)
chair("table4_b_chair_w", 5.17, 2.55, -1, 0)
S.mesh("bar_counter", "深色木吧台", *K.box(1.25, 1.1, 0.35), pos=(4.825, 0.55, 2.75), color="#4d443c", material="木")
stool("bar_stool_a", 4.5, 2.35)
stool("bar_stool_b", 5.15, 2.35)
S.mesh("menu_stand", "立式菜单牌", *K.box(0.5, 1.8, 0.35), pos=(7.75, 0.9, -1.95), color="#4d443c", material="亚克力灯箱")
S.mesh("service_station", "自助调味台", *K.box(0.6, 0.9, 1.2), pos=(7.65, 0.45, -0.5), color="#4d443c", material="木")
S.mesh("trash_bin", "分类垃圾桶", *K.box(0.5, 0.8, 0.7), pos=(7.6, 0.4, 0.55), color="#3a3a3a", material="塑")
S.mesh("plant", "大绿植", *K.cylinder(0.9, 1.5), pos=(7.55, 0, 2.35), color="#4f6b4a", material="陶盆绿植", smooth=True)
S.mesh("sky_w1_白天", "窗外天光", *K.box(3.8, 2.6, 0.02), pos=(4, 1.7, 3.2), color="#dfe8f0", glow=0.7, material="发光", kind="far")

# 每桌一盏压低的黑铁吊灯
for pfx, cx, cy in [("lamp_pair", -1.0, 2.55), ("lamp_pair_w", -1.4, 0.9), ("lamp_booth_a", 1.8, 1.85), ("lamp_booth_b", 3.0, 1.85),
                    ("lamp_t4a", 2.5, 0.45), ("lamp_t4b", 5.92, 2.55), ("lamp_bar_a", 4.5, 2.35), ("lamp_bar_b", 5.15, 2.35)]:
    pendant(pfx, cx, cy)

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb57c301c00000", "白天", points=[((4, 2.5, 0), "#f5f2ea", 1.4), ((-0.6, 2.5, 1.0), "#f5f2ea", 1.2), ((-2.4, 2.5, 1.6), "#f5f2ea", 0.9)], ambient=("#4d4a44", 0.35))
K.camera(S.hexid, "04fb57c301c00000", "连锁咖啡店-座位区", pos=(1.3, 1.6, -2.4), look_at=(0.29, 1.35, 1.98), fov=60, viewpoint="standing", note="站在座位区西南朝北看靠窗左侧的两人方桌：右前方是四人方桌与长条卡座，北窗在右，西墙的卫生间门在左")
