# 服装店  (Blender 5.2 LTS)
# 总平面：单房间——平价成衣店的店面（8 × 6 m，浅灰瓷砖地）。入户门在 z+ 墙右侧，通向未建模的店内通道（闭合门扇）；
# 橱窗在 z- 墙偏左（窗内站模特），右后角是试衣间，左右墙贴靠墙货架，西南角贴门是收银台。
import blend_lib as L

ROOM1 = "05179be0ef000003"

H = L.location("0507e713eac00000", name="服装店")

H.room(ROOM1, "服装店-未细分", at=(4.0, 0.0), size=(8.0, 6.0), height=2.9, wall=("#ded8ce", "漆"), floor=("#8f8578", "浅灰瓷砖"), entry="z+")
H.door("door", between=(), at="05179be0ef000003.z+", pos=1.44, size=(0.9, 2.0), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=-0.96, size=(1.6, 1.8), sill=0.7, name="橱窗")
