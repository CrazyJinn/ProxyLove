# 美食街 / 美食街-档口街面区  (Blender 5.2 LTS)
# 小吃街的近场物件与机位。街西侧：连排小吃档口（半开卷闸、油锅灶台、收摊半闭，往北接着几间）、条纹雨棚、
# 价目牌、玻璃卤味柜、油锅灶台；街面：路灯柱；街东侧：不锈钢公共长桌、原木条凳、红色塑料凳、
# 金属立柱撑起的遮阳棚，长桌后面是烧烤、糖水、煎饼三间档口。
import blend_lib as L

S = L.spot("054835b6f9c00000", room="054835b6f9c00000")

# ── 街西侧：连排小吃档口 ──
S.box("stall_row_near", "半开卷闸的小吃档口", pos=(-7.35, 1.15, 2.6), size=(1.3, 2.3, 2.6), color="#b0785a", material="金属", desc="半开卷闸的档口立面，摞起的蒸笼与垂挂的招牌横幅")
S.box("stall_row_mid", "油锅灶台小吃档口", pos=(-7.35, 1.15, 0.0), size=(1.3, 2.3, 2.6), color="#b0785a", material="金属", desc="油锅灶台与玻璃卤味柜的档口立面，蒸汽不断")
S.box("stall_row_far", "收摊半闭的小吃档口", pos=(-7.35, 1.15, -2.6), size=(1.3, 2.3, 2.6), color="#9c6b4e", material="金属", desc="收摊半闭的档口立面，堆叠的塑料筐")
S.box("stall_row_n4", "小吃档口", pos=(-7.35, 1.15, -5.2), size=(1.3, 2.3, 2.6), color="#c08568", material="金属", desc="沿街往北连排的档口")
S.box("stall_row_n5", "小吃档口", pos=(-7.35, 1.15, -7.8), size=(1.3, 2.3, 2.6), color="#b0785a", material="金属", desc="沿街往北连排的档口")
S.box("stall_row_n6", "小吃档口", pos=(-7.35, 1.15, -10.4), size=(1.3, 2.3, 2.6), color="#9c6b4e", material="金属", desc="沿街往北连排的档口")
S.box("awning_near", "条纹雨棚", pos=(-6.15, 2.15, 2.6), size=(1.3, 0.06, 2.5), color="#d94f3d", material="布", rot=(0, 0, -18), desc="档口门前外挑的红白条纹雨棚")
S.box("awning_mid", "条纹雨棚", pos=(-6.15, 2.15, 0.0), size=(1.3, 0.06, 2.5), color="#3f6fa8", material="布", rot=(0, 0, -18), desc="档口门前外挑的蓝白条纹雨棚")
S.box("awning_far", "条纹雨棚", pos=(-6.15, 2.15, -2.6), size=(1.3, 0.06, 2.5), color="#d94f3d", material="布", rot=(0, 0, -18), desc="档口门前外挑的红白条纹雨棚")
S.box("awning_n4", "条纹雨棚", pos=(-6.15, 2.15, -5.2), size=(1.3, 0.06, 2.5), color="#3f6fa8", material="布", rot=(0, 0, -18), desc="档口门前外挑的蓝白条纹雨棚")
S.box("awning_n5", "条纹雨棚", pos=(-6.15, 2.15, -7.8), size=(1.3, 0.06, 2.5), color="#d94f3d", material="布", rot=(0, 0, -18), desc="档口门前外挑的红白条纹雨棚")
S.box("awning_n6", "条纹雨棚", pos=(-6.15, 2.15, -10.4), size=(1.3, 0.06, 2.5), color="#3f6fa8", material="布", rot=(0, 0, -18), desc="档口门前外挑的蓝白条纹雨棚")
S.box("price_board_near", "价目牌", pos=(-6.66, 1.75, 2.2), size=(0.04, 0.7, 0.5), color="#f5e9c8", material="漆", desc="半开卷闸档口门前的手写价目牌")
S.box("price_board_mid", "价目牌", pos=(-6.66, 1.75, -0.6), size=(0.04, 0.7, 0.5), color="#f5e9c8", material="漆", desc="油锅灶台档口门前的手写价目牌")
S.box("glass_cabinet", "玻璃卤味柜", pos=(-6.15, 0.45, 0.1), size=(0.7, 0.9, 1.8), color="#bfe0ea", material="玻璃", desc="档口门前摆着的玻璃卤味凉菜柜")
S.box("stove", "油锅灶台", pos=(-6.2, 0.4, -1.6), size=(0.8, 0.8, 0.9), color="#5f6468", material="金属", desc="档口门前翻滚油锅的不锈钢灶台")

# ── 街面 ──
S.cylinder("lamp_post", "路灯柱", pos=(-5.6, 0.0, -7.0), dia=0.16, h=3.5, color="#5a5f66", material="金属", desc="街边路灯，白天熄着")

# ── 街东侧：公共长桌就餐区 ──
S.box("long_table", "不锈钢公共长桌", pos=(4.6, 0.38, -0.6), size=(3.2, 0.76, 0.95), color="#b8bec2", material="金属", desc="不锈钢台面公共长桌，陌生人拼桌共用")
S.stool("bench_a", "原木条凳", pos=(4.6, 0.0, 0.5), size=(2.9, 0.46, 0.35), color="#9a7b52", material="原木", desc="长桌前侧原木条凳，坐人一侧")
S.stool("bench_b", "原木条凳", pos=(4.6, 0.0, -1.7), size=(2.9, 0.46, 0.35), color="#9a7b52", material="原木", desc="长桌后侧原木条凳")
S.stool("plastic_stool_w", "红色塑料凳", pos=(2.95, 0.0, -0.5), size=(0.32, 0.45, 0.32), color="#d9443a", material="塑", rot=18, desc="长桌西端歪着的拼桌塑料凳")
S.stool("plastic_stool_e", "红色塑料凳", pos=(6.35, 0.0, -0.8), size=(0.32, 0.45, 0.32), color="#d9443a", material="塑", rot=-12, desc="长桌东端歪着的拼桌塑料凳")
S.box("awning", "遮阳棚", pos=(4.6, 2.4, -0.6), size=(3.8, 0.15, 3.0), color="#e8e2d4", material="布", desc="金属立柱撑起的米白条幅遮阳棚，替长桌挡住正午日头")
S.cylinder("awning_post_wn", "遮阳棚立柱", pos=(2.8, 0.0, 0.7), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="遮阳棚西北角立柱")
S.cylinder("awning_post_ws", "遮阳棚立柱", pos=(2.8, 0.0, -1.9), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="遮阳棚西南角立柱")
S.cylinder("awning_post_en", "遮阳棚立柱", pos=(6.4, 0.0, 0.7), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="遮阳棚东北角立柱")
S.cylinder("awning_post_es", "遮阳棚立柱", pos=(6.4, 0.0, -1.9), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="遮阳棚东南角立柱")
S.box("long_table_2", "不锈钢公共长桌", pos=(4.6, 0.38, -4.3), size=(3.2, 0.76, 0.95), color="#b8bec2", material="金属", desc="往北第二张不锈钢公共长桌")
S.stool("bench_c", "原木条凳", pos=(4.6, 0.0, -3.2), size=(2.9, 0.46, 0.35), color="#9a7b52", material="原木", desc="第二张长桌前侧原木条凳")
S.box("awning_2", "遮阳棚", pos=(4.6, 2.4, -4.3), size=(3.8, 0.15, 2.6), color="#e8e2d4", material="布", desc="第二张长桌上方的米白条幅遮阳棚")
S.cylinder("awning2_post_w", "遮阳棚立柱", pos=(2.8, 0.0, -3.2), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="第二座遮阳棚西侧立柱")
S.cylinder("awning2_post_e", "遮阳棚立柱", pos=(6.4, 0.0, -3.2), dia=0.07, h=2.4, color="#8a8f96", material="金属", desc="第二座遮阳棚东侧立柱")
S.box("stall_e_near", "烧烤小吃档口", pos=(8.0, 1.15, 3.0), size=(1.3, 2.3, 2.6), color="#b0785a", material="金属", desc="街东侧的烧烤档口立面，炭炉冒着烟")
S.box("stall_e_mid", "糖水小吃档口", pos=(8.0, 1.15, 0.4), size=(1.3, 2.3, 2.6), color="#9c6b4e", material="金属", desc="街东侧的糖水档口立面，一排保温桶")
S.box("stall_e_far", "煎饼小吃档口", pos=(8.0, 1.15, -2.2), size=(1.3, 2.3, 2.6), color="#c08568", material="金属", desc="街东侧的煎饼档口立面，铁板与酱料瓶")
S.box("awning_e_near", "条纹雨棚", pos=(7.15, 2.15, 3.0), size=(1.3, 0.06, 2.5), color="#d94f3d", material="布", rot=(0, 0, 18), desc="东侧档口门前外挑的红白条纹雨棚")
S.box("awning_e_mid", "条纹雨棚", pos=(7.15, 2.15, 0.4), size=(1.3, 0.06, 2.5), color="#3f6fa8", material="布", rot=(0, 0, 18), desc="东侧档口门前外挑的蓝白条纹雨棚")
S.box("awning_e_far", "条纹雨棚", pos=(7.15, 2.15, -2.2), size=(1.3, 0.06, 2.5), color="#d94f3d", material="布", rot=(0, 0, 18), desc="东侧档口门前外挑的红白条纹雨棚")

# ── 灯与机位（每个 Scene 一组）──
S.lights("054835b6f9c00001", tod="白天", points=[((0.0, 5.5, 0.5), "#fff2d0", 1.82)], ambient=("#e8eef2", 0.55))
S.camera("054835b6f9c00001", "美食街-档口街面", viewpoint="standing", zone="free", pos=(1.8, 1.55, 2.4), look_at=(-3.5, 1.2, -0.5), fov=60.0, note="站在街面中段斜对着街西侧的档口排看：近处是半开卷闸的档口，往里是油锅灶台与玻璃卤味柜，档口沿着街一直排到北头")

S.lights("054835b6f9c00002", tod="白天", points=[((0.0, 5.5, 0.5), "#fff2d0", 1.82)], ambient=("#e8eef2", 0.55))
S.camera("054835b6f9c00002", "美食街-公共长桌区", viewpoint="standing", zone="free", pos=(-2.4, 1.55, 2.2), look_at=(4.4, 1.1, -0.8), fov=60.0, note="站在街西侧往东看就餐区：遮阳棚下的不锈钢公共长桌与两侧原木条凳，长桌后面是街东侧的档口排")
