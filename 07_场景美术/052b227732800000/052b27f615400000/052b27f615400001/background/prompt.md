游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 火锅店
scene_id: 052b27f615400001
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  floor: [0, 59, 100, 22]
  back_wall: [41, 8, 59, 72]
  left_wall: [0, 12, 41, 64]
  ceiling: [0, 8, 100, 21]
  floor_material: 瓷砖
  wall_material: 瓷砖
lights:
- name: 光源
  pos: [48, 25]
  color: '#ffd9a0'
  intensity: 2.4
objects:
- id: booth_sofa_n
  name: 卡座沙发北位
  spot: 火锅店
  material: 原木
  bbox: [41, 51, 17, 14]
  depth: 7.27
  cname: 卡座沙发北位
- id: booth_table
  name: 火锅卡座桌
  spot: 火锅店
  material: 原木
  bbox: [36, 53, 15, 14]
  depth: 6.6
  cname: 火锅卡座桌
- id: booth_sofa_e
  name: 卡座沙发南位
  spot: 火锅店
  material: 原木
  bbox: [28, 52, 19, 18]
  depth: 6.01
  cname: 卡座沙发南位
- id: w1
  name: 窗
  bbox: [64, 25, 28, 30]
  depth: 6.0
  kind: opening
  desc: 临街大窗,午后日光斜照进来
- id: side_table
  name: 临窗小方桌
  spot: 火锅店
  material: 原木
  bbox: [66, 55, 10, 15]
  depth: 5.91
  cname: 临窗小方桌
deco: 油碟蒜泥香菜小料摆一圈,塑封菜单立在锅边,纸巾盒压着两听酸梅汤,公筷搁在锅沿
vibe: 午市喧腾的市井火锅店，红汤翻滚白汽蒸腾，邻桌谈笑的烟火气
time_of_day: 白天

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
