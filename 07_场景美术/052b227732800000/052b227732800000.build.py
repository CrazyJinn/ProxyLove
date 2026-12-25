# 火锅店  (Blender 5.2 LTS)
# 总平面：一间卡座就餐区（Spot 火锅店-火锅店，8 m × 6 m）。入口在 z+ 墙偏东，北墙一扇窗；
# 西侧两人卡座（火锅桌 + 南北对坐高背沙发），北窗下临窗小方桌与邻桌四人方桌，东墙调料台与饮料柜。
import blend_lib as L

ROOM1 = "052b27f615400000"

H = L.location("052b227732800000", name="火锅店")

H.room(ROOM1, "火锅店-火锅店", at=(4.0, 0.0), size=(8.0, 6.0), height=2.9, wall=("#a89684", "瓷砖"), floor=("#5c554c", "瓷砖"), entry="z+")
H.door("door", between=(), at="052b27f615400000.z+", pos=2.33, size=(1.0, 2.0), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=0.87, size=(2.4, 1.6), sill=0.9, name="窗")
