# 街角咖啡店 / 街角咖啡店-座位区  (Blender 5.2 LTS)
# 座位区：9 × 8，z+ 是临街入口门，z- 是整面临街大窗；窗下一长条皮质卡座，前排三张暖木小方桌，
# 每桌对面一把弯木椅，桌顶各吊一盏暖黄吊灯；西墙（x-）一段 2.6 m 宽的真开口通点餐台，没有门扇。
import blend_lib as L

S = L.spot("05566046c7000000", room="05566046c7000000")

# ── 固定大件 ──
S.box("window_banquette", "窗边卡座", pos=(0.0, 0.225, -3.65), size=(6.0, 0.45, 0.55), color="#7a5c3e", material="皮革",
      desc="临街大窗下的木质卡座长椅,皮质坐垫已磨得发亮")
S.box("window_banquette_back", "窗边卡座", pos=(0.0, 0.75, -3.93), size=(6.0, 0.6, 0.12), color="#7a5c3e", material="皮革",
      desc="卡座的皮质靠背")
S.box("seat_table", "卡座小方桌", pos=(0.0, 0.37, -2.95), size=(0.8, 0.74, 0.7), color="#7a5c3e", material="原木",
      desc="卡座前的暖木色小方桌")
S.box("seat_table_w", "邻桌小方桌", pos=(-2.0, 0.37, -2.95), size=(0.8, 0.74, 0.7), color="#7a5c3e", material="原木",
      desc="卡座前的暖木色小方桌")
S.box("seat_table_e", "邻桌小方桌", pos=(2.0, 0.37, -2.95), size=(0.8, 0.74, 0.7), color="#7a5c3e", material="原木",
      desc="卡座前的暖木色小方桌")
S.chair("chair_w", "弯木椅", kind="dining", pos=(-2.0, 0.0, -2.25), rot=180, color="#7a5c3e", material="原木",
        desc="西桌对面朝卡座的弯木椅")
S.chair("chair_c", "弯木椅", kind="dining", pos=(0.0, 0.0, -2.25), rot=180, color="#7a5c3e", material="原木",
        desc="中桌对面朝卡座的弯木椅")
S.chair("chair_e", "弯木椅", kind="dining", pos=(2.0, 0.0, -2.25), rot=180, color="#7a5c3e", material="原木",
        desc="东桌对面朝卡座的弯木椅")
S.cylinder("pendant_w", "吊灯灯罩", pos=(-2.0, 1.9, -2.95), dia=0.32, h=0.3, color="#c8a070", material="金属",
           desc="西桌上压得很低的暖黄吊灯")
S.cylinder("pendant_c", "吊灯灯罩", pos=(0.0, 1.9, -2.95), dia=0.32, h=0.3, color="#c8a070", material="金属",
           desc="中桌上压得很低的暖黄吊灯")
S.cylinder("pendant_e", "吊灯灯罩", pos=(2.0, 1.9, -2.95), dia=0.32, h=0.3, color="#c8a070", material="金属",
           desc="东桌上压得很低的暖黄吊灯")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_w_street_夜晚", "深夜窗外", pos=(0.0, 1.65, -4.2), size=(6.6, 2.4), rot=0, color="#0d1420", glow=0.6)

# ── 灯与机位（每个 Scene 一组）──
S.lights("05566046cd400000", tod="夜晚",
         points=[((-2.0, 1.85, -2.95), "#ffd9a0", 1.4), ((0.0, 1.85, -2.95), "#ffd9a0", 1.4), ((2.0, 1.85, -2.95), "#ffd9a0", 1.4),
                 ((1.4, 1.6, -4.6), "#ffb46a", 0.84)],
         ambient=("#3b3440", 0.35))
S.camera("05566046cd400000", "街角咖啡店-座位区", viewpoint="standing", zone="entry", pos=(0.0, 1.45, 3.2), look_at=(0.0, 1.15, -1.5),
         fov=60.0, note="站在临街入口门内，越过三张小方桌与弯木椅看向窗边卡座、桌上的吊灯与深夜街窗")
