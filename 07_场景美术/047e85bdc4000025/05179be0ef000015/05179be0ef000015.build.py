# 马路 / 马路-路口  (Blender 5.2 LTS)
# 站在路口东南侧的路面上朝西北看：对面北路人行道上的红绿灯与路灯，路口四周的临街楼与霓虹招牌，
# 雨幕里的湿路面反光。斑马线与积水洼是路面本身，不建几何（留给 deco）。
import blend_lib as L

S = L.spot("05179be0ef000015", room="05179be0ef000015")

# ── 固定大件 ──
# 人行道：比路面高 0.24 的路缘台
S.box("sidewalk_near", "南侧人行道", pos=(0.0, 0.12, 7.6), size=(20.0, 0.24, 2.4), color="#5a5c5e", material="混凝土", desc="南侧路缘人行道,打伞等红灯的行人")
S.box("sidewalk_far", "北侧人行道", pos=(0.0, 0.12, -7.6), size=(20.0, 0.24, 2.4), color="#5a5c5e", material="混凝土", desc="北侧路缘人行道")
S.box("sidewalk_left", "西侧人行道", pos=(-8.6, 0.12, 0.0), size=(2.4, 0.24, 12.8), color="#5a5c5e", material="混凝土", desc="西侧路缘人行道")
S.box("sidewalk_right", "东侧人行道", pos=(8.6, 0.12, 0.0), size=(2.4, 0.24, 12.8), color="#5a5c5e", material="混凝土", desc="东侧路缘人行道")
# 对面北路上的灯：红绿灯在西北角、路灯在中段
S.cylinder("traffic_pole", "红绿灯杆", pos=(-7.8, 0.24, -7.0), dia=0.3, h=5.5, color="#3a3d40", material="金属", desc="西北角的路口红绿灯杆")
S.sphere("traffic_head", "绿灯", pos=(-7.8, 5.54, -7.0), dia=0.5, color="#58d882", material="发光", glow=1.3, desc="正亮着的绿灯,雨幕里一团冷光")
S.cylinder("lamp_post", "路灯杆", pos=(0.0, 0.24, -7.0), dia=0.25, h=4.5, color="#43464a", material="金属", desc="北侧人行道的路灯杆")
S.sphere("lamp_head", "冷白路灯光", pos=(0.0, 4.86, -7.0), dia=0.5, color="#cfe0ee", material="发光", glow=1.0, desc="冷白路灯光,雨雾中晕开")
# 临街楼：路口北面与西面的商住楼，楼底坐在人行道面上
S.box("bldg_nw", "商住楼·西北角", pos=(-10.6, 4.74, -11.6), size=(4.8, 9.0, 4.8), color="#5e626a", material="混凝土", desc="西北角的商住楼,瓷砖外墙")
S.box("bldg_n", "商住楼·北侧", pos=(-4.25, 4.74, -12.7), size=(6.5, 9.0, 6.6), color="#666a72", material="瓷砖", desc="北路对面的临街商住楼")
S.box("bldg_ne", "商住楼·东北", pos=(3.5, 5.74, -12.2), size=(7.0, 11.0, 5.6), color="#585c64", material="混凝土", desc="东北侧更高的商住楼")
S.box("bldg_w", "商住楼·西侧", pos=(-13.75, 5.24, -4.5), size=(6.5, 10.0, 7.0), color="#62666e", material="瓷砖", desc="西路对面的临街商住楼")
# 霓虹招牌：贴在楼朝路口的一面
S.box("neon_nw", "霓虹招牌·冷蓝", pos=(-10.6, 5.2, -9.12), size=(2.4, 0.8, 0.15), color="#4fc3e8", material="发光", glow=1.3, desc="西北角楼面的冷蓝霓虹招牌")
S.box("neon_n", "霓虹招牌·粉紫", pos=(-4.25, 6.0, -9.32), size=(3.0, 0.9, 0.15), color="#e86ab8", material="发光", glow=1.3, desc="北侧楼面的粉紫霓虹招牌")
# 远景：雨雾里的远处楼群剪影（不进色块对照），正对机位
S.silhouette("skyline_far", "远处楼群剪影", pos=(-36.17, 12.0, -33.15), size=(160.0, 25.0), rot=47.2, color="#767c86", glow=0.9)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04a4d6069f800000", tod="白天", points=[((0.0, 4.86, -7.0), "#cfe0ee", 0.84)], ambient=("#6b7078", 0.8))
S.camera("04a4d6069f800000", "马路-路口", viewpoint="standing", zone="free", pos=(4.2, 1.6, 4.2), look_at=(-2.5, 0.9, -2.0), fov=60.0, note="站在路口东南侧的路面上朝西北看：对面北路人行道上的红绿灯与路灯，路口四周的临街楼与霓虹招牌，雨幕里湿路面反光")
