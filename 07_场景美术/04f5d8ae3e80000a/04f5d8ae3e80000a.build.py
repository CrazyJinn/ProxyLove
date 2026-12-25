# 林梦家  (Blender 5.2 LTS)
# 总平面：入户门开进客厅（南墙东侧）；电竞房、卧室并排在客厅北侧，南墙与客厅北墙相对，内门开在电视墙两侧，都是真开口；
#         两间卧室按同一层摆（库里没有叠层）。院门口是院墙外的敞开外景，单独摆在东边远处，不带墙与门。
import blend_lib as L

GAME = "052302c5b9800000"
BED = "053bc9e51bc00000"
LIVE = "053bc9e51bc00001"
GATE = "053cfff4b3c00000"

H = L.location("04f5d8ae3e80000a", name="林梦家")

# ── 客厅：真正的入口，保留入户门；西墙整面落地窗 ──
H.room(LIVE, "林梦家-客厅", at=(0.0, 0.0), size=(7.0, 5.5), height=3.2, wall=("#d5d2cc", "乳胶漆"), floor=("#84807a", "浅色大板砖"), entry="z+")
H.door("door", between=(), at="053bc9e51bc00001.z+", pos=2.6, size=(0.95, 2.0), name="入户门")
H.window("w1", on=LIVE, side="x-", pos=0.0, size=(4.5, 2.6), sill=0.4, name="落地窗")

# ── 电竞房：客厅北侧偏西，内门在电视墙西侧 ──
H.room(GAME, "林梦家-电竞房", at=(-1.3, -5.95), size=(4.5, 6.0), height=3.0, wall=("#3a3d44", "乳胶漆"), floor=("#4a4d55", "深色岩板"), entry="z+")
H.door("door_game", between=(LIVE, GAME), at="053bc9e51bc00001.z-", pos=-2.3, size=(0.85, 2.0), name="电竞房内门")
H.window("w_game", on=GAME, side="z-", pos=0.0, size=(2.6, 2.2), sill=0.6, name="电竞房窗")

# ── 卧室：电竞房东侧，内门在电视墙东侧 ──
H.room(BED, "林梦家-卧室", at=(3.15, -6.2), size=(4.0, 6.5), height=3.0, wall=("#d5d2cc", "乳胶漆"), floor=("#84807a", "浅色大板砖"), entry="z+")
H.door("door_bed", between=(LIVE, BED), at="053bc9e51bc00001.z-", pos=2.75, size=(0.85, 2.0), name="卧室内门")
H.window("w_bed", on=BED, side="z-", pos=0.0, size=(2.6, 2.2), sill=0.6, name="卧室窗")

# ── 院门口：敞开外壳，只有一整块巷道地面 ──
H.room(GATE, "林梦家-门外", at=(124.1, 0.0), size=(16.0, 8.0), height=7.0, wall=("#d8d6d0", "漆"), floor=("#a8a49c", "花岗岩"), shell="open", ground=(0.0, "#77746e"))
