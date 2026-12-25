# 路边摊  (Blender 5.2 LTS)
# 总平面：单 Spot 外景，没有墙与门。地面是夜市摊区的沥青路面（顶 0），摊车、桌子与两侧的卷帘门店面是 Spot 脚本里的物件。
import blend_lib as L

ROOM1 = "05319467c6c00004"

H = L.location("04f5d8ae3e80000b", name="路边摊")

H.room(ROOM1, "路边摊-夜市摊区", at=(7.0, 0.0), size=(14.0, 12.0), height=6.0, wall=("#d8d6d0", "漆"), floor=("#26282e", "沥青"), shell="open", ground=(0.0, "#26282e"))
