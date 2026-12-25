# 电影院 / 电影院-门口  (Blender 5.2 LTS)
# 影城门厅：8 × 5.5，z+ 是临街玻璃门，z- 墙正中是通往影厅的通道口（真开口，能看见里面的连排座椅）。
# 通道口前横着检票闸机、两侧海报灯箱与排队导流栏；西墙卖品柜台（爆米花机、饮料机、玻璃陈列柜），
# 东墙自助取票机与引导牌；顶上整片发光灯箱吊顶。
import blend_lib as L

S = L.spot("0556573b87800000", room="0556573b87800000")

# ── 固定大件 ──
S.box("ticket_gate", "检票闸机", pos=(0.0, 0.5, -2.45), size=(3.2, 1.0, 0.4), color="#2b2b33", material="金属",
      desc="贴后墙通道口前的双通道自动检票闸机，机身高光黑，翼门收在两侧")
S.box("gate_indicator", "闸机感应灯", pos=(0.0, 1.04, -2.45), size=(3.0, 0.08, 0.3), color="#5ce0a0", material="发光", glow=0.8,
      desc="闸机顶面一排绿色感应指示灯")
S.box("concession_counter", "卖品柜台", pos=(-3.65, 0.55, -1.7), size=(0.7, 1.1, 1.6), color="#7a2e35", material="原木",
      desc="贴西墙的卖品柜台，柜身暖光灯带")
S.box("popcorn_machine", "爆米花机", pos=(-3.65, 1.45, -2.2), size=(0.6, 0.7, 0.5), color="#f0c860", material="玻璃",
      desc="柜台西端的爆米花机，玻璃柜里堆着爆米花")
S.box("popcorn_machine_top", "爆米花机", pos=(-3.65, 1.86, -2.2), size=(0.64, 0.12, 0.54), color="#c8322b", material="金属",
      desc="爆米花机的红色机顶")
S.box("soda_fountain", "饮料机", pos=(-3.65, 1.4, -1.65), size=(0.55, 0.6, 0.45), color="#b0b4bc", material="金属",
      desc="柜台中段的饮料机")
S.box("counter_vitrine", "柜台玻璃陈列柜", pos=(-3.65, 1.3, -1.15), size=(0.65, 0.4, 0.5), color="#d0d8e0", material="玻璃",
      desc="柜台东端的玻璃陈列柜，摆着爆米花桶与饮料杯")
S.box("ticket_kiosk", "自助取票机", pos=(3.65, 0.95, -1.95), size=(0.7, 1.9, 1.1), color="#1f1f26", material="金属",
      desc="贴东墙的自助取票机，黑色机身亮着触摸屏")
S.box("guide_sign", "立式引导牌", pos=(3.72, 0.9, -0.9), size=(0.5, 1.8, 0.06), color="#2b2b33", material="金属",
      desc="取票机旁贴墙的立式电子引导牌")
S.plane("poster_left", "海报灯箱·左", pos=(-2.75, 1.7, -2.74), size=(1.5, 2.4), color="#c9d4e0", material="玻璃",
        desc="后墙通道口侧边的立式海报灯箱，冷白灯箱膜上映着影片海报")
S.plane("poster_right", "海报灯箱·右", pos=(2.75, 1.7, -2.74), size=(1.5, 2.4), color="#c9d4e0", material="玻璃",
        desc="后墙通道口另一侧的立式海报灯箱，冷白灯箱膜上映着影片海报")
S.stool("lobby_bench", "等候长凳", pos=(-2.75, 0.0, -2.35), size=(1.4, 0.45, 0.45), color="#8f7a5e", material="原木",
        desc="左海报灯箱下的实木等候长凳")
S.cylinder("queue_post_l1", "排队导流栏", pos=(-1.6, 0.0, -1.5), dia=0.06, h=0.95, color="#c8ccd0", material="镀铬",
           desc="闸机前左侧的镀铬排队立柱，拉着伸缩带")
S.cylinder("queue_post_l2", "排队导流栏", pos=(-1.6, 0.0, 0.0), dia=0.06, h=0.95, color="#c8ccd0", material="镀铬",
           desc="闸机前左侧的镀铬排队立柱，拉着伸缩带")
S.box("queue_belt_l", "排队导流栏", pos=(-1.6, 0.88, -0.75), size=(0.05, 0.05, 1.5), color="#c8322b", material="布",
      desc="左侧立柱之间的红色伸缩带")
S.cylinder("queue_post_r1", "排队导流栏", pos=(1.6, 0.0, -1.5), dia=0.06, h=0.95, color="#c8ccd0", material="镀铬",
           desc="闸机前右侧的镀铬排队立柱，拉着伸缩带")
S.cylinder("queue_post_r2", "排队导流栏", pos=(1.6, 0.0, 0.0), dia=0.06, h=0.95, color="#c8ccd0", material="镀铬",
           desc="闸机前右侧的镀铬排队立柱，拉着伸缩带")
S.box("queue_belt_r", "排队导流栏", pos=(1.6, 0.88, -0.75), size=(0.05, 0.05, 1.5), color="#c8322b", material="布",
      desc="右侧立柱之间的红色伸缩带")
S.box("ceiling_lightbox", "门厅灯箱吊顶", pos=(0.0, 3.5, -1.5), size=(5.0, 0.12, 1.6), color="#f4f6fa", material="发光", glow=0.6,
      desc="门厅顶上整片发光灯箱吊顶")

# ── 灯与机位（每个 Scene 一组）──
S.lights("0556573b8d800000", tod="白天", points=[((0.0, 3.3, 0.0), "#ffffff", 1.68), ((0.0, 3.1, -2.2), "#eaf2ff", 1.12)],
         ambient=("#57534d", 0.3))
S.camera("0556573b8d800000", "电影院-门口", viewpoint="standing", zone="entry", pos=(0.0, 1.55, 2.3), look_at=(0.0, 1.35, -2.0),
         fov=66.0, note="站在影城入口玻璃门内，越过排队导流栏与检票闸机看向影厅通道口")
