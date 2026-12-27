# 网咖 / 网咖-住宿区  (Blender 5.2 LTS)
import bpy, scene_kit as K

S = K.spot("0567042c0f000003")    # 网咖-住宿区

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)；盒的 pos 是中心，圆柱的 pos 是底面
# 家具口径：现代酒店三人客房——胡桃色木（#6a5a4a）与灰米色软包成套，白色床品，黄铜件与暖白灯；没有铁架与杂物
# 北墙：软包床头背景墙、三张酒店单人床（皮革床头板 + 木床体 + 白床垫）、两只床头柜各一台灯、背景墙上方两幅装饰画
S.mesh("headboard_panel", "软包床头背景墙", *K.box(5.4, 1.3, 0.06), pos=(11.9, 1.0, 2.26), color="#9a8c80", material="布艺")
for i, bx in enumerate((10.2, 11.9, 13.6), 1):
    S.mesh(f"bed_{i}_frame", "酒店单人床", *K.box(1.2, 0.35, 2.0), pos=(bx, 0.175, 1.13), color="#6a5a4a", material="木")
    S.mesh(f"bed_{i}_mattress", "酒店单人床", *K.box(1.14, 0.18, 1.9), pos=(bx, 0.44, 1.11), color="#e8e6e0", material="布")
    S.mesh(f"bed_{i}_headboard", "酒店单人床", *K.box(1.16, 1.1, 0.08), pos=(bx, 0.55, 2.17), color="#7a6a5c", material="皮革")
for i, nx in enumerate((11.05, 12.75), 1):
    S.mesh(f"nightstand_{i}", "床头柜", *K.box(0.5, 0.5, 0.45), pos=(nx, 0.25, 2.0), color="#6a5a4a", material="木")
    S.mesh(f"bedlamp_{i}_base", "床头台灯", *K.cylinder(0.14, 0.3), pos=(nx, 0.5, 2.0), color="#b8926a", material="金属", smooth=True)
    S.mesh(f"bedlamp_{i}_shade", "床头台灯", *K.cylinder(0.24, 0.22), pos=(nx, 0.78, 2.0), color="#fff0d8", glow=0.7, material="发光", smooth=True)
S.mesh("art_1", "装饰画", *K.box(0.7, 0.7, 0.03), pos=(10.9, 2.12, 2.27), color="#a08870", material="漆")
S.mesh("art_2", "装饰画", *K.box(0.7, 0.7, 0.03), pos=(12.9, 2.12, 2.27), color="#7088a0", material="漆")
# 天花靠北墙一排筒灯
for i, dx in enumerate((10.2, 11.9, 13.6), 1):
    S.mesh(f"downlight_{i}", "筒灯", *K.cylinder(0.12, 0.04), pos=(dx, 2.76, 1.95), color="#fff0d8", glow=0.8, material="发光", smooth=True)
# 地面：整幅地毯（床与床头柜都坐在上面）
S.mesh("rug", "地毯", *K.box(5.4, 0.02, 3.0), pos=(11.9, 0.01, 0.7), color="#7a716c", material="毯")
# 西墙：推拉门衣柜；东墙：写字台与梳妆镜
S.mesh("wardrobe", "推拉门衣柜", *K.box(0.6, 2.2, 1.6), pos=(8.5, 1.1, 1.3), color="#7a6e62", material="木")
S.mesh("desk", "写字台", *K.box(0.6, 0.76, 1.6), pos=(15.25, 0.38, 1.3), color="#6a5a4a", material="木")
S.mesh("vanity_mirror", "梳妆镜", *K.box(0.03, 0.9, 1.2), pos=(15.57, 1.5, 1.3), color="#c8d0d8", material="镜面")

# ── 灯与机位（每个 Scene 一组）──
# 暖白客房灯：顶灯主光、床头墙洗墙光、两只筒灯位；床只有 0.5 m 高，俯仰 −10° 让床身露出对话框
K.lights(S.hexid, "0567042c0f000004", "夜晚", points=[((11.9, 2.6, 1.0), "#fff1e0", 0.7), ((11.9, 1.5, 2.1), "#f5e6d0", 0.35), ((10.2, 2.7, 1.95), "#fff1e0", 0.35), ((13.6, 2.7, 1.95), "#fff1e0", 0.35)], ambient=("#6a6560", 0.38))
K.camera(S.hexid, "0567042c0f000004", "网咖-住宿区", pos=(11.9, 1.55, -2), look_at=(11.9, 0.93, 1.5), fov=60, viewpoint="standing", note="站在房间南侧正对三张酒店单人床与软包床头背景墙，床头柜上台灯亮着，右边是写字台与梳妆镜，左后是推拉门衣柜")
