# 火锅店 / 火锅店-火锅店  (Blender 5.2 LTS)
# 卡座就餐区：西侧两人卡座（圆桌嵌电磁炉，南北两张高背卡座沙发对坐），桌上方排烟罩；
# 北窗下临窗两人小方桌与邻桌四人方桌（各配木椅），东墙调料台、饮料柜与啤酒箱，西墙价目牌与壁挂空调。
# 油碟、菜单、纸巾盒等小物不建，留给 deco。
# 机位站在门口朝西北斜看两人卡座：火锅桌居中偏左，临窗小方桌与邻桌在右侧，北窗在最右。
import blend_lib as L

S = L.spot("052b27f615400000", room="052b27f615400000")

# ── 固定大件 ──
S.cylinder("booth_table", "火锅卡座桌", pos=(-2.18, 0.005, -1.75), dia=1.2, h=0.75, color="#7a4a2b", material="原木", desc="实木圆桌嵌电磁炉,红汤锅翻滚白汽直冒")
# 卡座沙发：座面、靠背、两侧扶手四个同名部件
S.box("booth_sofa_n_seat", "卡座沙发北位", pos=(-2.18, 0.22, -2.7), size=(2.2, 0.44, 0.6), color="#6e3020", material="皮革", desc="高背卡座沙发北位,暗红座垫")
S.box("booth_sofa_n_back", "卡座沙发北位", pos=(-2.18, 0.77, -2.93), size=(2.2, 0.66, 0.14), color="#6e3020", material="皮革", desc="高背卡座沙发北位靠背")
S.box("booth_sofa_n_arm_l", "卡座沙发北位", pos=(-3.24, 0.3, -2.7), size=(0.12, 0.6, 0.6), color="#5a3a28", material="原木", desc="高背卡座沙发北位扶手")
S.box("booth_sofa_n_arm_r", "卡座沙发北位", pos=(-1.12, 0.3, -2.7), size=(0.12, 0.6, 0.6), color="#5a3a28", material="原木", desc="高背卡座沙发北位扶手")
S.box("booth_sofa_e_seat", "卡座沙发南位", pos=(-2.18, 0.22, -0.85), size=(2.2, 0.44, 0.6), color="#6e3020", material="皮革", desc="高背卡座沙发南位,暗红座垫")
S.box("booth_sofa_e_back", "卡座沙发南位", pos=(-2.18, 0.77, -0.62), size=(2.2, 0.66, 0.14), color="#6e3020", material="皮革", desc="高背卡座沙发南位靠背")
S.box("booth_sofa_e_arm_l", "卡座沙发南位", pos=(-3.24, 0.3, -0.85), size=(0.12, 0.6, 0.6), color="#5a3a28", material="原木", desc="高背卡座沙发南位扶手")
S.box("booth_sofa_e_arm_r", "卡座沙发南位", pos=(-1.12, 0.3, -0.85), size=(0.12, 0.6, 0.6), color="#5a3a28", material="原木", desc="高背卡座沙发南位扶手")
S.box("hood_booth", "卡座排烟罩", pos=(-2.18, 2.05, -1.75), size=(1.3, 0.35, 1.3), color="#9aa0a3", material="金属", desc="卡座桌上方的不锈钢排烟罩")
S.box("duct_booth", "排烟管道", pos=(-2.18, 2.56, -1.75), size=(0.4, 0.67, 0.4), color="#9aa0a3", material="金属", desc="排烟罩上方通往天花的风管")
S.box("condiment_counter", "自助调料台", pos=(3.65, 0.45, -2.2), size=(0.7, 0.9, 1.6), color="#8a7a68", material="金属", desc="不锈钢台面,排着麻酱蒜泥香油碗和一摞小料碟")
S.box("drink_fridge", "饮料展示柜", pos=(3.6, 0.9, 0.45), size=(0.8, 1.8, 1.2), color="#3d4a52", material="玻璃", desc="玻璃门冷柜,酸梅汤凉茶可乐一排")
S.box("beer_crates", "啤酒箱堆", pos=(3.7, 0.2, -1.0), size=(0.5, 0.4, 0.8), color="#1f5fa0", material="塑", desc="调料台旁地上两摞蓝色啤酒箱")
S.box("side_table", "临窗小方桌", pos=(0.58, 0.375, -2.7), size=(0.7, 0.75, 0.6), color="#7a4a2b", material="原木", desc="两人位小方桌,桌面塑封菜单与纸巾盒")
S.chair("side_chair_a", "临窗木椅", kind="dining", pos=(0.33, 0.0, -2.05), rot=180, color="#7a2e1e", material="原木", desc="临窗小方桌前的红木椅")
S.chair("side_chair_b", "临窗木椅", kind="dining", pos=(0.83, 0.0, -2.05), rot=180, color="#7a2e1e", material="原木", desc="临窗小方桌前的红木椅")
S.box("table4", "邻桌四人方桌", pos=(2.3, 0.375, -2.05), size=(0.9, 0.75, 0.9), color="#7a4a2b", material="原木", desc="邻桌四人方桌,桌面摆着油碟")
S.chair("table4_chair_n", "邻桌木椅", kind="dining", pos=(2.3, 0.0, -2.77), rot=0, color="#7a2e1e", material="原木", desc="邻桌四人方桌北侧的木椅")
S.chair("table4_chair_s", "邻桌木椅", kind="dining", pos=(2.3, 0.0, -1.33), rot=180, color="#7a2e1e", material="原木", desc="邻桌四人方桌南侧的木椅")
S.chair("table4_chair_e", "邻桌木椅", kind="dining", pos=(2.97, 0.0, -2.05), rot=270, color="#7a2e1e", material="原木", desc="邻桌四人方桌东侧的木椅")
S.chair("table4_chair_w", "邻桌木椅", kind="dining", pos=(1.63, 0.0, -2.05), rot=90, color="#7a2e1e", material="原木", desc="邻桌四人方桌西侧的木椅")
S.box("hood_table4", "邻桌排烟罩", pos=(2.3, 2.05, -2.05), size=(0.9, 0.35, 0.9), color="#9aa0a3", material="金属", desc="邻桌上方的排烟罩")
S.box("duct_table4", "排烟管道", pos=(2.3, 2.56, -2.05), size=(0.35, 0.67, 0.35), color="#9aa0a3", material="金属", desc="邻桌排烟罩上方的风管")
S.plane("price_board", "红油漆价目牌", pos=(-3.98, 1.9, -1.75), size=(1.8, 1.0), rot=90, color="#b3261e", material="漆", desc="西墙卡座上方手写价目牌")
S.box("ac_unit", "壁挂空调", pos=(-3.85, 2.45, 1.3), size=(0.25, 0.3, 1.0), color="#e8e8e6", material="塑", desc="西墙高处壁挂空调")

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_w1_白天", "窗外天光", pos=(0.87, 1.7, -3.2), size=(3.0, 2.0), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("052b27f615400001", tod="白天", points=[((0.0, 2.3, 0.0), "#ffd9a0", 1.68)], ambient=("#57534d", 0.3))
S.camera("052b27f615400001", "火锅店", viewpoint="standing", zone="entry", pos=(2.47, 1.55, 2.78), look_at=(-0.73, 1.15, -1.12), fov=60.0, note="站在门口朝西北斜看两人卡座：火锅桌居中偏左，临窗小方桌与邻桌在右侧，北窗在最右")
