# 街角咖啡店  (Blender 5.2 LTS)
# 总平面：街角咖啡店。座位区朝 z+ 开临街入口门，z- 是临街大窗；点餐台贴在座位区西侧（x-），净尺寸之间留 0.2 m 墙，
# 两间之间是一段 2.6 m 宽的真开口（没有门扇），点完单拐进座位区。两间的 z- 墙都临街，各带窗。
import blend_lib as L

SEATS = "05566046c7000000"     # 座位区 9 × 8
BAR = "05179be0ef000016"       # 点餐台 8 × 6

H = L.location("04c03a73cbc00001", name="街角咖啡店")

H.room(SEATS, "街角咖啡店-座位区", at=(0.0, 0.0), size=(9.0, 8.0), height=3.2, wall=("#b8a894", "乳胶漆"), floor=("#6e6257", "水泥自流平"), entry="z+")
H.door("door", between=(), at="05566046c7000000.z+", pos=1.3, size=(0.9, 2.0), name="临街入口门")
H.window("w_street", on=SEATS, side="z-", pos=0.0, size=(6.0, 2.0), sill=0.65, name="临街大窗")
H.room(BAR, "街角咖啡店-点餐台", at=(-8.7, 0.0), size=(8.0, 6.0), height=2.8, wall=("#b8a894", "乳胶漆"), floor=("#6e6257", "水泥自流平"), entry="x+")
H.window("w1", on=BAR, side="z-", pos=0.0, size=(2.2, 1.7), sill=0.75, name="窗")
H.door("passage_bar", between=(BAR, SEATS), at="05179be0ef000016.x+", pos=0.2, size=(2.6, 2.4), name="点餐台通座位区开口")
