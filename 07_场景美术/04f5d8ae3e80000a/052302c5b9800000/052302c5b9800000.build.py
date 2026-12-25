# 林梦家 / 林梦家-电竞房  (Blender 5.2 LTS)
# 电竞工作站：北墙整面窗前一张电竞长桌，桌上三屏阵列、桌侧 RGB 主机，窗两侧遮光窗帘；东墙下布艺矮榻、上方壁挂搁板（手办与奖杯）；
# 电竞椅停在桌前（夜里停在西端半转向，白天拉到桌前端）。内门在南墙西侧，通客厅。机位站在内门口斜看长桌与东墙。
import blend_lib as L

S = L.spot("052302c5b9800000", room="052302c5b9800000")

NIGHT, DAY = "052302c5b9800001", "053c67eddec00000"

# ── 固定大件 ──
S.box("game_desk", "电竞长桌", pos=(0.3, 0.36, -2.6), size=(2.4, 0.72, 0.8), color="#2e3138", material="金属", desc="贴北墙电竞长桌,三屏阵列亮着,桌下藏线")
S.box("pc_tower", "RGB主机箱", pos=(1.75, 0.25, -2.72), size=(0.3, 0.5, 0.55), color="#1c1f26", material="玻璃", desc="桌侧立式主机箱,RGB灯效透出")
S.box("monitor_l", "电竞显示器(左)", pos=(-0.36, 0.94, -2.93), size=(0.62, 0.44, 0.04), color="#9cc0e8", material="发光", glow=1.2, desc="长桌三屏阵列左屏,亮着")
S.box("monitor_c", "电竞显示器(中)", pos=(0.3, 0.94, -2.93), size=(0.62, 0.44, 0.04), color="#9cc0e8", material="发光", glow=1.2, desc="长桌三屏阵列中屏,亮着")
S.box("monitor_r", "电竞显示器(右)", pos=(0.96, 0.94, -2.93), size=(0.62, 0.44, 0.04), color="#9cc0e8", material="发光", glow=1.2, desc="长桌三屏阵列右屏,亮着")
S.box("wall_shelf", "壁挂搁板", pos=(2.08, 1.55, -0.8), size=(0.3, 0.08, 2.2), color="#55585f", material="木", desc="东墙高位壁挂搁板,一排手办与联赛奖杯")
S.box("low_bench", "布艺矮榻", pos=(1.85, 0.17, -0.8), size=(0.7, 0.34, 1.7), color="#4d5158", material="布艺", desc="东墙下贴墙矮榻,排位间隙瘫一会儿")
S.plane("curtain_l", "遮光窗帘(左)", pos=(-1.52, 1.55, -2.95), size=(0.4, 2.8), color="#3d434d", material="布艺", desc="窗西侧通顶遮光窗帘")
S.plane("curtain_r", "遮光窗帘(右)", pos=(1.52, 1.55, -2.95), size=(0.4, 2.8), color="#3d434d", material="布艺", desc="窗东侧通顶遮光窗帘")
S.chair("game_chair", "电竞椅", kind="gaming", pos=(-0.45, 0.0, -1.72), rot=70, color="#23262d", accent="#c8322b", scenes={NIGHT}, desc="夜里停在桌前西端的电竞椅,半转向像刚起身")
S.chair("game_chair_day", "电竞椅", kind="gaming", pos=(0.3, 0.0, -1.72), rot=180, color="#23262d", accent="#c8322b", scenes={DAY}, desc="白天拉在桌前端,正对三屏")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w1_夜晚", "深夜窗外", pos=(0.0, 1.7, -3.2), size=(3.2, 2.6), rot=0, color="#0d1420", glow=0.6, scenes={"052302c5b9800001"})
S.silhouette("sky_w1_白天", "窗外天光", pos=(0.0, 1.7, -3.2), size=(3.2, 2.6), rot=0, color="#dfe8f0", glow=0.7, scenes={"053c67eddec00000"})

# ── 灯与机位（每个 Scene 一组）──
S.lights("052302c5b9800001", tod="夜晚", points=[((0.3, 1.25, -2.3), "#a8c4e0", 1.68), ((1.75, 0.7, -2.6), "#8f6fe8", 0.98), ((0.0, 1.8, -2.7), "#5f7290", 0.84)], ambient=("#2e3440", 0.3))
S.camera("052302c5b9800001", "林梦家-电竞房", viewpoint="standing", zone="entry", pos=(0.3, 1.55, 2.7), look_at=(2.05, 0.95, -2.4), fov=60.0, note="站在通客厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")

S.lights("053c67eddec00000", tod="白天", points=[((0.0, 1.9, -2.6), "#ffe9c4", 1.4), ((0.3, 1.25, -2.3), "#a8c4e0", 0.98)], ambient=("#4a4f58", 0.35))
S.camera("053c67eddec00000", "林梦家-电竞房-白天", viewpoint="standing", zone="entry", pos=(0.3, 1.55, 2.7), look_at=(2.05, 0.95, -2.4), fov=60.0, note="站在通客厅的内门口，斜看电竞长桌东段、三屏与东墙搁板")
