# 理发店 / 理发店-剪发区  (Blender 5.2 LTS)
# 社区美式 barbershop 的剪发区（8 × 6 m，黑白格瓷砖地）：贴北墙是长镜台连桌，墙上整面镜、镜前一条亮得干脆的灯带，
# 台前两把皮质转椅式理发椅与一辆放推剪的工具车；东北角贴墙的洗头床带陶瓷盆，西北角落地复古音箱；
# 西墙临街窗下是皮质等候长凳，门侧是收银台。
import blend_lib as L

S = L.spot("05179be0ef000018", room="05179be0ef000018")

# ── 固定大件 ──
S.box("mirror_station", "镜台连桌", pos=(-1.8, 0.55, -2.75), size=(2.4, 1.1, 0.5), color="#4a3d32", material="原木", desc="贴北墙长镜台,台面推剪刀夹发胶罐")
S.plane("mirror_glass", "镜台镜面", pos=(-1.8, 1.75, -2.98), size=(2.4, 1.1), color="#c9d2d8", material="镜面玻璃", desc="镜台连桌上方的整面镜")
S.box("mirror_light", "镜前灯带", pos=(-1.8, 2.36, -2.9), size=(2.4, 0.06, 0.06), color="#ffffff", material="发光", glow=1.0, desc="镜面上沿亮得干脆的灯带")
S.chair("barber_chair_1", "理发椅一", kind="office", pos=(-2.4, 0.0, -1.75), rot=180, color="#5c4033", material="皮革", desc="镜台前皮质理发椅,皮围布搭椅背")
S.chair("barber_chair_2", "理发椅二", kind="office", pos=(-1.2, 0.0, -1.75), rot=180, color="#5c4033", material="皮革", desc="镜台前第二把皮质理发椅")
S.box("trolley", "理发工具车", pos=(-2.95, 0.425, -1.55), size=(0.4, 0.85, 0.5), color="#8a8f94", material="金属", desc="理发椅旁放推剪与剪刀夹的工具车")
S.box("washbed", "洗头床", pos=(3.05, 0.325, -2.55), size=(1.4, 0.65, 0.8), color="#8f8a84", material="瓷", desc="东北角贴北墙的陶瓷洗头床")
S.cylinder("washbasin", "洗头盆", pos=(3.55, 0.65, -2.55), dia=0.45, h=0.15, color="#e6e4df", material="瓷", desc="洗头床东端的陶瓷盆")
S.box("speaker", "复古音箱", pos=(-3.7, 0.35, -2.75), size=(0.45, 0.7, 0.4), color="#6b4a2f", material="原木", desc="西北角落地复古音箱,放着 hip-hop")
S.box("bench", "等候长凳", pos=(-3.75, 0.225, 2.2), size=(0.5, 0.45, 1.6), color="#6b5236", material="皮革", desc="贴西墙皮质等候长凳")
S.box("counter", "收银台", pos=(0.0, 0.5, 2.77), size=(1.2, 1.0, 0.45), color="#4a3d32", material="原木", desc="门侧收银台,台上杂志与预约本")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-4.2, 1.5, 0.75), size=(2.1, 1.8), rot=90, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04fb57ec00c00000", tod="白天", points=[((0.0, 2.0, -1.0), "#ffffff", 1.3), ((-1.8, 2.1, -2.0), "#ffffff", 1.1), ((1.5, 2.1, 0.6), "#fff4e6", 0.8)], ambient=("#555048", 0.35))
S.camera("04fb57ec00c00000", "理发店-剪发区", viewpoint="standing", zone="entry", pos=(2.48, 1.6, 2.34), look_at=(-0.95, 1.45, -2.25), fov=60.0, note="站在入口右侧、离门一段，斜看向左后：正中是贴北墙的镜台连桌与镜前灯带，台前两把皮质理发椅；右后角是洗头床，左边是窗与等候长凳")
