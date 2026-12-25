# 灵魂夹缝 / 灵魂夹缝-未细分  (Blender 5.2 LTS)
# 站在南岸朝西北看湖：脚下是岸边草地，前面的浅滩里是芦苇与卵石，右侧岬角上一间茅草屋，
# 湖面尽头是对岸山林剪影与暮色薄雾。带 rot 41.6 的物件与机位视线垂直（岸线、剪影卡正对机位）。
import blend_lib as L

S = L.spot("05179be0ef00000d", room="05179be0ef00000d")

# ── 固定大件 ──
# 岸：薄板顶面在 0，比湖面（地面 -0.4）高 0.4；近边离机位 0.5 m，岸线离机位 6.5 m
S.box("shore_main", "岸边草地", pos=(1.88, -0.15, 4.18), size=(40.0, 0.3, 6.0), rot=41.6, color="#5e6148", material="毯", desc="南岸踩实的草地，岸线离水边六米多")
S.box("shore_point", "岬角草地", pos=(1.78, -0.15, -6.09), size=(8.5, 0.3, 9.5), rot=41.6, color="#5e6148", material="毯", desc="右侧伸进湖里的岬角，茅草屋立在角上")
S.box("cottage", "原木茅草屋", pos=(1.05, 1.5, -5.78), size=(4.0, 3.0, 3.2), rot=61.6, color="#8a7350", material="原木茅草", desc="岬角上的茅草屋,原木框架厚茅草披顶,屋前踩实空地通向水边")
# 浅滩：芦苇与卵石从水里长出来（底在 -0.45，湖面 -0.4）
S.box("reeds_near", "芦苇丛近", pos=(-4.77, 0.45, 2.73), size=(2.8, 1.8, 0.8), color="#7d7a54", material="芦苇", desc="左前近岸摇曳的芦苇丛")
S.box("reeds_mid", "芦苇丛中", pos=(-3.31, 0.4, -3.92), size=(3.5, 1.7, 0.8), color="#74714e", material="芦苇", desc="岬角左侧的芦苇带")
S.box("reeds_left", "芦苇丛左", pos=(-9.67, 0.35, 1.73), size=(3.0, 1.6, 0.8), color="#74714e", material="芦苇", desc="西边岸外的芦苇")
S.box("reeds_right", "芦苇丛远", pos=(-3.26, 0.3, -10.64), size=(3.0, 1.5, 0.8), color="#6d6b4c", material="芦苇", desc="岬角尖外的浅滩芦苇")
S.box("stones", "浅滩卵石带", pos=(-2.81, -0.3, -0.35), size=(6.0, 0.3, 1.4), rot=41.6, color="#7c786e", material="卵石", desc="浅滩卵石错落的石滩台,只露出水面一截")
S.box("stones_left", "浅滩卵石堆·左", pos=(-7.22, -0.3, 2.23), size=(2.4, 0.3, 1.2), rot=41.6, color="#7c786e", material="卵石", desc="西边浅滩的卵石堆")
S.box("stones_right", "浅滩卵石堆·右", pos=(-0.61, -0.3, -1.63), size=(2.0, 0.3, 1.2), rot=41.6, color="#7c786e", material="卵石", desc="岬角根前的卵石堆")

# ── 远景：剪影卡（不进色块对照），由近到远 ──
S.silhouette("mist_far", "对岸薄雾", pos=(-23.68, 0.8, -24.61), size=(140.0, 2.4), rot=41.6, color="#8e8f96", glow=0.9)
S.silhouette("ridge_near", "对岸山林剪影·近", pos=(-38.88, 2.6, -19.14), size=(90.0, 6.0), rot=41.6, color="#444c58", glow=0.7)
S.silhouette("ridge_far", "对岸山林剪影·远", pos=(-32.31, 4.1, -34.33), size=(160.0, 9.0), rot=41.6, color="#3a4450", glow=0.6)
S.silhouette("dusk_glow", "暮霞", pos=(-30.98, 6.6, -44.88), size=(180.0, 14.0), rot=41.6, color="#9a6e6e", glow=0.8)
S.silhouette("sky_dusk", "暮色天幕", pos=(-42.27, 24.6, -45.55), size=(220.0, 50.0), rot=41.6, color="#4a4258", glow=0.8)

# ── 灯与机位（每个 Scene 一组）──
S.lights("04af869238800000", tod="黄昏", points=[((-8.0, 3.0, -6.0), "#f0a860", 1.54), ((-1.0, 3.0, -2.0), "#e0b890", 2.0)], ambient=("#3d4453", 0.5))
S.camera("04af869238800000", "灵魂夹缝", viewpoint="standing", zone="free", pos=(4.2, 1.6, 6.8), look_at=(-4.5, 1.1, -3.0), fov=60.0, note="站在南岸草地上朝西北看湖：左前是浅滩芦苇与卵石，右侧岬角上一间茅草屋，湖面尽头的对岸山林浸在暮色薄雾里")
