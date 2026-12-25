# 苏晓禾家  (Blender 5.2 LTS)
# 总平面：独居公寓。门厅在南（入户门朝楼道），客厅在北，隔墙上正对入户门一道敞口；客厅北墙一扇窗。
import blend_lib as L

LIVING = "0549ef349b400000"    # 客厅
HALL = "0556573b7b400000"      # 门厅

H = L.location("0549441f52800000", name="苏晓禾家")

H.room(LIVING, "苏晓禾家-客厅", at=(0.0, 0.0), size=(4.6, 3.5), height=2.8, entry="z+",
       wall=("#e8e4dc", "乳胶漆"), floor=("#c9a87c", "原木地板"))
H.room(HALL, "苏晓禾家-门厅", at=(0.35, 3.15), size=(2.2, 2.4), height=2.8, entry="z+",
       wall=("#e8e4dc", "乳胶漆"), floor=("#c9a87c", "原木地板"))

H.door("passage", between=(HALL, LIVING), at="0556573b7b400000.z-", pos=0.0, size=(1.2, 2.2), name="客厅敞口")
H.door("entry_door", between=(), at="0556573b7b400000.z+", pos=0.0, size=(0.95, 2.05),
       panel=("#7c6a58", "木"), name="入户门")                  # 通向楼道：未建模，闭合的门

H.window("w1", on=LIVING, side="z-", pos=-0.3, size=(1.8, 1.6), sill=0.8, name="北窗")
