# 小酒馆 / 小酒馆-吧台区  (Blender 5.2 LTS)
# 夜里的小酒馆一角：北墙正中是暖光灯带勾边的通顶酒架，架前横着实木吧台、台前两只高脚凳；
# 左后角是高背卡座沙发配茶桌与对面长凳（拼杯的那一桌），右侧靠东窗一张散台圆桌配两把木靠背椅，北墙右侧挂酒标装饰画。
import blend_lib as L

S = L.spot("05319467c6c00002", room="05319467c6c00002")

# ── 固定大件 ──
S.box("back_shelf", "吧台酒架", pos=(0.6, 1.825, -2.85), size=(3.2, 1.85, 0.3), color="#4a3828", material="原木", desc="北墙通顶格层酒架，格层里酒瓶林立")
S.box("shelf_light", "酒架灯带", pos=(0.6, 2.77, -2.68), size=(3.2, 0.05, 0.05), color="#ffb870", material="发光", glow=1.0, desc="酒架顶沿的暖黄灯带")
S.box("shelf_light_mid", "酒架灯带", pos=(0.6, 1.8, -2.68), size=(3.2, 0.04, 0.04), color="#ffb870", material="发光", glow=0.9, desc="酒架格层间的暖黄灯带")
S.box("bar_counter", "吧台台体", pos=(0.6, 0.55, -1.7), size=(3.2, 1.1, 0.6), color="#6b4a2f", material="原木", desc="酒架前的实木吧台，台面横在灯带下")
S.stool("bar_stool_1", "吧台高脚凳", pos=(-0.2, 0.0, -1.05), size=(0.36, 0.72, 0.36), color="#5a3c3c", material="皮革", desc="吧台前暗红皮面高脚凳")
S.stool("bar_stool_2", "吧台高脚凳", pos=(1.4, 0.0, -1.05), size=(0.36, 0.72, 0.36), color="#5a3c3c", material="皮革", desc="吧台前暗红皮面高脚凳")
S.plane("wall_art", "酒标装饰画", pos=(2.93, 1.5, -2.99), size=(0.9, 0.9), color="#2f2620", material="布艺", desc="北墙吧台侧手绘老酒标装饰画")
S.box("booth_sofa", "卡座沙发", pos=(-3.25, 0.225, -2.5), size=(1.3, 0.45, 0.55), color="#5a3c3c", material="皮革", desc="西北角高背卡座沙发的座面，暗红皮面磨得发亮")
S.box("booth_sofa_back", "卡座沙发", pos=(-3.25, 0.8, -2.9), size=(1.3, 0.7, 0.2), color="#5a3c3c", material="皮革", desc="卡座沙发的高靠背")
S.box("booth_sofa_arm_w", "卡座沙发", pos=(-3.84, 0.6, -2.5), size=(0.12, 0.3, 0.6), color="#5a3c3c", material="皮革", desc="卡座沙发西扶手")
S.box("booth_sofa_arm_e", "卡座沙发", pos=(-2.66, 0.6, -2.5), size=(0.12, 0.3, 0.6), color="#5a3c3c", material="皮革", desc="卡座沙发东扶手")
S.box("booth_table", "卡座茶桌", pos=(-3.25, 0.375, -1.6), size=(1.3, 0.75, 0.7), color="#5b4636", material="原木", desc="卡座沙发膝前茶桌，桌沿磨白")
S.box("booth_bench", "卡座对面长凳", pos=(-3.25, 0.225, -1.0), size=(1.3, 0.45, 0.4), color="#5a3c3c", material="皮革", desc="卡座茶桌对面的皮面长凳")
S.cylinder("table_round", "散台圆桌", pos=(2.3, 0.0, -0.4), dia=0.7, h=0.75, color="#5b4636", material="原木", desc="东侧靠窗的散台圆桌")
S.chair("table_chair_1", "木靠背椅", kind="dining", pos=(1.7, 0.0, -0.4), rot=90, color="#6b4a2f", material="原木", desc="散台圆桌西侧的木靠背椅")
S.chair("table_chair_2", "木靠背椅", kind="dining", pos=(2.9, 0.0, -0.4), rot=-90, color="#6b4a2f", material="原木", desc="散台圆桌东侧的木靠背椅")
S.stool("window_stool", "窗边高脚凳", pos=(3.45, 0.0, 1.2), size=(0.36, 0.72, 0.36), color="#5a3c3c", material="皮革", desc="东窗边的高脚凳，凳背上搭着件外套")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_win_east_夜晚", "深夜窗外", pos=(4.2, 1.5, 1.17), size=(1.8, 1.6), rot=90, color="#0d1420", glow=0.6)

# ── 灯与机位（每个 Scene 一组）──
S.lights("05319467c6c00003", tod="夜晚", points=[((0.0, 2.7, 0.3), "#ffd9a0", 1.4), ((0.6, 1.7, -2.3), "#ffb870", 1.1), ((-3.2, 2.2, -1.8), "#ffd9a0", 0.9)], ambient=("#4a3b32", 0.3))
S.camera("05319467c6c00003", "小酒馆-吧台卡座", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.74), look_at=(0.0, 1.19, -2.35), fov=50.0, note="站门口正中往里看：正前方是暖光灯带下的酒架与横着的吧台、台前两只高脚凳；左后是卡座沙发与茶桌，右侧靠窗一张散台圆桌")
