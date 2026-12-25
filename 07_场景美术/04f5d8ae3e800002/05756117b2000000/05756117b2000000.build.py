# 南滨路 / 南滨路-江边树下  (Blender 5.2 LTS)
# 步道旁的临江露天餐座：花岗岩地面（就是地面本身），一棵两人合抱的大树罩着几张餐桌。
#   江在 -z 侧：树干后面一排临江金属护栏，护栏外是江面与淡在对岸的楼群。
#   餐座：主餐桌在树荫正中，左右各一把折叠椅；左边远处还有一张；大树根上一圈石凳。
# 机位站在餐座靠步道一侧（+z），隔着主桌望向江面，树冠从左上方罩到画面正中。
import blend_lib as L

S = L.spot("05756117b2000000", room="05756117b2000000")

NOON = "05756117b2000001"

# ── 大树：树干、树池坐凳、三团树冠 ──
S.cylinder("tree_trunk", "临江大树树干", pos=(-1.4, 0.0, -3.6), dia=0.6, h=3.2, color="#5a4a3c", material="原木", desc="两人合抱的临江大树树干，树皮深褐")
S.cylinder("tree_planter", "树池坐凳", pos=(-1.4, 0.0, -3.6), dia=2.6, h=0.42, color="#8f8a82", material="石", desc="围着树根的一圈矮石凳")
S.sphere("tree_canopy", "临江大树树冠", pos=(-1.4, 5.5, -3.6), dia=7.2, color="#4e6b45", desc="浓密树冠罩住整片餐座")
S.sphere("tree_canopy_b", "临江大树树冠", pos=(1.0, 5.0, -0.8), dia=5.2, color="#53704a", desc="伸到主桌上方的树冠")
S.sphere("tree_canopy_c", "临江大树树冠", pos=(-3.6, 5.2, -2.2), dia=5.0, color="#4a6643", desc="向左展开的树冠")

# ── 餐座：主桌与两把折叠椅 ──
S.box("dining_table", "树下餐桌", pos=(0.6, 0.37, -0.2), size=(1.2, 0.74, 0.8), color="#7b6a55", material="原木", desc="树荫下的双人餐桌，桌面浅木色")
S.chair("chair_left", "折叠椅", kind="dining", pos=(-0.3, 0.0, -0.2), rot=90.0, color="#4a4d50", material="金属", desc="主桌左边的折叠椅，面向江面一侧的桌边")
S.chair("chair_right", "折叠椅", kind="dining", pos=(1.5, 0.0, -0.2), rot=-90.0, color="#4a4d50", material="金属", desc="主桌右边的折叠椅")

# ── 餐座：左边远处的一桌 ──
S.box("dining_table_2", "树下餐桌", pos=(-3.4, 0.37, -2.0), size=(1.2, 0.74, 0.8), color="#7b6a55", material="原木", desc="树荫左边的第二张餐桌")
S.chair("chair_2_left", "折叠椅", kind="dining", pos=(-4.3, 0.0, -2.0), rot=90.0, color="#4a4d50", material="金属")
S.chair("chair_2_right", "折叠椅", kind="dining", pos=(-2.5, 0.0, -2.0), rot=-90.0, color="#4a4d50", material="金属")

# ── 临江护栏（左、中、右三段，铺满画面宽度）──
S.box("railing_near", "临江护栏·左段", pos=(-6.4, 0.55, -5.4), size=(8.2, 1.1, 0.18), color="#4d5154", material="金属", desc="临江金属护栏左段")
S.box("railing_mid", "临江护栏·中段", pos=(0.0, 0.55, -5.4), size=(4.6, 1.1, 0.18), color="#4d5154", material="金属", desc="临江金属护栏中段，正对主桌")
S.box("railing_far", "临江护栏·右段", pos=(6.4, 0.55, -5.4), size=(8.2, 1.1, 0.18), color="#4d5154", material="金属", desc="临江金属护栏右段")

# ── 江面与对岸 ──
S.box("river", "江面", pos=(0.0, 0.04, -33.775), size=(140.0, 0.08, 56.45), color="#8fa6b4", material="塑", desc="护栏外映着天光的江面")
S.box("far_bank_a", "对岸楼群", pos=(-40.0, 2.5, -68.0), size=(30.0, 5.0, 8.0), color="#b7c4ce", material="漆", desc="对岸淡在薄雾里的楼群")
S.box("far_bank_b", "对岸楼群", pos=(-6.0, 3.0, -68.0), size=(32.0, 6.0, 8.0), color="#b0bfca", material="漆")
S.box("far_bank_c", "对岸楼群", pos=(31.0, 2.0, -68.0), size=(38.0, 4.0, 8.0), color="#bcc8d1", material="漆")

# ── 灯与机位（每个 Scene 一组）──
S.lights(NOON, tod="白天", points=[((4.5, 7.5, 2.5), "#fff4dc", 6.0), ((0.6, 2.5, -7.0), "#d8e6f2", 2.0)], ambient=("#cfe4f6", 0.42))
S.camera(NOON, "南滨路-江边树下", viewpoint="standing", zone="free", pos=(0.6, 1.5, 4.2), look_at=(0.6, 1.0, -1.5), fov=60.0,
         note="站在露天餐座靠步道一侧，隔着主桌与两把折叠椅望向江面：大树在桌后偏左，树冠罩到画面正中，护栏外是江面与对岸")
