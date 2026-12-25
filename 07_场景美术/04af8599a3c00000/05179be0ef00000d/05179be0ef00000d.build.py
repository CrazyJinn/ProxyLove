# 灵魂夹缝 / 灵魂夹缝-未细分  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef00000d")    # 灵魂夹缝-未细分

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("shore_main", "岸边草地", *K.box(40, 0.3, 6), pos=(13.88, -0.15, -4.18), rot=41.6, color="#5e6148", material="毯")
S.mesh("shore_point", "岬角草地", *K.box(8.5, 0.3, 9.5), pos=(13.78, -0.15, 6.09), rot=41.6, color="#5e6148", material="毯")
S.mesh("cottage", "原木茅草屋", *K.box(4, 3, 3.2), pos=(13.05, 1.5, 5.78), rot=61.6, color="#8a7350", material="原木茅草")
S.mesh("reeds_near", "芦苇丛近", *K.box(2.8, 1.8, 0.8), pos=(7.23, 0.45, -2.73), color="#7d7a54", material="芦苇")
S.mesh("reeds_mid", "芦苇丛中", *K.box(3.5, 1.7, 0.8), pos=(8.69, 0.4, 3.92), color="#74714e", material="芦苇")
S.mesh("reeds_left", "芦苇丛左", *K.box(3, 1.6, 0.8), pos=(2.33, 0.35, -1.73), color="#74714e", material="芦苇")
S.mesh("reeds_right", "芦苇丛远", *K.box(3, 1.5, 0.8), pos=(8.74, 0.3, 10.64), color="#6d6b4c", material="芦苇")
S.mesh("stones", "浅滩卵石带", *K.box(6, 0.3, 1.4), pos=(9.19, -0.3, 0.35), rot=41.6, color="#7c786e", material="卵石")
S.mesh("stones_left", "浅滩卵石堆·左", *K.box(2.4, 0.3, 1.2), pos=(4.78, -0.3, -2.23), rot=41.6, color="#7c786e", material="卵石")
S.mesh("stones_right", "浅滩卵石堆·右", *K.box(2, 0.3, 1.2), pos=(11.39, -0.3, 1.63), rot=41.6, color="#7c786e", material="卵石")
S.mesh("mist_far", "对岸薄雾", *K.box(140, 2.4, 0.02), pos=(-11.68, 0.8, 24.61), rot=41.6, color="#8e8f96", glow=0.9, material="发光", kind="far")
S.mesh("ridge_near", "对岸山林剪影·近", *K.box(90, 6, 0.02), pos=(-26.88, 2.6, 19.14), rot=41.6, color="#444c58", glow=0.7, material="发光", kind="far")
S.mesh("ridge_far", "对岸山林剪影·远", *K.box(160, 9, 0.02), pos=(-20.31, 4.1, 34.33), rot=41.6, color="#3a4450", glow=0.6, material="发光", kind="far")
S.mesh("dusk_glow", "暮霞", *K.box(180, 14, 0.02), pos=(-18.98, 6.6, 44.88), rot=41.6, color="#9a6e6e", glow=0.8, material="发光", kind="far")
S.mesh("sky_dusk", "暮色天幕", *K.box(220, 50, 0.02), pos=(-30.27, 24.6, 45.55), rot=41.6, color="#4a4258", glow=0.8, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04af869238800000", "黄昏", points=[((4, 3, 6), "#f0a860", 1.54), ((11, 3, 2), "#e0b890", 2)], ambient=("#3d4453", 0.5))
K.camera(S.hexid, "04af869238800000", "灵魂夹缝", pos=(16.2, 1.6, -6.8), look_at=(7.5, 1.1, 3), fov=60, viewpoint="standing", note="站在南岸草地上朝西北看湖：左前是浅滩芦苇与卵石，右侧岬角上一间茅草屋，湖面尽头的对岸山林浸在暮色薄雾里")
