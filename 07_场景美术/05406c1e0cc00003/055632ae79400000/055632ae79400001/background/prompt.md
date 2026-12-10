游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 网吧-门口墙角
scene_id: 055632ae79400001
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  ground_desc: 人行道外侧的车行道，夜里偶有车灯扫过
  sky_desc: 夏夜深蓝天空，薄云，无月
  floor_material: 混凝土
lights:
- name: 光源
  pos: [39, 28]
  color: '#9fd6e8'
  intensity: 1.6
- name: 光源
  pos: [40, 49]
  color: '#7fb0d8'
  intensity: 1.1
- name: 光源
  pos: [-1, -4]
  color: '#ffe2b0'
  intensity: 1.5
  out_of_frame: true
objects:
- id: ac_unit
  name: 空调外机
  spot: 门口
  material: 金属
  bbox: [66, 25, 8, 8]
  depth: 9.36
- id: facade_main
  name: 网吧门面墙
  spot: 门口
  material: 金属
  bbox: [4, 10, 74, 52]
  depth: 9.11
- id: window_glass
  name: 落地玻璃窗
  spot: 门口
  material: 玻璃
  bbox: [54, 36, 18, 22]
  depth: 9.11
- id: sign_lightbox
  name: 门楣灯箱
  spot: 门口
  material: 金属
  bbox: [20, 24, 37, 11]
  depth: 8.83
- id: glass_door
  name: 玻璃门
  spot: 门口
  material: 玻璃
  bbox: [27, 38, 23, 25]
  depth: 8.78
- id: entry_step
  name: 门前台阶
  spot: 门口
  material: 混凝土
  bbox: [21, 60, 34, 5]
  depth: 8.34
- id: lamp_post
  name: 人行道灯柱
  spot: 门口
  material: 金属
  bbox: [0, 0, 3, 69]
  depth: 7.79
  clipped: 左上缘越出
- id: side_wall
  name: 墙角侧墙
  spot: 门口
  material: 混凝土
  bbox: [77, 0, 23, 100]
  depth: 7.73
  clipped: 右上下缘越出
deco: 墙角踩扁的烟头与揉皱的烟盒;门边立着的灭烟砂桶与塑料凳;台阶边滚落的空易拉罐;人行道边一辆共享单车
vibe: 夏夜闷热无风，门楣灯箱的青白冷光压过路灯暖黄，空气里混着烟味与门内透出的机器热气
time_of_day: 夜晚

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
