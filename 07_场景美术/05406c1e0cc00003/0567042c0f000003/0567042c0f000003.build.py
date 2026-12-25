# 网咖 / 网咖-住宿区  (Blender 5.2 LTS)
# 队员合宿的小间：三张上下铺铁架床贴东西两墙，西墙前段开门通训练区，门旁是衣柜，北墙墙角有行李架。
import blend_lib as L

S = L.spot("0567042c0f000003", room="0567042c0f000003")

# ── 固定大件 ──
# 上下铺铁架床 = 四根立柱 + 下铺床板 + 上铺床板 + 上铺护栏（走道一侧），部件同名。
#     (oid,       中心 x, 中心 z, 长 z, 高,  走道方向)
BUNKS = (("bunk_bed_a", -3.225, -1.275, 2.05, 1.85, 1),
         ("bunk_bed_b", 3.225, -1.275, 2.05, 1.85, -1),
         ("bunk_bed_c", 3.225, 0.95, 1.90, 1.85, -1))
for oid, cx, cz, d, h, side in BUNKS:
    w = 0.95
    desc = "深蓝灰铁架的上下铺"
    for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        S.box(f"{oid}_post{i}", "上下铺铁架床", pos=(cx + sx * (w / 2 - 0.03), h / 2, cz + sz * (d / 2 - 0.03)),
              size=(0.06, h, 0.06), color="#3b4654", material="金属", desc=desc)
    S.box(oid, "上下铺铁架床", pos=(cx, 0.45, cz), size=(w - 0.1, 0.16, d - 0.1), color="#3b4654", material="金属", desc=desc)
    S.box(f"{oid}_up", "上下铺铁架床", pos=(cx, 1.6, cz), size=(w - 0.1, 0.16, d - 0.1), color="#3b4654", material="金属", desc=desc)
    S.box(f"{oid}_rail", "上下铺铁架床", pos=(cx + side * (w / 2 - 0.02), 1.81, cz), size=(0.04, 0.26, d - 0.3),
          color="#3b4654", material="金属", desc=desc)
S.box("quilt_b", "下铺被褥", pos=(3.225, 0.58, -1.15), size=(0.75, 0.1, 1.5), color="#8c7b6a", material="布艺", desc="东侧后段下铺摊开的被褥")
S.box("towel_b", "毛巾", pos=(2.73, 1.62, -0.9), size=(0.03, 0.45, 0.5), color="#d9d4c8", material="布", desc="搭在东侧上铺护栏上的毛巾")
S.box("wardrobe", "双门衣柜", pos=(-3.4, 1.0, 0.4), size=(0.6, 2.0, 1.2), color="#8a7a66", material="木", desc="西墙靠门一侧的双门衣柜")
S.box("luggage_rack", "行李架", pos=(1.9, 0.25, -2.05), size=(1.4, 0.5, 0.5), color="#5c636e", material="金属", desc="北墙墙角的铁艺矮行李架")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0567042c0f000004", tod="夜晚", points=[((0.0, 2.6, -1.2), "#ffe3b8", 0.91), ((0.0, 1.5, -2.1), "#ffd9a6", 0.49)], ambient=("#57534d", 0.35))
S.camera("0567042c0f000004", "网咖-住宿区", viewpoint="standing", zone="free", pos=(0.0, 1.55, 2.0), look_at=(0.0, 1.15, -1.5), fov=60.0,
         note="站在房间南侧看三张上下铺，右侧是东墙前后两张，左后是西墙那张")
