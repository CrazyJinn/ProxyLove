# 林梦家 / 林梦家-卧室  (Blender 5.2 LTS)
# 酒店般空旷的主卧：北墙大窗下低床架双人床，两侧床头柜（左侧床头灯），床尾长凳；西墙通顶衣柜，东墙梳妆台、梳妆镜与一把靠背椅。
# 内门在南墙中轴，通客厅。机位站在卧室门口正对大窗与床。
import blend_lib as L

S = L.spot("053bc9e51bc00000", room="053bc9e51bc00000")

MORN, NIGHT = "053bc9e51bc00002", "0575549291000000"

# ── 固定大件 ──
S.box("bed", "低床架双人床", pos=(0.0, 0.23, -2.3), size=(2.0, 0.46, 1.5), color="#b8b2a8", material="布艺", desc="贴北墙低床架双人床,醒来正对陌生天花板")
S.box("mattress", "浅灰床垫", pos=(0.0, 0.56, -2.35), size=(1.9, 0.2, 1.4), color="#c9c7c3", material="布艺", desc="床上浅灰床品")
S.box("bedside_l", "床头柜(左)", pos=(-1.3, 0.25, -2.7), size=(0.5, 0.5, 0.5), color="#6b635b", material="木", desc="床左侧床头柜")
S.box("bedside_r", "床头柜(右)", pos=(1.3, 0.25, -2.7), size=(0.5, 0.5, 0.5), color="#6b635b", material="木", desc="床右侧床头柜")
S.cylinder("bed_lamp_night", "床头灯", pos=(-1.3, 0.5, -2.7), dia=0.32, h=0.42, color="#ffd9a0", material="发光", glow=0.7, scenes={NIGHT}, desc="深夜唯一亮着的一盏床头灯")
S.cylinder("bed_lamp_day", "床头灯", pos=(-1.3, 0.5, -2.7), dia=0.32, h=0.42, color="#d9d2c6", material="布艺", scenes={MORN}, desc="清晨没开的床头灯")
S.stool("bed_bench", "床尾长凳", pos=(0.0, 0.0, -1.25), size=(1.3, 0.45, 0.45), color="#8a857f", material="布艺", desc="床尾长凳,搭着客用浴袍")
S.box("wardrobe", "通顶衣柜", pos=(-1.7, 1.2, -1.75), size=(0.6, 2.4, 1.3), color="#6b635b", material="木", desc="西墙通顶衣柜")
S.box("dresser", "梳妆台", pos=(1.75, 0.375, -1.7), size=(0.5, 0.75, 1.2), color="#6b635b", material="木", desc="东墙梳妆台")
S.plane("mirror", "梳妆镜", pos=(1.97, 1.35, -1.7), size=(0.9, 0.9), rot=90, color="#aeb8c0", material="镜面", desc="梳妆台上方梳妆镜")
S.chair("chair", "靠背椅", kind="dining", pos=(1.3, 0.0, -1.2), rot=125, color="#7a7268", desc="梳妆台前的靠背椅,椅背搭着外套")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_清晨", "窗外天光", pos=(0.0, 1.7, -3.45), size=(3.2, 2.6), rot=0, color="#e6eef7", glow=0.7, scenes={"053bc9e51bc00002"})
S.silhouette("sky_w1_夜晚", "深夜窗外", pos=(0.0, 1.7, -3.45), size=(3.2, 2.6), rot=0, color="#0d1420", glow=0.6, scenes={"0575549291000000"})

# ── 灯与机位（每个 Scene 一组）──
S.lights("053bc9e51bc00002", tod="清晨", points=[((0.0, 1.9, -2.8), "#dceafa", 1.54)], ambient=("#3a3f46", 0.3))
S.camera("053bc9e51bc00002", "林梦家-卧室", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.9), look_at=(0.0, 0.45, -2.6), fov=60.0, note="站在通客厅的卧室门口，正对北墙大窗与床")

S.lights("0575549291000000", tod="夜晚", points=[((0.0, 1.9, -2.8), "#a8c4e0", 0.21), ((-1.3, 1.02, -2.7), "#ffd9a0", 1.3), ((-0.4, 0.25, 3.2), "#9fb6d8", 0.84)], ambient=("#1e2230", 0.18))
S.camera("0575549291000000", "林梦家-卧室", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.9), look_at=(0.0, 0.45, -2.6), fov=60.0, note="站在通客厅的卧室门口，正对北墙大窗与床")
