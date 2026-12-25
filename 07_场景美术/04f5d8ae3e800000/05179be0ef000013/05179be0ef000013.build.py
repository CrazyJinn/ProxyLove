# 长江大桥 / 长江大桥-护栏段  (Blender 5.2 LTS)
# 两个机位都站在桥面西端朝东看：脚下是混凝土桥面，左侧（北）一路的金属护栏与桥面路灯，右侧栏外是下沉 20 m 的江面，
# 尽头是对岸。桥面与北侧护栏沿桥轴拆成近 / 远两段，近段从夜机位前方 2.2 m（晨机位前方 0.7 m）才开始——长条的包围盒不能跨过机位。
# 对岸灯火带与晨雾是剪影卡（不进色块对照），按 Scene 切换。
import blend_lib as L

S = L.spot("05179be0ef000013", room="05179be0ef000013")

NIGHT, MORNING = "04fb568006c00000", "056ca25e5b400002"

# ── 固定大件 ──
# 桥面：8 m 宽的混凝土板，顶面在 0
S.box("deck_near", "桥面·近段", pos=(4.85, -0.1, 0.0), size=(14.3, 0.2, 8.0), color="#4a4d52", material="混凝土", desc="近处桥面，沥青质感与磨损白线清晰")
S.box("deck_far", "桥面·远段", pos=(30.0, -0.1, 0.0), size=(36.0, 0.2, 8.0), color="#43464b", material="混凝土", desc="桥面向画面深处延伸")
# 护栏：北侧重一些，南侧只建近段（机位右侧）
S.box("railing_n_near", "金属护栏·北侧近段", pos=(4.85, 0.55, -3.9), size=(14.3, 1.1, 0.08), color="#6a7078", material="金属", desc="近处护栏，立柱与横杆细节可辨")
S.box("railing_n_far", "金属护栏·北侧远段", pos=(30.0, 0.55, -3.9), size=(36.0, 1.1, 0.08), color="#5d636b", material="金属", desc="中景护栏连贯排列，远端渐细")
S.box("railing_s_near", "金属护栏·南侧近段", pos=(1.0, 0.55, 3.9), size=(6.0, 1.1, 0.08), color="#6a7078", material="金属", desc="南侧近处护栏")
S.box("railing_s_far", "金属护栏·南侧远段", pos=(26.0, 0.55, 3.9), size=(44.0, 1.1, 0.08), color="#5d636b", material="金属", desc="南侧护栏一路向前")
# 桥面路灯：贴着北侧护栏
S.cylinder("lamppost_1", "桥面路灯·近", pos=(3.0, 0.0, -3.2), dia=0.18, h=8.0, color="#39404a", material="金属", desc="近处路灯杆")
S.sphere("lamp_head_1", "路灯冷白光", pos=(3.0, 8.1, -3.2), dia=0.5, color="#cfe0ee", material="发光", glow=1.5, desc="主光源灯头，冷白")
S.cylinder("lamppost_2", "桥面路灯·远", pos=(13.0, 0.0, -3.2), dia=0.18, h=8.0, color="#39404a", material="金属", desc="远处路灯杆")
S.sphere("lamp_head_2", "灯头·远", pos=(13.0, 8.1, -3.2), dia=0.5, color="#cfe0ee", material="发光", glow=1.5, desc="远处灯头")

# ── 对岸灯火（夜）：江对岸几点暖黄灯火 ──
S.box("far_light_a", "对岸灯火", pos=(84.8, -6.0, -12.0), size=(0.2, 0.6, 1.2), color="#ffd9a0", material="发光", glow=1.6, scenes={NIGHT}, desc="对岸楼群隔江模糊成一片的灯火")
S.box("far_light_b", "对岸灯火", pos=(84.8, -9.0, 8.0), size=(0.2, 0.6, 1.2), color="#ffd9a0", material="发光", glow=1.6, scenes={NIGHT})

# ── 远景：剪影卡（不进色块对照），横在桥轴前方 ──
S.silhouette("far_shore_night", "对岸夜色", pos=(85.0, -4.0, -30.0), size=(240.0, 32.0), rot=90, color="#1e2836", glow=0.9, scenes={NIGHT})
S.silhouette("far_haze_morning", "对岸晨雾", pos=(85.0, -4.0, -30.0), size=(240.0, 32.0), rot=90, color="#a9b2ba", glow=1.0, scenes={MORNING})
S.silhouette("mist_band", "江面晨雾", pos=(60.0, -16.0, -30.0), size=(240.0, 10.0), rot=90, color="#cdd5da", glow=1.0, scenes={MORNING})

# ── 灯与机位（每个 Scene 一组）──
S.lights("04fb568006c00000", tod="夜晚", points=[((3.0, 8.1, -3.2), "#cfe0ee", 1.82), ((-1.0, 3.5, 0.8), "#9ab0d0", 3.5)], ambient=("#26323f", 0.55))
S.camera("04fb568006c00000", "长江大桥-护栏段", viewpoint="standing", zone="free", pos=(-4.5, 1.55, -0.9), look_at=(16.0, 0.8, -4.2), fov=60.0, note="站在桥面西侧朝东看：脚下桥面向前延伸，左侧北护栏与路灯，右侧栏外是下沉的江面与对岸灯火")

S.lights("056ca25e5b400002", tod="清晨", points=[((6.0, 9.0, -20.0), "#ffe2c0", 1.68), ((3.0, 8.1, -3.2), "#cfe0ee", 0.56)], ambient=("#6a7580", 0.4))
S.camera("056ca25e5b400002", "长江大桥-护栏段-清晨", viewpoint="standing", zone="free", pos=(-3.0, 1.6, 2.2), look_at=(14.0, 0.9, -3.2), fov=62.0, note="站在桥面南侧朝东北看：左侧北护栏一路向前，跑道伸向桥面最高点，右侧栏外江面浮着晨雾")
