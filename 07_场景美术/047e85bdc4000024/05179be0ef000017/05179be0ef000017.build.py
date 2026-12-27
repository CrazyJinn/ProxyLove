# 酒店 / 酒店-客房  (Blender 5.2 LTS)
# 家具口径：商务酒店标房、暖调清晨——软包的米色床尾凳、布艺扶手椅、皮革书桌椅；柜体（床头柜、行李衣柜、电视矮柜、迷你吧柜、书桌）深胡桃木饰面，床品与窗帘米白 / 驼色，成套
import bpy, math, scene_kit as K

S = K.spot("05179be0ef000017")    # 酒店-客房  净范围 x 0–5.0, y -1.75–4.45；入户门北墙东侧，卫生间门东墙北段，窗在南墙 x 0.9–3.9

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)；box 的 pos 是盒中心，cylinder 的 pos 是底面中心
# 双人床：床架 + 床垫 + 软包床头板 + 两只枕头 + 凌乱的被子，床头靠西墙
S.mesh("bed_base", "双人床", *K.box(2.0, 0.3, 1.8), pos=(1.0, 0.15, 3.1), color="#5a4634", material="木饰面")
S.mesh("bed_mattress", "双人床", *K.box(1.92, 0.25, 1.72), pos=(1.06, 0.425, 3.1), color="#e8e0d4", material="布")
S.mesh("bed_head", "双人床", *K.box(0.08, 1.1, 1.9), pos=(0.04, 0.55, 3.1), color="#9a8a76", material="布")
S.mesh("bed_pillow0", "双人床", *K.box(0.45, 0.12, 0.6), pos=(0.4, 0.60, 2.65), color="#f0ece4", material="布")
S.mesh("bed_pillow1", "双人床", *K.box(0.45, 0.12, 0.6), pos=(0.4, 0.60, 3.55), color="#f0ece4", material="布")
S.mesh("bed_duvet", "双人床", *K.box(1.25, 0.12, 1.7), pos=(1.33, 0.60, 3.1), rot=4, color="#d9cfc0", material="布")
# 床头柜 ×2 + 床头灯 ×2（床头柜顶面 0.55）
for i, ny in enumerate((1.975, 4.225)):
    S.mesh(f"nightstand{i}", "床头柜", *K.box(0.45, 0.55, 0.45), pos=(0.225, 0.275, ny), color="#5a4634", material="木饰面")
    S.mesh(f"bedlamp_base{i}", "床头灯", *K.cylinder(0.12, 0.35), pos=(0.225, 0.54, ny), color="#b8a67e", material="金属", smooth=True)
    S.mesh(f"bedlamp_shade{i}", "床头灯", *K.cylinder(0.26, 0.2), pos=(0.225, 0.86, ny), color="#e8dcc8", material="布", smooth=True)
# 床头装饰画（西墙，床头板上方，双联）
S.mesh("art0", "床头装饰画", *K.box(0.03, 0.6, 0.5), pos=(0.02, 1.7, 2.8), color="#c08a5a", material="漆")
S.mesh("art1", "床头装饰画", *K.box(0.03, 0.6, 0.5), pos=(0.02, 1.7, 3.4), color="#c08a5a", material="漆")
# 软包床尾凳（床尾之外）
S.mesh("bench_seat", "软包床尾凳", *K.box(0.5, 0.12, 1.2), pos=(2.4, 0.44, 3.1), color="#c9bda8", material="布")
for i, (lx, ly) in enumerate(((2.2, 2.55), (2.6, 2.55), (2.2, 3.65), (2.6, 3.65))):
    S.mesh(f"bench_leg{i}", "软包床尾凳", *K.box(0.05, 0.40, 0.05), pos=(lx, 0.20, ly), color="#3a2e24", material="木饰面")
# 行李衣柜（西墙北端）+ 衣柜穿衣镜
S.mesh("wardrobe", "行李衣柜", *K.box(0.55, 2.2, 1.3), pos=(0.275, 1.1, -1.1), color="#5a4634", material="木饰面")
S.mesh("mirror", "衣柜穿衣镜", *K.box(0.02, 1.7, 1.1), pos=(0.57, 1.1, -1.1), color="#d4dce0", material="镜面")
# 书桌（北墙，桌面 0.7）
S.mesh("desk_top", "书桌", *K.box(1.2, 0.05, 0.5), pos=(1.8, 0.725, -1.5), color="#5a4634", material="木饰面")
S.mesh("desk_side0", "书桌", *K.box(0.05, 0.72, 0.48), pos=(1.225, 0.36, -1.5), color="#5a4634", material="木饰面")
S.mesh("desk_side1", "书桌", *K.box(0.05, 0.72, 0.48), pos=(2.375, 0.36, -1.5), color="#5a4634", material="木饰面")
# 皮革书桌椅（五爪脚，面朝北对着书桌）
cx, cy = 1.8, -0.85
for k in range(5):
    a = math.radians(72 * k)
    S.mesh(f"desk_chair_arm{k}", "皮革书桌椅", *K.box(0.05, 0.045, 0.27),
           pos=(cx + 0.15 * math.cos(a), 0.075, cy + 0.15 * math.sin(a)), rot=72 * k + 90, color="#3a3d42", material="金属")
    S.mesh(f"desk_chair_caster{k}", "皮革书桌椅", *K.cylinder(0.055, 0.06),
           pos=(cx + 0.285 * math.cos(a), 0, cy + 0.285 * math.sin(a)), color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_lift", "皮革书桌椅", *K.cylinder(0.05, 0.17), pos=(cx, 0.05, cy), color="#3a3d42", material="金属", smooth=True)
S.mesh("desk_chair_sleeve", "皮革书桌椅", *K.cylinder(0.07, 0.08), pos=(cx, 0.05, cy), color="#1c1e22", material="塑", smooth=True)
S.mesh("desk_chair_post", "皮革书桌椅", *K.cylinder(0.03, 0.25), pos=(cx, 0.20, cy), color="#3a3d42", material="金属", smooth=True)
S.mesh("desk_chair_seat", "皮革书桌椅", *K.box(0.5, 0.09, 0.5), pos=(cx, 0.47, cy), color="#4a4238", material="皮革")
S.mesh("desk_chair_back", "皮革书桌椅", *K.box(0.48, 0.62, 0.08), pos=(cx, 0.80, cy + 0.25), color="#4a4238", material="皮革")
for i, sx in enumerate((-0.22, 0.22)):
    S.mesh(f"desk_chair_armpost{i}", "皮革书桌椅", *K.box(0.06, 0.2, 0.05), pos=(cx + sx, 0.58, cy), color="#3a3d42", material="金属")
    S.mesh(f"desk_chair_armpad{i}", "皮革书桌椅", *K.box(0.04, 0.04, 0.27), pos=(cx + sx, 0.69, cy), color="#1c1e22", material="塑")
# 迷你吧柜（北墙，书桌与入户门之间）
S.mesh("minibar", "迷你吧柜", *K.box(0.8, 0.9, 0.6), pos=(3.1, 0.45, -1.45), color="#5a4634", material="木饰面")
# 电视矮柜 + 壁挂电视（东墙北段，对着床）
S.mesh("tv_console", "电视矮柜", *K.box(0.6, 0.5, 1.2), pos=(4.7, 0.25, 0.7), color="#5a4634", material="木饰面")
S.mesh("tv", "壁挂电视", *K.box(0.08, 0.65, 1.1), pos=(4.95, 1.3, 0.7), color="#111111", material="玻璃")
# 布艺扶手椅（东南角窗边，面朝北对着房间）
ax, ay = 4.25, 3.9
for i, (lx, ly) in enumerate(((ax - 0.3, ay - 0.3), (ax + 0.3, ay - 0.3), (ax - 0.3, ay + 0.3), (ax + 0.3, ay + 0.3))):
    S.mesh(f"armchair_leg{i}", "布艺扶手椅", *K.box(0.05, 0.32, 0.05), pos=(lx, 0.16, ly), color="#3a2e24", material="木饰面")
S.mesh("armchair_seat", "布艺扶手椅", *K.box(0.7, 0.14, 0.7), pos=(ax, 0.37, ay), color="#9a8a76", material="布")
S.mesh("armchair_back", "布艺扶手椅", *K.box(0.7, 0.45, 0.1), pos=(ax, 0.64, ay + 0.3), color="#9a8a76", material="布")
S.mesh("armchair_arm0", "布艺扶手椅", *K.box(0.08, 0.22, 0.6), pos=(ax - 0.31, 0.53, ay), color="#9a8a76", material="布")
S.mesh("armchair_arm1", "布艺扶手椅", *K.box(0.08, 0.22, 0.6), pos=(ax + 0.31, 0.53, ay), color="#9a8a76", material="布")
# 落地灯（扶手椅东侧）
S.mesh("floorlamp_base", "落地灯", *K.cylinder(0.3, 0.03), pos=(4.8, 0, 4.1), color="#3a2e24", material="金属", smooth=True)
S.mesh("floorlamp_pole", "落地灯", *K.cylinder(0.03, 1.5), pos=(4.8, 0.02, 4.1), color="#3a2e24", material="金属", smooth=True)
S.mesh("floorlamp_shade", "落地灯", *K.cylinder(0.4, 0.3), pos=(4.8, 1.45, 4.1), color="#e8dcc8", material="布", smooth=True)
# 窗帘（半拉：东侧一幅遮住窗的东段，西侧一幅束起）+ 窗帘盒
S.mesh("curtain_e", "窗帘", *K.box(0.7, 2.5, 0.12), pos=(3.55, 1.45, 4.37), color="#c9bda8", material="布")
S.mesh("curtain_w", "窗帘", *K.box(0.4, 2.5, 0.12), pos=(1.0, 1.45, 4.37), color="#c9bda8", material="布")
S.mesh("curtain_box", "窗帘盒", *K.box(3.3, 0.18, 0.25), pos=(2.4, 2.71, 4.32), color="#cfc8bf", material="布")
# 窗外天光卡（清晨）
S.mesh("sky_w1_清晨", "窗外天光", *K.box(3.4, 2.1, 0.02), pos=(2.4, 1.5, 4.75), color="#e6eef7", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "04a4d0ca64800000", "清晨",
        points=[((2.4, 2.3, 3.9), "#fff0d0", 1.6), ((3.9, 2.5, 0.6), "#f2e2c4", 0.9), ((1.2, 2.5, 0.2), "#f2e2c4", 0.7)],
        ambient=("#4a4440", 0.35))
K.camera(S.hexid, "04a4d0ca64800000", "酒店-客房", pos=(3.9, 1.5, 0.4), look_at=(2.4, 0.61, 4.11), fov=58, viewpoint="standing",
         note="站在房间东北侧朝西南斜看：双人床在画面左半、床头靠西墙、软包床尾凳在床尾，晨光从正前方的落地窗进来，半拉的窗帘在窗的东段，布艺扶手椅与落地灯在右侧窗边")
