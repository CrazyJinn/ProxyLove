# 连锁咖啡店  (Blender 5.2 LTS)
# 总平面：一间座位区（Spot 连锁咖啡店-座位区，8 m × 6 m）。入口在 z+ 墙偏东，门旁东墙立式菜单牌；
# 北墙整面落地大窗，窗下长条卡座；西墙双人对桌；东墙自助台与绿植。
import blend_lib as L

ROOM1 = "05179be0ef000019"

H = L.location("04f5d8ae3e800004", name="连锁咖啡店")

H.room(ROOM1, "连锁咖啡店-座位区", at=(4.0, 0.0), size=(8.0, 6.0), height=2.9, wall=("#e8e2d8", "漆"), floor=("#9c8e7e", "浅木复合地板"), entry="z+")
H.door("door", between=(), at="05179be0ef000019.z+", pos=2.88, size=(0.95, 2.0), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=0.0, size=(3.2, 2.2), sill=0.6, name="窗")
