# 电影院 / 电影院-电影厅  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0549f03e11000000")    # 电影院-电影厅

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("screen", "巨幅银幕", *K.box(10, 4.2, 0.3), pos=(0, 2.6, 18.8), color="#d8e4f2", material="发光")
S.mesh("screen_speaker", "银幕低音音箱", *K.box(8, 0.5, 0.4), pos=(0, 0.25, 18.5), color="#1a1a1f", material="金属")
S.mesh("seats_r1", "连排座椅", *K.box(9, 0.45, 0.75), pos=(0, 0.225, 14.15), color="#7a2e35", material="布艺")
S.mesh("seats_r1_back", "连排座椅", *K.box(9, 0.7, 0.15), pos=(0, 0.8, 13.85), color="#7a2e35", material="布艺")
S.mesh("seats_r2", "连排座椅", *K.box(9, 0.45, 0.75), pos=(0, 0.225, 12.75), color="#7a2e35", material="布艺")
S.mesh("seats_r2_back", "连排座椅", *K.box(9, 0.7, 0.15), pos=(0, 0.8, 12.45), color="#7a2e35", material="布艺")
S.mesh("seats_r3", "连排座椅", *K.box(9, 0.45, 0.75), pos=(0, 0.225, 11.35), color="#7a2e35", material="布艺")
S.mesh("seats_r3_back", "连排座椅", *K.box(9, 0.7, 0.15), pos=(0, 0.8, 11.05), color="#7a2e35", material="布艺")
S.mesh("seats_r4", "连排座椅", *K.box(9, 0.45, 0.75), pos=(0, 0.225, 9.95), color="#7a2e35", material="布艺")
S.mesh("seats_r4_back", "连排座椅", *K.box(9, 0.7, 0.15), pos=(0, 0.8, 9.65), color="#7a2e35", material="布艺")
S.mesh("seats_r5", "连排座椅", *K.box(9, 0.45, 0.75), pos=(0, 0.225, 8.55), color="#7a2e35", material="布艺")
S.mesh("seats_r5_back", "连排座椅", *K.box(9, 0.7, 0.15), pos=(0, 0.8, 8.25), color="#7a2e35", material="布艺")
S.mesh("speaker_l1", "影院环绕音箱", *K.box(0.3, 0.6, 0.45), pos=(-5.85, 3.2, 14.45), color="#1e1e24", material="金属")
S.mesh("speaker_l2", "影院环绕音箱", *K.box(0.3, 0.6, 0.45), pos=(-5.85, 3.2, 9.95), color="#1e1e24", material="金属")
S.mesh("speaker_r1", "影院环绕音箱", *K.box(0.3, 0.6, 0.45), pos=(5.85, 3.2, 14.45), color="#1e1e24", material="金属")
S.mesh("speaker_r2", "影院环绕音箱", *K.box(0.3, 0.6, 0.45), pos=(5.85, 3.2, 9.95), color="#1e1e24", material="金属")
S.mesh("exit_sign_l", "安全出口指示灯", *K.box(0.45, 0.16, 0.02), pos=(-5.98, 0.35, 16.95), rot=90, color="#3ee0d0", material="发光")
S.mesh("exit_sign_r", "安全出口指示灯", *K.box(0.45, 0.16, 0.02), pos=(5.98, 0.35, 16.95), rot=90, color="#3ee0d0", material="发光")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0549f03e11000001", "黄昏", points=[((0, 2.6, 16.95), "#cfe0ff", 1.68), ((-5, 0.4, 12.95), "#e8c890", 0.8), ((5, 0.4, 12.95), "#e8c890", 0.8), ((0, 4.5, 7.95), "#cfe0ff", 0.7)], ambient=("#2e2e3a", 0.35))
K.camera(S.hexid, "0549f03e11000001", "电影院-电影厅", pos=(0, 1.7, 3.25), look_at=(0, 1.7, 18.95), fov=65, viewpoint="standing", note="站在影厅后排通道口前，越过五排空着的连排座椅看向放映中的银幕")
