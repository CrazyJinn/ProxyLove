# 书店  (Blender 5.2 LTS)
# 总平面：单房间——临街两层小书店的二楼书区（8 × 6 m）。入户门在 z+ 墙右侧，通向未建模的楼梯间（闭合门扇）；
# 临街窗在 z- 墙正中，窗下矮书台、两侧分别是护理专区矮书架与收银台，左右墙贴通顶分类书架。
import blend_lib as L

ROOM1 = "0549c2c86e800000"

H = L.location("05499753a6800000", name="书店")

H.room(ROOM1, "书店-二楼书区", at=(4.0, 0.0), size=(8.0, 6.0), height=2.8, wall=("#ebe7de", "乳胶漆"), floor=("#b39b78", "原木"), entry="z+")
H.door("door", between=(), at="0549c2c86e800000.z+", pos=2.08, size=(0.95, 2.05), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=0.0, size=(2.4, 1.5), sill=0.95, name="临街窗")
