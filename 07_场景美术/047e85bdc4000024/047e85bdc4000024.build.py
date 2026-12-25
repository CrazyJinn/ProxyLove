# 酒店  (Blender 5.2 LTS)
# 总平面：一间客房（Spot 酒店-客房，4.5 m × 3.5 m）。入口在 z+ 墙偏东；北墙一扇窗（晨光进来），双人床床头靠北窗、
# 床身贴西墙；东墙电视矮柜 + 壁挂电视正对床，东北角工作桌；西墙南段衣柜（带穿衣镜）。
import blend_lib as L

ROOM1 = "05179be0ef000017"

H = L.location("047e85bdc4000024", name="酒店")

H.room(ROOM1, "酒店-客房", at=(2.25, 0.0), size=(4.5, 3.5), height=2.8, wall=("#cfc8bf", "乳胶漆"), floor=("#8a7a66", "地毯"), entry="z+")
H.door("door", between=(), at="05179be0ef000017.z+", pos=0.6, size=(0.85, 1.95), name="入户门")
H.window("w1", on=ROOM1, side="z-", pos=0.0, size=(1.9, 1.7), sill=0.65, name="窗")
