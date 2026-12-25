# 马路  (Blender 5.2 LTS)
# 总平面：单 Spot 外景，没有墙与门。地面是路口的沥青路面（顶 0），四条人行道与临街楼是 Spot 脚本里的物件。
import blend_lib as L

ROOM1 = "05179be0ef000015"

H = L.location("047e85bdc4000025", name="马路")

H.room(ROOM1, "马路-路口", at=(10.0, 0.0), size=(20.0, 20.0), height=6.0, wall=("#d8d6d0", "漆"), floor=("#2a2c30", "沥青"), shell="open", ground=(0.0, "#2a2c30"))
