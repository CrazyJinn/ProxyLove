# 平面图与登记层速查（v2）

> 适用于所有地点。存量 29 个地点已由 `migrate_build_kit.py` 转成 svg 加 `scene_kit` 的 Spot 脚本（转换时逐地点和旧链对过账：物件、灯、相机、外壳）。
> 目录里留下的 `<loc>.build.py` 是退役的旧总平面脚本——有 svg 之后 `blend_build.py` 不再读它，不要改它，生成机验收后删除。旧口径见 [blend-build-v1.md](blend-build-v1.md)，只作留档。
> 解析与外壳算法在 [.claude/scripts/svg_plan.py](../../../../.claude/scripts/svg_plan.py)，登记层在 `scene_kit.py`，规则与数值在 `blend_rules.py`；驱动是 `blend_run.py`。
> 规矩与设计见[实施文档](../../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md)。本文只讲怎么画、怎么写、怎么跑、怎么读。

## 1. 文件与路径

| 文件 | 管什么 | 路径 |
|---|---|---|
| 平面图 | 布局真源：楼层、房间、区域名、门窗、Spot 归属 | `07_场景美术/<loc>/<loc>.svg` |
| Spot 脚本 | 近场物件、楼梯、剪影卡、每个 Scene 的灯与相机 | `07_场景美术/<loc>/<spot>/<spot>.build.py` |
| 平面预览 | 各层并排的平面图；叠了机位的是 `plan_cams.png` | `07_场景美术/<loc>/<loc>.png`、`plan_cams.png` |
| 各 Scene 的产物 | `render_slots.png`（主审看）、`prompt.md`、`background.png`、`background_slots.png`（轻审看） | `07_场景美术/<loc>/<spot>/<scene>/background/` |

- 目录名与文件名都是节点 id。图上 `n.id` 就是 hexid。
- Spot 的 `dsl_path` 登记 Spot 脚本的项目根相对路径，以 `.build.py` 结尾走这条链；平面图和 Location 由它所在目录推导。路径是约定，图上不加字段。
- 房间、门窗、楼层只在 svg 里写一次；墙、地板、天花由脚本生成，不手摆。改画面只有一条路：改 svg 或脚本 → 重建 → 看图 → 重渲 → 出图。不手改产物。
- 一个 Location 一个 blend，每次全量重建；各 Scene 共存在里面，渲染时按相机切换灯组与物件变体。

## 2. 平面图怎么画

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 9">
  <g id="plan">                                                    <!-- 手写层，单位米 -->
    <g class="floor" data-level="1" data-height="3.0" transform="translate(0.5,0.5)">
      <rect id="<spot_hexid>" class="room" data-spot="<spot_hexid>" data-height="3.0" x="0" y="0" width="6" height="8"/>
      <text class="label" x="3" y="4">客厅</text>
      <rect id="<spot_hexid>" class="room" data-spot="<spot_hexid>" x="6.2" y="0" width="5.8" height="8"/>
      <text class="label" x="9" y="4">门厅</text>
      <rect class="room stair" data-kind="stair" x="12.2" y="5" width="3" height="3"/>
      <text class="label" x="13.7" y="6.5">楼梯间</text>
      <line class="door" x1="6" y1="3" x2="6" y2="4"/>             <!-- 顺着墙画，落在两间之间的缝里 -->
      <line class="window" x1="1" y1="0" x2="3" y2="0" data-sill="0.9"/>
    </g>
    <g class="floor" data-level="2" data-height="2.8" transform="translate(16.5,0.5)">
      <rect class="room" data-spot="<spot_hexid>" x="0" y="0" width="12" height="8"/>
      <text class="label" x="6" y="4">卧室</text>
      <rect class="room stair" data-kind="stair" x="12.2" y="5" width="3" height="3"/>   <!-- 与一层楼梯间对位 -->
      <line class="door" x1="12" y1="6" x2="12" y2="7"/>           <!-- 通楼梯间 -->
    </g>
  </g>
  <g id="overlay"/>                                                <!-- 生成层，重建时覆盖，不手写 -->
</svg>
```

| 写什么 | 怎么写 |
|---|---|
| 一层 | `<g class="floor" data-level="1…" data-height="层高" transform="translate(x, y)">`。各层在图上并排摆开；房间坐标写在本层自己的坐标系里，不含 translate，所以上下层直接对位 |
| 房间 / 区域 | `rect.room` 或 `polygon.room`，**室内净范围**，只能横平竖直。`id` 写 Spot hexid（外壳零件用它命名），`data-spot` 是归属，`data-name` 或落在房间里的 `text.label` 是区域名 |
| 区域类型 | `data-kind`：`room`（默认）/ `stair` 楼梯间 / `corridor` 走廊 / `open` 室外场地（只有地面，四周各宽出 40 m） |
| 层高 | 楼层写 `data-height`；某间不同再写房间自己的 `data-height` |
| 颜色 | `data-wall` / `data-floor` / `data-ceiling`，值是 `#rrggbb` 或 `#rrggbb:材质词` |
| 室外场地 | `data-kind="open"` 的区域只有地面，四周各宽出 40 m；`data-ground` 是地面相对本层地面的高度（可为负） |
| 分区（开放场景） | 室外场地里的功能区域：`rect.zone` / `polygon.zone` / `circle.zone`（圆写 `cx cy r`）/ `polyline.zone`（轨道，写 `points`）。`data-name` 区域名、`data-type` 类型（下表）、`data-spot` = 归哪个 Spot 的脚本刻画（不写 = 只占位、不刻画）、`data-h` 体块高度（不写 = 平的地面色块）、`data-floor` 地面色。分区必须落在场地红线内；有体块的分区之间不能相压，平的分区可以被压。游乐园、街道、草坪这类开放场景靠分区把布局圈出来：有脚本的设施按物件落位圈，普通场所都有的地方（售票亭、卫生间、停车场…）圈成占位分区 |
| 分区类型 | 平的：`plaza` 广场 / `path` 步道 / `lawn` 草坪绿化 / `parking` 停车场 / `water` 水面 / `track` 轨道。有体块：`building` 建筑 / `booth` 售卖亭 / `service` 服务设施 / `gate` 闸机·出入口 / `ride` 游乐设施（这五类没写 `data-h` 按 3 m 出体块并报警） |
| 门扇 | 门外什么都没有的门放一扇闭合门扇，`data-panel` 写它的 `#rrggbb:材质词`（默认木门） |
| 门 | `line.door`，**顺着墙画**，落在两间之间的缝里或外墙线上。高 2.1，`data-height` 可改。两间都建模的是通道；门外是室外场地的是敞口；门外什么都没有的放一扇闭合门扇 |
| 窗 | `line.window`，同上。窗台 `data-sill`（默认 0.9），窗高 `data-height`（默认 1.3） |
| 楼梯间 | 上下两层各画一个、位置对齐：上层不铺地板（留洞），下层不铺天花；楼梯本身在 Spot 脚本里建 |

- 图纸上向右是 +x，**图面向上是 +z**（离入口近的一边画在上面）。单位米。
- 相邻两间之间留 0.2 m（墙厚 0.1，各出一面）；不是 0.2 会报警。
- 单层地点可以不写 `floor` 分组（按 1 层处理，会有一条提醒）。

**报警**（`svg_plan.py` 只报告，不拦；`blend_run.py build` 时以 `BUILD_PLAN WARN` 打出来）：

| 码 | 意思 |
|---|---|
| W01 | 房间重叠 |
| W02 / W03 / W04 / W05 | 门不在墙上 / 上层开门通向室外 / 窗不在墙上 / 窗在内墙上 |
| W06 / W07 / W08 | 房间没归属 Spot / Spot 没有房间（跑 check 时按图上的 Spot 对）/ Spot 跨楼层 |
| W09 / W10 | 楼层在图上叠在一起 / 楼层号不是 1…N |
| W11 / W12 / W13 / W14 | 不支持的 transform / 形状 / 数字或颜色写错 / 没有 floor 分组或标签不在房间里 |
| W16 / W17 / W18 / W19 | 外景没有敞开区域 / 墙不横平竖直 / 门窗不与墙平行 / 墙缝不是 0.2 |
| W20 / W21 / W22 | 分区超出场地红线（或没有场地可放）/ 有体块的分区相压或压在房间上 / 分区的 `data-spot` 在图上没有对应区域 |
| check：相机出场地 / 相机不在任何分区里 | 外景地点：机位站在红线外，或平面图有分区却没站在任何一块里（把机位挪进就近的分区，或圈一块） |

## 3. Spot 脚本：原生 bpy 加登记

```python
import bpy, scene_kit as K
S = K.spot("<spot_hexid>")                                   # 所在房间、楼层由平面图的 data-spot 决定
S.mesh("bed", "单人床", *K.box(2.0, 0.5, 1.0), pos=(1.2, 0.25, 6.5), color="#5a6a8a", material="布")
S.mesh("lamp", "台灯", *K.cylinder(0.18, 0.4), pos=(2.6, 0.5, 6.5), color="#c8b89a", material="瓷")
bpy.ops.mesh.primitive_cube_add(size=1, location=(3.0, S.z(0.4), 1.0))      # 原生 bpy 建的：直接用世界坐标
K.register(bpy.context.active_object, "书桌", oid="desk", color="#6b5236", material="原木")
K.camera("<spot_hexid>", "<scene_hexid>", "卧室-白天", pos=(0.8, 1.55, 7.0), look_at=(2.0, 1.2, 0.0), note="自门口向里")
K.lights("<spot_hexid>", "<scene_hexid>", "夜晚", points=[((2.0, 1.8, 3.0), "#ffe9c8", 0.8)], ambient=("#3a4450", 0.25))
```

| 接口 | 说明 |
|---|---|
| `K.spot(hexid)` | 绑定 Spot。`S.z(h)` 给出离地 h 米的世界 z；`S.base` 是本层地面高度 |
| `S.mesh(oid, name, verts, faces, pos, rot, color, material, scenes, glow)` | 用 `K.box(宽, 高, 深)` / `K.cylinder(直径, 高)` / `K.sphere(直径)` 的输出建一个网格并登记。`pos=(x, 离地高度, 图纸 y)` 是物件原点；`rot` 是绕竖直轴的角度，0 时物件面朝图纸上方 |
| `K.register(ob, name, oid, spot_id, material, color, scenes, glow, kind)` | 自己建好的网格：改名归位、写属性。给了 `material` 或 `color` 就套词族材质（颜色取物件色）；都不给保留物件自己的材质。`kind="far"` 是剪影卡 |
| `K.camera(spot, scene, name, pos, look_at, fov, viewpoint, note)` | 一个 Scene 一个相机。`fov` 是竖直视场；`pos` / `look_at` 同 `(x, 离地高度, 图纸 y)` |
| `K.lights(spot, scene, tod, points, ambient, emission_boost)` | 每个 Scene 一组灯。`tod` 用图上 `Scene.time_of_day`；`points` 每项 `(pos, 颜色, intensity)` |

- **坐标**：Blender 世界坐标就是平面图坐标（x 向右、y 是图纸的 y、z 是高度，楼层地面已经叠好）。kit 接口里的位置写成 `(x, 离地高度, 图纸 y)`。
- **只建近场的东西**：家具、楼梯、剪影卡、灯、相机。墙、地板、天花、外景地面、门扇都由平面图生成，不要重复建。
- **名字写到种类**：「电竞椅」不写「椅子」。名字原样进提示词的色块对照。一件家具由几个网格拼成时，每个网格都登记，`name` 相同。
- **只建固定大件**：每房间 5–12 件看得出的东西。可移动小物写进图上 `Scene.deco`。大件贴墙布置，房间正中不放挡视线的大件；特征放在机位看得到的那一面。
- **没登记的物件不存在**：不进提示词、不进指纹、check 的画内清单里也看不到。
- **材质词**挑词族里的词：金属、不锈钢、镀铬、镜面、玻璃、原木、木、皮革、布艺、布、毯、瓷砖、瓷、陶、石、花岗岩、混凝土、水泥、沥青、漆、塑、亚克力、发光。别的词 check 报「未映射材质」。
- **灯功率 = `intensity × 40` 瓦，环境光强度 = `strength × 2.5`**。室内一盏主灯 `intensity` 1–2；夜晚环境光 0.2–0.3，白天 0.3–0.5。
- **同一 Spot 的 Scene 变体**：给物件传 `scenes={<scene hexid>, …}`，没传的对全部 Scene 可见。

## 4. 外壳是怎么来的

- 房间的多边形是室内净范围，墙贴在外面、厚 0.1 m，从地板之下立到层高；门窗处按洞分段，不用布尔。
- 每间自己的地板（厚 0.1，顶面在楼层地面高度）和天花。下面还有楼层的房间，天花整体下移 0.11 m，免得和上层地板的底面重叠。
- 楼梯间：上层不铺地板，下层不铺天花。
- 门：两间都建模 → 通道；门外是室外场地 → 敞口；其余 → 一扇闭合门扇。两间的墙没贴上时门洞下面补一块地面。
- 分区：平的铺一层地面色（比场地地面高 0.02 m，颜色 `data-floor` 或按类型默认）；写 `data-h` 的出方盒，圆出圆柱；折线（轨道）不出东西。体块是给远景和 i2i 当结构的占位，细节仍在 Spot 脚本里。

## 5. 读数与报警

合法性由你看图判断（第 7 节），check 只给线索。**FAIL 只有执行类的错**，其余都是 WARN。

| 级别 | 项 |
|---|---|
| FAIL | 相机跑不出来（脚本报错）；图上有这个 Scene、脚本里没有相机；渲染尺寸不是 1536×1024 |
| WARN · 相机 | `viewpoint` 缺省；眼高越出档位（站 1.40–1.70、坐 1.00–1.30、躺 0.50–1.00）；俯仰不在 0 到 −15°；视平线不在画面 20–52%；`fov` 不在 20–120；相机出房；偏航超过 20° 且无 `note` |
| WARN · 构图 | 立绘平面近于 1.7 m 的物件落在画面横向 10–90%；R1 / R2 / R3 立绘安全区；对话线（物件整个在对话框后面） |
| WARN · 物件与房间 | 物件出房 / 悬空 / 穿到上层 |
| WARN · 其他 | 槽射线落空或三槽深度差超过 3 m；穿开口视线落到没有几何的空间；没有灯组；`tod` 与图不一致；夜晚有 SUN；未映射材质 |

每相机的读数在 `CHECK_` 行和 `check.json` 的 `info` 里：视平线、俯仰、偏航（前向与背后那面墙的夹角）、光轴到墙的距离、焦面宽、三槽深度、画内 / 被遮挡 / 画外件数、出房 / 悬空 / 穿到上层的物件、压着对话框区的物件。

**眼高跟着主角走。** 要给人看的是贴地的矮家具（床、沙发、茶几）时，坐姿或躺姿往往比加大俯角自然。立绘分左中右三槽，占画面横向 10–90%；对话框盖住底部 23.4%。游戏里被立绘或对话框挡住的地方，不放这个机位要给人看的东西。

## 6. 命令

在 `Asset` 根下跑。Windows 上用 `D:/python/python.exe`；别的系统用带 requests、numpy、PIL 的 `python3`。

```bash
D:/python/python.exe .claude/scripts/blend_run.py all --loc <loc_hexid>        # build → check → plan → render → prompt，不花钱
D:/python/python.exe .claude/scripts/blend_run.py build,check,plan --loc <loc_hexid>   # 不渲染，只要读数和平面图叠机位
D:/python/python.exe .claude/scripts/blend_run.py status --loc <loc_hexid>     # 逐机位：门禁结论、指纹、参考图新旧、迁移标记
D:/python/python.exe .claude/scripts/blend_run.py view --loc <loc_hexid> --scene <scene_hexid>   # 在 Blender 界面里看 3D
D:/python/python.exe .claude/scripts/svg_plan.py <loc_hexid>                   # 不进 Blender：解析平面图、报警、出平面预览 <loc>.png
D:/python/python.exe .claude/scripts/svg_plan.py <loc_hexid> --fit-viewbox     # viewBox 改成刚好包住全部内容（只动这一个属性）；画完/挪完房间跑一次
D:/python/python.exe .claude/scripts/blend_run.py i2i --loc <loc_hexid> --scene <scene_hexid> --yes   # 付费出图，归 scene-layer-designer
```

- Blender 的路径写在项目根 `settings.json` 的 `blender_path`，或设环境变量 `BLENDER_EXE`。
- 看图不用进 Blender：dashboard 场景页签点开 Location / Spot / Scene 节点卡，卡里就是这张平面图（房间填色、门窗着色、区域名与尺寸，Spot/Scene 卡会红框所在房间），「新窗口打开」看整张。原图文件本身只有 rect/line 与 `data-*` 属性、没有样式，git 网页或编辑器里直接打开只是一堆黑块，属正常。
- stdout 里大写前缀开头的行是给 agent 读的：`BUILD_PLAN`、`PLAN_OK`、`CHECK_SCENE`、`CHECK_ WARN`、`CHECK_ FAIL`、`CHECK_DONE`、`STATUS`、`MIGRATED_SPOT`。

## 7. 自检循环：看图为主，上限 3 轮

每轮看三样：`plan_cams.png`（机位落在哪个房间、朝哪面墙）、每个机位的 `render_slots.png`、`CHECK_` 行的读数与 WARN。对每个机位给结论：

1. **过的**：说一句依据（要给人看的东西在画面哪、没被立绘和对话框挡住）。
2. **要改的**：说清问题在布局、物件还是机位，改哪里。布局归 svg，物件、灯、相机归 Spot 脚本。WARN 里该动手的几条：对话线报了陈设里点到的东西，换眼高或俯仰；立绘安全区报的大件挡住了主角，挪家具；物件出房 / 悬空，挪回房间里、落到地上；相机出房，挪机位。
3. 改完对**全部相机**重跑（相机共享几何，挪一件家具影响所有机位）。

上限 3 轮。仍不过的机位挂起，逐个列进汇报（机位、问题、已试过什么）。FAIL 必须修，它挡这个 Scene 出图。

## 8. 相关文档

- [blend-build-v1.md](blend-build-v1.md)：没有 svg 的存量地点走的旧总平面脚本（`blend_lib`）
- [实施文档](../../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md)：规矩、流程与设计、术语表
- [美术风格.md](../../../../00_init/美术风格.md)：风格收尾串
- [场景美术 Schema](../../../../00_init/Schema/场景美术/)：Location、Spot、Scene、SceneLayer
