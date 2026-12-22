游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 网咖-住宿区
scene_id: 0567042c0f000004
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  back_wall: [0, 14, 100, 57]
  floor_material: 瓷砖
  wall_material: 乳胶漆
lights:
- name: 光源
  pos: [50, 10]
  color: '#ffe3b8'
  intensity: 1.3
- name: 光源
  pos: [50, 41]
  color: '#ffd9a6'
  intensity: 0.7
objects:
- id: bunk_bed_a
  name: 上下铺铁架床
  spot: 住宿区
  material: 金属
  bbox: [0, 28, 14, 68]
  depth: 4.64
  clipped: 左缘越出
- id: bunk_bed_b
  name: 上下铺铁架床
  spot: 住宿区
  material: 金属
  bbox: [86, 28, 14, 68]
  depth: 4.64
  clipped: 右缘越出
deco: 墙角堆着的行李箱与旅行袋;下铺摊开的被褥与卷起的枕头;床头拖到插排的充电线;床下踢歪的球鞋与拖鞋;床架横杆上搭着的毛巾与换洗衣物
vibe: 顶灯昏黄偏暖的合宿小间，隔墙渗着隐约的键盘敲击声，空气里混着洗衣液与被褥的暖味
time_of_day: 夜晚

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
