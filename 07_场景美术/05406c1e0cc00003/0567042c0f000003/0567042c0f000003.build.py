# 网咖 / 网咖-住宿区  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0567042c0f000003")    # 网咖-住宿区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("bunk_bed_a_post0", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(8.23, 0.925, 2.27), color="#3b4654", material="金属")
S.mesh("bunk_bed_a_post1", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(9.12, 0.925, 2.27), color="#3b4654", material="金属")
S.mesh("bunk_bed_a_post2", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(9.12, 0.925, 0.28), color="#3b4654", material="金属")
S.mesh("bunk_bed_a_post3", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(8.23, 0.925, 0.28), color="#3b4654", material="金属")
S.mesh("bunk_bed_a", "上下铺铁架床", *K.box(0.85, 0.16, 1.95), pos=(8.675, 0.45, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_a_up", "上下铺铁架床", *K.box(0.85, 0.16, 1.95), pos=(8.675, 1.6, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_a_rail", "上下铺铁架床", *K.box(0.04, 0.26, 1.75), pos=(9.13, 1.81, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_post0", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(14.68, 0.925, 2.27), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_post1", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(15.57, 0.925, 2.27), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_post2", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(15.57, 0.925, 0.28), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_post3", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(14.68, 0.925, 0.28), color="#3b4654", material="金属")
S.mesh("bunk_bed_b", "上下铺铁架床", *K.box(0.85, 0.16, 1.95), pos=(15.125, 0.45, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_up", "上下铺铁架床", *K.box(0.85, 0.16, 1.95), pos=(15.125, 1.6, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_b_rail", "上下铺铁架床", *K.box(0.04, 0.26, 1.75), pos=(14.67, 1.81, 1.275), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_post0", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(14.68, 0.925, -0.03), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_post1", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(15.57, 0.925, -0.03), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_post2", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(15.57, 0.925, -1.87), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_post3", "上下铺铁架床", *K.box(0.06, 1.85, 0.06), pos=(14.68, 0.925, -1.87), color="#3b4654", material="金属")
S.mesh("bunk_bed_c", "上下铺铁架床", *K.box(0.85, 0.16, 1.8), pos=(15.125, 0.45, -0.95), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_up", "上下铺铁架床", *K.box(0.85, 0.16, 1.8), pos=(15.125, 1.6, -0.95), color="#3b4654", material="金属")
S.mesh("bunk_bed_c_rail", "上下铺铁架床", *K.box(0.04, 0.26, 1.6), pos=(14.67, 1.81, -0.95), color="#3b4654", material="金属")
S.mesh("quilt_b", "下铺被褥", *K.box(0.75, 0.1, 1.5), pos=(15.125, 0.58, 1.15), color="#8c7b6a", material="布艺")
S.mesh("towel_b", "毛巾", *K.box(0.03, 0.45, 0.5), pos=(14.63, 1.62, 0.9), color="#d9d4c8", material="布")
S.mesh("wardrobe", "双门衣柜", *K.box(0.6, 2, 1.2), pos=(8.5, 1, -0.4), color="#8a7a66", material="木")
S.mesh("luggage_rack", "行李架", *K.box(1.4, 0.5, 0.5), pos=(13.8, 0.25, 2.05), color="#5c636e", material="金属")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0567042c0f000004", "夜晚", points=[((11.9, 2.6, 1.2), "#ffe3b8", 0.91), ((11.9, 1.5, 2.1), "#ffd9a6", 0.49)], ambient=("#57534d", 0.35))
K.camera(S.hexid, "0567042c0f000004", "网咖-住宿区", pos=(11.9, 1.55, -2), look_at=(11.9, 1.15, 1.5), fov=60, viewpoint="standing", note="站在房间南侧看三张上下铺，右侧是东墙前后两张，左后是西墙那张")
