# 瑜伽馆 / 瑜伽馆-练习室  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05489f3ad3800000")    # 瑜伽馆-练习室

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("mirror_wall", "练习区整面镜", *K.box(5, 2.4, 0.02), pos=(8.6, 1.5, 3.99), color="#d4dce0", material="镜面玻璃")
S.mesh("prop_shelf", "辅具收纳架", *K.box(0.8, 1.8, 3), pos=(11.6, 0.9, 1.4), color="#a89274", material="原木")
S.mesh("shoe_bench_top", "换鞋凳", *K.box(0.6, 0.045, 1.6), pos=(11.2, 0.427, -3.2), color="#9c8f7f", material="原木")
S.mesh("shoe_bench_leg0", "换鞋凳", *K.box(0.04, 0.405, 0.04), pos=(10.935, 0.203, -2.435), color="#9c8f7f", material="原木")
S.mesh("shoe_bench_leg1", "换鞋凳", *K.box(0.04, 0.405, 0.04), pos=(11.465, 0.203, -2.435), color="#9c8f7f", material="原木")
S.mesh("shoe_bench_leg2", "换鞋凳", *K.box(0.04, 0.405, 0.04), pos=(11.465, 0.203, -3.965), color="#9c8f7f", material="原木")
S.mesh("shoe_bench_leg3", "换鞋凳", *K.box(0.04, 0.405, 0.04), pos=(10.935, 0.203, -3.965), color="#9c8f7f", material="原木")
S.mesh("plant_big", "大盆龟背竹", *K.cylinder(0.9, 1.5), pos=(7.2, 0, 3.5), color="#4e7a52", material="布艺", smooth=True)
S.mesh("plant_small", "角落琴叶榕", *K.cylinder(0.7, 1.2), pos=(11.5, 0, -0.9), color="#57794a", material="布艺", smooth=True)
S.mesh("reception", "前台接待台", *K.box(1.8, 1, 0.6), pos=(8.4, 0.5, -3.2), color="#b9a88e", material="原木")
S.mesh("water_dispenser", "饮水机", *K.box(0.4, 1, 0.4), pos=(4.7, 0.5, 3.7), color="#e6e8ea", material="塑")
S.mesh("mat_rack", "备用垫卷架", *K.box(0.45, 1.2, 1), pos=(11.7, 0.6, -1.85), color="#8c8478", material="金属")
S.mesh("sky_w1_白天", "窗外天光", *K.box(3.2, 2.4, 0.02), pos=(3, 1.8, 3.2), color="#dfe8f0", glow=0.7, material="发光", kind="far")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05489f3ad3800001", "白天", points=[((6, 2.9, 0), "#ffffff", 1.68)], ambient=("#57534d", 0.3))
K.camera(S.hexid, "05489f3ad3800001", "瑜伽馆", pos=(1.8, 1.55, -2.6), look_at=(2.4, 1.55, 3.99), fov=60, viewpoint="standing", note="站在练习厅西南角，朝北墙大窗看：窗外天光居中，练习区在身前，镜墙在右侧")
