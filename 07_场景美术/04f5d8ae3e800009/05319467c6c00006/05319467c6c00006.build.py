# 漫展会场 / 漫展会场-展厅区  (Blender 5.2 LTS)
# 展馆内的展厅主通道：两侧是展位背板、陈列桌与巨幅海报，通道尽头挂着主题横幅；
# 南墙正门通入口广场，东墙开口通舞台区。
import blend_lib as L

S = L.spot("05319467c6c00006", room="05319467c6c00006")

# ── 固定大件 ──
S.box("booth_l_back", "展位背板·左后", pos=(-4.5, 1.3, -4.0), size=(1.0, 2.6, 6.0), color="#b34a3e", material="金属", desc="左侧展位背板后段，喷绘海报墙")
S.box("booth_l_front", "展位背板·左前", pos=(-4.5, 1.3, 2.5), size=(1.0, 2.6, 4.0), color="#c05a4c", material="金属", desc="左侧展位背板前段，灯箱展架")
S.box("booth_r_back", "展位背板·右后", pos=(4.5, 1.3, -4.0), size=(1.0, 2.6, 6.0), color="#3e6db3", material="金属", desc="右侧展位背板后段，喷绘海报墙")
S.box("booth_r_front", "展位背板·右前", pos=(4.5, 1.3, 2.5), size=(1.0, 2.6, 4.0), color="#4a7ac2", material="金属", desc="右侧展位背板前段，灯箱展架")
S.box("banner", "漫展主视觉横幅", pos=(0.0, 5.6, -6.0), size=(8.0, 1.0, 0.12), color="#e8d24a", material="布艺", desc="跨通道悬挂的主题横幅，本届主视觉")
S.box("stamp_desk", "集章台", pos=(3.6, 0.5, 1.9), size=(1.6, 1.0, 0.8), color="#7a828c", material="金属", desc="贴右前展位的集章台，台面印章与集章卡")
S.box("stall_table_l", "展位陈列桌", pos=(-3.55, 0.45, -3.0), size=(0.9, 0.9, 3.0), color="#e9e6df", material="漆", desc="左后展位前的白色陈列长桌，桌面摆限定商品")
S.box("stall_table_r", "展位陈列桌", pos=(3.55, 0.45, -3.0), size=(0.9, 0.9, 3.0), color="#e9e6df", material="漆", desc="右后展位前的白色陈列长桌，桌面摆限定商品")
S.box("standee_l", "等身立牌", pos=(-3.05, 0.9, -0.3), size=(0.6, 1.8, 0.06), color="#f0e6c8", material="塑", desc="左后展位端头的等身立牌")
S.box("standee_r", "等身立牌", pos=(3.05, 0.9, -0.3), size=(0.6, 1.8, 0.06), color="#f0e6c8", material="塑", desc="右后展位端头的等身立牌")
S.box("poster_l", "巨幅主题海报", pos=(-4.97, 4.4, -2.5), size=(0.06, 2.4, 5.0), color="#d9483b", material="发光", glow=1.4, desc="左展位背板上方的巨幅主题海报，灯箱亮面")
S.box("poster_r", "巨幅主题海报", pos=(4.97, 4.4, -2.5), size=(0.06, 2.4, 5.0), color="#2f62b8", material="发光", glow=1.4, desc="右展位背板上方的巨幅主题海报，灯箱亮面")
S.box("photo_frame", "立式合影相框", pos=(-3.4, 1.1, 1.4), size=(0.14, 2.2, 0.14), color="#f2d34e", material="漆", desc="通道左侧拍照打卡点的立式相框左立柱")
S.box("photo_frame_r", "立式合影相框", pos=(-1.2, 1.1, 1.4), size=(0.14, 2.2, 0.14), color="#f2d34e", material="漆", desc="通道左侧拍照打卡点的立式相框右立柱")
S.box("photo_frame_top", "立式合影相框", pos=(-2.3, 2.35, 1.4), size=(2.4, 0.3, 0.14), color="#f2d34e", material="漆", desc="通道左侧拍照打卡点的立式相框顶梁")
S.box("sign_exit", "吊挂指示牌", pos=(0.0, 4.6, 1.0), size=(2.4, 0.7, 0.08), color="#1f4fa8", material="发光", desc="通道上方吊挂的展区与出口指示牌")

# ── 灯与机位（每个 Scene 一组）──
S.lights("05319467c6c00007", tod="白天", points=[((0.0, 6.5, -1.0), "#f2f5f8", 1.68), ((0.0, 6.5, -6.5), "#eef1f5", 1.4)], ambient=("#4a4f55", 0.4))
S.camera("05319467c6c00007", "漫展会场-展厅通道", viewpoint="standing", zone="free", pos=(0.0, 1.55, 6.4), look_at=(0.0, 1.55, -5.0), fov=60.0, note="站在南门内侧沿主通道往里看，两侧展位与巨幅海报，尽头是主题横幅")
