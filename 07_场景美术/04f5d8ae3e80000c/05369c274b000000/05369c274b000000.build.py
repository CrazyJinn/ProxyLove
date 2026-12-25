# 康复中心 / 康复中心-门口  (Blender 5.2 LTS)
# 临街一层入口（外景，10 m × 12 m）：北缘是米白主立面，正中玻璃双开主门（门里是前台）与门楣招牌，两翼横向窗带，
# 两侧接邻楼立面；门前人行道与一级平台，左侧无障碍坡道带扶手，右侧门口绿植箱与导诊立牌，右前方人行道灯柱，左前方人行道树。
import blend_lib as L

S = L.spot("05369c274b000000", room="05369c274b000000")

# ── 固定大件 ──
S.box("facade", "临街主立面", pos=(-4.15, 3.0, -5.8), size=(5.7, 6.0, 0.5), color="#e2e5df", material="混凝土",
      desc="康复中心临街主立面，米白外墙与横向窗带；西翼")
S.box("facade_r", "临街主立面", pos=(4.15, 3.0, -5.8), size=(5.7, 6.0, 0.5), color="#e2e5df", material="混凝土",
      desc="主立面东翼")
S.box("facade_top", "临街主立面", pos=(0.0, 4.15, -5.8), size=(2.6, 3.7, 0.5), color="#e2e5df", material="混凝土",
      desc="主门上方的门楣外墙")
S.box("band_l", "横向窗带", pos=(-4.15, 3.7, -5.5), size=(4.6, 0.8, 0.12), color="#5b7a8c", material="镜面",
      desc="主立面二层横向窗带，西翼")
S.box("band_r", "横向窗带", pos=(4.15, 3.7, -5.5), size=(4.6, 0.8, 0.12), color="#5b7a8c", material="镜面",
      desc="主立面二层横向窗带，东翼")
S.box("door_glass", "玻璃主门", pos=(0.0, 1.15, -5.5), size=(2.6, 2.3, 0.15), color="#a8c8d4", material="玻璃",
      desc="玻璃双开主门，门腰贴机构标识与开放时间，门里透出大厅白光")
S.box("sign_board", "门楣招牌", pos=(0.0, 2.95, -5.45), size=(3.4, 0.75, 0.2), color="#4a7086", material="金属",
      desc="门楣机构招牌，蓝底白字与康复图标")
S.box("sidewalk", "门前人行道", pos=(0.0, -0.03, -3.675), size=(24.0, 0.06, 4.75), color="#b9b4ac", material="混凝土",
      desc="沿主立面铺开的浅灰人行道，与门内地面齐平")
S.box("entry_apron", "门前平台", pos=(0.0, 0.06, -4.8), size=(3.6, 0.12, 1.45), color="#c4beb4", material="混凝土",
      desc="主门前浅灰平台与一级台阶")
S.box("ramp", "无障碍坡道", pos=(-3.2, 0.0, -4.8), size=(2.8, 0.12, 1.45), rot=(0, 0, 2.45), color="#c9c4bb",
      material="混凝土", desc="由门前平台西侧放下的人行道坡道，双侧金属扶手")
S.box("rail_n", "坡道扶手", pos=(-3.2, 0.96, -5.48), size=(2.8, 0.05, 0.05), rot=(0, 0, 2.45), color="#8a9298", material="金属")
S.box("rail_s", "坡道扶手", pos=(-3.2, 0.96, -4.12), size=(2.8, 0.05, 0.05), rot=(0, 0, 2.45), color="#8a9298", material="金属")
S.box("post_1", "坡道扶手", pos=(-1.95, 0.56, -5.48), size=(0.05, 0.9, 0.05), color="#8a9298", material="金属")
S.box("post_2", "坡道扶手", pos=(-1.95, 0.56, -4.12), size=(0.05, 0.9, 0.05), color="#8a9298", material="金属")
S.box("post_3", "坡道扶手", pos=(-4.45, 0.46, -5.48), size=(0.05, 0.9, 0.05), color="#8a9298", material="金属")
S.box("post_4", "坡道扶手", pos=(-4.45, 0.46, -4.12), size=(0.05, 0.9, 0.05), color="#8a9298", material="金属")
S.box("planter", "门口绿植箱", pos=(3.1, 0.4, -4.6), size=(0.9, 0.8, 0.9), color="#7f9484", desc="门口绿植箱，龟背竹与鹅卵石覆面")
S.sphere("planter_plant", "龟背竹", pos=(3.1, 1.15, -4.6), dia=1.0, color="#4f7d4c", desc="绿植箱里探出的龟背竹")
S.sphere("planter_plant2", "龟背竹", pos=(2.75, 1.3, -4.5), dia=0.7, color="#5f9058")
S.box("sign_stand", "导诊立牌", pos=(2.05, 0.63, -4.4), size=(0.6, 1.1, 0.08), color="#eef3f5", material="亚克力",
      desc="门边落地导诊立牌")
S.box("sign_stand_base", "导诊立牌", pos=(2.05, 0.04, -4.4), size=(0.6, 0.08, 0.3), color="#8a9298", material="金属")
S.box("lamp_post", "人行道灯柱", pos=(4.6, 1.9, -1.6), size=(0.16, 3.8, 0.16), color="#6a7480", material="金属",
      desc="人行道灯柱，挂机构小道旗")
S.box("neighbor_l", "邻楼立面", pos=(-13.0, 3.5, -5.8), size=(12.0, 7.0, 0.5), color="#cfc8bc", material="混凝土",
      desc="主立面西侧相邻的沿街建筑")
S.box("neighbor_r", "邻楼立面", pos=(13.0, 3.5, -5.8), size=(12.0, 7.0, 0.5), color="#c5c9c6", material="混凝土",
      desc="主立面东侧相邻的沿街建筑")
S.cylinder("street_tree_trunk", "人行道树", pos=(-5.6, 0.0, -3.0), dia=0.2, h=2.4, color="#7a5c44", material="原木",
           desc="人行道西侧的行道树")
S.sphere("street_tree_crown", "人行道树", pos=(-5.6, 3.4, -3.0), dia=2.6, color="#6f8f5f")

# ── 灯与机位（每个 Scene 一组）──
S.lights("05369c274b000001", tod="白天", points=[((3.0, 5.5, 2.0), "#fff1d6", 1.68)], ambient=("#dfe8ef", 0.55))
S.camera("05369c274b000001", "康复中心-门口", viewpoint="standing", zone="free", pos=(0.0, 1.55, 4.6),
         look_at=(0.0, 1.35, -5.2), fov=60.0, note="站在街对面的人行道上正对临街入口：玻璃主门与门楣招牌居中，左侧无障碍坡道，右侧绿植箱、导诊立牌与灯柱")
