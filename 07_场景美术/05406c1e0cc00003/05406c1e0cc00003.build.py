# 网咖  (Blender 5.2 LTS)
# 总平面：南面临街是门口（外景）；玻璃门内是未建模的大厅，大厅后面是训练区，训练区东墙开门通住宿区。
import blend_lib as L

TRAIN = "0540eb5467400000"    # 训练区
GATE = "055632ae79400000"     # 门口（外景）
DORM = "0567042c0f000003"     # 住宿区

H = L.location("05406c1e0cc00003", name="网咖")

H.room(TRAIN, "网咖-训练区", at=(4.0, 0.0), size=(8.0, 6.0), height=3.0, entry="z+",
       wall=("#565b63", "乳胶漆"), floor=("#3d4046", "瓷砖"))
H.door("door", between=(), at=f"{TRAIN}.z+", pos=2.16, size=(1.6, 2.1), name="训练区大门")
H.room(GATE, "网咖-门口", at=(4.0, 11.8), size=(14.0, 12.0), height=5.0,
       wall=("#d8d6d0", "漆"), floor=("#5c6066", "混凝土"), shell="open", ground=(0.0, "#5c6066"))
H.room(DORM, "网咖-住宿区", at=(11.9, 0.0), size=(7.4, 4.6), height=2.8, entry="x-",
       wall=("#7d7a74", "乳胶漆"), floor=("#4a4a4c", "瓷砖"))
H.door("d_train_dorm", between=(TRAIN, DORM), at=f"{TRAIN}.x+", pos=1.65, size=(0.9, 2.1), name="训练区通往住宿区内门")
