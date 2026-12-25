# 南滨路 / 南滨路-滨江步道  (Blender 5.2 LTS)
# 沿江的红色塑胶跑步道：跑道沿 x 轴延伸，江在 -z 侧。
#   江侧：一排金属护栏，护栏外是江面，对岸是楼群（夜里多一条沿江灯火）。
#   陆侧（+z）：路灯、面朝江面的岸边长椅、抬高的绿化带与行道树；绿化带后面是临江住宅楼，
#   再往前（-x 远处）是一家超市——晨跑遇雨时冲进去的那家。
# 两个机位站在同一处（跑道偏江侧），沿跑道朝 -x 看：右手护栏与江面，左手路灯与长椅。
# 沿 x 的长物（护栏、绿化带、江面）按离机位的远近拆段或截到机位前方，包围盒不跨过机位。
import blend_lib as L

S = L.spot("05179be0ef000014", room="05179be0ef000014")

DAWN = "04fb5737eb800000"
NIGHT = "05755bb4f1000000"

# ── 江侧：护栏（机位右手，从画面右缘汇向远方）──
S.box("railing_near", "江侧护栏·近段", pos=(1.6, 0.55, -2.9), size=(4.0, 1.1, 0.18), color="#4d5154", material="金属", desc="紧挨机位右手的临江金属护栏")
S.box("railing_mid", "江侧护栏·中段", pos=(-3.7, 0.55, -2.9), size=(6.6, 1.1, 0.18), color="#4d5154", material="金属", desc="临江金属护栏中段")
S.box("railing_far", "江侧护栏·远段", pos=(-14.5, 0.55, -2.9), size=(15.0, 1.1, 0.18), color="#4d5154", material="金属", desc="临江金属护栏远段，延伸向薄雾")

# ── 陆侧：路灯 ──
S.cylinder("lamp_post", "路灯杆", pos=(-2.0, 0.0, 2.7), dia=0.22, h=4.2, color="#4a4d50", material="金属", desc="跑道陆侧的路灯杆")
S.sphere("lamp_head", "路灯头", pos=(-2.0, 4.35, 2.7), dia=0.45, color="#ffe9c4", material="发光", desc="路灯头，清晨未熄、夜里亮着")
S.cylinder("lamp_post_mid", "路灯杆", pos=(-12.0, 0.0, 2.7), dia=0.22, h=4.2, color="#4a4d50", material="金属")
S.sphere("lamp_head_mid", "路灯头", pos=(-12.0, 4.35, 2.7), dia=0.45, color="#ffe9c4", material="发光")
S.cylinder("lamp_post_far", "路灯杆", pos=(-22.0, 0.0, 2.7), dia=0.22, h=4.2, color="#4a4d50", material="金属")
S.sphere("lamp_head_far", "路灯头", pos=(-22.0, 4.35, 2.7), dia=0.45, color="#ffe9c4", material="发光")
S.cylinder("lamp_post_end", "路灯杆", pos=(-32.0, 0.0, 2.7), dia=0.22, h=4.2, color="#4a4d50", material="金属")
S.sphere("lamp_head_end", "路灯头", pos=(-32.0, 4.35, 2.7), dia=0.45, color="#ffe9c4", material="发光")

# ── 陆侧：岸边长椅（面朝江面）──
S.stool("bench_near", "岸边长椅", pos=(-7.0, 0.0, 2.55), size=(1.8, 0.45, 0.5), color="#7d5f43", material="原木", desc="路灯之间的岸边木长椅，面朝江面")
S.box("bench_near_back", "岸边长椅", pos=(-7.0, 0.6175, 2.825), size=(1.8, 0.425, 0.05), color="#7d5f43", material="原木")
S.stool("bench_far", "岸边长椅", pos=(-17.0, 0.0, 2.55), size=(1.8, 0.45, 0.5), color="#7d5f43", material="原木", desc="再远一盏路灯旁的岸边木长椅")
S.box("bench_far_back", "岸边长椅", pos=(-17.0, 0.6175, 2.825), size=(1.8, 0.425, 0.05), color="#7d5f43", material="原木")

# ── 陆侧：绿化带与行道树 ──
S.box("verge", "绿化带", pos=(-31.5, 0.3, 6.2), size=(61.0, 0.6, 5.6), color="#4f6a45", desc="长椅后面抬高的绿化带，种着行道树")
S.cylinder("tree_trunk_a", "行道树干", pos=(-7.0, 0.6, 6.2), dia=0.32, h=3.2, color="#5a4a3c", material="原木", desc="绿化带里的行道树")
S.sphere("tree_canopy_a", "行道树冠", pos=(-7.0, 5.2, 6.2), dia=4.6, color="#577a4b")
S.cylinder("tree_trunk_b", "行道树干", pos=(-17.0, 0.6, 6.4), dia=0.32, h=3.2, color="#5a4a3c", material="原木")
S.sphere("tree_canopy_b", "行道树冠", pos=(-17.0, 5.2, 6.4), dia=4.6, color="#577a4b")
S.cylinder("tree_trunk_c", "行道树干", pos=(-29.0, 0.6, 6.0), dia=0.32, h=3.2, color="#5a4a3c", material="原木")
S.sphere("tree_canopy_c", "行道树冠", pos=(-29.0, 5.2, 6.0), dia=4.6, color="#577a4b")

# ── 陆侧远景：超市与临江住宅楼 ──
S.box("supermarket", "远处超市", pos=(-36.0, 3.25, 14.0), size=(18.0, 6.5, 10.0), color="#d9d2c4", material="漆", desc="绿化带后面、步道前方的超市")
S.box("supermarket_sign", "超市招牌", pos=(-26.9, 5.25, 14.0), size=(0.2, 1.3, 7.0), color="#ff6a3d", material="发光", desc="超市朝向步道一面的招牌")
S.box("city_block_near", "临江住宅楼·近", pos=(-30.0, 7.5, 24.0), size=(8.0, 15.0, 8.0), color="#b9b4aa", material="漆", desc="绿化带后面的临江住宅楼")
S.box("city_block_mid", "临江住宅楼·中", pos=(-44.0, 9.0, 27.0), size=(12.0, 18.0, 10.0), color="#aaa69e", material="漆")
S.box("city_block_far", "临江住宅楼·远", pos=(-49.0, 12.0, 40.0), size=(14.0, 24.0, 12.0), color="#9fa0a0", material="漆")

# ── 江面（贴着地面的一层，清晨与夜里各一块）──
S.box("river_dawn", "江面", pos=(-29.2, 0.04, -34.525), size=(65.6, 0.08, 62.95), color="#aeb9bd", material="塑", scenes={DAWN}, desc="护栏外映着晨光的江面")
S.box("river_night", "江面", pos=(-29.2, 0.04, -34.525), size=(65.6, 0.08, 62.95), color="#3d4c6c", material="发光", glow=1.2, scenes={NIGHT}, desc="夜里浮着对岸灯火碎光的江面")

# ── 对岸楼群与灯火 ──
S.box("far_bank_a_dawn", "对岸楼群", pos=(-82.5, 6.0, -66.0), size=(25.0, 12.0, 8.0), color="#cdc8bf", material="漆", scenes={DAWN}, desc="薄雾里淡成一片的对岸楼群")
S.box("far_bank_b_dawn", "对岸楼群", pos=(-111.5, 9.0, -66.0), size=(27.0, 18.0, 8.0), color="#c8c3ba", material="漆", scenes={DAWN})
S.box("far_bank_c_dawn", "对岸楼群", pos=(-64.0, 4.0, -66.0), size=(12.0, 8.0, 8.0), color="#d0cbc3", material="漆", scenes={DAWN})
S.box("far_bank_a_night", "对岸楼群", pos=(-82.5, 6.0, -66.0), size=(25.0, 12.0, 8.0), color="#101722", material="漆", scenes={NIGHT}, desc="夜里的对岸楼群，只剩轮廓")
S.box("far_bank_b_night", "对岸楼群", pos=(-111.5, 9.0, -66.0), size=(27.0, 18.0, 8.0), color="#0e141e", material="漆", scenes={NIGHT})
S.box("far_bank_c_night", "对岸楼群", pos=(-64.0, 4.0, -66.0), size=(12.0, 8.0, 8.0), color="#111826", material="漆", scenes={NIGHT})
S.box("far_lights_night", "对岸灯火", pos=(-93.0, 1.1, -59.9), size=(74.0, 1.0, 0.2), color="#ffd9a8", material="发光", glow=0.9, scenes={NIGHT}, desc="对岸沿江连成一线的灯火")

# ── 远景：跑道尽头 ──
S.silhouette("far_haze_dawn", "远处薄雾", pos=(-60.0, 6.0, -8.0), size=(90.0, 16.0), color="#d6cfc3", rot=90.0, scenes={DAWN})
S.silhouette("far_haze_night", "远处夜霭", pos=(-60.0, 6.0, -8.0), size=(90.0, 16.0), color="#5a6c96", rot=90.0, glow=0.45, scenes={NIGHT})

# ── 灯与机位（每个 Scene 一组）──
S.lights(DAWN, tod="清晨", points=[((-6.0, 7.0, -8.0), "#ffd9a8", 6.0), ((-20.0, 6.0, 2.0), "#fff1dc", 4.0)], ambient=("#e4dacb", 0.42))
S.camera(DAWN, "南滨路-滨江步道", viewpoint="standing", zone="free", pos=(3.5, 1.55, 0.2), look_at=(-10.0, 1.1, -1.2), fov=60.0,
         note="站在跑道偏江侧，沿步道望向薄雾里的远处：右手一排临江护栏与江面，左手路灯与岸边长椅")

S.lights(NIGHT, tod="夜晚", points=[((-2.0, 4.2, 2.7), "#ffd9a8", 9.0), ((-12.0, 4.2, 2.7), "#ffd9a8", 9.0),
                                    ((-22.0, 4.2, 2.7), "#ffd9a8", 9.0), ((-32.0, 4.2, 2.7), "#ffd9a8", 9.0),
                                    ((-6.0, 9.0, -2.0), "#8fa6d0", 14.0), ((-24.0, 9.0, -2.0), "#8fa6d0", 14.0)],
         ambient=("#3a4a6c", 0.4), emission_boost=1.2)
S.camera(NIGHT, "南滨路-滨江步道", viewpoint="standing", zone="free", pos=(3.5, 1.55, 0.2), look_at=(-10.0, 1.1, -1.2), fov=60.0,
         note="夜里站在跑道偏江侧，沿步道望向对岸灯火：右手护栏被路灯照成一段段暖黄，左手路灯与空着的岸边长椅")
