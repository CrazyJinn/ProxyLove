# 八楼出租屋  (Blender 5.2 LTS)
# 总平面：外间门厅在南（入户门朝楼道），内间卧室在北，隔墙上 x=0.4 一道内门；卧室北墙一扇旧窗，门厅东墙高处一扇小窗。
import blend_lib as L

HALL = "052300baa9800001"    # 门厅
BED = "052300baa9800000"     # 卧室

H = L.location("04f5d8ae3e800001", name="八楼出租屋")

H.room(HALL, "门厅", at=(0.0, 1.3), size=(3.6, 2.6), height=2.6,
       wall=("#8a9484", "漆"), floor=("#6b5f52", "原木地板"))
H.room(BED, "卧室", at=(0.0, -1.7), size=(3.6, 3.0), height=2.6,
       wall=("#8a9484", "漆"), floor=("#6b5f52", "原木地板"))

H.door("inner_door", between=(HALL, BED), at="052300baa9800001.z-", pos=0.4, size=(0.85, 1.95), name="卧室内门")
H.door("entry_door", between=(HALL,), at="052300baa9800001.z+", pos=-1.0, size=(0.85, 1.95),
       panel=("#7c8794", "金属"), name="入户门")                   # 通向楼道：未建模，闭合的薄铁门

H.window("w_bed", on=BED, side="z-", pos=0.0, size=(1.2, 1.3), sill=0.8, name="卧室旧窗")
H.window("w_hall", on=HALL, side="x+", pos=-0.5, size=(0.6, 0.5), sill=1.35, name="厨房小窗")
