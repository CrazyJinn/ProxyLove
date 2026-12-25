# 瑜伽馆 / 瑜伽馆-练习室  (Blender 5.2 LTS)
# 练习大厅：北墙西段大窗（窗外天色卡）、东段整面练习镜正对入口；东墙辅具架与琴叶榕；
# 门侧前台接待台、换鞋凳；东墙南段备用垫卷架，窗下饮水机。瑜伽垫与纸杯等小物不建，留给 deco。
# 机位站在西南角朝北墙大窗看：窗外天光居中，镜墙在画面右侧。
import blend_lib as L

S = L.spot("05489f3ad3800000", room="05489f3ad3800000")

# ── 固定大件 ──
S.plane("mirror_wall", "练习区整面镜", pos=(2.6, 1.5, -3.99), size=(5.0, 2.4), color="#d4dce0", material="镜面玻璃", desc="北墙东侧整面练习镜,体式校正对照用")
S.box("prop_shelf", "辅具收纳架", pos=(5.6, 0.9, -1.4), size=(0.8, 1.8, 3.0), color="#a89274", material="原木", desc="东墙开放格架,码放瑜伽砖与弹力带、泡沫轴")
S.stool("shoe_bench", "换鞋凳", pos=(5.2, 0.0, 3.2), size=(0.6, 0.45, 1.6), color="#9c8f7f", material="原木", desc="门侧换鞋凳,下方格层放拖鞋")
S.cylinder("plant_big", "大盆龟背竹", pos=(1.2, 0.0, -3.5), dia=0.9, h=1.5, color="#4e7a52", material="布艺", desc="大盆龟背竹,立在镜墙前西侧")
S.cylinder("plant_small", "角落琴叶榕", pos=(5.5, 0.0, 0.9), dia=0.7, h=1.2, color="#57794a", material="布艺", desc="东墙辅具架南端绿植琴叶榕,陶盆")
S.box("reception", "前台接待台", pos=(2.4, 0.5, 3.2), size=(1.8, 1.0, 0.6), color="#b9a88e", material="原木", desc="入口西侧的木质前台,台面上签到表与香薰机")
S.box("water_dispenser", "饮水机", pos=(-1.3, 0.5, -3.7), size=(0.4, 1.0, 0.4), color="#e6e8ea", material="塑", desc="北墙窗下饮水机,旁边一排纸杯")
S.box("mat_rack", "备用垫卷架", pos=(5.7, 0.6, 1.85), size=(0.45, 1.2, 1.0), color="#8c8478", material="金属", desc="东墙钢制垫卷架,竖插几卷备用瑜伽垫")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(-3.0, 1.8, -3.2), size=(3.2, 2.4), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("05489f3ad3800001", tod="白天", points=[((0.0, 2.9, 0.0), "#ffffff", 1.68)], ambient=("#57534d", 0.3))
S.camera("05489f3ad3800001", "瑜伽馆", viewpoint="standing", zone="free", pos=(-4.2, 1.55, 2.6), look_at=(-3.6, 1.55, -3.99), fov=60.0, note="站在练习厅西南角，朝北墙大窗看：窗外天光居中，练习区在身前，镜墙在右侧")
