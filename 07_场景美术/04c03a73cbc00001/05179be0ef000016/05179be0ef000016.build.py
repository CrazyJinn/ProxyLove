# 街角咖啡店 / 街角咖啡店-点餐台  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef000016")    # 街角咖啡店-点餐台

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("counter_a", "吧台横段", *K.box(2.2, 1.1, 0.7), pos=(-8.1, 0.55, 2.65), color="#7a5c3e", material="原木")
S.mesh("counter_b", "吧台侧段", *K.box(0.7, 1.1, 0.9), pos=(-12.35, 0.55, 1.31), color="#7a5c3e", material="原木")
S.mesh("back_cabinet", "后柜", *K.box(0.9, 0.9, 0.7), pos=(-5.15, 0.45, 2.65), color="#5e4a34", material="原木")
S.mesh("display_case", "蛋糕展示柜", *K.box(1, 1.3, 0.6), pos=(-9.7, 0.65, 2.7), color="#c9c4bc", material="玻璃")
S.mesh("espresso_machine", "意式咖啡机", *K.box(0.75, 0.5, 0.5), pos=(-7.7, 1.35, 2.7), color="#b8bcc4", material="金属")
S.mesh("grinder", "磨豆机", *K.cylinder(0.2, 0.5), pos=(-5.35, 0.9, 2.65), color="#2a2a2a", material="金属", smooth=True)
S.mesh("milk_fridge", "牛奶冰箱", *K.box(0.6, 1.2, 0.6), pos=(-6.15, 0.6, 2.65), color="#c8ccd0", material="金属")
S.mesh("menu_board", "黑板菜单", *K.box(1.3, 1, 0.02), pos=(-6.3, 2.1, 2.98), color="#26262a", material="漆")
S.mesh("wall_shelf", "墙上置物架", *K.box(0.3, 0.04, 0.9), pos=(-12.55, 1.55, 1.31), color="#7a5c3e", material="原木")
S.mesh("sky_w1_清晨", "窗外天光", *K.box(2.8, 2.1, 0.02), pos=(-8.7, 1.6, 3.2), color="#e6eef7", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04c03a73cbc00004", "清晨", points=[((-8.1, 2.2, 0.75), "#ffd9a0", 1.54), ((-10.2, 2.3, -1.6), "#ffd9a0", 0.7)], ambient=("#4a4238", 0.3))
K.camera(S.hexid, "04c03a73cbc00004", "街角咖啡店-点餐台", pos=(-9.5, 1.6, -2.91), look_at=(-7.7, 0.8, 1.88), fov=60, viewpoint="standing", note="站在吧台西南侧的墙边，斜看北墙吧台上的意式咖啡机、蛋糕柜与黑板菜单，右侧东墙的开口通座位区")
