# 八楼出租屋 / 卧室  (Blender 5.2 LTS)
# 内间卧室：北墙旧窗，窗西沿墙单人床，窗东贴墙电脑桌；坐标跟随房间（原点 = 房间地面中心，+z 朝内门）。
import blend_lib as L

DESK_BEFORE = "04fb56fa62800000"    # 电脑桌直播位-更新设备前（夜晚）
DESK_AFTER = "05141b8c24c00000"     # 电脑桌直播位-更新设备后（夜晚）
BED_NIGHT = "04fb56fa62800002"      # 床铺区（夜晚）
BED_MORNING = "0568767428400000"    # 床铺区-清晨

S = L.spot("052300baa9800000", room="052300baa9800000")

# ── 固定大件 ──
S.box("bed", "单人床", pos=(-1.3, 0.25, -0.5), size=(1.0, 0.5, 2.0), color="#3d4854", material="布艺",
      desc="窗左侧沿西墙，床头朝窗墙")
S.box("duvet", "深色薄被", pos=(-1.3, 0.56, -0.2), size=(0.96, 0.12, 1.35), color="#56606c", material="布艺")
S.box("pillow", "枕头", pos=(-1.3, 0.57, -1.25), size=(0.62, 0.14, 0.38), color="#b9bcc2", material="布艺")
S.stool("stool", "床头小板凳", pos=(-0.68, 0.0, -1.32), size=(0.34, 0.4, 0.32), color="#7a6a52", material="原木")
S.box("desk", "旧电脑桌", pos=(1.2, 0.375, -1.2), size=(1.2, 0.75, 0.6), color="#7a5c3e", material="原木",
      desc="窗右贴北墙到东墙转角")
S.chair("chair", "电竞椅", kind="gaming", pos=(1.12, 0.0, -0.5), rot=205, color="#2a2d33", accent="#c8322b",
        material="皮革", desc="拉开 15 厘米、转 25°，显示器与主机都露出来")
S.box("curtain", "半拉旧窗帘", pos=(-0.62, 1.4, -1.45), size=(0.55, 1.7, 0.05), color="#b8b4a8", material="布")
S.plane("poster_1", "卷边游戏海报", pos=(-1.15, 1.85, -1.48), size=(0.42, 0.55), color="#8c93b5")
S.plane("poster_2", "卷边游戏海报", pos=(1.2, 1.75, -1.48), size=(0.5, 0.68), color="#b39a7a")
S.cylinder("ceiling_lamp", "天花白炽灯", pos=(0.0, 2.5, -0.3), dia=0.26, h=0.1, color="#e8e4d8", material="瓷")

# ── 设备变体：更新前一套旧设备，更新后双屏 ──
S.box("monitor_old", "旧显示器", pos=(1.2, 1.0, -1.42), size=(0.55, 0.34, 0.03), color="#9fc4ea", material="发光",
      scenes={DESK_BEFORE}, glow=1.5)
S.box("tower_old", "旧主机", pos=(1.66, 0.94, -1.32), size=(0.2, 0.38, 0.44), color="#3a3d42", material="金属",
      scenes={DESK_BEFORE})
S.box("monitor_new", "新显示器", pos=(1.12, 1.02, -1.42), size=(0.62, 0.37, 0.03), color="#cfe6ff", material="发光",
      scenes={DESK_AFTER}, glow=2.2)
S.box("monitor_new_2", "竖屏副屏", pos=(1.64, 1.08, -1.38), size=(0.34, 0.6, 0.03), color="#cfe6ff", material="发光",
      scenes={DESK_AFTER}, glow=2.2)
S.box("tower_new", "新主机", pos=(1.66, 0.95, -1.28), size=(0.22, 0.4, 0.42), color="#c9cdd3", material="金属",
      scenes={DESK_AFTER})

# ── 窗外天色卡 ──
S.silhouette("sky_night", "深夜窗外", pos=(0.0, 1.4, -1.8), size=(1.8, 2.0), color="#0d1420",
             scenes={DESK_BEFORE, DESK_AFTER, BED_NIGHT}, glow=0.6)
S.silhouette("sky_morning", "清晨天光", pos=(0.0, 1.4, -1.8), size=(1.8, 2.0), color="#e6eef7",
             scenes={BED_MORNING}, glow=0.9)

# ── 灯与机位（每个 Scene 一组）──
S.lights(DESK_BEFORE, tod="夜晚", points=[((1.15, 1.0, -1.1), "#bcd4f0", 1.6)], ambient=("#3a4450", 0.25))
S.camera(DESK_BEFORE, "八楼出租屋-电脑桌直播位-更新设备前", pos=(-0.75, 1.6, 1.38), look_at=(1.5, 1.15, -1.2),
         fov=60, note="站门口斜看窗右电脑桌；机位比门中线偏右 10 厘米，床整个留在左缘画外")

S.lights(DESK_AFTER, tod="夜晚", points=[((1.15, 1.0, -1.15), "#dff0ff", 2.2)], ambient=("#3a4450", 0.25))
S.camera(DESK_AFTER, "八楼出租屋-电脑桌直播位-更新设备后", pos=(-0.75, 1.6, 1.38), look_at=(1.5, 1.15, -1.2),
         fov=60, note="站门口斜看窗右电脑桌；机位比门中线偏右 10 厘米，床整个留在左缘画外")

S.lights(BED_NIGHT, tod="夜晚", points=[((0.0, 2.45, -0.2), "#e8d9b0", 0.8)], ambient=("#4a4f58", 0.2))
S.camera(BED_NIGHT, "八楼出租屋-床铺区", pos=(0.85, 1.6, 1.35), look_at=(-1.55, 1.0, -0.9), fov=52,
         note="站门口斜看沿西墙的单人床")

S.lights(BED_MORNING, tod="清晨",
         points=[((0.0, 1.45, -1.25), "#fff6e4", 1.2), ((-0.2, 1.9, -0.4), "#e8f2ff", 0.6)],
         ambient=("#6b727a", 0.3), emission_boost=1.0)
S.camera(BED_MORNING, "八楼出租屋-床铺区-清晨", pos=(1.0, 1.55, 1.35), look_at=(-1.4, 0.72, -1.35), fov=50,
         note="站门口斜看床与窗前晨光；俯 13°，把床、枕头与床头小板凳抬到对话线以上")
