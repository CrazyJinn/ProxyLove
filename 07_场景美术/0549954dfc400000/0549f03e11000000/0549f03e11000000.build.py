# 电影院 / 电影院-电影厅  (Blender 5.2 LTS)
# 放映厅：12 × 16 的单厅，巨幅银幕贴 z- 墙、五排连排软座面向银幕，侧壁挂着环绕音箱与青色出口指示灯；
# 通道口在后墙（z+）正中，从门口（门厅）的检票闸机后进来。放映中，厅内只剩银幕的冷光。
import blend_lib as L

S = L.spot("0549f03e11000000", room="0549f03e11000000")

# ── 固定大件 ──
S.box("screen", "巨幅银幕", pos=(0.0, 2.6, -7.85), size=(10.0, 4.2, 0.3), color="#d8e4f2", material="发光", glow=1.0,
      desc="微弧形巨幅幕布，放映中泛着冷白画面光")
S.box("screen_speaker", "银幕低音音箱", pos=(0.0, 0.25, -7.55), size=(8.0, 0.5, 0.4), color="#1a1a1f", material="金属",
      desc="银幕下沿贴地的一排低音音箱")
for i, z in enumerate((-3.2, -1.8, -0.4, 1.0, 2.4), start=1):
    S.box(f"seats_r{i}", "连排座椅", pos=(0.0, 0.225, z), size=(9.0, 0.45, 0.75), color="#7a2e35", material="布艺",
          desc="高靠背绒面联排软座的座面")
    S.box(f"seats_r{i}_back", "连排座椅", pos=(0.0, 0.8, z + 0.3), size=(9.0, 0.7, 0.15), color="#7a2e35", material="布艺",
          desc="高靠背绒面联排软座的靠背")
S.box("speaker_l1", "影院环绕音箱", pos=(-5.85, 3.2, -3.5), size=(0.3, 0.6, 0.45), color="#1e1e24", material="金属",
      desc="西墙高处的黑色环绕音箱")
S.box("speaker_l2", "影院环绕音箱", pos=(-5.85, 3.2, 1.0), size=(0.3, 0.6, 0.45), color="#1e1e24", material="金属",
      desc="西墙高处的黑色环绕音箱")
S.box("speaker_r1", "影院环绕音箱", pos=(5.85, 3.2, -3.5), size=(0.3, 0.6, 0.45), color="#1e1e24", material="金属",
      desc="东墙高处的黑色环绕音箱")
S.box("speaker_r2", "影院环绕音箱", pos=(5.85, 3.2, 1.0), size=(0.3, 0.6, 0.45), color="#1e1e24", material="金属",
      desc="东墙高处的黑色环绕音箱")
S.plane("exit_sign_l", "安全出口指示灯", pos=(-5.98, 0.35, -6.0), size=(0.45, 0.16), rot=90, color="#3ee0d0",
        material="发光", glow=1.0, desc="西墙贴地的青色安全出口指示灯")
S.plane("exit_sign_r", "安全出口指示灯", pos=(5.98, 0.35, -6.0), size=(0.45, 0.16), rot=90, color="#3ee0d0",
        material="发光", glow=1.0, desc="东墙贴地的青色安全出口指示灯")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0549f03e11000001", tod="黄昏",
         points=[((0.0, 2.6, -6.0), "#cfe0ff", 1.68), ((-5.0, 0.4, -2.0), "#e8c890", 0.8), ((5.0, 0.4, -2.0), "#e8c890", 0.8),
                 ((0.0, 4.5, 3.0), "#cfe0ff", 0.7)],
         ambient=("#2e2e3a", 0.35))
S.camera("0549f03e11000001", "电影院-电影厅", viewpoint="standing", zone="entry", pos=(0.0, 1.7, 7.7), look_at=(0.0, 1.7, -8.0),
         fov=65.0, note="站在影厅后排通道口前，越过五排空着的连排座椅看向放映中的银幕")
