# 沈暮雪家  (Blender 5.2 LTS)
# 总平面：高层公寓的一户。玄关在南（入户门朝楼道），客厅在北，隔墙上 x=1.6 一道 1.6 m 宽的敞口；客厅东墙整面落地窗。
import blend_lib as L

LIVING = "05673205eb800000"    # 客厅
HALL = "05753625ad400000"      # 玄关

H = L.location("054c00682e800001", name="沈暮雪家")

H.room(LIVING, "沈暮雪家-客厅", at=(0.0, 0.0), size=(6.0, 4.2), height=2.8, entry="z+",
       wall=("#c9ccd1", "漆"), floor=("#a7aab0", "瓷砖"))
H.room(HALL, "沈暮雪家-玄关", at=(1.6, 3.2), size=(2.4, 2.0), height=2.8, entry="z+",
       wall=("#c9ccd1", "漆"), floor=("#6f7278", "石"))

H.door("passage", between=(HALL, LIVING), at="05753625ad400000.z-", pos=0.0, size=(1.6, 2.2), name="客厅敞口")
H.door("entry_door", between=(), at="05753625ad400000.z+", pos=-0.2, size=(0.95, 2.1),
       panel=("#3a3d42", "金属"), name="入户门")                  # 通向楼道：未建模，闭合的门

H.window("win_city", on=LIVING, side="x+", pos=0.0, size=(3.6, 2.4), sill=0.15, name="落地窗")
