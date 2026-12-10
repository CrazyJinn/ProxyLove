游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 菜市场-蔬菜摊前
scene_id: 0553f0cdb4c00002
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  floor: [0, 55, 72, 7]
  ground: [0, 75, 71, 18]
  ground_desc: 摊区外更远处的市场通道与邻排摊位，清晨天光下淡成一片
  sky_desc: 初夏清晨的淡蓝天空，清透的冷白天光斜洒下来
  floor_material: 混凝土
lights:
- name: 光源
  pos: [10, -80]
  color: '#eef4fa'
  intensity: 2.4
  out_of_frame: true
objects:
- id: neighbor_stalls_left
  name: 对排邻摊-左
  spot: 菜市场-水产蔬菜摊区
  material: 原木
  bbox: [0, 37, 12, 28]
  depth: 10.92
  cname: 青菜与彩色篷布的杂色
  clipped: 左缘越出
- id: neighbor_stalls_right
  name: 对排邻摊-右
  spot: 菜市场-水产蔬菜摊区
  material: 原木
  bbox: [38, 39, 37, 20]
  depth: 9.58
  cname: 青菜与彩色篷布的杂色
- id: seafood_stall
  name: 水产摊台
  spot: 菜市场-水产蔬菜摊区
  material: 金属
  bbox: [0, 52, 12, 19]
  depth: 8.61
  cname: 青灰不锈钢台面
  clipped: 左缘越出
- id: veg_stall
  name: 蔬菜摊台
  spot: 菜市场-水产蔬菜摊区
  material: 原木
  bbox: [35, 50, 30, 14]
  depth: 7.5
  cname: 旧木台面的黄褐
deco: 竹筐里码成小山的青菜与番茄；摊沿垫着的麻袋；台角的电子秤与一摞卷起的塑料袋；菜叶残片与水珠洒在台前地面
vibe: 清晨露水未干的早市蔬菜摊前，泥土与青菜的生腥气清清凉凉，吆喝声在人堆里此起彼伏
time_of_day: 清晨

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
