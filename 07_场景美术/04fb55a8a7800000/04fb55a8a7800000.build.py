# 理发店  (Blender 5.2 LTS)
# 总平面：单房间——社区美式 barbershop 的剪发区（8 × 6 m，黑白格瓷砖地）。入户门在 z+ 墙左侧，通向未建模的街道（闭合门扇）；
# 临街窗在 x-（西）墙中段，窗下是等候长凳；北墙（z-）贴长镜台，东北角洗头床。
import blend_lib as L

ROOM1 = "05179be0ef000018"

H = L.location("04fb55a8a7800000", name="理发店")

H.room(ROOM1, "理发店-剪发区", at=(4.0, 0.0), size=(8.0, 6.0), height=2.7, wall=("#3d3a36", "漆"), floor=("#55524e", "黑白格瓷砖"), entry="z+")
H.door("door", between=(), at="05179be0ef000018.z+", pos=-1.52, size=(0.9, 2.0), name="入户门")
H.window("w1", on=ROOM1, side="x-", pos=0.75, size=(1.5, 1.4), sill=0.8, name="临街窗")
