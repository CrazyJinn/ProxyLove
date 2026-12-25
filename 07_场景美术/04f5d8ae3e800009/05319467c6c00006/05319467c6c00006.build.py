# 漫展会场 / 漫展会场-展厅区  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05319467c6c00006")    # 漫展会场-展厅区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("booth_l_back", "展位背板·左后", *K.box(1, 2.6, 6), pos=(0.5, 1.3, 4), color="#b34a3e", material="金属")
S.mesh("booth_l_front", "展位背板·左前", *K.box(1, 2.6, 4), pos=(0.5, 1.3, -2.5), color="#c05a4c", material="金属")
S.mesh("booth_r_back", "展位背板·右后", *K.box(1, 2.6, 6), pos=(9.5, 1.3, 4), color="#3e6db3", material="金属")
S.mesh("booth_r_front", "展位背板·右前", *K.box(1, 2.6, 4), pos=(9.5, 1.3, -2.5), color="#4a7ac2", material="金属")
S.mesh("banner", "漫展主视觉横幅", *K.box(8, 1, 0.12), pos=(5, 5.6, 6), color="#e8d24a", material="布艺")
S.mesh("stamp_desk", "集章台", *K.box(1.6, 1, 0.8), pos=(8.6, 0.5, -1.9), color="#7a828c", material="金属")
S.mesh("stall_table_l", "展位陈列桌", *K.box(0.9, 0.9, 3), pos=(1.45, 0.45, 3), color="#e9e6df", material="漆")
S.mesh("stall_table_r", "展位陈列桌", *K.box(0.9, 0.9, 3), pos=(8.55, 0.45, 3), color="#e9e6df", material="漆")
S.mesh("standee_l", "等身立牌", *K.box(0.6, 1.8, 0.06), pos=(1.95, 0.9, 0.3), color="#f0e6c8", material="塑")
S.mesh("standee_r", "等身立牌", *K.box(0.6, 1.8, 0.06), pos=(8.05, 0.9, 0.3), color="#f0e6c8", material="塑")
S.mesh("poster_l", "巨幅主题海报", *K.box(0.06, 2.4, 5), pos=(0.03, 4.4, 2.5), color="#d9483b", glow=1.4, material="发光")
S.mesh("poster_r", "巨幅主题海报", *K.box(0.06, 2.4, 5), pos=(9.97, 4.4, 2.5), color="#2f62b8", glow=1.4, material="发光")
S.mesh("photo_frame", "立式合影相框", *K.box(0.14, 2.2, 0.14), pos=(1.6, 1.1, -1.4), color="#f2d34e", material="漆")
S.mesh("photo_frame_r", "立式合影相框", *K.box(0.14, 2.2, 0.14), pos=(3.8, 1.1, -1.4), color="#f2d34e", material="漆")
S.mesh("photo_frame_top", "立式合影相框", *K.box(2.4, 0.3, 0.14), pos=(2.7, 2.35, -1.4), color="#f2d34e", material="漆")
S.mesh("sign_exit", "吊挂指示牌", *K.box(2.4, 0.7, 0.08), pos=(5, 4.6, -1), color="#1f4fa8", material="发光")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05319467c6c00007", "白天", points=[((5, 6.5, 1), "#f2f5f8", 1.68), ((5, 6.5, 6.5), "#eef1f5", 1.4)], ambient=("#4a4f55", 0.4))
K.camera(S.hexid, "05319467c6c00007", "漫展会场-展厅通道", pos=(5, 1.55, -6.4), look_at=(5, 1.55, 5), fov=60, viewpoint="standing", note="站在南门内侧沿主通道往里看，两侧展位与巨幅海报，尽头是主题横幅")
