# 登山步道  (Blender 5.2 LTS)
# 总平面：两处外景各占一块地面——地面比房间范围四周宽出 40 m，所以两处沿 x 分开摆，互不压住。
#   登山步道-全线：半山的林间石阶（沿 -z 方向上坡）与右侧的半山木质观景台；地面是山坡的绿。
#   登山步道-山顶：山顶平台，地面比平台低 4 m，是薄雾里的山下。
import blend_lib as L

ROOM1 = "05319467c6c00008"
ROOM2 = "053d0e7275400000"

H = L.location("04f5d8ae3e800007", name="登山步道")

H.room(ROOM1, "登山步道-全线", at=(7.0, 0.0), size=(14.0, 18.0), height=7.0, wall=("#d8d6d0", "漆"), floor=("#9c9488", "混凝土"), shell="open", ground=(0.0, "#6f7d5e"))
H.room(ROOM2, "登山步道-山顶", at=(121.0, 0.0), size=(14.0, 14.0), height=7.0, wall=("#d8d6d0", "漆"), floor=("#a39a8c", "混凝土"), shell="open", ground=(-4.0, "#7a8a96"))
