# 马路 / 马路-路口  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05179be0ef000015")    # 马路-路口

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("sidewalk_near", "南侧人行道", *K.box(20, 0.24, 2.4), pos=(10, 0.12, -7.6), color="#5a5c5e", material="混凝土")
S.mesh("sidewalk_far", "北侧人行道", *K.box(20, 0.24, 2.4), pos=(10, 0.12, 7.6), color="#5a5c5e", material="混凝土")
S.mesh("sidewalk_left", "西侧人行道", *K.box(2.4, 0.24, 12.8), pos=(1.4, 0.12, 0), color="#5a5c5e", material="混凝土")
S.mesh("sidewalk_right", "东侧人行道", *K.box(2.4, 0.24, 12.8), pos=(18.6, 0.12, 0), color="#5a5c5e", material="混凝土")
S.mesh("traffic_pole", "红绿灯杆", *K.cylinder(0.3, 5.5), pos=(2.2, 0.24, 7), color="#3a3d40", material="金属", smooth=True)
S.mesh("traffic_head", "绿灯", *K.sphere(0.5), pos=(2.2, 5.54, 7), color="#58d882", glow=1.3, material="发光", smooth=True)
S.mesh("lamp_post", "路灯杆", *K.cylinder(0.25, 4.5), pos=(10, 0.24, 7), color="#43464a", material="金属", smooth=True)
S.mesh("lamp_head", "冷白路灯光", *K.sphere(0.5), pos=(10, 4.86, 7), color="#cfe0ee", material="发光", smooth=True)
S.mesh("bldg_nw", "商住楼·西北角", *K.box(4.8, 9, 4.8), pos=(-0.6, 4.74, 11.6), color="#5e626a", material="混凝土")
S.mesh("bldg_n", "商住楼·北侧", *K.box(6.5, 9, 6.6), pos=(5.75, 4.74, 12.7), color="#666a72", material="瓷砖")
S.mesh("bldg_ne", "商住楼·东北", *K.box(7, 11, 5.6), pos=(13.5, 5.74, 12.2), color="#585c64", material="混凝土")
S.mesh("bldg_w", "商住楼·西侧", *K.box(6.5, 10, 7), pos=(-3.75, 5.24, 4.5), color="#62666e", material="瓷砖")
S.mesh("neon_nw", "霓虹招牌·冷蓝", *K.box(2.4, 0.8, 0.15), pos=(-0.6, 5.2, 9.12), color="#4fc3e8", glow=1.3, material="发光")
S.mesh("neon_n", "霓虹招牌·粉紫", *K.box(3, 0.9, 0.15), pos=(5.75, 6, 9.32), color="#e86ab8", glow=1.3, material="发光")
S.mesh("skyline_far", "远处楼群剪影", *K.box(160, 25, 0.02), pos=(-26.17, 12, 33.15), rot=47.2, color="#767c86", glow=0.9, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04a4d6069f800000", "白天", points=[((10, 4.86, 7), "#cfe0ee", 0.84)], ambient=("#6b7078", 0.8))
K.camera(S.hexid, "04a4d6069f800000", "马路-路口", pos=(14.2, 1.6, -4.2), look_at=(7.5, 0.9, 2), fov=60, viewpoint="standing", note="站在路口东南侧的路面上朝西北看：对面北路人行道上的红绿灯与路灯，路口四周的临街楼与霓虹招牌，雨幕里湿路面反光")
