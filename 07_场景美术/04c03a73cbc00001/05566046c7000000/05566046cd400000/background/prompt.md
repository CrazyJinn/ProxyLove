游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 街角咖啡店-座位区
scene_id: 05566046cd400000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  back_wall: [13, 23, 73, 39]
  floor_material: 水泥自流平
  wall_material: 乳胶漆
lights:
- name: 光源
  pos: [31, 34]
  color: '#ffd9a0'
  intensity: 2.0
- name: 光源
  pos: [50, 34]
  color: '#ffd9a0'
  intensity: 2.0
- name: 光源
  pos: [69, 34]
  color: '#ffd9a0'
  intensity: 2.0
- name: 光源
  pos: [60, 43]
  color: '#ffb46a'
  intensity: 1.2
objects:
- id: w_street
  name: 临街大窗
  bbox: [26, 30, 49, 24]
  depth: 7.19
  kind: opening
  desc: 临街大窗,夜里映着街灯与车灯的暖光
- id: window_banquette
  name: 窗边卡座
  spot: 座位区
  material: 皮革
  bbox: [24, 56, 52, 7]
  depth: 7.0
- id: seat_table_w
  name: 邻桌小方桌
  spot: 座位区
  material: 原木
  bbox: [26, 54, 10, 12]
  depth: 6.56
- id: seat_table_e
  name: 邻桌小方桌
  spot: 座位区
  material: 原木
  bbox: [64, 54, 10, 12]
  depth: 6.56
- id: seat_table
  name: 卡座小方桌
  spot: 座位区
  material: 原木
  bbox: [46, 54, 8, 12]
  depth: 6.24
deco: 桌上两只带碟的陶瓷咖啡杯;邻桌尚未收走的杯碟;卡座磨旧的皮质坐垫;每张桌对面一把弯木椅
vibe: 夜里快打烊的店内安静下来,只剩头顶几团压低的暖黄灯光,窗外偶有车灯扫过,空气里还留着白天烘豆的焦香
time_of_day: 夜晚

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
