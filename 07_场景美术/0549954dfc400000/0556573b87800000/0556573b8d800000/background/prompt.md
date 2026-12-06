游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 电影院-门口
scene_id: 0556573b8d800000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  back_wall: [9, 14, 83, 55]
  floor_material: 瓷砖
  wall_material: 金属
lights:
- name: 光源
  pos: [50, -14]
  color: '#ffffff'
  intensity: 2.4
  out_of_frame: true
- name: 光源
  pos: [50, 19]
  color: '#eaf2ff'
  intensity: 1.6
objects:
- id: poster_left
  name: 海报灯箱·左
  spot: 门口
  material: 玻璃
  bbox: [14, 25, 16, 37]
  depth: 5.74
- id: poster_right
  name: 海报灯箱·右
  spot: 门口
  material: 玻璃
  bbox: [70, 25, 16, 37]
  depth: 5.74
- id: ticket_kiosk
  name: 自助取票机
  spot: 门口
  material: 金属
  bbox: [85, 39, 15, 39]
  depth: 5.63
  clipped: 右缘越出
- id: concession_counter
  name: 卖品柜台
  spot: 门口
  material: 原木
  bbox: [0, 54, 15, 29]
  depth: 5.51
  clipped: 左缘越出
- id: passage_halls
  name: 影厅通道口
  bbox: [33, 30, 33, 40]
  depth: 5.05
  kind: opening
  desc: 通往各放映厅的通道口，通道顶灯带常亮
- id: ticket_gate
  name: 检票闸机
  spot: 门口
  material: 金属
  bbox: [32, 55, 36, 17]
  depth: 4.86
deco: 闸机翼门上方的感应灯；柜台玻璃柜里的爆米花桶与饮料杯陈列；取票机旁的立式引导牌；地面的排队导流地贴
vibe: 灯箱全亮的影城门厅，冷白光洗着深色墙地，空气里滚着现爆爆米花的焦糖甜香
time_of_day: 黄昏

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
