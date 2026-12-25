# 网咖 / 网咖-门口  (Blender 5.2 LTS)
# 临街的网咖门口（外景）：深灰门面墙、玻璃双开门与门楣灯箱，右侧折出的侧墙围出门口墙角；
# 墙角有灭烟柱，人行道边有灯柱与行道树。
import blend_lib as L

S = L.spot("055632ae79400000", room="055632ae79400000")

DAY, NIGHT = "0577a51940400000", "055632ae79400001"

# ── 固定大件 ──
S.box("facade_main", "网咖门面墙", pos=(0.0, 2.5, -4.85), size=(11.0, 5.0, 0.5), color="#2f333b", material="金属", desc="网咖临街门面，深灰铝塑板外墙，右端折出一面侧墙")
S.box("side_wall", "墙角侧墙", pos=(5.75, 2.5, -1.3), size=(0.5, 5.0, 7.4), color="#3a3f48", material="混凝土", desc="门面右端向人行道折出的侧墙，与门面围成门口墙角")
S.box("glass_door", "玻璃门", pos=(-0.6, 1.2, -4.52), size=(3.4, 2.4, 0.14), color="#8fb8d0", material="玻璃", desc="玻璃双开门，夜里门内透出成排屏幕的冷光")
S.box("window_glass", "落地玻璃窗", pos=(3.0, 1.5, -4.53), size=(2.8, 2.2, 0.1), color="#7fa8c4", material="玻璃", desc="门右侧的落地玻璃窗，隔着玻璃可见成排亮着的屏幕")
S.box("sign_lightbox", "门楣灯箱", pos=(-0.6, 3.2, -4.42), size=(5.2, 0.9, 0.36), color="#9fd6e8", material="金属", desc="门楣通长发光灯箱，青白色灯面")
S.box("ac_unit", "空调外机", pos=(3.9, 3.3, -4.3), size=(1.0, 0.72, 0.4), color="#cfd3d2", material="金属", desc="外挂在门面上部的空调外机")
S.box("entry_step", "门前台阶", pos=(-0.6, 0.075, -3.95), size=(4.4, 0.15, 1.2), color="#5a5d64", material="混凝土", desc="门前一级浅灰台阶与人行道相接")
S.box("lamp_post", "人行道灯柱", pos=(-4.2, 2.6, -2.0), size=(0.18, 5.2, 0.18), color="#555b64", material="金属", desc="人行道灯柱，暖黄路灯照着门前")
S.box("neighbor_wall_l", "邻铺外墙", pos=(-7.75, 2.5, -4.85), size=(4.5, 5.0, 0.5), color="#6e6a66", material="混凝土", desc="门面左侧相邻店铺的外墙")
S.box("neighbor_wall_r", "邻铺外墙", pos=(7.75, 2.5, -4.85), size=(4.5, 5.0, 0.5), color="#6e6a66", material="混凝土", desc="门面右侧相邻店铺的外墙")
S.cylinder("ash_pillar", "灭烟柱", pos=(5.05, 0.0, -3.6), dia=0.3, h=1.0, color="#b8bcc2", material="不锈钢", desc="墙角立着的不锈钢灭烟柱")
S.cylinder("street_tree", "行道树", pos=(-6.0, 0.0, -1.5), dia=0.16, h=2.6, color="#5a4636", material="原木", desc="人行道边的行道树")
S.sphere("street_tree_crown", "行道树", pos=(-6.0, 3.4, -1.5), dia=2.6, color="#3f6b3a", material="原木", desc="人行道边的行道树")

# ── 灯与机位（每个 Scene 一组）──
S.lights(NIGHT, tod="夜晚", points=[((-0.6, 3.2, -3.9), "#9fd6e8", 1.12), ((-0.6, 1.3, -5.6), "#7fb0d8", 0.77), ((-4.2, 4.9, -2.0), "#ffe2b0", 1.05)],
         ambient=("#34435c", 0.55))
S.camera(NIGHT, "网咖-门口墙角", viewpoint="standing", zone="free", pos=(0.4, 1.55, 4.2), look_at=(0.9, 1.25, -3.0), fov=60.0,
         note="站在人行道上斜看门口，玻璃门、门楣灯箱与右侧墙角")

S.lights(DAY, tod="白天", points=[((-0.6, 4.0, 2.0), "#fff4e0", 0.8)], ambient=("#dfe8f0", 0.38))
S.camera(DAY, "网咖-门口", viewpoint="standing", zone="free", pos=(-0.6, 1.55, 5.4), look_at=(-0.3, 1.35, -4.5), fov=60.0,
         note="站在人行道上正对玻璃门，看门面、门楣灯箱与落地窗")
