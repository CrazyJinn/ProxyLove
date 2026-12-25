# 长江大桥  (Blender 5.2 LTS)
# 总平面：单 Spot 外景，没有墙与门。地面是江面（顶 -20），桥面与两侧护栏是 Spot 脚本里的薄板与长条，桥面比江面高 20 m。
import blend_lib as L

ROOM1 = "05179be0ef000013"

H = L.location("04f5d8ae3e800000", name="长江大桥")

H.room(ROOM1, "长江大桥-护栏段", at=(30.0, 0.0), size=(60.0, 8.0), height=9.0, wall=("#d8d6d0", "漆"), floor=("#2a3644", "默认"), shell="open", ground=(-20.0, "#2a3644"))
