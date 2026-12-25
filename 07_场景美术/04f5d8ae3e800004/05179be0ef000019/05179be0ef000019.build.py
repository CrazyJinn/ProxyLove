# 连锁咖啡店 / 连锁咖啡店-座位区  (Blender 5.2 LTS)
# 座位区：北墙落地大窗，窗下长条软座卡座 + 卡座长桌与木椅；西墙双人对桌（两把木椅对坐）与墙面装饰画；
# 中西段四人方桌一、东北角四人方桌二（各配四把木椅）；窗边吧台与两只吧凳；东墙立式菜单牌、自助调味台、分类垃圾桶与大绿植。
# 咖啡杯、笔记本电脑、纸巾等小物不建，留给 deco。
# 机位站在门口朝西看靠墙的双人对桌：右侧是北窗与长条卡座，四人方桌一在中间偏左。
import blend_lib as L

S = L.spot("05179be0ef000019", room="05179be0ef000019")

# ── 固定大件 ──
S.box("table_pair", "双人对桌", pos=(-3.6, 0.375, 0.15), size=(0.8, 0.75, 0.8), color="#8a7154", material="原木", desc="靠西墙双人对桌,桌面两杯美式与一台笔记本电脑")
S.chair("pair_chair_n", "双人桌木椅", kind="dining", pos=(-3.6, 0.0, -0.65), rot=0, color="#8a7154", material="原木", desc="双人对桌北侧的木椅")
S.chair("pair_chair_s", "双人桌木椅", kind="dining", pos=(-3.6, 0.0, 0.95), rot=180, color="#8a7154", material="原木", desc="双人对桌南侧的木椅")
S.plane("wall_art", "墙面装饰画", pos=(-3.98, 1.9, 0.15), size=(1.0, 0.6), rot=90, color="#c9b9a2", material="漆", desc="西墙双人对桌上方的装饰画")
# 长条卡座：座面与靠背两个同名部件
S.box("booth_seat", "长条卡座", pos=(-1.6, 0.225, -2.72), size=(2.6, 0.45, 0.56), color="#6f5a44", material="布艺", desc="贴北窗下的长条软座卡座座面")
S.box("booth_back", "长条卡座", pos=(-1.6, 0.675, -2.94), size=(2.6, 0.45, 0.12), color="#6f5a44", material="布艺", desc="贴北窗下的长条软座卡座靠背")
S.box("booth_table", "卡座长桌", pos=(-1.6, 0.375, -1.85), size=(2.2, 0.75, 0.7), color="#8a7154", material="原木", desc="长条卡座前的木长桌")
S.chair("booth_chair_w", "卡座木椅", kind="dining", pos=(-2.3, 0.0, -1.2), rot=180, color="#8a7154", material="原木", desc="卡座长桌南侧的木椅")
S.chair("booth_chair_e", "卡座木椅", kind="dining", pos=(-0.9, 0.0, -1.2), rot=180, color="#8a7154", material="原木", desc="卡座长桌南侧的木椅")
S.box("table4_a", "四人方桌一", pos=(-1.5, 0.375, -0.45), size=(0.9, 0.75, 0.9), color="#8a7154", material="原木", desc="座位区中西段的四人方桌")
S.chair("table4_a_chair_n", "四人桌木椅", kind="dining", pos=(-1.5, 0.0, -1.17), rot=0, color="#8a7154", material="原木", desc="四人方桌一北侧的木椅")
S.chair("table4_a_chair_s", "四人桌木椅", kind="dining", pos=(-1.5, 0.0, 0.27), rot=180, color="#8a7154", material="原木", desc="四人方桌一南侧的木椅")
S.chair("table4_a_chair_e", "四人桌木椅", kind="dining", pos=(-0.78, 0.0, -0.45), rot=270, color="#8a7154", material="原木", desc="四人方桌一东侧的木椅")
S.chair("table4_a_chair_w", "四人桌木椅", kind="dining", pos=(-2.22, 0.0, -0.45), rot=90, color="#8a7154", material="原木", desc="四人方桌一西侧的木椅")
S.box("table4_b", "四人方桌二", pos=(1.92, 0.375, -2.55), size=(0.9, 0.75, 0.9), color="#8a7154", material="原木", desc="靠北窗四人方桌")
S.chair("table4_b_chair_s", "四人桌木椅", kind="dining", pos=(1.92, 0.0, -1.75), rot=180, color="#8a7154", material="原木", desc="四人方桌二南侧的木椅")
S.chair("table4_b_chair_e", "四人桌木椅", kind="dining", pos=(2.67, 0.0, -2.55), rot=270, color="#8a7154", material="原木", desc="四人方桌二东侧的木椅")
S.chair("table4_b_chair_w", "四人桌木椅", kind="dining", pos=(1.17, 0.0, -2.55), rot=90, color="#8a7154", material="原木", desc="四人方桌二西侧的木椅")
S.box("bar_counter", "窗边吧台", pos=(0.825, 0.55, -2.75), size=(1.25, 1.1, 0.35), color="#4d443c", material="木", desc="北窗下的高脚吧台")
S.stool("bar_stool_a", "吧凳", pos=(0.5, 0.0, -2.35), size=(0.4, 0.75, 0.4), color="#3a3330", material="原木", desc="窗边吧台前的吧凳")
S.stool("bar_stool_b", "吧凳", pos=(1.15, 0.0, -2.35), size=(0.4, 0.75, 0.4), color="#3a3330", material="原木", desc="窗边吧台前的吧凳")
S.box("menu_stand", "立式菜单牌", pos=(3.75, 0.9, 1.95), size=(0.5, 1.8, 0.35), color="#4d443c", material="亚克力灯箱", desc="贴东墙立式菜单灯牌")
S.box("service_station", "自助调味台", pos=(3.65, 0.45, 0.5), size=(0.6, 0.9, 1.2), color="#4d443c", material="木", desc="东墙自助台,奶糖浆纸巾吸管")
S.box("trash_bin", "分类垃圾桶", pos=(3.6, 0.4, -0.55), size=(0.5, 0.8, 0.7), color="#3a3a3a", material="塑", desc="自助台旁的分类垃圾桶")
S.cylinder("plant", "大绿植", pos=(3.55, 0.0, -2.1), dia=0.9, h=1.5, color="#4f6b4a", material="陶盆绿植", desc="东北角盆栽绿植")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(0.0, 1.7, -3.2), size=(3.8, 2.6), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04fb57c301c00000", tod="白天", points=[((0.0, 2.5, 0.0), "#f5f2ea", 1.4)], ambient=("#4d4a44", 0.35))
S.camera("04fb57c301c00000", "连锁咖啡店-座位区", viewpoint="standing", zone="entry", pos=(2.88, 1.6, 2.7), look_at=(-3.2, 1.35, -1.2), fov=60.0, note="站在门口朝西看靠墙的双人对桌：右侧是北窗与长条卡座，四人方桌一在中间偏左")
