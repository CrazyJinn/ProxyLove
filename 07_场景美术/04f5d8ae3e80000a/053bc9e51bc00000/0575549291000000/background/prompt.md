游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 林梦家-卧室
scene_id: 0575549291000000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  back_wall: [30, 10, 40, 44]
  floor_material: 浅色大板砖
  wall_material: 乳胶漆
lights:
- name: 光源
  pos: [50, 27]
  color: '#a8c4e0'
  intensity: 0.3
- name: 光源
  pos: [37, 43]
  color: '#ffd9a0'
  intensity: 1.6
- name: 光源
  pos: [1059, 1770]
  color: '#9fb6d8'
  intensity: 1.2
  out_of_frame: true
objects:
- id: w1
  name: 窗
  bbox: [37, 14, 26, 33]
  depth: 6.13
  kind: opening
  desc: 北墙大窗,正对床铺
- id: bedside_l
  name: 床头柜(左)
  spot: 林梦家-卧室
  material: 木饰面
  bbox: [34, 48, 6, 9]
  depth: 5.89
- id: bedside_r
  name: 床头柜(右)
  spot: 林梦家-卧室
  material: 木饰面
  bbox: [60, 48, 6, 9]
  depth: 5.89
- id: bed
  name: 低床架双人床
  spot: 林梦家-卧室
  material: 布艺
  bbox: [37, 49, 25, 13]
  depth: 5.36
deco: 床头灯亮着，手机反扣在床头柜上，椅子背搭着外套，地板上一道门缝透进的光
vibe: 深夜主卧只亮一盏床头灯，暖光压在浅灰床品上，门缝透进一线楼道冷光，静得只剩手机屏幕明灭
time_of_day: 夜晚

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
