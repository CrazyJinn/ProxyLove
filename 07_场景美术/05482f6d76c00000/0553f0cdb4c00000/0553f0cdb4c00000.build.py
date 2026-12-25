# 菜市场 / 菜市场-水产蔬菜摊区  (Blender 5.2 LTS)
# 早市摊区的近场物件与机位。西半是水产摊：不锈钢摊台、台上的玻璃鱼缸与红色塑料盆、台角的电子秤、
# 摊前摞着的白色泡沫箱，头顶蓝色条纹棚布；东半是蔬菜摊：旧木摊台、台上码成小山的青菜与番茄、竹筐、电子秤，
# 头顶红色条纹棚布；两个摊后面是对排的邻摊货架，再往北是连成片的远处摊棚，场地两侧各有一张邻摊摊台。
import blend_lib as L

S = L.spot("0553f0cdb4c00000", room="0553f0cdb4c00000")

# ── 水产摊 ──
S.box("seafood_stall", "水产摊不锈钢摊台", pos=(-3.2, 0.42, -3.8), size=(3.6, 0.84, 1.3), color="#7f8a90", material="金属", desc="水产摊不锈钢摊台，台面湿漉漉泛着水光")
S.box("fish_tank", "玻璃鱼缸", pos=(-3.7, 1.09, -3.9), size=(1.6, 0.5, 0.6), color="#a9d4de", material="玻璃", desc="摊台上摆着的长方形玻璃鱼缸，增氧泵咕嘟冒泡")
S.cylinder("red_basin", "红色塑料盆", pos=(-2.3, 0.84, -3.5), dia=0.5, h=0.22, color="#d9443a", material="塑", desc="摊台上接水养鱼的红色塑料盆")
S.box("scale_sea", "电子秤", pos=(-1.7, 0.92, -3.7), size=(0.34, 0.16, 0.3), color="#e9e9e4", material="塑", desc="摊台台角的电子秤")
S.box("foam_box_a", "白色泡沫箱", pos=(-4.9, 0.24, -2.75), size=(0.6, 0.48, 0.44), color="#f2f2ee", material="塑", desc="摊前地上摞着的泡沫箱")
S.box("foam_box_b", "白色泡沫箱", pos=(-4.9, 0.70, -2.78), size=(0.58, 0.44, 0.42), color="#f2f2ee", material="塑", desc="摊前地上叠在上层的泡沫箱")
S.box("foam_box_c", "白色泡沫箱", pos=(-1.9, 0.24, -2.8), size=(0.6, 0.48, 0.44), color="#f2f2ee", material="塑", desc="摊前地上单放的泡沫箱")
S.box("canopy_sea", "蓝色条纹棚布", pos=(-3.2, 2.3, -4.0), size=(4.6, 0.06, 3.0), color="#2f6fb0", material="布", rot=(6, 0, 0), desc="撑在水产摊上方的蓝白条纹棚布，前沿略低")
S.cylinder("canopy_sea_post_wn", "棚布立柱", pos=(-5.4, 0.0, -5.4), dia=0.06, h=2.4, color="#8a8f96", material="金属", desc="水产摊棚布西北角立柱")
S.cylinder("canopy_sea_post_ws", "棚布立柱", pos=(-5.4, 0.0, -2.6), dia=0.06, h=2.2, color="#8a8f96", material="金属", desc="水产摊棚布西南角立柱")
S.cylinder("canopy_sea_post_en", "棚布立柱", pos=(-1.0, 0.0, -5.4), dia=0.06, h=2.4, color="#8a8f96", material="金属", desc="水产摊棚布东北角立柱")
S.cylinder("canopy_sea_post_es", "棚布立柱", pos=(-1.0, 0.0, -2.6), dia=0.06, h=2.2, color="#8a8f96", material="金属", desc="水产摊棚布东南角立柱")
S.box("price_board_sea", "手写价目牌", pos=(-2.2, 1.75, -3.14), size=(0.5, 0.36, 0.03), color="#f5e9c8", material="漆", desc="水产摊台前挑起的手写价目牌")

# ── 蔬菜摊 ──
S.box("veg_stall", "蔬菜摊木摊台", pos=(3.2, 0.42, -3.8), size=(3.6, 0.84, 1.3), color="#8b7b64", material="原木", desc="蔬菜摊旧木摊台，台沿垫着竹筐与麻袋")
S.box("veg_pile_a", "码成小山的青菜", pos=(2.3, 0.98, -3.75), size=(0.8, 0.28, 0.7), color="#5f9a45", material="布", desc="摊台上竹筐里码成小山的青菜")
S.cylinder("veg_pile_b", "码成小山的番茄", pos=(3.3, 0.84, -3.75), dia=0.7, h=0.3, color="#c9463b", material="布", desc="摊台上竹筐里码成小山的番茄")
S.box("veg_pile_c", "码成小山的青菜", pos=(4.2, 0.98, -3.75), size=(0.8, 0.28, 0.7), color="#8fb84a", material="布", desc="摊台上竹筐里码成小山的青菜")
S.cylinder("basket_w", "竹筐", pos=(2.0, 0.0, -2.9), dia=0.6, h=0.3, color="#b89a62", material="原木", desc="摊前地上垫在摊沿下的竹筐")
S.cylinder("basket_e", "竹筐", pos=(4.4, 0.0, -2.9), dia=0.6, h=0.3, color="#b89a62", material="原木", desc="摊前地上垫在摊沿下的竹筐")
S.box("scale_veg", "电子秤", pos=(4.6, 0.92, -3.7), size=(0.34, 0.16, 0.3), color="#e9e9e4", material="塑", desc="摊台台角的电子秤")
S.box("canopy_veg", "红色条纹棚布", pos=(3.2, 2.3, -4.0), size=(4.6, 0.06, 3.0), color="#c9463b", material="布", rot=(6, 0, 0), desc="撑在蔬菜摊上方的红白条纹棚布，前沿略低")
S.cylinder("canopy_veg_post_wn", "棚布立柱", pos=(1.0, 0.0, -5.4), dia=0.06, h=2.4, color="#8a8f96", material="金属", desc="蔬菜摊棚布西北角立柱")
S.cylinder("canopy_veg_post_ws", "棚布立柱", pos=(1.0, 0.0, -2.6), dia=0.06, h=2.2, color="#8a8f96", material="金属", desc="蔬菜摊棚布西南角立柱")
S.cylinder("canopy_veg_post_en", "棚布立柱", pos=(5.4, 0.0, -5.4), dia=0.06, h=2.4, color="#8a8f96", material="金属", desc="蔬菜摊棚布东北角立柱")
S.cylinder("canopy_veg_post_es", "棚布立柱", pos=(5.4, 0.0, -2.6), dia=0.06, h=2.2, color="#8a8f96", material="金属", desc="蔬菜摊棚布东南角立柱")
S.box("price_board_veg", "手写价目牌", pos=(2.4, 1.75, -3.14), size=(0.5, 0.36, 0.03), color="#f5e9c8", material="漆", desc="蔬菜摊台前挑起的手写价目牌")

# ── 摊台后面对排的邻摊、两侧的邻摊、远处的摊棚 ──
S.box("neighbor_stalls_left", "对排的邻摊货架", pos=(-4.9, 0.95, -5.5), size=(6.0, 1.9, 0.9), color="#6f8272", material="原木", desc="水产摊后方对排的邻摊立面，货架与篷布连成一片")
S.box("neighbor_stalls_right", "对排的邻摊货架", pos=(4.9, 0.95, -5.5), size=(6.0, 1.9, 0.9), color="#6f8272", material="原木", desc="蔬菜摊后方对排的邻摊立面，货架与篷布连成一片")
S.box("side_stall_l", "邻摊摊台", pos=(-7.6, 0.6, -1.0), size=(1.3, 1.2, 5.0), color="#8b7b64", material="原木", desc="场地西侧顺着走道摆开的邻摊摊台")
S.box("side_stall_r", "邻摊摊台", pos=(7.6, 0.6, -1.0), size=(1.3, 1.2, 5.0), color="#8b7b64", material="原木", desc="场地东侧顺着走道摆开的邻摊摊台")
S.box("far_stalls", "远处连片的摊棚", pos=(0.0, 1.2, -12.0), size=(30.0, 2.4, 3.0), color="#7e8f84", material="原木", desc="走道北头连成一片的低矮摊棚")
S.box("far_shed", "远处连片的摊棚", pos=(0.0, 2.2, -18.0), size=(40.0, 4.4, 4.0), color="#9aa6a0", material="原木", desc="摊棚后面更高的市场大棚")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0553f0cdb4c00001", tod="清晨", points=[((0.0, 6.5, -1.0), "#eef4fa", 1.68)], ambient=("#c9d6e2", 0.5))
S.camera("0553f0cdb4c00001", "菜市场-水产摊前", viewpoint="standing", zone="free", pos=(-1.4, 1.5, 3.4), look_at=(-3.2, 0.95, -3.6), fov=60.0, note="站在走道里正对水产摊看：蓝色条纹棚布下的不锈钢摊台，台上有玻璃鱼缸，摊前摞着泡沫箱，左边是邻摊")

S.lights("0553f0cdb4c00002", tod="清晨", points=[((0.0, 6.5, -1.0), "#eef4fa", 1.68)], ambient=("#c9d6e2", 0.5))
S.camera("0553f0cdb4c00002", "菜市场-蔬菜摊前", viewpoint="standing", zone="free", pos=(1.4, 1.5, 3.4), look_at=(3.2, 0.95, -3.6), fov=60.0, note="站在走道里正对蔬菜摊看：红色条纹棚布下的旧木摊台，台上码着青菜与番茄，摊前垫着竹筐，右边是邻摊")
