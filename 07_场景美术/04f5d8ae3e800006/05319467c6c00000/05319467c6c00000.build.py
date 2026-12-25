# 超市 / 超市-店内  (Blender 5.2 LTS)
# 清晨的沿街超市店内（14 m × 10 m）。南墙是入口门与临街窗；一条主通道从入口直通后墙的通高货架墙；
# 通道两侧各一座双面通道货架岛，端头贴黄底促销签；右后角立式玻璃门冷柜（层架上排排牛奶），左后角生鲜台；
# 主通道左前方一座促销堆头（成箱的酸奶）；入口右侧收银台与收银凳；天花两排顶灯。
import blend_lib as L

S = L.spot("05319467c6c00000", room="05319467c6c00000")

# ── 固定大件 ──
S.box("shelf_back", "后墙货架墙", pos=(0.0, 1.35, -4.75), size=(11.0, 2.7, 0.5), color="#8a9296", material="金属",
      desc="后墙通高货架墙，层板从地面附近码到顶端，零食泡面酱料日用杂货密密排开")
S.box("shelf_back_g1", "货架商品", pos=(0.0, 0.6, -4.75), size=(11.04, 0.43, 0.54), color="#c94a3a", material="塑",
      desc="后墙货架底层码满的红色包装零食")
S.box("shelf_back_g2", "货架商品", pos=(0.0, 1.25, -4.75), size=(11.04, 0.43, 0.54), color="#e0a832", material="塑",
      desc="后墙货架第二层黄色包装")
S.box("shelf_back_g3", "货架商品", pos=(0.0, 1.9, -4.75), size=(11.04, 0.43, 0.54), color="#4a80b8", material="塑",
      desc="后墙货架第三层蓝色包装日化")
S.box("shelf_back_g4", "货架商品", pos=(0.0, 2.5, -4.75), size=(11.04, 0.43, 0.54), color="#5a9a5c", material="塑",
      desc="后墙货架顶层绿色包装")
S.box("gondola_left", "通道货架岛·左", pos=(-3.2, 0.95, -3.8), size=(1.0, 1.9, 2.0), color="#97a0a4", material="金属",
      desc="卖场中部双面货架岛，两侧层板摆满饮料罐头与膨化食品，与后墙货架墙形成通道透视")
S.box("gondola_left_g1", "货架商品", pos=(-3.2, 0.5, -3.8), size=(1.04, 0.4, 2.04), color="#c0392b", material="塑",
      desc="左侧货架岛底层红色包装")
S.box("gondola_left_g2", "货架商品", pos=(-3.2, 1.1, -3.8), size=(1.04, 0.4, 2.04), color="#e67e22", material="塑",
      desc="左侧货架岛中层橙色包装")
S.box("gondola_left_g3", "货架商品", pos=(-3.2, 1.7, -3.8), size=(1.04, 0.4, 2.04), color="#2e86c1", material="塑",
      desc="左侧货架岛上层蓝色包装饮料")
S.box("gondola_right", "通道货架岛·右", pos=(3.2, 0.95, -3.8), size=(1.0, 1.9, 2.0), color="#97a0a4", material="金属",
      desc="卖场中部双面货架岛，两侧层板摆满调味瓶罐与纸巾日化，通道向深处延伸")
S.box("gondola_right_g1", "货架商品", pos=(3.2, 0.5, -3.8), size=(1.04, 0.4, 2.04), color="#27ae60", material="塑",
      desc="右侧货架岛底层绿色包装")
S.box("gondola_right_g2", "货架商品", pos=(3.2, 1.1, -3.8), size=(1.04, 0.4, 2.04), color="#f1c40f", material="塑",
      desc="右侧货架岛中层黄色包装")
S.box("gondola_right_g3", "货架商品", pos=(3.2, 1.7, -3.8), size=(1.04, 0.4, 2.04), color="#8e6bb8", material="塑",
      desc="右侧货架岛上层紫色包装")
S.plane("promo_sign_l", "黄底促销签", pos=(-3.2, 1.45, -2.76), size=(0.7, 0.45), color="#e8c23a", material="漆",
        desc="左侧货架岛端头的黄底红字促销签")
S.plane("promo_sign_r", "黄底促销签", pos=(3.2, 1.45, -2.76), size=(0.7, 0.45), color="#e8c23a", material="漆",
        desc="右侧货架岛端头的黄底红字促销签")
S.box("cooler_back", "立式冷柜组", pos=(6.4, 1.15, -4.625), size=(1.2, 2.3, 0.75), color="#dfe6ea", material="金属",
      desc="右后角一组立式玻璃门冷柜，层架上码着牛奶酸奶与盒装鸡蛋，柜内灯管泛白光")
S.box("cooler_canopy", "立式冷柜组", pos=(6.4, 2.2, -4.55), size=(1.2, 0.2, 0.9), color="#aebfc7", material="金属")
S.box("cooler_base", "立式冷柜组", pos=(6.4, 0.15, -4.55), size=(1.2, 0.3, 0.9), color="#aebfc7", material="金属")
S.box("milk_1", "排排牛奶", pos=(6.4, 0.5, -4.185), size=(1.1, 0.3, 0.12), color="#f4f6f8", desc="冷柜底层一排牛奶")
S.box("milk_2", "排排牛奶", pos=(6.4, 1.05, -4.185), size=(1.1, 0.3, 0.12), color="#f4f6f8", desc="冷柜中层一排牛奶")
S.box("milk_3", "排排牛奶", pos=(6.4, 1.6, -4.185), size=(1.1, 0.3, 0.12), color="#f4f6f8", desc="冷柜上层一排牛奶")
S.box("cooler_glass", "冷柜玻璃门", pos=(6.4, 1.2, -4.1), size=(1.2, 1.8, 0.03), color="#bfe0ea", material="玻璃",
      desc="冷柜的玻璃门")
S.box("produce_back", "生鲜台", pos=(-6.4, 0.45, -4.5), size=(1.2, 0.9, 1.0), color="#7d9b6f", material="原木",
      desc="左后角生鲜台，斜口浅筐里码着青菜番茄黄瓜，码得新鲜饱满")
S.box("produce_1", "生鲜蔬果", pos=(-6.75, 1.025, -4.5), size=(0.35, 0.25, 0.8), color="#5f9e4a", desc="生鲜台上的青菜黄瓜")
S.box("produce_2", "生鲜蔬果", pos=(-6.4, 1.025, -4.5), size=(0.35, 0.25, 0.8), color="#d9483b", desc="生鲜台上的番茄")
S.box("produce_3", "生鲜蔬果", pos=(-6.05, 1.025, -4.5), size=(0.35, 0.25, 0.8), color="#e8a33a", desc="生鲜台上的橙子南瓜")
S.box("checkout_front", "收银台", pos=(5.8, 0.5, 4.2), size=(2.2, 1.0, 0.8), color="#9aa0a3", material="金属",
      desc="门口收银台，台面扫码枪与小票打印机，后面一格烟柜与口香糖挂架")
S.stool("cashier_stool", "收银凳", pos=(6.4, 0, 3.4), size=(0.36, 0.5, 0.36), material="原木", desc="收银台后的高脚凳")
S.box("promo_pallet", "促销堆头", pos=(-1.9, 0.06, -0.6), size=(1.2, 0.12, 1.0), color="#b08a5a", material="原木",
      desc="主通道左侧的木托盘堆头")
S.box("promo_box1", "成箱的酸奶", pos=(-1.9, 0.26, -0.6), size=(1.1, 0.28, 0.9), color="#eef2f6", desc="堆头底层成箱的酸奶")
S.box("promo_box2", "成箱的酸奶", pos=(-1.9, 0.54, -0.6), size=(1.0, 0.28, 0.85), color="#dfe9f2", desc="堆头第二层成箱的酸奶")
S.box("promo_box3", "成箱的酸奶", pos=(-1.9, 0.80, -0.6), size=(0.8, 0.24, 0.7), color="#eef2f6", desc="堆头顶层成箱的酸奶")
S.box("ceil_l1", "顶灯", pos=(-2.6, 3.34, -3.6), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)
S.box("ceil_l2", "顶灯", pos=(-2.6, 3.34, -1.6), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)
S.box("ceil_l3", "顶灯", pos=(-2.6, 3.34, 0.4), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)
S.box("ceil_r1", "顶灯", pos=(2.6, 3.34, -3.6), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)
S.box("ceil_r2", "顶灯", pos=(2.6, 3.34, -1.6), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)
S.box("ceil_r3", "顶灯", pos=(2.6, 3.34, 0.4), size=(0.32, 0.06, 1.3), color="#f6f8f4", material="发光", glow=0.8)

# ── 窗外天色（窗是墙上真开的洞）──
S.silhouette("sky_win_front_清晨", "窗外天光", pos=(-3.2, 1.8, 5.2), size=(5.6, 2.4), rot=0, color="#e6eef7", glow=0.7)

# ── 灯与机位（每个 Scene 一组）──
S.lights("05319467c6c00001", tod="清晨",
         points=[((0.0, 3.1, 0.0), "#f2f7f0", 1.82), ((0.0, 3.0, -3.5), "#eaf2ec", 1.12), ((-2.6, 3.0, -3.6), "#f2f7f0", 1.2),
                 ((2.6, 3.0, -3.6), "#f2f7f0", 1.2), ((-2.6, 3.0, -1.0), "#f2f7f0", 1.2), ((2.6, 3.0, -1.0), "#f2f7f0", 1.2),
                 ((0.0, 3.0, 2.2), "#f2f7f0", 1.0)],
         ambient=("#7d7b76", 0.45))
S.camera("05319467c6c00001", "超市-店内", viewpoint="standing", zone="entry", pos=(0.0, 1.6, 4.3),
         look_at=(0.0, 1.3, -3.0), fov=66.0, note="站在入口门内侧正对主通道：两侧通道货架岛夹出纵深，尽头是后墙货架墙，右后角立式冷柜、左后角生鲜台，左前方促销堆头")
