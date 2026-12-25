# 网咖 / 网咖-训练区  (Blender 5.2 LTS)
# 战队训练区：北墙整排训练长桌与六联显示器，桌前六把电竞椅；西墙是储物柜、战术白板与壁挂空调；
# 东墙屏风旁开门通住宿区，南墙大门通网咖大厅。
import blend_lib as L

S = L.spot("0540eb5467400000", room="0540eb5467400000")

DAY, NIGHT = "0540eb5467400001", "056eead7aac00000"

# ── 固定大件 ──
S.box("train_desk_row", "训练长桌", pos=(0.0, 0.375, -2.65), size=(6.6, 0.75, 0.7), color="#3a3d42", material="金属", desc="整排连体训练桌，桌面分格六联机位，桌下走线槽扎着线缆")
S.box("monitor_wall", "六联显示器排", pos=(0.0, 1.05, -2.96), size=(6.4, 0.55, 0.08), color="#1a1d24", material="玻璃", desc="固定支架上的六联显示器，屏幕亮着训练赛界面与数据面板")
S.box("partition_screen", "隔断屏风", pos=(3.97, 0.9, -0.65), size=(0.06, 1.8, 3.1), color="#4f5560", material="布艺", desc="一米八高灰蓝隔断屏风，把战队训练区与网咖散客区隔开")
S.box("storage_cabinet", "储物柜", pos=(-3.7, 0.9, -1.44), size=(0.6, 1.8, 1.4), color="#6b7280", material="金属", desc="贴墙玻璃门储物柜，队服外套与备用外设分层摆放")
S.box("tactic_board", "战术白板", pos=(-3.98, 1.75, 0.96), size=(0.04, 1.1, 1.8), color="#e8e8e6", material="金属", desc="白板上贴着赛程表与手写战术要点")
for i, x in enumerate((-2.75, -1.65, -0.55, 0.55, 1.65, 2.75)):
    S.chair(f"chair_{i + 1}", "电竞椅", kind="gaming", pos=(x, 0.0, -1.62), rot=180, color="#1f2228", accent="#c8322b",
            desc="训练桌前并排的六把电竞椅，深黑椅身红色撞色")
S.box("blackout_curtain", "遮光帘", pos=(-1.35, 1.38, 2.94), size=(5.1, 2.7, 0.06), color="#2b3240", material="布", desc="南墙落地窗前拉严的深色遮光帘")
S.box("ac_unit", "壁挂空调", pos=(-3.86, 2.5, -1.44), size=(0.24, 0.32, 0.95), color="#e6e8ea", material="塑", desc="西墙储物柜上方的壁挂空调")
S.box("ceiling_light", "荧光灯盘", pos=(0.0, 2.94, -1.9), size=(4.8, 0.08, 0.3), color="#cfe6f5", material="发光", glow=1.2,
      scenes={DAY}, desc="训练桌上方的冷白荧光灯盘")

# ── 灯与机位（每个 Scene 一组）──
S.lights(DAY, tod="白天", points=[((0.0, 2.8, 0.0), "#9fc3e8", 0.77), ((0.0, 1.4, -2.4), "#7fb0d8", 0.63)], ambient=("#57534d", 0.3))
S.camera(DAY, "网咖-训练区", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.88), look_at=(0.0, 1.2, -2.16), fov=60.0,
         note="站在南门边看训练长桌与六联显示器，桌前六把电竞椅，左侧是储物柜与战术白板")

S.lights(NIGHT, tod="夜晚", points=[((0.0, 1.05, -2.6), "#7fb0d8", 2.4), ((0.0, 2.8, 0.0), "#4a5a78", 0.245), ((0.0, 2.7, 1.4), "#5a7099", 1.2)],
         ambient=("#2a2e3a", 0.36))
S.camera(NIGHT, "网咖-训练区", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.88), look_at=(0.0, 1.2, -2.16), fov=60.0,
         note="站在南门边看训练长桌与六联显示器，桌前六把电竞椅，左侧是储物柜与战术白板")
