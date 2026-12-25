# 瑜伽馆  (Blender 5.2 LTS)
# 总平面：一间练习大厅（Spot 瑜伽馆-练习室，12 m × 8 m）。入口在 z+ 墙东段，门东侧换鞋凳、西侧前台；
# 北墙西段大窗（上午阳光进来），北墙东段整面镜墙正对入口；东墙辅具架与备用垫卷架。
import blend_lib as L

ROOM1 = "05489f3ad3800000"

H = L.location("0548420441400000", name="瑜伽馆")

H.room(ROOM1, "瑜伽馆-练习室", at=(6.0, 0.0), size=(12.0, 8.0), height=3.2, wall=("#e8e4dc", "乳胶漆"), floor=("#c9b48f", "原木"), entry="z+")
H.door("door", between=(), at="05489f3ad3800000.z+", pos=4.4, size=(1.0, 2.1), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=-3.0, size=(2.4, 1.8), sill=0.9, name="窗")
