# 沈暮雪家 / 客厅  (Blender 5.2 LTS)
# 客餐厅一体：北墙下布艺转角沙发与岩板茶几，沙发右端一盏哑金落地灯，北墙右侧一排星耀队徽相框；
# 东墙落地窗外是城市夜景，靠窗一侧是餐桌。坐标跟随房间（原点 = 房间地面中心，+z 朝玄关敞口）。
import blend_lib as L

LIVING_NIGHT = "05673205eb800001"    # 客厅（夜晚）

S = L.spot("05673205eb800000", room="05673205eb800000")

# ── 固定大件 ──
# 转角沙发：沿北墙的主段加左侧向南伸出的贵妃位，几个部件同名
S.box("sofa_main", "布艺转角沙发", pos=(-1.0, 0.22, -1.55), size=(2.6, 0.44, 1.0), color="#4a4f57", material="布艺",
      desc="主段坐面，背靠北墙")
S.box("sofa_back", "布艺转角沙发", pos=(-1.0, 0.70, -1.92), size=(2.6, 0.52, 0.30), color="#4a4f57", material="布艺")
S.box("sofa_chaise", "布艺转角沙发", pos=(-2.15, 0.22, -0.65), size=(1.0, 0.44, 1.6), color="#4a4f57", material="布艺",
      desc="贵妃位向南伸出")
S.box("sofa_chaise_back", "布艺转角沙发", pos=(-2.48, 0.70, -0.65), size=(0.30, 0.52, 1.6), color="#4a4f57", material="布艺")
S.box("throw", "针织盖毯", pos=(-2.15, 0.47, -0.25), size=(0.9, 0.06, 0.9), color="#8a2f3a", material="布")
S.box("coffee_table", "岩板茶几", pos=(-0.6, 0.18, -0.45), size=(1.3, 0.36, 0.7), color="#2b2d33", material="石")
S.box("rug", "短绒地毯", pos=(-0.6, 0.006, -0.5), size=(3.2, 0.012, 2.2), color="#6b6f78", material="毯")
S.cylinder("lamp_base", "哑金落地灯", pos=(0.75, 0.0, -1.7), dia=0.30, h=0.02, color="#b08d4f", material="金属")
S.cylinder("lamp_pole", "哑金落地灯", pos=(0.75, 0.0, -1.7), dia=0.035, h=1.55, color="#b08d4f", material="金属")
S.cylinder("lamp_shade", "哑金落地灯", pos=(0.75, 1.45, -1.7), dia=0.42, h=0.28, color="#e8d9b8", material="发光",
           glow=0.8)
S.plane("frame_1", "星耀队徽相框", pos=(0.35, 1.75, -2.085), size=(0.34, 0.42), color="#8a6d3b")
S.plane("frame_2", "星耀队徽相框", pos=(0.85, 1.75, -2.085), size=(0.34, 0.42), color="#8a6d3b")
S.plane("frame_3", "星耀队徽相框", pos=(1.35, 1.75, -2.085), size=(0.34, 0.42), color="#8a6d3b")
S.plane("frame_4", "星耀队徽相框", pos=(1.85, 1.75, -2.085), size=(0.34, 0.42), color="#8a6d3b")
S.plane("frame_5", "星耀队徽相框", pos=(2.35, 1.75, -2.085), size=(0.34, 0.42), color="#8a6d3b")
S.box("dining_table", "岩板餐桌", pos=(2.15, 0.37, -0.2), size=(0.85, 0.74, 1.5), color="#2b2d33", material="石",
      desc="靠窗的长桌，短边朝北")
S.chair("dining_chair_n", "餐椅", kind="dining", pos=(2.15, 0.0, -1.1), rot=0, color="#3a3d42", material="皮革")
S.chair("dining_chair_e", "餐椅", kind="dining", pos=(2.8, 0.0, -0.2), rot=270, color="#3a3d42", material="皮革")

# ── 窗外 ──
S.silhouette("city_night", "窗外城市夜景", pos=(3.6, 0.5, 0.0), size=(4.4, 2.0), rot=90, color="#0d1420", glow=0.5)
S.silhouette("tower_1", "远处高楼", pos=(9.0, 5.0, -2.4), size=(5.0, 10.0), rot=90, color="#0a0f18", glow=0.3)
S.silhouette("tower_2", "远处高楼", pos=(9.0, 3.5, 2.6), size=(4.0, 7.0), rot=90, color="#0a0f18", glow=0.3)

# ── 灯与机位（每个 Scene 一组）──
S.lights(LIVING_NIGHT, tod="夜晚",
         points=[((0.75, 1.5, -1.7), "#e8c98a", 1.5), ((-1.0, 1.6, -0.3), "#d8b98a", 0.9)],
         ambient=("#1a2230", 0.26))
S.camera(LIVING_NIGHT, "沈暮雪家-客厅", pos=(0.3, 1.55, 1.6), look_at=(-0.6, 0.8, -1.4), fov=55,
         note="站在玄关敞口前斜看北墙下的转角沙发，落地灯在沙发右端")
