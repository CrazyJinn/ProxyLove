# 康复中心  (Blender 5.2 LTS)
# 总平面：临街一层的康复中心，南侧临街。门口（外景）在南，玻璃主门内是前台（前厅，进门与训练大厅之间的缓冲）；
# 前台北面是训练大厅，训练大厅东墙外是花园（外景，患者户外活动场地）。
# 三处相通都是真开口：门口 → 前台 玻璃主门、前台 → 训练大厅 大厅门、训练大厅 → 花园 花园玻璃门。
# 两个外景的地面各往外铺 40 m、互相叠压：花园的草坪面高一层，门口镜头里人行道以外露出的是街边绿化带；
# 门口的人行道由门口 Spot 脚本里的一块薄板铺出来，与室内地面齐平。
import blend_lib as L

ROOM1 = "052b10c082800000"   # 训练大厅
ROOM2 = "05369c274b000000"   # 门口（外景）
ROOM3 = "053c967372800000"   # 前台
ROOM4 = "054594ee89c00000"   # 花园（外景）

H = L.location("04f5d8ae3e80000c", name="康复中心")

# 训练大厅 12 × 8：南墙开门通前台，东墙开门通花园，北墙开窗
H.room(ROOM1, "康复中心-训练大厅", at=(0.0, 0.0), size=(12.0, 8.0), height=3.0,
       wall=("#e8eae6", "乳胶漆"), floor=("#b4bcc0", "浅灰塑胶"), entry="z+")

# 前台 8 × 6.5：紧贴训练大厅南侧（净尺寸间 0.2 m），南墙开玻璃主门通门口，西墙开窗
H.room(ROOM3, "康复中心-前台", at=(0.0, 7.45), size=(8.0, 6.5), height=3.2,
       wall=("#e8eae6", "乳胶漆"), floor=("#b4bcc0", "浅灰塑胶"), entry="z+")

# 门口（外景）10 × 12：紧贴前海南侧（净尺寸间 0.2 m），主立面临在其北缘
H.room(ROOM2, "康复中心-门口", at=(0.0, 16.9), size=(10.0, 12.0), height=6.0,
       wall=("#d8d6d0", "漆"), floor=("#b9b4ac", "混凝土"), shell="open", ground=(-0.04, "#b9b4ac"))

# 花园（外景）12 × 10：转 90° 摆在训练大厅东墙外（净尺寸间 0.2 m），本地 z- 朝西对着主楼
H.room(ROOM4, "康复中心-花园", at=(11.2, 0.0), size=(12.0, 10.0), height=6.0, rot_z=90,
       wall=("#d8d6d0", "漆"), floor=("#8aa36f", "草坪"), shell="open", ground=(-0.02, "#8aa36f"))

# 门窗
H.window("w1", on=ROOM1, side="z-", pos=-4.6, size=(1.8, 1.8), sill=0.7, name="北窗")
H.window("w_hall", on=ROOM3, side="x-", pos=-2.4, size=(1.1, 2.2), sill=0.0, name="西窗")
H.door("door", between=(ROOM1, ROOM3), at=f"{ROOM1}.z+", pos=2.0, size=(1.8, 2.2), name="大厅门")
H.door("door_entry", between=(ROOM3, ROOM2), at=f"{ROOM3}.z+", pos=0.0, size=(2.6, 2.3), name="玻璃主门")
H.door("door_garden", between=(ROOM1, ROOM4), at=f"{ROOM1}.x+", pos=-2.6, size=(2.2, 2.3), name="花园玻璃门")
