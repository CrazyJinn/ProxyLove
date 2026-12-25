# 小酒馆  (Blender 5.2 LTS)
# 总平面：单房间——小酒馆的吧台区（8 × 6 m，木质墙板）。入户门在 z+ 墙右侧偏中，通向未建模的街道（闭合门扇）；
# 临街窗在 x+ 墙靠入口一侧，窗边放高脚凳；北墙（z-）是酒架与吧台，西北角是卡座。
import blend_lib as L

ROOM1 = "05319467c6c00002"

H = L.location("05317fdd19000000", name="小酒馆")

H.room(ROOM1, "小酒馆-吧台区", at=(4.0, 0.0), size=(8.0, 6.0), height=2.9, wall=("#4a3b32", "木质墙板"), floor=("#5b4636", "原木"), entry="z+")
H.door("door", between=(), at="05319467c6c00002.z+", pos=1.6, size=(1.0, 2.1), name="入户门")
H.window("win_east", on=ROOM1, side="x+", pos=1.17, size=(1.2, 1.2), sill=0.9, name="临街窗")
