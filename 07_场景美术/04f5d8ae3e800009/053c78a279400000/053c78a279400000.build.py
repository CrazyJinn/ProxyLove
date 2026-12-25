# 漫展会场 / 漫展会场-舞台区  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("053c78a279400000")    # 漫展会场-舞台区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("stage_main", "主舞台台体", *K.box(12, 1.2, 5), pos=(18.2, 0.6, 9.5), color="#4a4038", material="金属")
S.mesh("led_screen", "应援主屏", *K.box(11, 4.5, 0.3), pos=(18.2, 3.5, 11.8), color="#1d3a5f", material="金属")
S.mesh("speaker_l", "线阵音箱塔·左", *K.box(1.2, 3.6, 1.2), pos=(11.2, 1.8, 11.2), color="#26292e", material="金属")
S.mesh("speaker_r", "线阵音箱塔·右", *K.box(1.2, 3.6, 1.2), pos=(25.2, 1.8, 11.2), color="#26292e", material="金属")
S.mesh("truss_lights", "灯光桁架", *K.box(15, 0.5, 0.5), pos=(18.2, 7.5, 7.5), color="#3a3f45", material="金属")
S.mesh("truss_back", "灯光桁架", *K.box(15, 0.5, 0.5), pos=(18.2, 7.5, 10.5), color="#3a3f45", material="金属")
S.mesh("curtain_l", "舞台幕布", *K.box(2, 6, 0.1), pos=(11.3, 4, 11.85), color="#2a1f4a", material="布")
S.mesh("curtain_r", "舞台幕布", *K.box(2, 6, 0.1), pos=(25.1, 4, 11.85), color="#2a1f4a", material="布")
S.mesh("side_screen_l", "舞台侧屏", *K.box(0.12, 4, 5), pos=(10.26, 4, 9), color="#3a6fd8", material="发光")
S.mesh("side_screen_r", "舞台侧屏", *K.box(0.12, 4, 5), pos=(26.14, 4, 9), color="#3a6fd8", material="发光")
S.mesh("stage_step", "台口台阶", *K.box(3, 0.6, 0.8), pos=(18.2, 0.3, 6.6), color="#4a4038", material="金属")
S.mesh("barrier_l", "舞台隔离栏", *K.box(5.6, 1.1, 0.08), pos=(13.8, 0.55, 6.2), color="#8a8f98", material="金属")
S.mesh("barrier_r", "舞台隔离栏", *K.box(5.6, 1.1, 0.08), pos=(22.6, 0.55, 6.2), color="#8a8f98", material="金属")
S.mesh("foh_desk", "调音控台", *K.box(1.8, 1.05, 0.8), pos=(22.6, 0.525, 1), color="#26292e", material="金属")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "053c78a279400001", "白天", points=[((18.2, 6.5, 7.5), "#ffffff", 1.82), ((18.2, 5, 10), "#ffd9a0", 1.26), ((18.2, 8, 1), "#e8ecf5", 1.1)], ambient=("#5a6270", 0.5))
K.camera(S.hexid, "053c78a279400001", "漫展会场-主舞台", pos=(18.2, 1.65, -3.5), look_at=(18.2, 1.65, 10.5), fov=60, viewpoint="standing", note="站在观众区后排正对舞台，看主屏、台口与两侧音箱塔")
