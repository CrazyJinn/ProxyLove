# 长江大桥 / 长江大桥-护栏段  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef000013")    # 长江大桥-护栏段

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("deck_near", "桥面·近段", *K.box(14.3, 0.2, 8), pos=(34.85, -0.1, 0), color="#4a4d52", material="混凝土")
S.mesh("deck_far", "桥面·远段", *K.box(36, 0.2, 8), pos=(60, -0.1, 0), color="#43464b", material="混凝土")
S.mesh("railing_n_near", "金属护栏·北侧近段", *K.box(14.3, 1.1, 0.08), pos=(34.85, 0.55, 3.9), color="#6a7078", material="金属")
S.mesh("railing_n_far", "金属护栏·北侧远段", *K.box(36, 1.1, 0.08), pos=(60, 0.55, 3.9), color="#5d636b", material="金属")
S.mesh("railing_s_near", "金属护栏·南侧近段", *K.box(6, 1.1, 0.08), pos=(31, 0.55, -3.9), color="#6a7078", material="金属")
S.mesh("railing_s_far", "金属护栏·南侧远段", *K.box(44, 1.1, 0.08), pos=(56, 0.55, -3.9), color="#5d636b", material="金属")
S.mesh("lamppost_1", "桥面路灯·近", *K.cylinder(0.18, 8), pos=(33, 0, 3.2), color="#39404a", material="金属", smooth=True)
S.mesh("lamp_head_1", "路灯冷白光", *K.sphere(0.5), pos=(33, 8.1, 3.2), color="#cfe0ee", glow=1.5, material="发光", smooth=True)
S.mesh("lamppost_2", "桥面路灯·远", *K.cylinder(0.18, 8), pos=(43, 0, 3.2), color="#39404a", material="金属", smooth=True)
S.mesh("lamp_head_2", "灯头·远", *K.sphere(0.5), pos=(43, 8.1, 3.2), color="#cfe0ee", glow=1.5, material="发光", smooth=True)
S.mesh("far_light_a", "对岸灯火", *K.box(0.2, 0.6, 1.2), pos=(114.8, -6, 12), color="#ffd9a0", glow=1.6, material="发光", scenes=["04fb568006c00000"])
S.mesh("far_light_b", "对岸灯火", *K.box(0.2, 0.6, 1.2), pos=(114.8, -9, -8), color="#ffd9a0", glow=1.6, material="发光", scenes=["04fb568006c00000"])
S.mesh("far_shore_night", "对岸夜色", *K.box(240, 32, 0.02), pos=(115, -4, 30),
       rot=90, color="#1e2836", glow=0.9, material="发光", scenes=["04fb568006c00000"], kind="far")
S.mesh("far_haze_morning", "对岸晨雾", *K.box(240, 32, 0.02), pos=(115, -4, 30), rot=90, color="#a9b2ba", material="发光", scenes=["056ca25e5b400002"], kind="far")
S.mesh("mist_band", "江面晨雾", *K.box(240, 10, 0.02), pos=(90, -16, 30), rot=90, color="#cdd5da", material="发光", scenes=["056ca25e5b400002"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04fb568006c00000", "夜晚", points=[((33, 8.1, 3.2), "#cfe0ee", 1.82), ((29, 3.5, -0.8), "#9ab0d0", 3.5)], ambient=("#26323f", 0.55))
K.lights(S.hexid, "056ca25e5b400002", "清晨", points=[((36, 9, 20), "#ffe2c0", 1.68), ((33, 8.1, 3.2), "#cfe0ee", 0.56)], ambient=("#6a7580", 0.4))
K.camera(S.hexid, "04fb568006c00000", "长江大桥-护栏段", pos=(25.5, 1.55, 0.9), look_at=(46, 0.8, 4.2), fov=60, viewpoint="standing", note="站在桥面西侧朝东看：脚下桥面向前延伸，左侧北护栏与路灯，右侧栏外是下沉的江面与对岸灯火")
K.camera(S.hexid, "056ca25e5b400002", "长江大桥-护栏段-清晨", pos=(27, 1.6, -2.2), look_at=(44, 0.9, 3.2), fov=62, viewpoint="standing", note="站在桥面南侧朝东北看：左侧北护栏一路向前，跑道伸向桥面最高点，右侧栏外江面浮着晨雾")
