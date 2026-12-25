# 漫展会场 / 漫展会场-入口区  (Blender 5.2 LTS)
# 展馆外的入口广场（外景）：蛇形围栏夹着排队通道，闸机与主题拱门在通道尽头，正对着展馆正门。
import blend_lib as L

S = L.spot("0536a8f275c00018", room="0536a8f275c00018")

# ── 固定大件 ──
S.box("arch", "漫展主题拱门", pos=(-4.25, 3.2, -8.3), size=(1.5, 6.4, 1.2), color="#c8452f", material="金属", desc="广场尽头的主题拱门左立柱，本届主题插画喷绘")
S.box("arch_r", "漫展主题拱门", pos=(4.25, 3.2, -8.3), size=(1.5, 6.4, 1.2), color="#c8452f", material="金属", desc="广场尽头的主题拱门右立柱，本届主题插画喷绘")
S.box("arch_top", "漫展主题拱门", pos=(0.0, 5.6, -8.3), size=(10.0, 1.6, 1.2), color="#c8452f", material="金属", desc="广场尽头的主题拱门顶梁，本届主题插画喷绘")
S.box("gate_l", "验票闸机·左", pos=(-3.2, 0.55, -6.2), size=(2.2, 1.1, 0.6), color="#5b6672", material="金属", desc="左侧闸机组，扇门与指示灯")
S.box("gate_c", "验票闸机·中", pos=(0.0, 0.55, -6.2), size=(2.2, 1.1, 0.6), color="#5b6672", material="金属", desc="中部闸机组")
S.box("gate_r", "验票闸机·右", pos=(3.2, 0.55, -6.2), size=(2.2, 1.1, 0.6), color="#5b6672", material="金属", desc="右侧闸机组")
S.box("security_desk", "安检台", pos=(6.2, 0.4, -6.4), size=(1.8, 0.8, 0.9), color="#454b55", material="金属", desc="闸机右侧的安检传送台")
S.box("fence_l_near", "排队围栏·左前", pos=(-4.6, 0.5, 1.5), size=(0.08, 1.0, 5.0), color="#d8d3ca", material="金属", desc="左侧蛇形围栏前段，挂主题指示牌")
S.box("fence_l_far", "排队围栏·左后", pos=(-4.6, 0.5, -4.0), size=(0.08, 1.0, 5.0), color="#cfcabf", material="金属", desc="左侧蛇形围栏后段")
S.box("fence_r_near", "排队围栏·右前", pos=(4.6, 0.5, 1.5), size=(0.08, 1.0, 5.0), color="#d8d3ca", material="金属", desc="右侧蛇形围栏前段")
S.box("fence_r_far", "排队围栏·右后", pos=(4.6, 0.5, -4.0), size=(0.08, 1.0, 5.0), color="#cfcabf", material="金属", desc="右侧蛇形围栏后段")
S.box("hall_wall_l", "场馆外墙", pos=(-6.5, 4.0, -8.8), size=(3.0, 8.0, 0.4), color="#cfd2d6", material="乳胶漆", desc="展馆正门左侧的浅灰外墙")
S.box("hall_wall_r", "场馆外墙", pos=(6.5, 4.0, -8.8), size=(3.0, 8.0, 0.4), color="#cfd2d6", material="乳胶漆", desc="展馆正门右侧的浅灰外墙")
S.box("flag_board_l", "彩旗立牌", pos=(-6.6, 1.2, -3.0), size=(0.9, 2.4, 0.12), color="#f0c04a", material="发光", desc="广场左侧的彩旗立牌，主题色灯箱面")
S.box("flag_board_r", "彩旗立牌", pos=(6.6, 1.2, -3.0), size=(0.9, 2.4, 0.12), color="#f0c04a", material="发光", desc="广场右侧的彩旗立牌，主题色灯箱面")
S.silhouette("skyline_l", "远处城市楼群", pos=(-15.0, 8.0, -14.0), size=(16.0, 20.0), color="#b9c3cc", rot=90.0, scenes={"0536a8f275c00019"}, glow=0.6)
S.silhouette("skyline_r", "远处城市楼群", pos=(15.0, 8.0, -14.0), size=(16.0, 20.0), color="#b9c3cc", rot=90.0, scenes={"0536a8f275c00019"}, glow=0.6)

# ── 灯与机位（每个 Scene 一组）──
S.lights("0536a8f275c00019", tod="白天", points=[((2.0, 6.0, 1.0), "#fff2dc", 1.54)], ambient=("#e8ecf0", 0.42))
S.camera("0536a8f275c00019", "漫展会场-入口", viewpoint="standing", zone="free", pos=(0.0, 1.55, 6.4), look_at=(0.0, 1.5, -6.5), fov=60.0, note="站在排队围栏之间朝展馆方向看，闸机、主题拱门与展馆正门连成一线")
