游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 南滨路-江边树下
scene_id: 05756117b2000001
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  ground_desc: 江面,映着天光
  sky_desc: 步道上空的天色,随时间变化
  floor_material: 花岗岩
lights:
- name: 光源
  pos: [127, -175]
  color: '#fff0d0'
  intensity: 2.4
  out_of_frame: true
- name: 光源
  pos: [50, 29]
  color: '#d8e6f2'
  intensity: 1.0
objects:
- id: railing_near
  name: 临江护栏近段
  spot: 江边树下
  material: 金属
  bbox: [4, 46, 28, 10]
  depth: 10.96
- id: railing_far
  name: 临江护栏远段
  spot: 江边树下
  material: 金属
  bbox: [60, 46, 28, 10]
  depth: 10.44
- id: railing_mid
  name: 临江护栏中段
  spot: 江边树下
  material: 金属
  bbox: [32, 46, 28, 10]
  depth: 9.67
- id: tree_canopy
  name: 临江大树树冠
  spot: 江边树下
  material: 原木
  bbox: [0, 0, 74, 41]
  depth: 8.86
  clipped: 左上缘越出
- id: tree_trunk
  name: 临江大树下段树干
  spot: 江边树下
  material: 原木
  bbox: [32, 22, 6, 37]
  depth: 8.05
- id: chair_left
  name: 餐椅(左)
  spot: 江边树下
  material: 金属
  bbox: [35, 54, 7, 19]
  depth: 4.61
- id: chair_right
  name: 餐椅(右)
  spot: 江边树下
  material: 金属
  bbox: [58, 54, 7, 19]
  depth: 4.61
- id: dining_table
  name: 树下餐桌
  spot: 江边树下
  material: 原木
  bbox: [41, 56, 17, 18]
  depth: 4.54
deco: 桌面摊着一次性餐盒与纸巾；椅背搭着帆布袋；护栏顶落着江鸟；树根边散着几片落叶
vibe: 正午树荫罩着临江的露天餐座，叶隙日光随风晃动，江风带着水汽掠过树影
time_of_day: 白天

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
