# 服装店 / 服装店-未细分  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef000003")    # 服装店-未细分

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("shelf_wall_1", "靠墙货架一", *K.box(0.4, 2, 2.4), pos=(0.2, 1, 1), color="#6b6156", material="金属镀铬")
S.mesh("shelf_wall_2", "靠墙货架二", *K.box(0.4, 2, 2.4), pos=(7.8, 1, 1), color="#6b6156", material="金属镀铬")
S.mesh("shelf_back_w", "靠墙货架三", *K.box(2, 2, 0.4), pos=(1.1, 1, 2.8), color="#6b6156", material="金属镀铬")
S.mesh("display_table", "展示矮台", *K.box(1.2, 0.85, 0.6), pos=(4.6, 0.425, 2.6), color="#d9d2c6", material="木")
S.mesh("mannequin_1", "橱窗模特", *K.cylinder(0.36, 1.3), pos=(2.65, 0.3, 2.5), color="#e8e2d8", material="塑", smooth=True)
S.mesh("mannequin_2", "橱窗模特", *K.cylinder(0.36, 1.3), pos=(3.45, 0.3, 2.5), color="#e8e2d8", material="塑", smooth=True)
S.mesh("fitting", "试衣间隔间", *K.box(1.6, 2.2, 0.7), pos=(7.2, 1.1, 2.65), color="#9a9288", material="布")
S.mesh("fitting_curtain", "试衣间门帘", *K.box(0.75, 2, 0.02), pos=(6.8, 1.05, 2.29), color="#c9b8a8", material="布艺")
S.mesh("mirror", "全身镜", *K.box(0.7, 2, 0.02), pos=(5.75, 1, 2.98), color="#c9d2d8", material="镜面玻璃")
S.mesh("stool_fitting_top", "试衣间外矮凳", *K.box(0.4, 0.045, 0.4), pos=(5.9, 0.427, 1.6), color="#8f8578", material="原木")
S.mesh("stool_fitting_leg0", "试衣间外矮凳", *K.box(0.04, 0.405, 0.04), pos=(5.735, 0.203, 1.765), color="#8f8578", material="原木")
S.mesh("stool_fitting_leg1", "试衣间外矮凳", *K.box(0.04, 0.405, 0.04), pos=(6.065, 0.203, 1.765), color="#8f8578", material="原木")
S.mesh("stool_fitting_leg2", "试衣间外矮凳", *K.box(0.04, 0.405, 0.04), pos=(6.065, 0.203, 1.435), color="#8f8578", material="原木")
S.mesh("stool_fitting_leg3", "试衣间外矮凳", *K.box(0.04, 0.405, 0.04), pos=(5.735, 0.203, 1.435), color="#8f8578", material="原木")
S.mesh("rack_mid_1", "中岛挂杆一", *K.box(0.05, 0.05, 1.4), pos=(1.2, 1.53, 1.2), color="#9a9a9a", material="金属")
S.mesh("rack_mid_1_post_a", "中岛挂杆一", *K.box(0.05, 1.55, 0.05), pos=(1.2, 0.775, 1.9), color="#9a9a9a", material="金属")
S.mesh("rack_mid_1_post_b", "中岛挂杆一", *K.box(0.05, 1.55, 0.05), pos=(1.2, 0.775, 0.5), color="#9a9a9a", material="金属")
S.mesh("rack_mid_1_foot_a", "中岛挂杆一", *K.box(0.5, 0.06, 0.08), pos=(1.2, 0.03, 1.9), color="#9a9a9a", material="金属")
S.mesh("rack_mid_1_foot_b", "中岛挂杆一", *K.box(0.5, 0.06, 0.08), pos=(1.2, 0.03, 0.5), color="#9a9a9a", material="金属")
S.mesh("rack_mid_1_clothes", "挂杆成衣", *K.box(0.5, 1, 1.3), pos=(1.2, 1, 1.2), color="#5f6b7a", material="布艺")
S.mesh("rack_mid_2", "中岛挂杆二", *K.box(0.05, 0.05, 1.4), pos=(6.8, 1.53, 1.2), color="#9a9a9a", material="金属")
S.mesh("rack_mid_2_post_a", "中岛挂杆二", *K.box(0.05, 1.55, 0.05), pos=(6.8, 0.775, 1.9), color="#9a9a9a", material="金属")
S.mesh("rack_mid_2_post_b", "中岛挂杆二", *K.box(0.05, 1.55, 0.05), pos=(6.8, 0.775, 0.5), color="#9a9a9a", material="金属")
S.mesh("rack_mid_2_foot_a", "中岛挂杆二", *K.box(0.5, 0.06, 0.08), pos=(6.8, 0.03, 1.9), color="#9a9a9a", material="金属")
S.mesh("rack_mid_2_foot_b", "中岛挂杆二", *K.box(0.5, 0.06, 0.08), pos=(6.8, 0.03, 0.5), color="#9a9a9a", material="金属")
S.mesh("rack_mid_2_clothes", "挂杆成衣", *K.box(0.5, 1, 1.3), pos=(6.8, 1, 1.2), color="#7a5f6b", material="布艺")
S.mesh("cashier", "收银台", *K.box(1, 1, 0.7), pos=(0.5, 0.5, -2.65), color="#5e5346", material="木")
S.mesh("sky_w1_白天", "窗外天光", *K.box(2.2, 2.2, 0.02), pos=(3.04, 1.6, 3.2), color="#dfe8f0", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0507e713eac00001", "白天", points=[((4, 2.6, -0.2), "#ffffff", 1.4), ((4, 2.6, 1.8), "#ffffff", 1), ((3.04, 1.7, 2.4), "#e8f0f8", 0.6)], ambient=("#57534d", 0.35))
K.camera(S.hexid, "0507e713eac00001", "服装店", pos=(4, 1.55, -2.4), look_at=(4, 0.95, 1.8), fov=60, viewpoint="standing", note="站门口正中往里看：正前方是橱窗与两只模特，左后靠墙货架与中岛挂杆，右后是布帘半拉的试衣间与全身镜，两侧挂杆之间是正中走道")
