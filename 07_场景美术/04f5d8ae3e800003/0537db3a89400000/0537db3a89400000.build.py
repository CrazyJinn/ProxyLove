# 星耀电竞基地 / 星耀电竞基地-办公区  (Blender 5.2 LTS)
# 经理办公室（8 m × 6 m，净高 2.9 m，吸音板墙、深灰地毯）：南墙东段开门通大厅，北墙开窗、窗两侧挂白纱帘。
# 大班台摆在北窗前，经理转椅在桌后（背窗面门）；北墙西端一组文件柜；西墙北段整面书柜；
# 东墙中段挂队标灯板画，画下一对洽谈椅相对、中间小边几；门侧东南角立着衣帽架。
import blend_lib as L

S = L.spot("0537db3a89400000", room="0537db3a89400000")

# ── 固定大件 ──
S.box("manager_desk", "经理大班台", pos=(0.74, 0.36, -1.25), size=(2.0, 0.72, 0.9), color="#5b4636", material="原木",
      desc="北窗前的深胡桃木大班台，二队合同落笔处")
S.chair("manager_chair", "经理转椅", kind="office", pos=(0.74, 0.0, -2.2), rot=0, color="#3a2c22", accent="#6b5140",
        desc="大班台后的经理转椅，背窗面门")
S.box("file_cabinet", "文件柜", pos=(-1.8, 0.6, -2.7), size=(1.0, 1.2, 0.5), color="#4b4f55", material="金属",
      desc="北墙西端的文件柜")
S.box("bookcase_w", "书柜", pos=(-3.82, 1.1, -1.9), size=(0.36, 2.2, 2.0), color="#4a4238", material="原木",
      desc="西墙北段整面书柜，码着战术手册与几座旧奖杯")
S.plane("curtain_w", "白纱帘", pos=(-0.87, 1.37, -2.96), size=(0.55, 2.7), color="#f1efe8", material="布艺",
        desc="北窗西侧的白纱帘")
S.plane("curtain_e", "白纱帘", pos=(2.35, 1.37, -2.96), size=(0.55, 2.7), color="#f1efe8", material="布艺",
        desc="北窗东侧的白纱帘")
S.box("wall_art", "队标灯板画", pos=(3.97, 1.6, -1.44), size=(0.06, 1.1, 1.5), color="#1d2b45", material="亚克力灯板",
      desc="东墙队标灯板画")
S.chair("talk_chair_n", "洽谈椅", kind="office", pos=(3.55, 0.0, -2.35), rot=0, color="#5a4a3c", accent="#8a7460",
        desc="东墙洽谈椅，面朝南")
S.chair("talk_chair_s", "洽谈椅", kind="office", pos=(3.55, 0.0, -0.55), rot=180, color="#5a4a3c", accent="#8a7460",
        desc="东墙洽谈椅，面朝北")
S.stool("side_table", "小边几", pos=(3.7, 0.0, -1.45), size=(0.5, 0.55, 0.5), color="#4a3b2e", material="原木",
        desc="一对洽谈椅之间的小边几")
S.cylinder("coat_rack", "衣帽架", pos=(3.7, 0.0, 2.6), dia=0.06, h=1.75, color="#3a3d42", material="金属",
           desc="门侧的立式衣帽架")

# ── 窗外天色（每个时段一张卡，窗是墙上真开的洞）──
S.silhouette("sky_window_n_白天", "窗外天光", pos=(0.74, 1.8, -3.2), size=(3.2, 2.0), rot=0, color="#dfe8f0", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("0537db3a89400001", tod="白天",
         points=[((0.0, 2.75, 0.0), "#f2ead8", 1.68), ((0.74, 2.2, -2.4), "#fff4e0", 1.1)], ambient=("#57534d", 0.3))
S.camera("0537db3a89400001", "星耀电竞基地-经理办公室", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.76),
         look_at=(0.62, 1.35, -2.4), fov=75.0,
         note="站在办公室南墙边、门内西侧，望向北窗前的大班台：白纱帘滤光落在台面，右侧东墙洽谈角，左侧书柜一角")
