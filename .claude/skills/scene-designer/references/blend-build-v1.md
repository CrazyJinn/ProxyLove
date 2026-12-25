# build 脚本速查与契约（v1：退役的旧总平面脚本，只作留档）

> 存量地点已全部由 `migrate_build_kit.py` 转成平面图 svg 加 `scene_kit` 的 Spot 脚本，这条路线不再使用；现行口径见 [blend-build-v2.md](blend-build-v2.md)。
> 下面表格里的 FAIL 都已降为 WARN（check 只报不拦，FAIL 只有执行类的错），补家具规程仅供读懂旧脚本。

> 写 build 脚本前必读。库是 [.claude/scripts/blend_lib.py](../../../../.claude/scripts/blend_lib.py)，规则与数值在同目录的 `blend_rules.py`；驱动是 `blend_run.py`。
> 规矩、设计、门禁清单与术语表见[实施文档](../../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md)（术语在第 12 章）。本文只讲怎么写、怎么跑、怎么读门禁。

## 1. 文件与路径

| 文件 | 管什么 | 路径 |
|---|---|---|
| Location 脚本 | 地面、房间摆放、走廊、门窗、地标 | `07_场景美术/<loc>/<loc>.build.py` |
| Spot 脚本 | 近场物件、剪影卡、每个 Scene 的灯与相机 | `07_场景美术/<loc>/<spot>/<spot>.build.py` |
| 各 Scene 的产物 | `render_slots.png`（主审看）、`prompt.md`、`background.png`、`background_slots.png`（轻审看） | `07_场景美术/<loc>/<spot>/<scene>/background/` |

- 目录名与文件名都是节点 id。图上 `n.id` 就是 hexid；拿不准先 `python .claude/scripts/snowflake_base62.py -x <id>`。
- Spot 的 `dsl_path` 登记 Spot 脚本的项目根相对路径，以 `.build.py` 结尾走这条链；Location 脚本由它所在目录推导。
- 脚本是数据加库函数调用，**不碰 bpy**，写脚本的 agent 不打开 Blender。
- 脚本是空间事实的唯一真源。改画面只有一条路：改脚本 → 重建 → 门禁 → 重渲 → 出图。不手改产物。
- 一个 Location 一个 blend，每次全量重建；各 Scene 共存在里面，渲染时按相机切换灯组与物件变体。

## 2. 坐标

- 脚本坐标同 room.yml：米；x 右、y 上、z 朝房间入口。`pos` 是物件中心（`cylinder` 是底面中心），`size` 是全尺寸 `(宽, 高, 深)`。
- Spot 坐标默认跟随所在房间，原点是房间地面中心。Location 总平面用 `at=(x, z)` 摆房间，`rot_z` 只支持 90° 的倍数。
- 房间 `size` 是室内净尺寸，墙、地板、天花贴在净尺寸之外；相邻两间的净尺寸之间留 0.2 m。
- `rot` 是绕竖直轴的角度（度），也可以给三轴 `(rx, ry, rz)`。组合家具 `rot=0` 时人面朝 +z。

## 3. Location 脚本：总平面

```python
import blend_lib as L
H = L.location("<loc_hexid>", name="<地点名>")
H.room("<spot_hexid>", "<房间名>", at=(0.0, 0.0), size=(3.6, 3.0), height=2.6, entry="z+",
       wall=("#d8d6d0", "漆"), floor=("#8a8078", "原木地板"))
H.door("inner_door", between=("<spot_a>", "<spot_b>"), at="<spot_a>.z-", pos=0.4, size=(0.85, 1.95), name="卧室内门")
H.window("w_bed", on="<spot_a>", side="z-", pos=0.0, size=(1.2, 1.3), sill=0.8, name="卧室旧窗")
```

| 函数 | 说明 |
|---|---|
| `H.room(key, name, at, size, height, wall, floor, ceiling, entry, shell, ground)` | `key` 是 Spot hexid；`size=(宽, 深)`；`entry` 是入口所在墙（`z+` `z-` `x+` `x-`）。外景用 `shell="open", ground=(高度, 颜色)`：只有一块地面，没有墙与天花 |
| `H.door(oid, between, at, pos, size, panel, name)` | `between` 两端都建模就是真开口，能从一间看到另一间；只到未建模区域（楼道、屋外）就放一扇闭合门扇。`at="<房间>.<墙>"`，`pos` 是沿墙坐标，`size=(宽, 高)` |
| `H.window(oid, on, side, pos, size, sill, name)` | 同上；`sill` 是窗台高 |
| `H.corridor(key, at, size, …)` | 走廊：没有入口墙的房间 |
| `H.landmark(lid, name, pos, color, size)` | 远景剪影卡，Location 坐标 |

房间之间的空间关系只在 Location 脚本里写一次，门两侧由同一个定义生成。Spot 脚本只写自己的内容与机位，不碰墙。

## 4. Spot 脚本：内容与机位

```python
import blend_lib as L
S = L.spot("<spot_hexid>", room="<spot_hexid>")
S.box("bed", "单人床", pos=(-1.3, 0.25, -0.5), size=(1.0, 0.5, 2.0), color="#3d4854", material="布艺")
S.chair("chair", "电竞椅", kind="gaming", pos=(1.12, 0.0, -0.5), rot=205, color="#2a2d33", accent="#c8322b")
S.stool("stool", "床头小板凳", pos=(-0.68, 0.0, -1.32), size=(0.34, 0.4, 0.32), material="原木")
S.silhouette("sky_night", "深夜窗外", pos=(0.0, 1.4, -1.8), size=(1.8, 2.0), color="#0d1420", glow=0.6)
S.lights("<scene_hexid>", tod="夜晚", points=[((1.15, 1.0, -1.1), "#bcd4f0", 1.6)], ambient=("#3a4450", 0.25))
S.camera("<scene_hexid>", "<Scene 名>", pos=(-0.75, 1.6, 1.38), look_at=(1.5, 1.15, -1.2), fov=60, note="站门口斜看电脑桌")
```

| 函数 | 说明 |
|---|---|
| `S.box(oid, name, pos, size, color, material, rot, scenes, glow)` | 盒子。床垫、箱子、台面、柜体这类块状的东西用它 |
| `S.cylinder(oid, name, pos, dia, h, …)` | 圆柱，`pos` 是底面中心 |
| `S.plane(oid, name, pos, size, rot, …)` | 贴墙薄板（海报、瓷砖带），`size=(宽, 高)` |
| `S.sphere(oid, name, pos, dia, …)` | 球 |
| `S.silhouette(oid, name, pos, size, color, rot, scenes, glow)` | 剪影卡：窗外天色、远景。`size=(宽, 高)` |
| `S.chair(oid, name, kind, pos, rot, color, accent, material, scenes, glow)` | 组合家具·椅子：`kind` 是 `gaming` 电竞椅、`office` 转椅、`dining` 四腿靠背椅。`pos` 是座面中心下方的地面点；`color` 是主色，`accent` 是撞色 |
| `S.stool(oid, name, pos, size, color, material, rot, scenes, glow)` | 组合家具·板凳，`pos` 是落地中心，`size=(宽, 高, 深)` |
| `S.lights(scene, tod, points, ambient, emission_boost)` | 每个 Scene 一组灯。`tod` 用图上 `Scene.time_of_day` 的四个值；`points` 每项 `(pos, 颜色, intensity)`；`ambient=(颜色, strength)` 是环境光 |
| `S.camera(scene, name, viewpoint, zone, pos, look_at, fov, note)` | 一个 Scene 一个相机。`fov` 是竖直视场 |

**物件的写法**

- **名字写到种类**：「电竞椅」「转椅」「木椅」不写「椅子」，「布艺沙发」不写「沙发或凳子」。名字原样进提示词的色块对照，写得含糊模型只能猜。
- **有腿、有靠背的东西用组合家具**。一块盒子或两块板拼的椅子、板凳，图生图照着描出来就是方墩。组合家具的部件同名，门禁按部件算投影框，提示词按名字合成一条。
- **只建固定大件**：每房间 5–12 件看得出的东西。可移动小物（杯子、书、外卖盒、线缆）不建几何，写进图上 `Scene.deco`。
- **大件贴墙布置**，房间正中不放挡视线的大件。高靠背的家具会挡住主角：先定这一场要给人看什么，再摆其余家具；挡住了就拉开、转个角度。
- **特征要放在机位看得到的那一面**：头枕、腰靠在椅子正面，机位在椅子背后时看不见。
- **同一 Spot 的 Scene 变体**：给物件传 `scenes={<scene hexid>, …}`，没传的对全部 Scene 可见。
- **材质词**挑一个词族里的词：金属、不锈钢、镀铬、镜面、玻璃、原木、木、皮革、布艺、布、毯、瓷砖、瓷、陶、石、花岗岩、混凝土、水泥、沥青、漆、塑、亚克力、发光。别的词门禁报「未映射材质」。
- **贴墙的薄板别压在门窗洞上**：洞是墙上真开的口，薄板浮在洞前就是一块悬空的色块。门禁不查这一条。
- **灯功率 = `intensity × 40` 瓦，环境光强度 = `strength × 2.5`**。室内一盏主灯 `intensity` 1–2；夜晚环境光 0.2–0.3，白天 0.3–0.5。外景的天色就是环境光的颜色。

## 5. 相机契约

| 项 | 规则 | 级别 |
|---|---|---|
| `viewpoint` | `standing` 站 / `seated` 坐 / `lying` 躺，必填 | FAIL |
| 眼高 | standing 1.55（1.40–1.70）；seated 1.15（1.00–1.30）；lying 0.8（0.50–1.00） | FAIL 越界 |
| 俯仰 | 0 到 −15°，水平到略向下 | FAIL 越界 |
| 视平线 | 画面高度的 20–52% | FAIL 越界 |
| `fov` | 20–120，竖直视场。对话机位 50–60 | FAIL |
| 位置 | 室内：在房内。外景不限 | FAIL |
| 站位 | `entry` 离入口墙 0.1–0.8 m；`reverse` 离入口对面的墙 0.1–0.8 m；`free` 不查。外景一律 `free` | FAIL |
| 门可见 | `zone=reverse` 时入口门在画内 | FAIL |
| 立绘平面 | 近于 1.7 m、高过 0.35 m 的物件不得落在画面横向 10–90% | FAIL，列 id |
| R1 / R2 / R3 立绘安全区 | 背景大件会不会和立绘穿插 | WARN |
| 偏航 | 超过 20° 须有 `note` | WARN |
| 槽后深差 | 左中右三槽的射线深度，最大减最小不超过 3 m（外景不查） | WARN |
| 穿开口视线 | 射线穿过门窗后落到没有几何的空间 | WARN |
| 文字与灯光一致 | 脚本的 `tod` 与图上 `Scene.time_of_day` 一致；夜晚没有 SUN | WARN |
| 未映射材质 | 材质词没有对应的词族 | WARN |
| 对话线 | 进提示词的物件不得整个在对话框后面（对话框盖住画面底部 23.4%） | WARN，列名字 |

**眼高跟着主角走。** 这一场要给人看的是贴地的矮家具（床、沙发、茶几）时，坐姿或躺姿往往比加大俯角自然：站姿眼高 1.55 m、俯仰 4°、物件的顶面比眼平线低出 18° 以上，整个物件就落在对话框后面。站姿机位把俯仰加到 13° 也可以，3 m 外 0.4 m 高的物件就整个在对话线以上。天花板在坐姿机位基本出画，是正常的。

**游戏里被立绘或对话框挡住的地方，不放这个机位要给人看的东西。** 立绘分左中右三槽，占画面横向 10–90%，顶边在画面高度 29% 上下；对话框盖住底部 23.4%。

## 6. 命令

在 `Asset` 根下跑。Windows 上用 `D:/python/python.exe`——PATH 上的 `python` 是 Dashboard 的虚拟环境，没有 requests、numpy、PIL；别的系统用带这几样的 `python3`。

```bash
D:/python/python.exe .claude/scripts/blend_run.py all --loc <loc_hexid>        # build → check → render → prompt，约 8 秒，不花钱
D:/python/python.exe .claude/scripts/blend_run.py check --loc <loc_hexid>      # 只组装与门禁
D:/python/python.exe .claude/scripts/blend_run.py status --loc <loc_hexid>     # 逐机位：门禁结论、指纹、参考图新旧、迁移标记
D:/python/python.exe .claude/scripts/blend_run.py view --loc <loc_hexid> --scene <scene_hexid>   # 在 Blender 界面里看 3D
D:/python/python.exe .claude/scripts/blend_run.py i2i --loc <loc_hexid> --scene <scene_hexid> --yes   # 付费出图，归 scene-layer-designer
```

- 换机器时 Blender 的路径写在项目根 `settings.json` 的 `blender_path`，或设环境变量 `BLENDER_EXE`。
- 出图那一步归 scene-layer-designer，写脚本的 agent 不跑；不带 `--yes` 只 dry-run。
- stdout 里大写前缀开头的行是给 agent 读的：`CHECK_SCENE`、`CHECK_ FAIL`、`CHECK_ WARN`、`CHECK_DONE`、`STATUS`、`MIGRATED_SPOT`。

## 7. 读门禁与自修循环

- **FAIL** 挡这个 Scene 出图，是确定性的错：相机契约、相机出房、立绘平面近件、reverse 时入口门不在画内。必须修。
- **WARN** 可以带着出图，由主审看渲染图裁。其中两条 agent 该动手：**对话线**报了陈设里点到的东西，就换眼高或俯仰；**立绘安全区**报的大件挡住了主角，就挪家具。其余 WARN 留给主审。
- **门禁按相机独立**：一个相机 FAIL 只挡它那一个 Scene。
- **自修循环**：读门禁输出 → 按归属改脚本 → 重建 → 复跑。墙、门窗、房间摆放归 Location 脚本；物件、灯、相机归 Spot 脚本。上限 5 轮，仍不过则这个 Scene 挂起并列进汇报。
- 全部相机共享几何：挪一件家具影响所有机位，所以每次改完都对全部相机重跑，不只看改过的那个。

## 8. 迁移标记与补家具

迁移工具转出来的脚本首行是 `# MIGRATED_FROM_ROOM_YML`（总平面脚本和 Spot 脚本都有）：房间、门窗、原有物件、机位、灯都在，窗外有天色卡。但有三样是机械转换给不了的，出图前先补：

1. **房间关系**。转换器把各房间沿 x 排成一排、互不连通，每间都有一扇闭合的入户门。按地点的描述与 Spot 名改成真实的布局：只有真正的入口（门厅、玄关、门口）保留入户门；房间挨着摆（净尺寸之间留 0.2 m），相通的地方用 `H.door(..., between=(甲, 乙), ...)` 做成真开口；多余的入户门删掉。外景没有门。
2. **物件**。旧 room.yml 只建了几件固定大件。读 `07_场景美术/<loc>/<loc>.scenes.json`（每个 Scene 的 vibe / deco / 时段）和挂在这几个 Scene 上的事件，按 deco、物件 desc 与 Spot 的 description 补固定大件：有腿、有靠背的用 `chair` / `stool`，沙发用几个同名部件（座面、靠背、扶手），其余用 `box` 等基本体；名字写到种类；一场戏的主角（要给人看的东西）要有几何。每个房间 5–12 件。杯子、书、手机这类可移动小物不建，留给 deco；贴地的地垫也不建——它一定在对话框后面，建了只会多一条改不掉的 WARN。
3. **机位**。逐个核：FAIL 逐条修；对话线 WARN 点到的陈设换眼高或俯仰，或挪家具；立绘安全区 WARN 的大件挡住主角就挪家具。`note` 里的「迁移自 room.yml」换成一句说明（站在哪、看什么）；偏航超过 20° 时 `note` 必须写。

图上有、脚本里没有的 Scene（状态 0 的占位机位）在这一步定机位与灯。它的 vibe / deco 若是空的，拟好写进汇报，由调用方写图——写脚本的 agent 不写图。

做完：

4. 跑 `all`，看 `07_场景美术/<loc>/preview.png`（全部机位的槽位图拼在一起），确认要给人看的东西不在对话框与立绘的后面。夜里太黑（渲染图亮度均值不到 0.1）就加一盏补光。
5. 删掉每份脚本首行的迁移标记，再跑 `status` 确认不再列 `MIGRATED_SPOT`、没有 FAIL。

## 9. 相关文档

- [实施文档](../../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md)：规矩（第 2 章）、流程与设计（第 3、4 章）、没验证的（第 9 章）、术语表（第 12 章）
- [room-yml-v3.md](room-yml-v3.md)：冻结的旧链 DSL，只作留档
- [美术风格.md](../../../../00_init/美术风格.md)：风格收尾串
- [场景美术 Schema](../../../../00_init/Schema/场景美术/)：Location、Spot、Scene、SceneLayer
