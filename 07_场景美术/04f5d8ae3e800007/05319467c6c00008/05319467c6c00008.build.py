# 登山步道 / 登山步道-全线  (Blender 5.2 LTS)
# 半山段：石阶沿 -z 方向上坡（近、中、远三段），左侧（-x）是密林带，坡顶的石阶没入杉树荫；
# 右侧（+x）与中段石阶相接的是架在支撑柱上的木质观景台，台上有面朝山谷的长凳和护栏。
# 观景台护栏外是脚下的一片林海，再远是薄雾里的城区与层叠山脊。
# 两个机位：林间石阶站在石阶起点往上望；半山观景台站在木平台靠步道一侧的台前望向护栏。
import blend_lib as L

S = L.spot("05319467c6c00008", room="05319467c6c00008")

STAIRS = "053cbe6bd9800000"
DECK = "05319467c6c00009"

# ── 石阶：近、中、远三段 ──
S.box("stair_near", "石阶·近段", pos=(0.0, 0.15, 2.6), size=(3.0, 0.3, 3.6), color="#a89f90", material="混凝土", desc="近段石阶，宽石级微潮，边缘落着碎叶")
S.box("stair_mid", "石阶·中段", pos=(0.0, 0.7, -1.2), size=(3.0, 0.3, 3.6), color="#a29a8b", material="混凝土", desc="中段石阶，坡度渐陡，级缝里钻出蕨叶")
S.box("stair_far", "石阶·远段", pos=(0.0, 1.25, -5.0), size=(3.0, 0.3, 3.6), color="#9d9587", material="混凝土", desc="远段石阶，向上没入林荫转角")

# ── 步道旁的里程指示牌 ──
S.cylinder("signpost", "指示牌立柱", pos=(1.9, 0.0, 1.4), dia=0.08, h=1.5, color="#5d4a36", material="原木", desc="石阶起点右侧的木立柱")
S.box("signboard", "里程指示牌", pos=(1.9, 1.42, 1.4), size=(0.5, 0.35, 0.05), color="#8f9a7a", material="木", desc="褪色的里程指示牌")

# ── 半山观景台：架高的木平台、支撑柱、长凳、护栏 ──
S.box("platform", "观景台平台", pos=(4.2, 1.0, -2.0), size=(4.6, 0.25, 4.2), color="#8a6f52", material="原木", desc="半山木质观景平台，防腐木铺面与石阶中段相接")
S.cylinder("deck_post_1", "平台支撑柱", pos=(2.15, 0.0, -0.2), dia=0.22, h=0.9, color="#6f5740", material="原木", desc="架起木平台的支撑柱")
S.cylinder("deck_post_2", "平台支撑柱", pos=(6.3, 0.0, -1.7), dia=0.22, h=0.9, color="#6f5740", material="原木")
S.cylinder("deck_post_3", "平台支撑柱", pos=(2.15, 0.0, -3.9), dia=0.22, h=0.9, color="#6f5740", material="原木")
S.cylinder("deck_post_4", "平台支撑柱", pos=(6.3, 0.0, -3.9), dia=0.22, h=0.9, color="#6f5740", material="原木")
S.stool("bench", "观景台长凳", pos=(3.2, 1.125, -2.4), size=(0.45, 0.45, 1.3), color="#7d5f43", material="原木", desc="平台上带靠背的木长凳，凳面磨得发亮，面朝观景台里侧")
S.box("bench_back", "观景台长凳", pos=(2.95, 1.7, -2.4), size=(0.05, 0.34, 1.3), color="#7d5f43", material="原木")
S.box("rail_deck", "观景台护栏", pos=(4.2, 1.6, -3.95), size=(4.6, 0.9, 0.08), color="#6f5740", material="原木", desc="平台外缘木护栏，面向山谷与远处城市")

# ── 林带：步道两侧 ──
S.box("treebelt_left", "林带·左", pos=(-3.4, 2.6, -3.2), size=(1.6, 5.2, 9.6), color="#44583f", desc="步道左侧密林带，杉樟混交，枝叶交叠漏下斑驳树荫")
S.box("treebelt_right", "林带·右", pos=(2.2, 3.2, -7.6), size=(1.6, 5.6, 5.5), color="#3f5239", desc="步道右侧后方密林带，树影深浓")

# ── 杉树：坡顶石阶两侧与观景台右侧 ──
S.cylinder("cedar_trunk_1", "杉树干", pos=(-2.9, 0.0, -9.5), dia=0.35, h=2.6, color="#4e3f33", material="原木", desc="坡顶石阶左侧的杉树")
S.cylinder("cedar_crown_1", "杉树冠", pos=(-2.9, 2.4, -9.5), dia=2.4, h=5.6, color="#3d5a3a")
S.cylinder("cedar_trunk_2", "杉树干", pos=(-1.2, 0.0, -13.0), dia=0.35, h=2.6, color="#4e3f33", material="原木", desc="石阶转角处的杉树，树荫罩在远段石阶上方")
S.cylinder("cedar_crown_2", "杉树冠", pos=(-1.2, 2.4, -13.0), dia=2.4, h=5.6, color="#3a5637")
S.cylinder("cedar_trunk_3", "杉树干", pos=(7.6, 0.0, -6.0), dia=0.35, h=2.6, color="#4e3f33", material="原木", desc="观景台右侧的杉树")
S.cylinder("cedar_crown_3", "杉树冠", pos=(7.6, 2.4, -6.0), dia=2.4, h=5.6, color="#3f5c3c")
S.cylinder("cedar_trunk_4", "杉树干", pos=(9.0, 0.0, -9.0), dia=0.35, h=2.6, color="#4e3f33", material="原木")
S.cylinder("cedar_crown_4", "杉树冠", pos=(9.0, 2.4, -9.0), dia=2.4, h=5.6, color="#3a5637")

# ── 观景台护栏外：脚下的林海 ──
S.sphere("forest_sea_1", "林海树冠", pos=(4.5, 0.4, -8.0), dia=3.2, color="#55704a", desc="护栏外脚下的林海")
S.sphere("forest_sea_2", "林海树冠", pos=(8.5, 0.4, -9.0), dia=3.2, color="#4f6a46")
S.sphere("forest_sea_3", "林海树冠", pos=(11.0, 0.4, -11.0), dia=3.2, color="#55704a")
S.sphere("forest_sea_4", "林海树冠", pos=(7.0, 0.4, -13.0), dia=3.2, color="#4f6a46")
S.sphere("forest_sea_5", "林海树冠", pos=(14.0, 0.4, -16.0), dia=3.2, color="#55704a")

# ── 远景：薄雾里的城区与层叠山脊 ──
S.box("city_left", "远处城区·左", pos=(-14.0, -5.0, -46.0), size=(32.0, 16.4, 6.0), color="#a3b2bf", desc="薄雾里淡成剪影的远处城区")
S.box("city_mid", "远处城区·中", pos=(16.5, -4.5, -48.0), size=(27.0, 17.4, 6.0), color="#a3b2bf")
S.box("ridge_near", "近处山脊", pos=(15.0, -7.5, -60.0), size=(70.0, 25.0, 10.0), color="#aebfcd", desc="近处一层山脊")
S.box("ridge_far", "远山山脊", pos=(15.0, -6.0, -105.0), size=(130.0, 30.0, 10.0), color="#c3d3e0", desc="更远更淡的一层山脊")

# ── 灯与机位（每个 Scene 一组）──
S.lights(STAIRS, tod="白天", points=[((3.5, 7.0, 1.0), "#fff2dc", 5.0), ((-3.0, 5.0, -4.0), "#e6f0e4", 2.0)], ambient=("#c9dcee", 0.45))
S.camera(STAIRS, "登山步道-林间石阶", viewpoint="standing", zone="free", pos=(0.0, 1.7, 5.4), look_at=(0.0, 1.7, -4.0), fov=60.0,
         note="站在石阶起点正中，沿石阶往上望：两侧林带，石阶向上没入杉树荫，右手边是半山观景台的木平台")

S.lights(DECK, tod="白天", points=[((6.5, 7.0, 1.0), "#fff2dc", 4.0), ((4.5, 3.0, -8.0), "#dce8f2", 2.5)], ambient=("#c3daee", 0.45))
S.camera(DECK, "登山步道-半山观景台", viewpoint="standing", zone="free", pos=(5.8, 1.7, 1.6), look_at=(4.9, 1.35, -3.4), fov=60.0,
         note="站在观景台靠步道一侧的台前，斜望过木平台与长凳，越过护栏看脚下的林海与薄雾里的城区")
