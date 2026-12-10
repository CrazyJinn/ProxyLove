游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 苏晓禾家-进门处
scene_id: 0556573b81400000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  floor: [0, 84, 99, 16]
  right_wall: [0, 0, 38, 100]
  floor_material: 原木
  wall_material: 乳胶漆
lights:
- name: 光源
  pos: [44, -68]
  color: '#fff4e0'
  intensity: 1.6
  out_of_frame: true
objects:
- id: door
  name: 入户门
  bbox: [42, 7, 27, 92]
  depth: 2.2
  kind: opening
  desc: 米白色入户门，哑光金属门锁
- id: shoe_cabinet
  name: 鞋柜
  spot: 苏晓禾家-门厅
  material: 原木
  bbox: [84, 75, 16, 25]
  depth: 1.81
  clipped: 右下缘越出
deco: 鞋柜台面的浅口钥匙碟；门内地垫上并排摆正的拖鞋；侧墙挂钩上挂着的帆布袋与折叠伞
vibe: 客厅窗光淡淡漫到门口，原木地板映着一线暖白，空气里浮着淡淡皂香，楼道声隔在门外
time_of_day: 白天

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
