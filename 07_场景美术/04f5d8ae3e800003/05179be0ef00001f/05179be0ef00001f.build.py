# 星耀电竞基地 / 星耀电竞基地-训练馆  (Blender 5.2 LTS)
# 训练馆（12 m × 8 m，净高 3.2 m，吸音板墙、深色橡胶地垫）：东墙南段开门通大厅。馆子北半、正中偏西是五连训练桌，
# 桌上五台训练机显示器亮着队标蓝，桌后（北）五把电竞椅面朝南就座；北墙正中悬着战术大屏，屏右是队标灯板，
# 屏左挂战术白板、板下一张复盘长凳；西墙北段一排队员储物柜；南半是空场。
import blend_lib as L

S = L.spot("05179be0ef00001f", room="05179be0ef00001f")

# ── 固定大件 ──
# 北墙（自西向东）：战术白板与板下复盘长凳、战术大屏、队标灯板
S.box("review_bench", "复盘长凳", pos=(-4.5, 0.25, -3.7), size=(2.2, 0.5, 0.6), color="#4a4440", material="皮革",
      desc="白板下贴墙的复盘长凳")
S.plane("whiteboard", "战术白板", pos=(-4.35, 1.75, -3.98), size=(1.3, 1.3), color="#e9ecee", material="漆",
        desc="大屏左侧的战术白板，写满对阵示意")
S.plane("tactic_screen", "战术大屏", pos=(-0.9, 2.05, -3.99), size=(4.6, 2.0), color="#5f9ae0", material="发光",
        glow=0.9, desc="北墙悬着的战术大屏，定格复盘画面")
S.plane("logo_wall", "队标灯板", pos=(3.6, 1.8, -3.98), size=(3.2, 2.2), color="#1d4f9c", material="发光",
        glow=0.7, desc="大屏右侧的队标灯板，透出队标蓝")

# 西墙北段：队员储物柜
S.box("lockers", "储物柜", pos=(-5.75, 1.0, -2.0), size=(0.5, 2.0, 2.6), color="#454a50", material="金属",
      desc="西墙北段的队员储物柜")

# 馆子北半：五连训练桌，桌上五台训练机显示器（屏面朝北对着座位，背面同样透出队标蓝），桌后五把电竞椅面朝南就座
S.box("desk_row", "五连训练桌", pos=(-0.92, 0.375, -2.15), size=(6.0, 0.75, 0.8), color="#33383e", material="金属",
      desc="馆子北半的五连工位训练桌")
S.box("monitor_1", "训练机显示器", pos=(-3.32, 1.02, -2.4), size=(0.62, 0.40, 0.04), color="#2f7fe0", material="发光",
      glow=1.6, desc="亮着队标蓝的训练机显示器")
S.box("monitor_2", "训练机显示器", pos=(-2.12, 1.02, -2.4), size=(0.62, 0.40, 0.04), color="#2f7fe0", material="发光",
      glow=1.6)
S.box("monitor_3", "训练机显示器", pos=(-0.92, 1.02, -2.4), size=(0.62, 0.40, 0.04), color="#2f7fe0", material="发光",
      glow=1.6)
S.box("monitor_4", "训练机显示器", pos=(0.28, 1.02, -2.4), size=(0.62, 0.40, 0.04), color="#2f7fe0", material="发光",
      glow=1.6)
S.box("monitor_5", "训练机显示器", pos=(1.48, 1.02, -2.4), size=(0.62, 0.40, 0.04), color="#2f7fe0", material="发光",
      glow=1.6)
S.box("monitor_foot_1", "训练机显示器", pos=(-3.32, 0.79, -2.37), size=(0.22, 0.08, 0.16), color="#2a2d33", material="金属")
S.box("monitor_foot_2", "训练机显示器", pos=(-2.12, 0.79, -2.37), size=(0.22, 0.08, 0.16), color="#2a2d33", material="金属")
S.box("monitor_foot_3", "训练机显示器", pos=(-0.92, 0.79, -2.37), size=(0.22, 0.08, 0.16), color="#2a2d33", material="金属")
S.box("monitor_foot_4", "训练机显示器", pos=(0.28, 0.79, -2.37), size=(0.22, 0.08, 0.16), color="#2a2d33", material="金属")
S.box("monitor_foot_5", "训练机显示器", pos=(1.48, 0.79, -2.37), size=(0.22, 0.08, 0.16), color="#2a2d33", material="金属")
S.chair("chair_1", "电竞椅", kind="gaming", pos=(-3.32, 0.0, -2.9), rot=0, color="#1f2330", accent="#2f6fd0",
        desc="训练桌后的电竞椅，面朝南就座，队标蓝撞色")
S.chair("chair_2", "电竞椅", kind="gaming", pos=(-2.12, 0.0, -2.9), rot=0, color="#1f2330", accent="#2f6fd0")
S.chair("chair_3", "电竞椅", kind="gaming", pos=(-0.92, 0.0, -2.9), rot=0, color="#1f2330", accent="#2f6fd0")
S.chair("chair_4", "电竞椅", kind="gaming", pos=(0.28, 0.0, -2.9), rot=0, color="#1f2330", accent="#2f6fd0")
S.chair("chair_5", "电竞椅", kind="gaming", pos=(1.48, 0.0, -2.9), rot=0, color="#1f2330", accent="#2f6fd0")

# ── 灯与机位（每个 Scene 一组）──
S.lights("04fb578ea6c00000", tod="白天",
         points=[((0.0, 2.9, 0.0), "#eaf2ff", 1.82), ((-2.7, 1.5, -1.5), "#3f8cff", 0.7), ((0.9, 1.5, -1.5), "#3f8cff", 0.7)],
         ambient=("#3a4150", 0.3))
S.camera("04fb578ea6c00000", "星耀电竞基地-训练馆", viewpoint="standing", zone="free", pos=(0.0, 1.65, 3.68),
         look_at=(-1.02, 1.5, -2.56), fov=60.0,
         note="站在训练馆南半空场、进门后的位置，望向馆子北半：五连训练桌五屏队标蓝迎面，桌后电竞椅与北墙战术大屏；略偏西北")
