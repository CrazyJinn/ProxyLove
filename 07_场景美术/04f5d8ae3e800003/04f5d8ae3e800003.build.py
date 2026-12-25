# 星耀电竞基地  (Blender 5.2 LTS)
# 总平面：单层基地。大厅（12 × 8）在南侧居中，南墙正中入户玻璃门通楼前广场，门两侧落地窗；
# 训练馆（12 × 8）在大厅西侧，东墙南段开门通大厅；经理办公室（8 × 6）在大厅北墙外偏东，南墙东段开门通大厅，北墙开窗。
# 三处相通都是真开口：大厅 ↔ 门口 入户玻璃门、大厅 ↔ 训练馆 训练馆门、大厅 ↔ 办公区 办公室门。
# 门口是外景，广场地面比室内地坪低 0.2 m（门前两级平台补齐），四周往外铺 40 m；玻璃幕墙主立面临在大厅南墙外。
import blend_lib as L

TRAIN = "05179be0ef00001f"    # 训练馆
GATE = "052343e5c0000000"     # 门口（外景）
OFFICE = "0537db3a89400000"   # 办公区
LOBBY = "0537db3a89400002"    # 大厅

H = L.location("04f5d8ae3e800003", name="星耀电竞基地")

# 大厅 12 × 8：南墙正中入户玻璃门通门口、两侧落地窗，西墙南段开门通训练馆，北墙东段开门通办公区
H.room(LOBBY, "星耀电竞基地-大厅", at=(0.0, 0.0), size=(12.0, 8.0), height=3.2,
       wall=("#33373d", "吸音板"), floor=("#45484e", "抛光瓷砖"), entry="z+")

# 训练馆 12 × 8：大厅西侧（净尺寸间 0.2 m），东墙南段开门通大厅
H.room(TRAIN, "星耀电竞基地-训练馆", at=(-12.2, 0.0), size=(12.0, 8.0), height=3.2,
       wall=("#2e3238", "吸音板"), floor=("#3c4046", "深色橡胶地垫"), entry="x+")

# 办公区 8 × 6：大厅北墙外偏东（净尺寸间 0.2 m），南墙东段开门通大厅，北墙开窗
H.room(OFFICE, "星耀电竞基地-办公区", at=(1.0, -7.2), size=(8.0, 6.0), height=2.9,
       wall=("#3a3d44", "吸音板"), floor=("#4a463f", "深灰地毯"), entry="z+")

# 门口（外景）16 × 6：大厅南侧的楼前广场，玻璃幕墙主立面临在大厅南墙外（见门口 Spot 脚本）
H.room(GATE, "星耀电竞基地-门口", at=(0.0, 8.3), size=(16.0, 6.0), height=5.0,
       wall=("#d8d6d0", "漆"), floor=("#868c94", "花岗岩"), shell="open", ground=(-0.2, "#868c94"))

# 门窗
H.door("door_entry", between=(LOBBY, GATE), at=f"{LOBBY}.z+", pos=0.0, size=(3.6, 2.6), name="入户玻璃门")
H.window("w_lobby_w", on=LOBBY, side="z+", pos=-3.9, size=(3.0, 2.6), sill=0.3, name="大厅落地窗")
H.window("w_lobby_e", on=LOBBY, side="z+", pos=3.9, size=(3.0, 2.6), sill=0.3, name="大厅落地窗")
H.door("door_train", between=(TRAIN, LOBBY), at=f"{TRAIN}.x+", pos=2.9, size=(1.1, 2.1), name="训练馆门")
H.door("door_office", between=(OFFICE, LOBBY), at=f"{OFFICE}.z+", pos=2.9, size=(0.95, 2.05), name="办公室门")
H.window("window_n", on=OFFICE, side="z-", pos=0.74, size=(2.6, 1.6), sill=1.0, name="办公室北窗")
