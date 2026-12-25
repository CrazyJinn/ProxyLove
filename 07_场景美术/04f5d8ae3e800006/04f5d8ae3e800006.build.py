# 超市  (Blender 5.2 LTS)
# 总平面：一间沿街超市的店内（14 m × 10 m），只有这一个 Spot。南墙临街：入口门与整面临街窗都在南墙；
# 门外是街道，不建模——门放闭合门扇，窗外的天色由店内 Spot 脚本的天色卡给出。
import blend_lib as L

ROOM1 = "05319467c6c00000"

H = L.location("04f5d8ae3e800006", name="超市")

H.room(ROOM1, "超市-店内", at=(7.0, 0.0), size=(14.0, 10.0), height=3.4, wall=("#dcdcd4", "乳胶漆"),
       floor=("#b0b6ba", "瓷砖"), entry="z+")
H.door("door", between=(), at="05319467c6c00000.z+", pos=1.6, size=(1.6, 2.4), name="入口门")
H.window("win_front", on=ROOM1, side="z+", pos=-3.2, size=(5.0, 2.0), sill=0.8, name="临街窗")
