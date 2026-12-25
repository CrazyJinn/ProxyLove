# 星耀电竞基地 / 星耀电竞基地-门口  (Blender 5.2 LTS)
# 基地楼前入口区（外景，16 m × 6 m；广场地面比室内地坪低 0.2 m，四周往外铺 40 m）：北缘是玻璃幕墙主立面，
# 正中入口玻璃门组（门里是大厅）与门头悬挑雨棚，楼顶两个发光大字「星耀」；门前两级花岗岩平台接广场铺装，
# 门两侧幕墙结构柱与金属铭牌，左右各一座修剪齐整的花坛绿篱，右前方访客指示牌立牌。
import blend_lib as L

S = L.spot("052343e5c0000000", room="052343e5c0000000")

# ── 固定大件 ──
S.plane("facade_wall", "玻璃幕墙立面", pos=(0.0, 2.3, -4.16), size=(20.0, 5.2), color="#b7c6d2", material="镜面",
        desc="临广场的整幅玻璃幕墙主立面，太阳底下反着光")
S.plane("entrance_door", "入口玻璃门组", pos=(0.0, 1.3, -4.10), size=(3.6, 2.6), color="#9fb2c4", material="玻璃",
        desc="双开玻璃门与门框灯带")
S.box("canopy", "门头悬挑雨棚", pos=(0.0, 2.9, -3.5), size=(4.4, 0.3, 1.4), color="#37404c", material="金属",
      desc="门头金属雨棚，边缘嵌队标蓝灯带")
S.box("canopy_strip", "门头悬挑雨棚", pos=(0.0, 2.9, -2.82), size=(4.4, 0.08, 0.06), color="#4aa8ff", material="发光",
      desc="雨棚前缘的队标蓝灯带")
S.box("roof_sign_a", "楼顶发光大字", pos=(-0.9, 5.5, -4.16), size=(1.5, 1.1, 0.25), color="#8fd0ff", material="发光",
      glow=1.5, desc="楼顶两个发光大字「星耀」")
S.box("roof_sign_b", "楼顶发光大字", pos=(0.9, 5.5, -4.16), size=(1.5, 1.1, 0.25), color="#8fd0ff", material="发光",
      glow=1.5)
S.cylinder("pillar_l", "幕墙结构柱", pos=(-2.7, 0.0, -4.0), dia=0.38, h=4.9, color="#4a525c", material="金属",
           desc="幕墙竖向结构柱")
S.cylinder("pillar_r", "幕墙结构柱", pos=(2.7, 0.0, -4.0), dia=0.38, h=4.9, color="#4a525c", material="金属")
S.plane("name_plaque", "门侧金属铭牌", pos=(2.2, 1.5, -4.12), size=(0.6, 0.9), color="#a9b2bc", material="金属",
        desc="门侧金属铭牌，刻着基地名")
S.box("entry_plat", "门前两级平台", pos=(0.0, -0.09, -3.0), size=(6.0, 0.22, 2.0), color="#7d838c", material="花岗岩",
      desc="门前浅色石材平台，台面与门内地面齐平")
S.box("entry_step", "门前两级平台", pos=(0.0, -0.145, -1.8), size=(6.0, 0.11, 0.4), color="#868c94", material="花岗岩",
      desc="平台前的下一级台阶")
S.box("planter_l", "门前花坛", pos=(-4.2, -0.1, -1.9), size=(2.2, 0.6, 0.9), color="#5a6455", material="石材",
      desc="石材花坛池")
S.box("planter_r", "门前花坛", pos=(4.2, -0.1, -1.9), size=(2.2, 0.6, 0.9), color="#5a6455", material="石材")
S.box("hedge_l", "花坛绿篱", pos=(-4.2, 0.65, -1.9), size=(2.0, 0.5, 0.7), color="#4f7a48",
      desc="花坛里修剪齐整的绿篱")
S.box("hedge_r", "花坛绿篱", pos=(4.2, 0.65, -1.9), size=(2.0, 0.5, 0.7), color="#4f7a48")
S.box("guide_totem", "访客指示牌立牌", pos=(3.5, 0.7, -2.9), size=(0.5, 1.8, 0.12), color="#22303f", material="亚克力",
      desc="门前右侧的访客指示牌立牌")

# ── 灯与机位（每个 Scene 一组）──
S.lights("052343e5c0000001", tod="白天", points=[((7.0, 6.0, 3.0), "#fff1d6", 1.96)], ambient=("#bccfe2", 0.45))
S.camera("052343e5c0000001", "星耀电竞基地-门口", viewpoint="standing", zone="free", pos=(0.6, 1.6, 4.6),
         look_at=(-0.4, 1.6, -3.6), fov=60.0,
         note="站在楼前广场上、正对入口偏右，望向玻璃幕墙主立面：入口玻璃门组与门头雨棚居中，楼顶发光大字，两侧花坛绿篱；略偏西")
