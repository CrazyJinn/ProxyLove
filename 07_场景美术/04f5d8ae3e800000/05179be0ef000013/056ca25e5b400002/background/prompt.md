游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 长江大桥-护栏段-清晨
scene_id: 056ca25e5b400002
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  ground_desc: 江面：宽阔的江水映着天光，对岸城市轮廓在雾气里若隐若现，无岸线细节
  sky_desc: 桥面上空的天色，随时间变化；近地平线处被对岸城市轮廓衬出层次
  floor_material: 混凝土
lights:
- name: 光源
  pos: [-18, 6]
  color: '#ffe2c0'
  intensity: 2.4
  out_of_frame: true
- name: 光源
  pos: [24, -30]
  color: '#cfe0ee'
  intensity: 0.8
  out_of_frame: true
objects:
- id: railing_far
  name: 金属护栏·远段
  spot: 护栏段
  material: 金属
  bbox: [53, 48, 8, 5]
  depth: 36.53
- id: road_far
  name: 桥面人行道·远段
  spot: 护栏段
  material: 混凝土
  bbox: [26, 50, 59, 21]
  depth: 25.15
- id: railing_mid
  name: 金属护栏·中段
  spot: 护栏段
  material: 金属
  bbox: [41, 49, 11, 8]
  depth: 18.09
- id: lamp_head_2
  name: 灯头·远
  spot: 护栏段
  material: 金属
  bbox: [48, 12, 2, 4]
  depth: 18.09
  cname: 晨光里未熄的路灯
- id: lamppost_2
  name: 桥面路灯·远
  spot: 护栏段
  material: 金属
  bbox: [49, 14, 1, 40]
  depth: 17.06
- id: lamppost_1
  name: 桥面路灯·近
  spot: 护栏段
  material: 金属
  bbox: [23, 0, 3, 65]
  depth: 8.42
  clipped: 上缘越出
- id: railing_near
  name: 金属护栏·近段
  spot: 护栏段
  material: 金属
  bbox: [26, 52, 1, 11]
  depth: 6.27
- id: road_near
  name: 桥面人行道·近段
  spot: 护栏段
  material: 混凝土
  bbox: [26, 62, 59, 9]
  depth: 2.95
deco: 赛道两侧连续的隔离铁马与橙白彩旗；护栏外江面浮着一层未散的白雾；赛道上成片的跑者剪影与号码布；远处里程牌与补给站纸杯；磨损的白漆人行道线
vibe: 深秋清晨的江雾被初升日光染成淡金，微凉的江风里桥面微微震颤的开阔清爽
time_of_day: 清晨

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
