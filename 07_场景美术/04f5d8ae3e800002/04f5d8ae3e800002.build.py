# 南滨路  (Blender 5.2 LTS)
# 总平面：两处外景各占一块地面——地面比房间范围四周宽出 40 m，所以两处沿 x 分开摆，互不压住。
#   南滨路-滨江步道：沿江的红色塑胶跑步道，江在 -z 侧，一排金属护栏；路面就是地面。
#   南滨路-江边树下：步道旁的花岗岩临江露天餐座，江在 -z 侧，护栏外是江面，大树罩着餐桌。
import blend_lib as L

ROOM1 = "05179be0ef000014"
ROOM2 = "05756117b2000000"

H = L.location("04f5d8ae3e800002", name="南滨路")

H.room(ROOM1, "南滨路-滨江步道", at=(22.0, 0.0), size=(44.0, 6.0), height=5.0, wall=("#d8d6d0", "漆"), floor=("#8a4a42", "塑胶跑道"), shell="open", ground=(0.0, "#8a4a42"))
H.room(ROOM2, "南滨路-江边树下", at=(151.0, 0.0), size=(14.0, 12.0), height=7.0, wall=("#d8d6d0", "漆"), floor=("#9a958c", "花岗岩"), shell="open", ground=(0.0, "#9a958c"))
