# 沈暮雪家 / 玄关  (Blender 5.2 LTS)
# 由 migrate_build_kit.py 从 blend_lib 脚本转成 scene_kit：物件、灯、相机与原脚本一一对应，坐标是平面图坐标。
import bpy, scene_kit as K

S = K.spot("05753625ad400000")    # 沈暮雪家-玄关

# ── 物件 ──  pos = (x, 离地高度, 图纸 y)
S.mesh("shoe_cabinet", "通长鞋柜", *K.box(1.8, 0.9, 0.35), pos=(1.3, 0.45, -2.48), color="#3a3d42", material="木")
S.mesh("mirror", "玄关穿衣镜", *K.box(0.6, 1.2, 0.02), pos=(2.5, 1.6, -2.315), color="#8fa3b8", material="镜面")
S.mesh("bench_top", "换鞋凳", *K.box(0.5, 0.045, 0.35), pos=(2.45, 0.397, -3.5), color="#7a6a52", material="原木")
S.mesh("bench_leg0", "换鞋凳", *K.box(0.04, 0.375, 0.04), pos=(2.235, 0.188, -3.36), color="#7a6a52", material="原木")
S.mesh("bench_leg1", "换鞋凳", *K.box(0.04, 0.375, 0.04), pos=(2.665, 0.188, -3.36), color="#7a6a52", material="原木")
S.mesh("bench_leg2", "换鞋凳", *K.box(0.04, 0.375, 0.04), pos=(2.665, 0.188, -3.64), color="#7a6a52", material="原木")
S.mesh("bench_leg3", "换鞋凳", *K.box(0.04, 0.375, 0.04), pos=(2.235, 0.188, -3.64), color="#7a6a52", material="原木")

# ── 灯与机位（每个 Scene 一组）──
K.lights(S.hexid, "05753625ad400001", "夜晚", points=[((1.6, 2.7, -3.3), "#e8d9b8", 1.1)], ambient=("#1a2230", 0.22))
K.camera(S.hexid, "05753625ad400001", "沈暮雪家-玄关", pos=(1.9, 1.55, -2.8), look_at=(1.4, 1.35, -4.3), fov=55, viewpoint="standing", note="站在客厅敞口边回看入户门，门外是楼道")
