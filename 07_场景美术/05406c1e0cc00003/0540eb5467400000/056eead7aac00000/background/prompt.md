游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 网咖-训练区
scene_id: 056eead7aac00000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  back_wall: [10, 22, 80, 44]
  floor_material: 瓷砖
  wall_material: 乳胶漆
lights:
- name: 光源
  pos: [50, 52]
  color: '#7fb0d8'
  intensity: 1.8
- name: 光源
  pos: [50, 5]
  color: '#4a5a78'
  intensity: 0.35
objects:
- id: monitor_wall
  name: 六联显示器排
  spot: 训练区
  material: 玻璃
  bbox: [18, 47, 64, 8]
  depth: 5.86
- id: storage_cabinet
  name: 储物柜
  spot: 训练区
  material: 金属
  bbox: [0, 38, 12, 42]
  depth: 5.72
  clipped: 左缘越出
- id: train_desk_row
  name: 训练长桌
  spot: 训练区
  material: 金属
  bbox: [14, 56, 73, 14]
  depth: 5.65
- id: partition_screen
  name: 隔断屏风
  spot: 训练区
  material: 布艺
  bbox: [94, 11, 6, 89]
  depth: 4.95
  clipped: 右下缘越出
deco: 桌面缠绕的线缆与机械键盘;桌前六把并排的电竞椅;堆高的空能量饮料罐与泡面桶;椅背上搭着队服外套;白板角贴的赛程便签;储物柜玻璃门里反着屏幕光
vibe: 熄了顶灯的深夜训练舱，设备冷光映着遮光帘，键盘声稀落后只剩空调低鸣，闷着熬夜的泡面味
time_of_day: 夜晚

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
