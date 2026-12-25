# 灵魂夹缝  (Blender 5.2 LTS)
# 总平面：单 Spot 外景，没有墙与门。地面是湖面（顶 -0.4，灰蓝），岸与岬角是 Spot 脚本里的薄板，物件立在板上。
import blend_lib as L

ROOM1 = "05179be0ef00000d"

H = L.location("04af8599a3c00000", name="灵魂夹缝")

H.room(ROOM1, "灵魂夹缝-未细分", at=(12.0, 0.0), size=(24.0, 14.0), height=3.0, wall=("#d8d6d0", "漆"), floor=("#6f7d86", "默认"), shell="open", ground=(-0.4, "#6f7d86"))
