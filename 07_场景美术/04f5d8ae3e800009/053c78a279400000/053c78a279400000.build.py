# 漫展会场 / 漫展会场-舞台区  (Blender 5.2 LTS)
# 漫展主舞台：贴后墙升高的台体、正后方的应援主屏、两侧线阵音箱塔与幕布；
# 台口前是带隔离栏的观众区，西墙开口通展厅区。
import blend_lib as L

S = L.spot("053c78a279400000", room="053c78a279400000")

# ── 固定大件 ──
S.box("stage_main", "主舞台台体", pos=(0.0, 0.6, -6.5), size=(12.0, 1.2, 5.0), color="#4a4038", material="金属", desc="贴后墙升高的主舞台台体，深色台面")
S.box("led_screen", "应援主屏", pos=(0.0, 3.5, -8.8), size=(11.0, 4.5, 0.3), color="#1d3a5f", material="金属", desc="舞台正后方的巨型LED屏，亮着应援色画面")
S.box("speaker_l", "线阵音箱塔·左", pos=(-7.0, 1.8, -8.2), size=(1.2, 3.6, 1.2), color="#26292e", material="金属", desc="舞台左侧吊装线阵音箱")
S.box("speaker_r", "线阵音箱塔·右", pos=(7.0, 1.8, -8.2), size=(1.2, 3.6, 1.2), color="#26292e", material="金属", desc="舞台右侧吊装线阵音箱")
S.box("truss_lights", "灯光桁架", pos=(0.0, 7.5, -4.5), size=(15.0, 0.5, 0.5), color="#3a3f45", material="金属", desc="台口上方横跨的灯光桁架，挂帕灯与追光")
S.box("truss_back", "灯光桁架", pos=(0.0, 7.5, -7.5), size=(15.0, 0.5, 0.5), color="#3a3f45", material="金属", desc="主屏前上方横跨的灯光桁架，挂帕灯与追光")
S.box("curtain_l", "舞台幕布", pos=(-6.9, 4.0, -8.85), size=(2.0, 6.0, 0.1), color="#2a1f4a", material="布", desc="主屏左侧垂落的深紫幕布")
S.box("curtain_r", "舞台幕布", pos=(6.9, 4.0, -8.85), size=(2.0, 6.0, 0.1), color="#2a1f4a", material="布", desc="主屏右侧垂落的深紫幕布")
S.box("side_screen_l", "舞台侧屏", pos=(-7.94, 4.0, -6.0), size=(0.12, 4.0, 5.0), color="#3a6fd8", material="发光", glow=1.0, desc="左墙上的竖向侧屏，亮着应援色")
S.box("side_screen_r", "舞台侧屏", pos=(7.94, 4.0, -6.0), size=(0.12, 4.0, 5.0), color="#3a6fd8", material="发光", glow=1.0, desc="右墙上的竖向侧屏，亮着应援色")
S.box("stage_step", "台口台阶", pos=(0.0, 0.3, -3.6), size=(3.0, 0.6, 0.8), color="#4a4038", material="金属", desc="台口正中的上台台阶")
S.box("barrier_l", "舞台隔离栏", pos=(-4.4, 0.55, -3.2), size=(5.6, 1.1, 0.08), color="#8a8f98", material="金属", desc="观众区与舞台之间的金属隔离栏左段，中间留出台口通道")
S.box("barrier_r", "舞台隔离栏", pos=(4.4, 0.55, -3.2), size=(5.6, 1.1, 0.08), color="#8a8f98", material="金属", desc="观众区与舞台之间的金属隔离栏右段")
S.box("foh_desk", "调音控台", pos=(4.4, 0.525, 2.0), size=(1.8, 1.05, 0.8), color="#26292e", material="金属", desc="观众区后侧的调音控台，台上是调音台与监视屏")

# ── 灯与机位（每个 Scene 一组）──
S.lights("053c78a279400001", tod="白天", points=[((0.0, 6.5, -4.5), "#ffffff", 1.82), ((0.0, 5.0, -7.0), "#ffd9a0", 1.26), ((0.0, 8.0, 2.0), "#e8ecf5", 1.1)], ambient=("#5a6270", 0.5))
S.camera("053c78a279400001", "漫展会场-主舞台", viewpoint="standing", zone="free", pos=(0.0, 1.65, 6.5), look_at=(0.0, 1.65, -7.5), fov=60.0, note="站在观众区后排正对舞台，看主屏、台口与两侧音箱塔")
