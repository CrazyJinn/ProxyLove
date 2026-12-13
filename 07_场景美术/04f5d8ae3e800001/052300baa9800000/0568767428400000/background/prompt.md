游戏对话背景图。

以下 YAML 描述一张游戏场景背景图的画幅布局：坐标百分比，原点=画幅左上角，x 向右、y 向下（图像像素坐标系）；objects 的 bbox [x,y,w,h] 为物件包围盒左上角位置与宽高，列表由远及近（遮挡序）；room_regions 为房间/环境结构的画面区域；lights 为光源位置与颜色（out_of_frame 表示光源在画外但光照有效）；time_of_day 为时段；deco 与 vibe 为氛围与细节描述；物件与地面/墙面可含 material 材质词，材质质感以该词为准。请严格按此布局生成图片：物件位置/大小/颜色以 YAML 为准，场景无角色。

scene_name: 八楼出租屋-床铺区-清晨
scene_id: 0568767428400000
canvas: 百分比布局（原点=画幅左上角，x 向右、y 向下；depth=距相机米数，列表由远及近=遮挡序）
room_regions:
  floor: [0, 96, 100, 4]
  back_wall: [46, 0, 54, 100]
  left_wall: [0, 0, 46, 100]
  ceiling: [0, 0, 100, 26]
  floor_material: 原木地板
lights:
- name: 光源
  pos: [77, 58]
  color: '#fff6e4'
  intensity: 2.2
- name: 光源
  pos: [59, 36]
  color: '#e8f2ff'
  intensity: 1.1
objects:
- id: bed
  name: 单人床
  spot: 卧室
  material: 布艺软包
  bbox: [5, 82, 57, 18]
  depth: 3.23
  clipped: 下缘越出
- id: w1
  name: 窗
  bbox: [65, 29, 33, 59]
  depth: 3.01
  kind: opening
  desc: 卧室旧窗，清晨天光透进，窗帘半拉
- id: desk
  name: 旧电脑桌
  spot: 卧室
  material: 原木
  bbox: [95, 90, 5, 10]
  depth: 2.81
  clipped: 右下缘越出
deco: 凌乱未叠的深色薄被与皱枕；半拉的旧素色窗帘缝漏进条状晨光；床头小板凳上充电中的手机与半杯白水；斑驳灰绿墙面贴着卷边褪色的游戏海报；床脚搭着换下的家居T恤
vibe: 夏初清晨的浅白晨光透进狭小卧室，刚醒时的静意中带着微凉的晴日气息
time_of_day: 清晨

油画风格，大色块平涂，忽略细节，冷色调，明亮通透，手绘厚涂质感，游戏美术，无角色，图面无描述性文字。
