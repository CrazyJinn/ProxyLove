# 漫展会场  (Blender 5.2 LTS)
# 总平面：南面是入口广场（外景，闸机与主题拱门在前）；展馆正门开在展厅区南墙；展厅区东墙开口通舞台区。
import blend_lib as L

HALL = "05319467c6c00006"     # 展厅区
PLAZA = "0536a8f275c00018"    # 入口区（外景）
STAGE = "053c78a279400000"    # 舞台区

H = L.location("04f5d8ae3e800009", name="漫展会场")

H.room(HALL, "漫展会场-展厅区", at=(5.0, 0.0), size=(10.0, 14.0), height=8.0, entry="z+",
       wall=("#cfd2d6", "乳胶漆"), floor=("#8f9296", "瓷砖"))
H.room(PLAZA, "漫展会场-入口区", at=(5.0, 16.2), size=(16.0, 18.0), height=9.0,
       wall=("#d8d6d0", "漆"), floor=("#85898f", "花岗岩"), shell="open", ground=(0.0, "#85898f"))
H.room(STAGE, "漫展会场-舞台区", at=(18.2, -3.0), size=(16.0, 18.0), height=9.0, entry="x-",
       wall=("#2e3338", "金属"), floor=("#3c4046", "混凝土"))

H.door("hall_gate", between=(HALL, PLAZA), at=f"{HALL}.z+", pos=0.0, size=(5.0, 4.0), name="展馆正门")
H.door("hall_stage", between=(HALL, STAGE), at=f"{HALL}.x+", pos=-0.25, size=(1.5, 3.0), name="展厅通舞台区开口")
