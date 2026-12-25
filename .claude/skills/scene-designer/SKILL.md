---
name: scene-designer
description: |
  推进 Scene 图节点（Location 粒度入口）：occurs_at 事件归组到机位 Scene、Spot 空间细分推理（zone 够用性，歧义点 AskUserQuestion 由用户敲定）、空间脚本（Location 平面图 svg 与 Spot 脚本，原生 bpy 经登记层，出图走 Blender 链）维护。
  在需要为某地点创建/追加场景视觉设定、推进已有 spot 流程、或为 Location 上未归组的事件做子空间细分时使用。spot 名/ID 直推兼容（经 part_of 定位所属 Location 后走全流程）。
argument-hint: <location_id 或 Location 名（兼容 spot_id/spot 名）>
arguments:
  - location
allowed-tools: Read, Bash, Write, Edit, AskUserQuestion
---

> **级联说明**：realizes/anchored_at 边 sync 恒 false——Location/Spot 属性变更不级联作废 Scene。Scene 自身仍是 SceneLayer 的 has_layer(sync=true) 上游：Scene 属性被编辑时 SceneLayer 照常重置。`status=-1` 的 Scene 仍须重新生成并覆盖，禁止因属性已有值而跳过。

# 场景设计（Scene · Location 粒度入口）

为单个 Location 决定空间细分与视觉实现：叙事推导期 Event 只 `occurs_at → Location`（一跳），本 skill 是 **事件归组（anchored_at→Scene）与 Scene 的唯一写入点**——按 Location 上挂载的事件推理既有 spot 是否够用、不够再新增，归组时把事件直挂到该 zone 的目标机位 Scene（**归组即拍机位**；Spot 提供空间语义 name/kind/description 与 3D 布局锚 dsl_path，Scene 补视觉维度 scene_type/time_of_day/机位）并绑定 `realizes` 边（**Spot → Scene**）。新建场景写入内容后即 `status=1`（已完成，无审批），直接参与下游 SceneLayer 生产。

## 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| location | Location 节点 ID（snowflake Base62）或 Location 名；兼容传 spot ID/spot 名（全名 `八楼出租屋-卧室` / 短名 `卧室`，经 part_of 定位所属 Location） | 必传 |

## 流程（三段式：查状态 → 完成任务 → 保存结果）

> 本 skill 是 Scene 内容与 status、Spot/anchored_at 归组的唯一写入点，也是空间脚本的写入点。空间事实的真源有两层：**Location 的平面图**（`07_场景美术/<loc>/<loc>.svg`：楼层、房间、门窗，Spot 提供空间语义 name/kind/description 与 3D 布局锚 dsl_path）和**各 Spot 脚本**（`<spot>/<spot>.build.py`：原生 bpy 建的近场物件、灯、相机，经登记层 `scene_kit` 登记）；Scene 是 Spot 脚本里的一个相机。**写之前必读 [references/blend-build-v2.md](references/blend-build-v2.md)**（平面图画法、登记层接口、读数、自检循环）。所有地点都走这条链；[references/blend-build-v1.md](references/blend-build-v1.md) 是退役的旧总平面脚本口径，只作留档。出图由 scene-layer-designer 按脚本渲染、拼提示词、出图，本 skill 不出图。

### 1. 查询目标节点状态

通过 `${CLAUDE_SKILL_DIR}/../../scripts/cypher_exec.py` 完成定位与决策依据查询：

**1a. 定位 Location**（按优先级依次尝试，命中即止；spot 入参先解析为所属 Location）：

```cypher
// ① 按 Location ID
MATCH (l:Location {id: '<输入>'}) RETURN l.id AS loc_id, l.name AS loc_name, l.description AS loc_desc;
// ② 按 Location 名
MATCH (l:Location {name: '<输入>'}) RETURN l.id AS loc_id, l.name AS loc_name, l.description AS loc_desc;
// ③ spot 入参兜底：按 spot ID / 全名 / 短名后缀定位 spot，经 part_of 取所属 Location
MATCH (l:Location)-[:part_of]->(sp:Spot {id: '<输入>'}) RETURN l.id AS loc_id, l.name AS loc_name, l.description AS loc_desc;
MATCH (l:Location)-[:part_of]->(sp:Spot {name: '<输入>'}) RETURN l.id AS loc_id, l.name AS loc_name, l.description AS loc_desc;
MATCH (l:Location)-[:part_of]->(sp:Spot) WHERE sp.name ENDS WITH '-<输入>' RETURN l.id AS loc_id, l.name AS loc_name, l.description AS loc_desc;
```

**1b. Location + 事件 + 既有 Spot/Scene 覆盖**（三个决策查询）：

```cypher
// ①a Location 总览：事件量
MATCH (l:Location {id: '<loc_id>'})
OPTIONAL MATCH (e:Event)-[:occurs_at]->(l)
WITH l, count(DISTINCT e) AS evt_cnt
RETURN l.name AS loc_name, l.description AS loc_desc, evt_cnt;

// ①b 既有 Spot 及 Scene 覆盖（每行一个 spot；无 Spot 的 Location 返回空）
MATCH (l:Location {id: '<loc_id>'})-[:part_of]->(sp:Spot)
OPTIONAL MATCH (sp)-[:realizes]->(s:Scene)
WITH sp.id AS spot_id, sp.name AS spot_name, sp.kind AS kind, sp.dsl_path AS dsl_path,
     collect(DISTINCT coalesce(s.name, s.id)) AS scenes
RETURN spot_id, spot_name, kind, dsl_path, scenes;

// ② 未归组事件清单（归组对象；scene-design 未推进过的 Location 此处=全部事件。Event 无 description，事件内容不参与空间判断）
MATCH (e:Event)-[:occurs_at]->(l:Location {id: '<loc_id>'})
WHERE NOT EXISTS { MATCH (e)-[:refines]->(:SubEvent)-[:anchored_at]->(:Scene)<-[:realizes]-(:Spot)<-[:part_of]-(l) }
RETURN e.id AS event_id, e.title AS title, e.start_time AS start_time
ORDER BY e.start_time;

// ③ 既有 zone Spot 归组分布（「既有 spot 够用性」的量化依据）
MATCH (l:Location {id: '<loc_id>'})-[:part_of]->(sp:Spot)
OPTIONAL MATCH (e:Event)-[:refines]->(:SubEvent)-[:anchored_at]->(:Scene)<-[:realizes]-(sp)
WITH sp.id AS spot_id, sp.name AS spot, sp.kind AS kind, sp.dsl_path AS dsl_path,
     collect(DISTINCT e.title) AS titles
RETURN spot_id, spot, kind, dsl_path, size(titles) AS grouped_cnt, titles[..5] AS sample
ORDER BY grouped_cnt DESC;
```

**1c. 探测本 Location 各 Spot 的空间脚本**：1b 返回的各 `dsl_path`——以 `.build.py` 结尾 → 直接用该路径（Spot 已在这条链上）；为空 → 按 id 规则探测磁盘 `07_场景美术/<loc_id>/<spot_id>/<spot_id>.build.py`（目录名与文件名都是节点 id，图上 `n.id` 就是 hexid）。磁盘上已有脚本就必须复用（空间只建模一次）。以 `.yml` 结尾的是没迁移的旧链：停下，在汇报里写「Spot 未迁移」，不读不写 room.yml。脚本首行是 `# MIGRATED_FROM_ROOM_YML` 的，先按 v1 速查 §8 的补家具规程补完再往下走。

**1d. 探测本 Location 的平面图与其他 Spot 的脚本**：`ls 07_场景美术/<loc_id>/`。`<loc_id>.svg` 是布局真源：往里加区域、门窗，已有房间的布局没有新证据不动。目录里的 `<loc_id>.build.py` 是退役的旧总平面脚本，有 svg 后不再读，不要改。同目录的 `.yml` 是迁移前的留档，不作依据。

**1e. Location 不存在时**：与调用方确认后**只新建 Location**（不连带建 Spot——Spot 由本流程 2b 按事件证据决定；**无人值守时不新建**，只在汇报里报告）：

```cypher
MERGE (l:Location {name: '<Location名>'})
  ON CREATE SET l.id = '<snowflake>', l.description = '...';
```

### 2. 完成任务（决策）

**2a. Spot 够用性推理与事件归组**（对 1b② 的每个未归组事件 u；U 为空则直接跳到 2b 的 Scene 决策）：

> **无人值守时跳过本步**（由 Harness 推进器以无头会话拉起、系统提示词注明「无人值守」时）：事件归组与 Spot / Scene 的创建归 `event-stager`——未归组 / 未细化的事件只在汇报里列出，不归组、不新建 Spot / Scene；本 skill 只消化**已经存在**的 Scene 占位（补字段、维护 build 脚本、置 1）与既有的 SceneLayer / BgmTrack 节点。交互式直呼时下面的流程照旧。

1. **子空间证据抽取**：从 Location.description、既有 Spot 的 name / description 与 u 的 title 找空间线索词（「电脑桌前」「点餐台」「床铺」「厨房」）。事件在图上没有 description，演出拍的 description 属叙事层——都不作空间证据。
2. **证据明确命中唯一既有 zone**（线索词与该 zone 短名/`description` 语义同空间）→ **自动归组不打扰**，建 `anchored_at(u → 该 zone 拍定机位 Scene)`（归组即拍机位：优先复用既有 Scene，证据指向时段/版本差异才新建），detail 写证据词。判「命中」须引用三条旁证（汇报中列明）：① 语义重合；② 该 zone 已有 Scene（归组即达绿档，零出图成本）；③ 该 zone grouped_cnt 未过载（单 zone 事件叙事密度合理）。
3. **歧义点 → 停下问（AskUserQuestion 多选，有歧义就问）**：
   - **触发面**：① 证据可命中**多个**既有 zone；② 粒度歧义——拆新 zone vs 同 Spot 多 Scene（机位/时间窗版本）均可行；③ 证据不足/笼统，需拆 zone。
   - **候选构成**：按事件语义拟 1-3 个 zone 方案（含短名=Location 名的**整点 zone** 候选——整点建模、全 Location 一个 Spot；Other 由工具自动提供）。
   - **多选语义**（multiSelect=true）：可同时勾选多个拆 zone 方案——事件归入最贴切的 zone，其余选中 zone 建为**预留**（无归组事件 → 2b 判「暂不出图」不建 Scene，零出图成本）。
   - **提问纪律**：每题附推荐选项（首位 + Recommended）且**可归因**——理由标签 + 数据依据（如「零拆分成本」「为后续事件预留细分」），不许「我觉得」；facts 不问用户（候选 zone 方案、既有归组分布现查），只问取舍；同 Location 多事件同模式**聚合为一题**、单题列全实体；**一题一答**、依赖排序（用户选拆 zone → 追问 zone 名——name 是人读显示名，不锚定目录，无字符约束）。
4. **按敲定结果执行**：新增 zone Spot（命名 `<Location名>-<区域>`，kind='zone'，整点即区域段=Location 名）建 part_of + anchored_at（→拍定机位 Scene），或归入用户选定的既有 zone。无子空间证据的归组一律经 3 敲定，不做自动兜底。
5. **粒度铁律**：同一物理空间的叙事细分优先吸收为同 Spot 多 Scene（机位/时间窗版本），确需拆 zone Spot（≈新物理空间、新空间脚本）时才新建；「新建 zone 一张图起」vs「归组到既有 zone 零成本」作为取舍依据写进提问的推荐理由与汇报。

**2b. Scene 复用 / 新建**（按归组后的每个 Spot 决定）：

- **已有 Scene 已覆盖事件集与时间窗** → 复用（跳过，幂等）——复用判定看 Scene 的版本语义（时段/氛围字段）是否覆盖事件需求，禁止为已有覆盖重复建 Scene。
- **zone Spot 有归组事件** → 建 Scene realize 之（Spot 提供空间语义，Scene 只补视觉维度）。
- **zone Spot 无归组事件** → 记录「暂不出图」，不建 Scene（美术按需）。
- **整点 zone（短名=Location 名）有归组事件** → 建整点 Scene（name=Location 名），realize 该 zone。
- **时间窗版本**（更新设备前/后、有赛/空场等）→ 同一 Spot 下多个 Scene，版本语义写在 Scene 名与字段（时段/氛围），不另建 Spot。

**2c. 机位决策**（新建 Scene 时显式决定）：为每个新建 Scene 在 Spot 脚本里定一个相机——`viewpoint`（站 / 坐 / 躺）、`pos`、`look_at`、`fov`、`note`（站在哪、看什么）。机位即构图——「机位后退、家具沿墙、中下部留空」由相机数值保证，参考区间（眼高、俯仰、视平线、视场）见 [references/blend-build-v2.md](references/blend-build-v2.md) §5，越界的项是 WARN 读数，由你看图裁。**眼高跟着主角走**：要给人看的是床、沙发这类贴地的矮家具，用坐姿或躺姿，或者把俯仰加到 13° 上下，否则它们整个落在对话框后面。室内对话机位自门口斜看、视场 50–60。机位落在平面图上的位置用 `plan_cams.png` 看，构图用 `render_slots.png` 看（界面区叠在渲染图上）。

对需**新建**的 Scene，生成 snowflake id 并填写内容——**先 Read [Scene.md](../../../00_init/Schema/场景美术/Scene.md)**：字段全集、类型与写法以该文件字段表为准，不凭记忆写字段（时段自 Event.start_time 推导；vibe/deco 撰写纪律已在字段表说明列）。

**内容生成规则**：
1. 构图/光影/配色**不写字段**——构图由相机数值保证（2c），光影由 Spot 脚本的灯承载，配色归美术风格.md 全局风格。
2. 调性/陈设类字段的职责分工与撰写纪律以 [00_init/Schema/场景美术/](../../../00_init/Schema/场景美术/) 字段表说明列为准（撰写总则见 [Schema总览.md](../../../00_init/Schema总览.md)）。

**2d. 画平面图、写 Spot 脚本（空间事实的真源）**

> 平面图怎么画、Spot 脚本怎么写在 [references/blend-build-v2.md](references/blend-build-v2.md)（**写之前必读**）。Spot 脚本写原生 bpy，几何经 `scene_kit` 登记；墙、地板、天花、门扇由平面图生成，不手摆。room.yml 与旧总平面脚本（`blend_lib`，[references/blend-build-v1.md](references/blend-build-v1.md)）都是冻结的留档，不再写。

- **两层真源**：`07_场景美术/<loc_id>/<loc_id>.svg` 管布局（楼层、房间、门窗，多个楼层并排画在同一张图里）；`07_场景美术/<loc_id>/<spot_id>/<spot_id>.build.py` 管这个 Spot 的近场物件、楼梯、剪影卡与每个 Scene 的灯和相机。**挂靠单元 = Spot**：同一物理空间的叙事细分优先吸收为同 Spot 多 Scene（同一脚本里多一个相机），确需拆 zone Spot（新物理空间）时才新建脚本与房间。
- **首个 Spot 建模时一并画平面图**，之后往里加区域，已有房间的布局没有新证据不动。房间之间的空间关系只在平面图里写一次。室外场地画成 `data-kind="open"` 的区域；开放场景（游乐园、街道、草坪、市场…）在场地里用 `class="zone"` 的分区把布局圈出来——有脚本的设施按物件落位圈并写 `data-spot`，普通场所都有的地方圈成占位分区（见 v2 §2）。
- **复用（已存在）**：只追加新 Scene 的灯与相机；物件除非有新事件证据不动。
- **新写**：建模依据 = Spot.description + Location.description + Scene.deco 里登记的陈设 + 同 Location 已有脚本；**证据不足的物件不建几何、写进图 Scene.deco**（禁止硬猜）。只建不移动的固定大件；可移动小物与杂物堆不建几何，其表现写进 Scene.deco。
- **家具自己拼、名字写到种类**：单一形状用 `S.mesh` 加 `K.box` / `K.cylinder` / `K.sphere` 一行；多部件的（有腿有靠背的椅子、沙发、床）每件用几个同名网格拼，或用 bpy 的基础体拼好逐个 `K.register`。物件名与门窗名原样进提示词，写到种类——「电竞椅」不写「椅子」。**大件贴墙布置，房间正中不放挡视线大件**；高靠背的家具别挡住这一场的主角。
- 带迁移标记的脚本（首行 `# MIGRATED_FROM_ROOM_YML`）现在已不存在；再遇到时按 v1 速查 §8 的补家具规程处理。
- **Scene（机位）**：`K.camera(...)` 一个 Scene 一个相机，来自 2c 的决策；每个 Scene 一组灯 `K.lights(...)`，`tod` 用图上 `Scene.time_of_day`。
- **文字归图**：一切叙事文字只写图 Scene 节点（字段以段 3 Read 的 Schema 字段表为准，表外不加）；平面图和脚本只存空间事实，不存叙事文字；构图/光影/配色**无字段**（真源=平面图 + 脚本 + 美术风格.md）。

**2e. build → check → 看图自检循环**（写 / 改后必跑，上限 3 轮）：

```bash
D:/python/python.exe .claude/scripts/blend_run.py all --loc <loc_id>     # build → check → plan → render → prompt，不花钱
```

每轮看三样：`07_场景美术/<loc>/plan_cams.png`（机位落在哪、朝哪面墙）、要出图的机位的 `render_slots.png`、`CHECK_` 行。**`CHECK_ FAIL` 是执行类的错（相机跑不出来、没相机、渲染尺寸），必须修**。WARN 是线索，其中该动手的：对话线报了陈设里点到的东西，换眼高或俯仰；立绘安全区报的大件挡住了主角，挪家具；物件出房 / 悬空，挪回去；相机出房，挪机位。对每个机位写一句「过 / 改」的依据。按归属改：布局归 svg，物件、灯、相机归 Spot 脚本；改完对全部相机重跑。**上限 3 轮**，仍不过的机位挂起并列进汇报（机位、问题、试过什么）。规程见 v2 速查文档 §7。

**主审**（交互式直呼时）：把 `07_场景美术/<loc>/<loc>.png`（平面预览）、`plan_cams.png`、`preview.png` 与要出图的机位的 `render_slots.png` 交给用户看——布局对不对、构图、机位、立绘三槽是否安全、要给人看的东西在不在对话框和立绘的后面；用户点头才进段 3。用户的主审意见（「右边太挤」「卧室该在门厅左边」「视平线低了」）转成 svg 或脚本改动，重建后再看。无人值守时跳过主审，自己看完图、没有 FAIL 就往下走。

### 3. 保存结果

#### Spot 新建与事件归组（若段 2a 建了新 Spot / 归组了事件）

```cypher
// 新建 zone Spot（幂等；MERGE 锚 id——name 可改名不建重复节点；整点 zone 同型，区域段=Location 名）
MERGE (sp:Spot {id: '<snowflake_id>'})
  ON CREATE SET sp.name = '<Location名>-<区域>', sp.kind = 'zone', sp.description = '...';
MATCH (sp:Spot {id: '<snowflake_id>'}), (l:Location {id: '<loc_id>'})
MERGE (l)-[r:part_of]->(sp) ON CREATE SET r.sync = false;   // 方向 Location→Spot
// 事件归组（occurs_at→Location 恒保留不动；重指只删本 Location 范围旧 anchored_at——跨地点事件其他地点的归组不动）
// （旧 Scene 的 Location 归属经 realizes←Spot←part_of 链判定，与 1b② 未归组查询同构）
MATCH (e:Event {id: '<event_id>'})-[:refines]->(sub:SubEvent)
MATCH (sub)-[old:anchored_at]->(:Scene)<-[:realizes]-(sp0:Spot)<-[:part_of]-(l0:Location {id: '<loc_id>'})
DELETE old;
MATCH (e:Event {id: '<event_id>'})-[:refines]->(sub:SubEvent), (scn:Scene {id: '<scene_id>'})   // 归组即拍机位：目标 = 该 zone 拍定的 Scene；sub 本语句内绑定（变量不跨 ; 语句）
MERGE (sub)-[r:anchored_at]->(scn) ON CREATE SET r.detail = '<证据词>', r.sync = false;
```

#### Scene 写入（MERGE 节点 + realizes 边，status=1 已完成）

**字段名以 Schema 为准**：Read [Scene.md](../../../00_init/Schema/场景美术/Scene.md)——SET 字段清单对照该表生成，表外字段一律不写。

```cypher
MERGE (s:Scene {id: '<snowflake_id>'})
  ON CREATE SET s.status = 0;
MATCH (sp:Spot {id: '<spot_id>'}), (s:Scene {id: '<snowflake_id>'})
MERGE (sp)-[r:realizes]->(s) ON CREATE SET r.sync = false;
MATCH (s:Scene {id: '<snowflake_id>'})
SET s.name = '<Location名-区域>',
    s.scene_type = '...', s.time_of_day = '...',
    s.vibe = '...', s.deco = '...',
    s.status = 1;
// 构图/光影/配色无字段（真源=build 脚本 + 美术风格.md）。
// Spot 登记 dsl_path（单一真源：指向 Spot 的 build 脚本，以 .build.py 结尾走 Blender 链；目录名与文件名都是节点 id）
MATCH (sp:Spot {id: '<spot_id>'})
SET sp.dsl_path = '07_场景美术/<loc_id>/<spot_id>/<spot_id>.build.py';
```

> realizes 重建时先清后建（幂等——上方「事件归组」段删除语句同构改用 realizes 即可；Scene 节点不删，层链由 scene-layer-designer 管理）。

**status 写入**：新建场景创建即 `status = 1`（已完成，无审批）。

**指纹门**（改了已有 Spot 脚本的物件、门窗或相机时，段 3 一并做）：跑 `blend_run.py status --loc <loc_id>`，`FP_DIFF` 的机位是构图变了、批准失效——对图上 `SceneLayer.status` 还是 11 的置 -1 并在汇报里点名（重出图由 scene-layer-designer 做，人重新审）。只改灯光不动指纹，已批的不回审，成图要不要重出由人定。

```cypher
// 指纹门：构图变了的已批图层作废重做（只动 FP_DIFF 且 status = 11 的，逐个点名写）
MATCH (s:Scene {id: '<scene_id>'})-[:has_layer]->(sl:SceneLayer {layer_type: 'background'})
WHERE sl.status = 11
SET sl.status = -1;
```

**验收**：本 Location 所有 occurs_at 事件要么已有 anchored_at 归组、要么在汇报中显式列「暂不归组（原因）」；每个新建 Scene 恰好 1 条 realizes 入边；realize 整点 zone 的 Scene 必须是「整点 Scene」决策（name=Location 名）。**脚本验收**：`blend_run.py check` 没有 FAIL（3 轮自检修不好的机位逐个挂起并列进汇报）；脚本里的每个相机与图上 Scene 一一对应；源 Spot.dsl_path 已登记且以 `.build.py` 结尾（Scene 节点不持有 dsl_path）；Spot 脚本不带迁移标记。

最后汇总：Location 归组了哪些事件（新建 zone / 归入既有 zone）、复用了哪些已有 Scene、新建了哪些（status=1 已完成）、哪些 zone 暂不出图。

## 参考文档

- [场景美术 Schema](../../../00_init/Schema/场景美术/) — Location/Spot/Scene 节点字段、anchored_at/part_of/realizes 边、scene_type 与所需图层
- [平面图与登记层速查 v2](references/blend-build-v2.md) — svg 画法、`scene_kit` 接口、外壳规则、读数表、命令、自检循环（写之前必读）
- [build 脚本速查与契约 v1](references/blend-build-v1.md) — 没有 svg 的存量地点：`blend_lib`、相机契约、补家具规程
- [场景背景出图链_实施文档](../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md) — 规矩、设计、术语表
- [room.yml v3](references/room-yml-v3.md) — 冻结的旧链 DSL，只作留档
- [剧情 Schema](../../../00_init/Schema/剧情/) — Event 节点、occurs_at/involved 边
- [场景美术风格](../../../00_init/美术风格.md) — 渲染与色彩基调、提示词硬约束（风格收尾串）
