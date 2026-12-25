# 漫展会场 / 漫展会场-入口区  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("0536a8f275c00018")    # 漫展会场-入口区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("arch", "漫展主题拱门", *K.box(1.5, 6.4, 1.2), pos=(0.75, 3.2, -7.9), color="#c8452f", material="金属")
S.mesh("arch_r", "漫展主题拱门", *K.box(1.5, 6.4, 1.2), pos=(9.25, 3.2, -7.9), color="#c8452f", material="金属")
S.mesh("arch_top", "漫展主题拱门", *K.box(10, 1.6, 1.2), pos=(5, 5.6, -7.9), color="#c8452f", material="金属")
S.mesh("gate_l", "验票闸机·左", *K.box(2.2, 1.1, 0.6), pos=(1.8, 0.55, -10), color="#5b6672", material="金属")
S.mesh("gate_c", "验票闸机·中", *K.box(2.2, 1.1, 0.6), pos=(5, 0.55, -10), color="#5b6672", material="金属")
S.mesh("gate_r", "验票闸机·右", *K.box(2.2, 1.1, 0.6), pos=(8.2, 0.55, -10), color="#5b6672", material="金属")
S.mesh("security_desk", "安检台", *K.box(1.8, 0.8, 0.9), pos=(11.2, 0.4, -9.8), color="#454b55", material="金属")
S.mesh("fence_l_near", "排队围栏·左前", *K.box(0.08, 1, 5), pos=(0.4, 0.5, -17.7), color="#d8d3ca", material="金属")
S.mesh("fence_l_far", "排队围栏·左后", *K.box(0.08, 1, 5), pos=(0.4, 0.5, -12.2), color="#cfcabf", material="金属")
S.mesh("fence_r_near", "排队围栏·右前", *K.box(0.08, 1, 5), pos=(9.6, 0.5, -17.7), color="#d8d3ca", material="金属")
S.mesh("fence_r_far", "排队围栏·右后", *K.box(0.08, 1, 5), pos=(9.6, 0.5, -12.2), color="#cfcabf", material="金属")
S.mesh("hall_wall_l", "场馆外墙", *K.box(3, 8, 0.4), pos=(-1.5, 4, -7.4), color="#cfd2d6", material="乳胶漆")
S.mesh("hall_wall_r", "场馆外墙", *K.box(3, 8, 0.4), pos=(11.5, 4, -7.4), color="#cfd2d6", material="乳胶漆")
S.mesh("flag_board_l", "彩旗立牌", *K.box(0.9, 2.4, 0.12), pos=(-1.6, 1.2, -13.2), color="#f0c04a", material="发光")
S.mesh("flag_board_r", "彩旗立牌", *K.box(0.9, 2.4, 0.12), pos=(11.6, 1.2, -13.2), color="#f0c04a", material="发光")
S.mesh("skyline_l", "远处城市楼群", *K.box(16, 20, 0.02), pos=(-10, 8, -2.2),
       rot=90, color="#b9c3cc", glow=0.6, material="发光", scenes=["0536a8f275c00019"], kind="far")
S.mesh("skyline_r", "远处城市楼群", *K.box(16, 20, 0.02), pos=(20, 8, -2.2),
       rot=90, color="#b9c3cc", glow=0.6, material="发光", scenes=["0536a8f275c00019"], kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "0536a8f275c00019", "白天", points=[((7, 6, -17.2), "#fff2dc", 1.54)], ambient=("#e8ecf0", 0.42))
K.camera(S.hexid, "0536a8f275c00019", "漫展会场-入口", pos=(5, 1.55, -22.6), look_at=(5, 1.5, -9.7), fov=60, viewpoint="standing", note="站在排队围栏之间朝展馆方向看，闸机、主题拱门与展馆正门连成一线")
