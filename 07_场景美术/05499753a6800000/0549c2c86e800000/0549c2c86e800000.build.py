# 书店 / 书店-二楼书区  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0549c2c86e800000")    # 书店-二楼书区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("shelf_main", "分类书架墙", *K.box(0.35, 2.3, 2.8), pos=(0.17, 1.15, 1.6), color="#8a6f52", material="原木")
S.mesh("shelf_med", "分类书架", *K.box(0.4, 2.2, 2.6), pos=(7.8, 1.1, 1.7), color="#7d6549", material="原木")
S.mesh("shelf_nursing", "护理专区矮书架", *K.box(2.2, 1, 0.4), pos=(1.55, 0.5, 2.8), color="#6f5a42", material="原木")
S.mesh("sign_nursing", "护理专区标牌", *K.box(1.2, 0.35, 0.02), pos=(1.55, 1.75, 2.99), color="#2f5d8a", material="漆")
S.mesh("bench_low", "窗下矮书台", *K.box(2.6, 0.34, 0.35), pos=(4, 0.17, 2.83), color="#9c8b72", material="原木")
S.mesh("table_rec", "结账收银台", *K.box(1.2, 0.9, 0.6), pos=(6.9, 0.45, 2.4), color="#b0a494", material="原木")
S.mesh("island_left", "新书展示台", *K.box(1.8, 0.72, 0.6), pos=(2, 0.36, 1.7), color="#a08f76", material="原木")
S.mesh("island_right", "畅销推荐台", *K.box(1.8, 0.72, 0.6), pos=(6, 0.36, 1.7), color="#a08f76", material="原木")
S.mesh("stool_read_1_top", "阅读木凳", *K.box(0.34, 0.045, 0.32), pos=(3, 0.397, 2.4), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg0", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(2.865, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg1", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(3.135, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg2", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(3.135, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_1_leg3", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(2.865, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_2_top", "阅读木凳", *K.box(0.34, 0.045, 0.32), pos=(5, 0.397, 2.4), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg0", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(4.865, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg1", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(5.135, 0.188, 2.525), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg2", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(5.135, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("stool_read_2_leg3", "阅读木凳", *K.box(0.04, 0.375, 0.04), pos=(4.865, 0.188, 2.275), color="#8a6f52", material="原木")
S.mesh("sky_w1_黄昏", "窗外暮色", *K.box(3, 1.9, 0.02), pos=(4, 1.7, 3.2), color="#e8b98a", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0549c2c86e800001", "黄昏", points=[((4, 2.65, -0.6), "#ffffff", 1.3), ((4, 2.65, 1.6), "#fff1dc", 1.2), ((4, 1.5, 2.5), "#e8b98a", 0.6)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "0549c2c86e800001", "书店-二楼书区", pos=(4, 1.55, -2.74), look_at=(4, 1.2, 2.06), fov=60, viewpoint="standing", note="站门口正中沿中央通道往里看：尽头是临街窗与窗下矮书台，左后护理专区矮书架、右后收银台，两侧通顶分类书架")
