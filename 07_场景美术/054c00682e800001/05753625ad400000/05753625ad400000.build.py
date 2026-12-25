# 沈暮雪家 / 玄关  (Blender 5.2 LTS)
# 进门玄关：北墙下通长鞋柜，柜上方的墙上一面穿衣镜；东墙边一张换鞋凳。坐标跟随房间（原点 = 房间地面中心，+z 朝入户门）。
import blend_lib as L

HALL_NIGHT = "05753625ad400001"    # 玄关（夜晚）

S = L.spot("05753625ad400000", room="05753625ad400000")

# ── 固定大件 ──
S.box("shoe_cabinet", "通长鞋柜", pos=(-0.3, 0.45, -0.82), size=(1.8, 0.9, 0.35), color="#3a3d42", material="木",
      desc="靠北墙，柜面放钥匙托盘与香薰")
S.plane("mirror", "玄关穿衣镜", pos=(0.9, 1.6, -0.985), size=(0.6, 1.2), color="#8fa3b8", material="镜面")
S.stool("bench", "换鞋凳", pos=(0.85, 0.0, 0.2), size=(0.5, 0.42, 0.35), color="#7a6a52", material="原木")

# ── 灯与机位（每个 Scene 一组）──
S.lights(HALL_NIGHT, tod="夜晚", points=[((0.0, 2.7, 0.0), "#e8d9b8", 1.1)], ambient=("#1a2230", 0.22))
S.camera(HALL_NIGHT, "沈暮雪家-玄关", zone="reverse", pos=(0.3, 1.55, -0.5), look_at=(-0.2, 1.35, 1.0), fov=55,
         note="站在客厅敞口边回看入户门，门外是楼道")
