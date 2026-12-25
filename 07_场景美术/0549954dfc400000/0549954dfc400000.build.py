# 电影院  (Blender 5.2 LTS)
# 总平面：城区商业综合体里的多厅影城。门口（门厅）朝 z+ 开临街玻璃门；电影厅贴在门厅正后方（z-），
# 两间净尺寸之间留 0.2 m 墙，门厅后墙的影厅通道口是真开口（能看见里面的连排座椅），检票闸机守在通道口前。
import blend_lib as L

HALL = "0549f03e11000000"      # 电影厅 12 × 16，银幕在 z- 一端
LOBBY = "0556573b87800000"     # 门口 8 × 5.5，影城入口玻璃门在 z+

H = L.location("0549954dfc400000", name="电影院")

H.room(LOBBY, "电影院-门口", at=(0.0, 0.0), size=(8.0, 5.5), height=3.6, wall=("#4a4a54", "金属"), floor=("#3c3c46", "瓷砖"), entry="z+")
H.door("door", between=(), at="0556573b87800000.z+", pos=0.0, size=(3.6, 2.8), panel=("#a8c0d0", "玻璃"), name="影城入口玻璃门")
H.room(HALL, "电影院-电影厅", at=(0.0, -10.95), size=(12.0, 16.0), height=6.0, wall=("#3a3a44", "布艺"), floor=("#5a3a3a", "地毯"), entry="z+")
H.door("passage_halls", between=(LOBBY, HALL), at="0556573b87800000.z-", pos=0.0, size=(3.2, 2.6), name="影厅通道口")
