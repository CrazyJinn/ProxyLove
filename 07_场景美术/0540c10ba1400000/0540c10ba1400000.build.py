# 美术馆  (Blender 5.2 LTS)
# 总平面：街角美术馆。门厅朝 z+ 开临街玻璃门与两扇落地窗；展厅贴在门厅正后方（z-），净尺寸之间留 0.2 m 墙，
# 门厅后墙正中的展厅入口是真开口（能看见展厅尽头的主画）。
import blend_lib as L

LOBBY = "0540e48376400000"     # 门厅 8 × 6
HALL = "0540e48376400001"      # 展厅 14 × 10

H = L.location("0540c10ba1400000", name="美术馆")

H.room(LOBBY, "美术馆-门厅", at=(0.0, 0.0), size=(8.0, 6.0), height=4.2, wall=("#e8e6e0", "乳胶漆"), floor=("#c9c5bd", "瓷砖"), entry="z+")
H.door("door", between=(), at="0540e48376400000.z+", pos=0.0, size=(2.4, 2.6), panel=("#a8c0d0", "玻璃"), name="入户门")
H.window("win_left", on=LOBBY, side="z+", pos=-2.65, size=(2.8, 3.0), sill=0.6, name="窗")
H.window("win_right", on=LOBBY, side="z+", pos=2.65, size=(2.8, 3.0), sill=0.6, name="窗")
H.room(HALL, "美术馆-展厅", at=(0.0, -8.2), size=(14.0, 10.0), height=4.5, wall=("#eae8e2", "乳胶漆"), floor=("#b7b2a8", "瓷砖"), entry="z+")
H.door("passage_hall", between=(LOBBY, HALL), at="0540e48376400000.z-", pos=0.0, size=(2.2, 2.6), name="展厅入口")
