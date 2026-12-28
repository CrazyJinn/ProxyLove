# 代恋 - 编排 Agent 流程图

> **本仓是数据仓**：`.claude/`（编排 agent / 生产 skill / 公用脚本）在同工作区的 **game-builder** 仓（Claude Code 在那边跑，经其 settings.json 的 `asset_root` 指回本仓读写产物）；本仓只有 Schema、剧情数据、美术、声音、剧本与 `99_game/`。下文的流程说明仍以 skill 为视角，路径一律以 game-builder 为准。

> **本文定位**：可视化 [.claude/agents/](../game-builder/.claude/agents/) 编排层 Agent（四链 `char-design` / `scene-design` / `plot-design` / `event-design`）与 [.claude/skills/](../game-builder/.claude/skills/) 叙事事件链 skill（`event-ideator` 共识提出 + `event-stager` 拆解定稿 + `suggest-consumer` 严检执行）的执行流程（[§3](#叙事事件生产流程五步)），统一用**时序图**表达。
> **现状**：`char-design` / `scene-design` / `plot-design` 三个编排 agent 已退役，人物 / 场景 / 节三链的派发归 Harness 推进器（[world_harness/pipeline-driver](../world_harness/pipeline-driver/README.md)：按轮次直调 skill，规则表是其唯一决策源）；本文对应它们的三段时序图保留为历史设计，只有 `event-design` 一段仍是现状。
>
> - **审批流程独立成节**（[§2](#2-审批流程)），不在各 Agent 时序图里展开——时序图只画"生产调度"主线，遇到待审就用 `⏸ 待审 → 批准` 一行带过并引用 §2。

---

## 目录

1. [四个 Agent 的共同铁律](#四个-agent-的共同铁律)
2. [审批流程](#2-审批流程)
3. [叙事事件生产流程（五步）](#叙事事件生产流程五步)
4. [char-design —— 角色美术 + 声音生产链](#char-design--角色美术--声音生产链)
5. [scene-design —— 场景美术生产链](#scene-design--场景美术生产链)
6. [plot-design —— 剧情创作生产链](#plot-design--剧情创作生产链)
7. [全部 Skill 功能概述](#全部-skill-功能概述)

---

## 四个 Agent 的共同铁律

> `char-design` / `scene-design` / `plot-design` / `event-design` 是四条生产链各自的**纯编排层**，骨架完全一致，差异只在"调度哪几个 skill / agent"。event-design 链是强交互链（skill 内含多轮问答与执行确认门）：其"只读查证"为文档存在性查证（非图 status），写图只经 suggest-consumer 的执行确认门、agent 不代答——其余铁律同样适用。

| 铁律 | 含义 |
|------|------|
| **纯分发，不亲自动手** | 入口决策只做：解析输入 → 只读查 status → 据 status 决策 → 用 `Skill` 工具加载生产 skill → 复查 → 汇报。**严禁**亲自写 Cypher 写入、亲自调生成脚本、绕过生产 skill 直调纯产出子 skill（`*-prompt-assembler` / `infra-image-generator`）。Skill 工具是扁平的——加载生产 skill 后在其三段式内执行（含按其指示调子 skill）是预期行为，不是越界。 |
| **只读查全量，禁止过滤 -1** | 开局一次查询拿到本地状态表。`-1`（作废重做）与 `0`（待生成）都是待办，**禁止**在 WHERE 加 `status >= 0` 把 `-1` 滤掉。 |
| **调度只看 status，不看产物文件** | 唯一判据是节点 `status` 是否到达该链最大门控。**禁止**因 `prompt_path`/`image_path`/`script_path` 已有值或磁盘文件已存在而跳过；`-1` 必须重生成并**覆盖**旧产物，重做时禁止读旧文件。 |
| **全量循环推进，禁止只推一个就停** | 枚举所有 `status < 10` 的待办逐个委派，直到全部到达终态、撞上审批阻塞（`10` 待 dashboard 批）、或撞上需用户决策的分歧点，才返回（plot-design 只按单节聚焦推进——目标节就绪即停，不做其他节的事情，不受此约束）。 |
| **Schema 变更须用户确认** | 图数据库 Schema 的任何增删改（节点/边/字段/边属性/枚举值/中文名）都是设计决策——单独列出变更项请用户裁定后再动，**非必要不加字段**。 |
| **审批阻塞** | 生产节点产物完成即入待审 `10`（VoiceDesign / Section（定稿审）/ LineAudio 由生产 skill 直写，无 submit 步）；批准 `11` 才允许下游推进；驳回归 `0`（Section 定稿驳回 → `-1` 走 dialoguer 重做）。审批由人工治理后台（独立项目 dailian-dashboard，gitee `crazyjinn/dailian-dashboard`）触发，**详见 [§2 审批流程](#2-审批流程)**。 |
| **复查就地在内存表更新** | 仅在 skill/agent 返回（发生一次写入）后，对**该被推进节点**复查一次；禁止每推一个就重查整张子图。 |
| **汇报逐节点交代** | 列出全部节点，逐个给 `status` + 本轮是否处理；未推进的说明原因；**禁止**把 `status=-1` 误报成"节点未创建"。 |

### status 语义（三链通用）

```
-1  作废重做（sync 级联重置后；看到 -1 必须重生成覆盖，禁止跳过）
 0  待处理 / 待生成
 1  已完成（数据节点；BgmTrack 中间态=描述已产出）
 2  归档态（BgmTrack：音频已归档）
10  待审（审批专属，等 dashboard）
11  批准（生产节点唯一"真正完成"值）
```

> 审批态与生产态数值隔开：生产用 `0/1/2`，审批专属 `10`/`11`。数据节点完成值 `1`（无审批）；生产节点完成值 `11`。**全图统一，无 label 专属值**。

---

## 2. 审批流程

> 所有**生产节点**（产出图片/剧本/章节结构的节点）完成后都要人工审批。审批态用 `10`（待审）/ `11`（批准），与生产态 `0/1/2` 隔开。本节是通用流程，各 Agent 时序图遇到待审均引用此处。

```mermaid
sequenceDiagram
    participant Skill as 生产 Skill
    participant Agent as 编排 Agent
    participant DB as Neo4j 图
    participant Dash as Dashboard 人工
    participant Down as 下游 Skill

    Skill->>DB: 产物完成，MERGE 写 status=10（待审）
    Skill-->>Agent: 返回 status=10
    Note over Agent,Down: ⏸ 审批阻塞：下游不可推进
    Dash->>Dash: 在 dashboard 审阅产物（图 / 剧本 / 章节结构）
    alt 批准
        Dash->>DB: status 10 → 11
        DB-->>Agent: status=11
        Note over Down: ✅ 解锁：下游可推进
        Down->>DB: 读上游=11，继续推进
    else 驳回
        Dash->>DB: status 10 → 0
        DB-->>Agent: status=0
        Note over Skill: 🔁 重做：skill 看到 0 / -1 重新生成并覆盖
        Skill->>DB: 重生成 → 再次写 10
    end
```

### 待审节点清单

| 节点 | 进入待审 | 批准解锁的下游 |
|------|---------|-----------------|
| DesignSheet | 图片完成 → 10 | IllusDesign |
| IllusDesign | 图片完成 → 10（同一次给这套着装 **ensure 锚点占位**：StandingIllustration `static=1`、`variant_label='平静'`，status=0 不出图） | StandingIllustration（选绘沿 SubEvent→appears_as→expands_to 取形象，只提需求、建占位；出图由 char-design 按角色推进——含锚点立绘） |
| StandingIllustration | 图片完成 → 10 | StandingVideo（立绘批准后由 char-stand-video 推进：首帧 = 该着装的锚点立绘，末帧 = 该立绘；调度方待定）；同时作为发布前置（质量确认） |
| StandingVideo | 绿底原视频完成 → 10（在 dashboard 看原视频批 / 驳） | 图上无下游；批准后由 `standing-video-finish` 抠像并装进 `99_game`（驳回 10→-1 回 `char-stand-video` 重出） |
| SceneLayer | 图片完成 → 10 | 无下游；作为发布前置 |
| VoiceDesign | 候选+试听落盘即写 `10`（无 submit 步；`candidates_path` 非空=候选待选，dashboard 试听「采用」固化 ref 后仍 10 走二审） | `11` → 节级配音（section-voice-publisher 要求 VoiceDesign=11） |
| Event（事件草稿；以事件为单位，两条互斥的车道） | 洗稿车道（默认）：`空` 未细化 → `0` 待写稿（细化入库时置：suggest-consumer 建 SubEvent 的语句一并写）→ 信封工具登记交稿后 `1` 轻小说已交 → 洗稿器洗出事件级 ink 后 `10` 待审 → 人工批准 `11`；作废重写 `1→-1`、驳回 / 撤回 `10` / `11→-1`（换新稿重新交稿后回 1；所在节已有的定稿一并作废）。跑团车道（可开关）：`0` 待跑团 → tabletop 守护进程落盘草稿后 `10` 草稿待审 → 人工批准 `11`；驳回 `10→-1` / 撤回 `11→-1` 重跑。草稿路径记在 `Event.draft_path` | 洗稿车道 `11`（事件级 ink 已批）/ 跑团车道 `11`（已批）→ 所在节的定稿 |
| Section（定稿态） | 定稿审：`0` 待定稿（成员事件草稿全部到位才能做：洗稿车道成员事件的事件级 ink 全 11、跑团车道全 11）→ 洗稿器 / dialoguer 产出 台词.ink 直写 `10` 定稿待审 → 人工批准 `11`；驳回 `10→-1`（洗稿车道由洗稿器重拼，跑团车道重走 dialoguer）；-1 亦来自成员事件草稿被作废/驳回/换稿/撤回、级联；**编辑保存即 11**（人工编辑免审） | `11`（已批）→ 节级拆分+配音 + 该节立绘推进 |
| LineAudio（逐句音频审） | 配音完成 → 行节点 `10`（section-voice-publisher 的 bind-graph 直写，不经 submit；**行级** status 只代表音频审批） | 全部行 `11` = 该节配音完成（派生判断，无节级批准按钮；全章各节产物就绪 + 立绘全 11 才发布） |

> Chapter **无 status**（结构审已取消，组章即结构就绪）；AppearanceStyle / LanguageStyle / CostumeStyle / Scene 等数据节点完成值 `1`，**无审批**。
> 产物各态独立——作废 / 驳回事件草稿（Event.status→-1，或洗稿车道上换了稿重新交；所在节的定稿若在 10 / 11 一并作废——定稿只能用当前这份草稿）、驳回定稿（Section.status→-1：洗稿车道由洗稿器重拼，跑团车道 plot-design 下轮重调 dialoguer 整篇重写；行不动）、驳回单句 LineAudio 行只重配该句；上游变更的作废走 sync 级联（见 §6）。定稿支持**人工微调回路**：直接编辑 台词.ink 改单句 →「保存并同步 LineAudio」**保存即 11**（人工编辑免审，不经审批；写文件 + 对齐进图，被改句置 0 重配、未变句按 text_sha1 保留审批结果，手改不丢）。

---

## 叙事事件生产流程（五步）

> **职责**：叙事事件从无到有的完整生产线——**① event-ideator 共识（启发新 Event + 叙事基础占位，多轮迭代产 `_共识.md`）→ ② event-stager 定稿（消化共识拆 SubEvent + 演出域占位，产 `_定稿.md`）→ ③ suggest-consumer 严检执行（产建议 JSON，**用户确认后执行写回**）→ ④ char-design / scene-design 消化占位产资产 → ⑤ 跑团与定稿（Harness 推进器按事件调 tabletop 守护进程 → 人审事件草稿 → plot-design 编排定稿 / 配音）**。①~③ 由 `event-design` agent 全链编排（亦可用户直触各 skill 跑单段）。
>
> **门控说明**：事件草稿与定稿**不等美术资产**（前驱只看叙事素材——信封工具与 tabletop 守护进程的结构校验报缺口），美术与写作并行推进；资产门控天然留在配音选绘（IllusDesign ≠ 11 报警跳过）与发布阶段，流程顺序靠占位节点（status=0 挂账，design 链入口查询天然圈到）+ 用户跑 design 链保证。**③ 执行写回前新事件不在图中**（共识→定稿全程文档接力，不经过图）——chapter-structurer 圈事件、出信封 / 跑团取材须在执行写回之后。

### 分工边界

| 环节 | 定位 | 产物通道 |
|------|------|---------|
| `event-ideator`（skill） | **需求提出层（发散）**——六模式启发（char→new→base 动机链 / char→new 质感 / base→new→base 间隙 / base→new 后果链 / new→base 因果回溯 / arc→new 故事线填充）+ 一次一问迭代到**共识显式确认**，产 Event + involved/occurs_at 边 + Character/Location 占位 + Info 与 establishes 边（随共识给成立承载事件）+ 认知条目（Cognition，知情者/偏差者）+ StoryArc 故事线（构建 I4 / 对账更新 description I5；存量补全同走此口：dashboard 体检页发现缺口 → 拿锚点跑本 skill） | `<日期>_<主题>_共识.md`（I1~I5）→ 默认交 event-stager 消化；纯 I 轮次交 suggest-consumer 直消 |
| `event-stager`（skill） | **需求细化层（收敛）**——双入口（共识文档 / 图中事件 id/title/时间窗），拆 SubEvent + 演出域占位物化（Spot 无 status 骨架；Scene/CostumeStyle/IllusDesign status=0 流水线起点），缺口不走文本留单而是图上占位自描述 | `<日期>_<主题>_定稿.md`（共识模式 I 域照抄+S 域追加 / 图模式纯 S）→ 交 suggest-consumer |
| `suggest-consumer`（skill） | **Schema 守门 + 执行层**——严检共识/定稿/补全文档（撰写契约+机器项+红线）、生成 snowflake id、组装建议 JSON（先节点后边、语句自包含、同文档指称绑定）、lint 全 PASS；**执行确认门**：用户明确同意后单事务执行写回 + 读回验证（dashboard 弹窗保留为人工备选，幂等共存） | 同名 `_建议.json` → 执行写回 / dashboard 人工采纳 |

### 时序图

```mermaid
sequenceDiagram
    actor U as 用户
    participant ED as event-design 编排Agent
    participant IDE as event-ideator skill
    participant STG as event-stager skill
    participant SC as suggest-consumer skill
    participant DB as Neo4j 图
    participant DA as Dashboard 人工
    participant CD as char-design 编排Agent
    participant SD as scene-design 编排Agent
    participant PD as plot-design 编排Agent

    rect rgb(235, 245, 255)
    Note over IDE,ED: ① event-ideator：六模式启发 + 多轮迭代 → 事件共识（一次一问附推荐，零图写入）
    U->>ED: 新想法（char + base event；或 arc 建线/对账）
    ED->>IDE: Skill event-ideator（入口四态分诊）
    IDE->>DB: 锚点关系查询（neighborhood.py：char×base 连通性/间接路径，或单锚一跳清单）<br/>+ 实体名录 / 待审建议防重
    Note over IDE: 推荐答案必须有图数据依据（人物设定/锚点关系，不凭空造戏）
    IDE-->>U: 候选批 + 评分对比表（人设契合/查图去重/戏剧价值/生产成本）
    loop 每个入选候选 × 决策维度（弧线贡献删除测试 / title / time / occurs_at / involved / 描述要点 / 因果）
        IDE-->>U: 一问（附推荐答案 + 理由标签）
        U->>IDE: 敲定 / 修改 / 放弃
    end
    Note over IDE: 三要素缺失实体 → Character/Location 占位提案（裸节点，无 status）<br/>共识成立确认（commit 前最后一问，必问）
    IDE-->>U: 共识落盘 02_剧情数据/<日期>_<主题>_共识.md（I1~I5；先占位后事件）
    ED->>U: 继续拆解演出？（推荐 → ② ／ 纯 I 轮次 → ③ 直消共识 ／ 暂停）
    end

    rect rgb(240, 255, 240)
    Note over STG,SC: ② event-stager：消化共识拆 SubEvent + 占位物化（逐 event 拍板；每批默认 3）
    U->>STG: event-stager <共识文档路径>（或图中事件 id/title/时间窗——存量细化，纯 S 域定稿）
    STG->>DB: preflight.py --consensus（只读）：I2 事件解析 + 既有 id 验图<br/>+ 占位收集（演出资源为零=预期态）+ 既有实体资源现状
    loop 每 Event 一题：完整方案整体拍板
        STG-->>U: N 个 sub + anchored_at/appears_as 目标（既有/占位/继承）+ 时间插值
        U->>STG: 拍板 / 改细节
    end
    Note over STG: sub.description 按 Schema 节拍级契约
    STG-->>U: 定稿落盘 <同日期同主题>_定稿.md（I 域照抄 + S 域追加）
    Note over ED,SC: ③ suggest-consumer：严检 + 组装 + 执行确认（同轮零停等连推，无人工审环节）
    SC->>DB: 严检机器项现查（枚举 / id 验图 / condition 换算 / 定稿I1/I2/I3 指称→id 映射）
    SC-->>U: 建议 JSON 落盘（先节点后边 I1→S1→I2→S2→S3/S4）+ lint 全 PASS + 跨条目依赖清单
    SC-->>U: 【执行确认门】是否直接执行写回图？（必停一问，agent 不代答）
    alt 用户明确同意
        SC->>DB: cypher_exec --multi 单事务执行（MERGE 幂等）+ 读回验证
        SC-->>U: 已写回：事件 N / SubEvent M / 占位 K——执行写回后方可分节推进
    else 暂缓（备选通道）
        U->>DA: /events 页「📥 补全建议」弹窗逐条人工采纳（与执行通道幂等共存）
        DA->>DB: 执行建议 cypher（MERGE 幂等，重复执行不建重复节点）
    end
    end

    rect rgb(255, 248, 240)
    Note over CD,SD: ④ 消化占位产资产（两链并行，各自完整生产链见 §4 / §5）
    CD->>DB: 入口查询圈占位（IllusDesign/CostumeStyle status=0；占位 Character 按缺外貌链结构判据圈定）
    SD->>DB: 入口查询圈 status=0 占位（Spot/Scene + 空间脚本细化）
    CD-->>U: IllusDesign → 10 待审 ⏸（见 §2 审批流程）
    SD-->>U: Scene → 1（无审批）/ SceneLayer → 10 待审 ⏸（见 §2 审批流程）
    end

    rect rgb(255, 240, 245)
    Note over PD,DB: ⑤ 事件草稿与定稿（不等美术资产——前驱只看叙事素材丰满度；以事件为单位，洗稿 / 跑团两条车道）
    U->>PD: Harness 推进器 run / plot-design section id（完整生产链见 §6）
    PD->>DB: 按 Event→refines→SubEvent→anchored_at/appears_as 取材（一个事件一份草稿：轻小说 / 跑团草稿；到位后才给所在的节定稿）
    Note over PD: 信封工具 / tabletop 守护进程报结构缺口 → 报缺口退出（用户跑 event-stager / event-ideator 补素材）<br/>选绘只提需求、建占位，立绘出图归 char-design（美术与写作并行，门控在发布）
    end
```

---

## char-design —— 角色美术 + 声音生产链

> **职责**：对角色进行基础设计，包括语言风格、声音、着装，以及立绘（锚点 + 表情变体——2026-12-03 起选绘只提需求、建占位，出图在这里完成，到待审为止；立绘视频由用户直触）。外貌不在这里设计——长相由设计图的参考照片决定，AppearanceStyle 的字段是用户的手工覆盖项（默认除身高外全空）。

### 节点 → Skill 映射

| 图节点 | Skill | Status 流程 | 审批 |
|--------|-------|------------|------|
| AppearanceStyle / LanguageStyle | char-concept-designer（AppearanceStyle 只建空节点 + 估身高，外貌字段由用户手工填；LanguageStyle 生成内容） | -1/0 → 1 | 无 |
| CostumeStyle | char-costume-designer | -1/0 → 1 | 无 |
| VoiceDesign | char-voice-design | -1/0→10→11 | ✅ |
| DesignSheet（首版/已有版本推进） | char-design-sheet `<char_id>` | -1/0→10→11 | ✅ |
| DesignSheet（增量版本，剪发等永久形象变更） | char-design-sheet `<char_id> <base_ds_id> <口述改动>`（图生图：参考版设计图为底，仅变更口述维度，保持同人物脸部一致） | 新建 →10→11 | ✅ |
| IllusDesign | char-illus-designer `<char_id> [design_sheet]` | -1/0→10→11 | ✅ |
| StandingIllustration（锚点 + 表情变体，含选绘提的需求占位） | char-stand-designer `<stand_id,…>`（前提：所属 IllusDesign=11；≥2 个 id 批量并发出图，每张 1 次付费出图） | -1/0→10→11 | ✅ |

> **设计图版本链（多版本形象）**：剧情永久外貌变更（如剪发）不改 AppearanceStyle、不改写旧版——以参考版 DesignSheet 为底**图生图新增版本**（`delta_notes` 口述变更 / `active_from` 生效锚点），下游为每 (DesignSheet, CostumeStyle) 组合各建一个 IllusDesign（产物按 ds_id 分目录）；选绘按 active_from 自动取「≤本节叙事位置的最新版本」。⚠️ 修正 `active_from`/`delta_notes` 用 cypher 直改——**勿走 dashboard 编辑器**（会 sync 级联作废该版本全部下游）。

> **外貌以参考照片为准**：设计图是参考照片图生图；AppearanceStyle 里**有值**的字段压过照片、没值的维度随照片（默认除身高外全空）。对设计图不满意 → 在 dashboard 编辑 AppearanceStyle（保存会沿 sync 边级联作废设计图）→ 重新触发 char-design 重出 → 满意后批准。**调整尽量在批准设计图之前做**：那时下游还没生成，只重出 1 张；批准之后再改，会作废该角色已出的立绘设计图与立绘。

### 时序图

```mermaid
sequenceDiagram
    actor U as 用户
    participant A as char-design 编排Agent
    participant DB as Neo4j 图
    participant S1 as char-concept-designer
    participant S2 as char-costume-designer
    participant SV as char-voice-design
    participant S3 as char-design-sheet
    participant S4 as char-illus-designer
    participant S5 as char-stand-designer

    U->>A: 角色名 / ID（如"陆择"）

    rect rgb(235, 245, 255)
    Note over A,DB: ① 解析 + 只读查全量状态
    A->>DB: MATCH (c:Character{name}) RETURN c.id
    A->>DB: 变长路径查全部美术+声音节点 status<br/>含 -1/0，禁止过滤（只读）；立绘另查明细（带上游 IllusDesign 的 status）
    DB-->>A: 本地状态表（含立绘）
    end

    rect rgb(240, 255, 240)
    Note over A,S5: ② 按依赖顺序逐节点整体委派 Skill
    A->>S1: Skill char-concept-designer char_id
    Note right of S1: 内部三段式：查→组装→MERGE 写 status
    S1-->>A: Appearance/Language → 1

    A->>S2: Skill char-costume-designer char_id
    S2-->>A: Costume → 1

    A->>SV: Skill char-voice-design char_id（与 costume 无依赖，可并列）
    Note right of SV: 读 LanguageStyle 生成 instruct + 统一长句 ref_text<br/>先落盘 3 候选 ref + 9 情绪试听（Qwen3 Base）再写图
    SV-->>A: VoiceDesign → 10 候选待选
    Note over A: ⏸ dashboard 逐候选试听「采用」（固化 ref，仍 10）<br/>→ 二审批准 11（见 §2 审批流程）

    A->>S3: Skill char-design-sheet char_id 2
    S3-->>A: DesignSheet → 10 待审
    Note over A: ⏸ 待审 → 批准 11（见 §2 审批流程）

    A->>S4: Skill char-illus-designer char_id 2
    S4-->>A: IllusDesign → 10 待审<br/>+ 该着装的锚点占位（平静立绘 static=1，status=0）
    Note over A: ⏸ 待审 → 批准 11（见 §2 审批流程）

    A->>S5: Skill char-stand-designer stand_id,…（上游 IllusDesign=11 之后；锚点 + 选绘提的表情变体占位——选绘只提需求，出图在这里完成）
    S5-->>A: StandingIllustration → 10 待审（批量并发，每张一次付费出图）
    Note over A: ⏸ 待审 → 批准 11（见 §2 审批流程）；立绘视频归用户直触
    end

    A-->>U: 逐节点汇报 status<br/>终点 StandingIllustration = 11
```

> **Skill 工具是扁平的**：加载 `char-design-sheet` / `char-illus-designer` 后在其三段式内执行（含调用子 skill `char-prompt-assembler` → `infra-image-generator`）——预期行为；status 由该 skill「保存结果」步统一写入。

---

## scene-design —— 场景美术 + BGM 生产链

> **职责**：对场景进行基础设计，包括整体氛围设计、背景图、BGM（BgmTrack 人工生成链：skill 产描述 → 用户外部工具生成 wav 归档）。**编排粒度 = spot**：agent 决定要推进的 spot（新建流程或推进已有流程），逐 spot 委派。

### 节点 → Skill 映射

| 图节点 | Skill | Status 流程 | 审批 |
|--------|-------|------------|------|
| Scene | scene-designer `<location_id 或 Location 名>`（Location 粒度入口，兼容 spot 直推） | -1/0 → 1 | 无 |
| SceneLayer | scene-layer-designer `<scene_id>` | -1/0→10→11 | ✅ |
| BgmTrack | bgm-designer（缺口兜底自建） | -1/0→1（描述产出）→2（用户放 wav 后检测） | 无 |

### 时序图

```mermaid
sequenceDiagram
    actor U as 用户
    participant A as scene-design 编排Agent
    participant DB as Neo4j 图
    participant Scene as scene-designer
    participant Layer as scene-layer-designer
    participant BGM as bgm-designer

    U->>A: spot 名/ID（如「卧室」）<br/>或地点名/ID（枚举其待办 spot）或无参（全图扫描）

    rect rgb(235, 245, 255)
    Note over A,DB: ① 解析入参（Location 三态）+ 只读查待办 Location
    A->>DB: Location.id → Location.name<br/>→ spot 入参经 part_of 解析（兼容）→ 无参全图扫描
    A->>DB: Location 待办判定查（occurs_at 事件量 + 未归组事件 + Scene/SceneLayer/BgmTrack status）<br/>含 -1/0，禁止过滤 + has_bgm 缺口排查（只读）
    DB-->>A: 待办 Location 清单（need_scene / ungrouped / 待重做 Scene / 缺层 / BGM 缺口）
    end

    rect rgb(240, 255, 240)
    Note over A,BGM: ② 逐 Location 按依赖顺序委派 Skill
    loop 每个待办 Location
        A->>Scene: Skill scene-designer location_id
        Note right of Scene: 定位 Location → 读 event-stager 建好的 Spot / Scene 占位<br/>（归组与 Spot 创建归 event-stager，本 skill 不做）<br/>→ 复用/补全 Scene 字段（用户点名加机位时新建）<br/>→ 写 build 脚本（blend_run.py all：组装、门禁、渲染）<br/>→ MERGE 写 status + Spot 登记 dsl_path
        Scene-->>A: Scene → 1

        A->>Layer: Skill scene-layer-designer scene_id
        Note right of Layer: Blender 链：blend_run.py 渲染参考图 + 脚本拼 prompt.md<br/>→ 图生图出 background.png<br/>（dsl_path 空的存量走 assembler 模式 A 自由文本）
        Layer-->>A: SceneLayer → 10 待审
        Note over A: ⏸ 待审 → 批准 11（见 §2 审批流程）

        A->>BGM: Skill bgm-designer scene 名（缺口或 -1/0）
        Note right of BGM: 无节点自行兜底建 BgmTrack(0)+has_bgm<br/>产音乐描述文字 → status=1
        BGM-->>A: 描述已产出（等用户外部生成 wav 归档 13_BGM/）
        Note over A,U: 🎵 用户动作阻塞：用户生成 wav 放入后<br/>再触发 bgm-designer 检测置 2（无审批）
    end
    end

    A-->>U: 按 spot 分组逐节点汇报 status
```

---

## plot-design —— 剧情创作生产链

> **唯一职责**：推进**单节**（section id）从已到位的事件草稿 → 定稿 → 拆分配音 → 选绘提需求（立绘出图归 char-design，plot-design 只核对汇报），到该节就绪为止。输入只认 section id（dashboard「推进此节」、Harness 推进器的无头会话或用户直呼；以标题指节时先查出唯一 id）。**无章级全量模式**——建章分节由用户直触 `chapter-structurer` 或 dashboard 人工编排，不经 plot-design；**跑团也不经 plot-design**（2026-12-06 起：事件草稿由 Harness 推进器按事件调 tabletop 守护进程，或用户直触，人在 dashboard 审）；BGM 走 scene-design，plot-design 不查不调；**发布不在职责内**——该节就绪即汇报退出，`chapter-publisher` 由用户直触。
>
> 创作链（节级）：事件草稿有两条互斥的车道——**洗稿车道（默认）**：Harness 的信封工具按事件出信封 → 外部写作 Agent 写轻小说、交稿（`Event.status=1`）→ Harness 的洗稿器 `ink-washer` 把每个事件的轻小说洗成事件级 台词.ink（`Event.status` 1 → 10，人在 dashboard 事件页批准 11）→ 不挂条件的成员事件的事件级 ink 全是 11 的节（挂条件的支线没批的先不写——节标 `branch_pruned`「裁剪预览」，发布链拒绝正式发布）由同一个洗稿器拼成节级 台词.ink（一份装下全部分支，不分周目；拼成基线、模型受控润色；写 sec.status=10 定稿待审）；**跑团车道（可开关）**：`tabletop-dialoguer` 按事件跑团（一个 Event 一份 跑团草稿.md，置 `Event.status=10` 草稿待审）→ 人工审事件草稿（dashboard 事件页批准 11 / 驳回 -1）→ `chapter-dialoguer`（台词.ink，从成员事件**已批**的草稿打磨，写 sec.status=10 定稿待审）。两条车道在定稿处汇合 → 人工定稿审（批准 11 / 驳回 -1） → `section-voice-publisher`（拆分进图 + 选绘 + 配音，行 10 待逐句审）→ 核对立绘需求（选绘只提需求、建占位；出图归 char-design，plot-design 不出图、只汇报）。**该节剧情侧就绪 = sec.status=11 ∧ 行全 11 ∧ say 行都有 uses 边；该节就绪 = 再加 本节 uses 立绘全 11**。

### 创作侧四阶段（对应 4 个 skill）

| 阶段 | Skill | 职责 |
|------|-------|------|
| ① 建章分节 | `chapter-structurer`（**用户直触**） | 建 Chapter + 分节建 Section + includes 边（节成员 = 事件物化，时间由成员推导）；零文件产出 |
| ② 事件轻小说（洗稿车道，默认） | Harness 的信封工具 `event-enveloper` + 外部写作 Agent（推进器批量出信封 / 登记交稿，或 dashboard 事件页出信封 / 交稿；**不经 plot-design**） | 信封 = 把事件的图料整理成给写作 Agent 的提示词（零 LLM）：这场戏演什么、谁在场、各自知道什么、一拍一拍必须演到什么。写作 Agent 据此写一篇轻小说，交回 `<事件id>.md`（信封里只写文件名、不写路径，可以在别的机器上写；整批的用信封工具 `export` / `import` 送收），落进工作区 `Harness/26_事件工坊/轻小说/<事件id>.md`（事件工坊按类型分文件夹、文件名就是事件 id：`信封/` + `轻小说/`）；信封工具登记交稿：Event.status 0 → 1、记 draft_path（它的唯一图写入；换稿时连带作废所在节定稿） |
| ②′ 事件跑团草稿（跑团车道，可开关） | `tabletop-dialoguer`（Harness 推进器按事件调度 / 用户直触，**不经 plot-design**） | 守护进程脚本跑团（`tabletop_runner.py run --event <id>`，实现在工作区 `Harness/tabletop-dialoguer/`、不依赖本仓库）：一次只演一个事件（骨架 / 静态包 / 认知编年史 / 共同经历，受限视角；同节前面的事件已发布的草稿作前情），角色出演与 DM 判定均为无状态 LLM 调用、journal 可断点续跑 → 产 **跑团草稿.md**（一个事件一份，落盘工作区 `Harness/24_跑团草稿/`；拍头 `【场景…｜block】` = 拓扑契约，头部取材指纹 --target tabletop）并置 Event.status 0 / -1 → 10、记 draft_path（唯一图写入）；草稿由人在 dashboard 审；结构缺口拒绝开跑 |
| ③ 节级定稿 | 洗稿车道：Harness 的洗稿器 `ink-washer` 两步——洗事件级 ink（推进器派发 / 事件页「洗 ink」直触）与拼节（推进器派发 / 看板「拼节」/ 入口 skill 直触；通常不经 plot-design 编排）；跑团车道：`chapter-dialoguer` | 洗稿器先按图上的骨架把每个事件的轻小说洗成**事件级 台词.ink**（块 = 拍的机位、说话人 = 在场人物与其灵魂、分支与 stitch 名定好；硬门禁通过才落盘，图写入 `Event.status` 1 → 10，人在事件页批准 11），再把成员事件**已批**的事件级 ink 拼成节级 **台词.ink**（一份装下全部分支，不分周目；去向 / 支线还没有已批 ink 的先不写——裁剪预览 `Section.branch_pruned`，发布链拒绝正式发布；基线零 LLM，模型只做受控润色、改动逐条报告；硬门禁通过才落盘），图写入 `SET sec.script_path + sec.status=10`。dialoguer：从成员事件**已批**的跑团草稿按发生顺序打磨台词（逐事件指纹自检，stale 则把该事件置 -1 撤回重跑）→ 产 **台词.ink**，图写入同上 |
| ④ 拆分+选绘+配音 | `section-voice-publisher` | 拆分对齐进图（幂等）→ LLM 逐句判 emotion / tts_text / 选立绘（portrait_binder 候选与建边 + 缺口占位 status=0——只提需求，出图归 char-design）→ Qwen3 逐句克隆 → 行 status=10 待逐句审；母带 = 行 `master_path`，不拷运行时副本 |

> **口径**：事件草稿的产出 / 到位由 `Event.status` 标记（洗稿车道 1 轻小说已交、10 事件级 ink 待审、11 已批；跑团车道 10 草稿待审 / 11 已批；一个事件一份，`Section` 的 1 / 2 已退役），新鲜度：洗稿器洗事件级 ink 前与拼节前校验信封（图在出信封之后变过的、重出后轻小说没重新交稿的不洗——Harness 推进器的报告点名，由人在 dashboard 事件页重出信封、核对轻小说后重新交稿，不自动重出、不自动作废）、dialoguer 自检指纹；成员事件草稿没全到位的节不定稿（没有存量小说 / 存量直连的兼容模式）；sec.status=11 才拆分配音；立绘 plot-design 不出图（归 char-design），行全 11 后只核对本节 uses 立绘、把未到 11 的按角色汇报；结构缺口（信封工具 / tabletop）报缺口退出，用户跑 `event-stager` / `event-ideator` 补全后重跑。

### 节点 → Skill 映射

| 图节点 | Skill | Status 流程 | 审批 |
|--------|-------|------------|------|
| Chapter | `chapter-structurer`（**用户直触**，不经 plot-design） | 无 status（组章即结构就绪，属性已从图删除） | — |
| Section（编排容器） | `chapter-structurer`（创建 status=0；**用户直触**）或 dashboard 人工编排直写；定稿态由洗稿器（拼节）或 dialoguer 写 | status 见下行 | — |
| Event.status（事件草稿） | `0`：suggest-consumer 细化入库时置（建 SubEvent 的语句一并写）；洗稿车道：Harness 的信封工具登记交稿（推进器批量 / dashboard 事件页）、洗稿器洗出事件级 ink（推进器 / 事件页「洗 ink」）；跑团车道：`tabletop-dialoguer`（推进器 / 用户直触）。**都不经 plot-design**；草稿为纯文件，路径记在 `Event.draft_path` | 洗稿车道：空 未细化 / 0 待写稿 / -1 作废重写 → 1 轻小说已交（信封工具登记时置位）→ 10 事件级 ink 待审（洗稿器洗出后置位）→ 11 已批（dashboard 批准）；换稿重新交、驳回 / 撤回事件级 ink，所在节定稿一并作废。跑团车道：0 待跑团 / -1 作废重跑 → 10 草稿待审（守护进程落盘草稿后置位）→ 11 已批（dashboard 批准）；驳回 10→-1、撤回 11→-1（所在节定稿一并作废）；新鲜度靠指纹（dialoguer 自检，stale 则 11→-1 撤回重跑） | 两条车道都有事件级审 ✅（10→11）：洗稿车道审事件级 ink，跑团车道审草稿 |
| Section.status（定稿态） | 洗稿器（洗稿车道）/ `chapter-dialoguer`（跑团车道）写 script_path+status=10；台词.ink 为纯文件产物 | 0 待定稿（成员事件草稿全到位才能做：洗稿车道成员事件的事件级 ink 全 11、跑团车道全 11）→10 定稿待审→11 已批（dashboard 批准/编辑保存即 11）；-1 作废（事件草稿被作废/驳回/撤回/换稿、级联、人工驳回）↔洗稿器 / dialoguer 重写回 10 | ✅（定稿审 10→11） |
| LineAudio（逐句台词行 ×N） | `section-voice-publisher`（拆分进图 + 配音） | say 行：-1/0→10→11；非音频行拆分即 11 | ✅（逐句审） |
| LineAudio（音频环境行 op=transition / bed_start） | `ambient-sfx-designer`（plot-design 单节聚焦在配音步之后编排） | sfx / bed 行：0→10→11 | ✅（逐句审） |
| StandingIllustration | 占位由 `section-voice-publisher` 选绘 apply 建（uses 边 + 缺口 status=0，只提需求）；出图归 `char-design`（char-stand-designer），plot-design 不推进 | 占位 0 →（char-design）10→11 | ✅ |
| BgmTrack | `bgm-designer`（**scene-design 编排**，plot-design 不查不调） | -1/0→1→2 | 无（手工放入文件夹即合格） |

> `chapter-publisher`（章级发布，不写节点 status）**不在此表**——由用户直接触发，不在 plot-design 职责内。

### 时序图

```mermaid
sequenceDiagram
    actor U as 用户
    participant A as plot-design 编排Agent
    participant DB as Neo4j 图
    participant DG as chapter-dialoguer
    participant SV as section-voice-publisher

    U->>A: section id（dashboard「推进此节」/ Harness 推进器 / 用户直呼）

    rect rgb(235, 245, 255)
    Note over A,DB: ① 解析 + 只读查该节状态（小节产生于 event 之后：<br/>建章分节由用户直触 structurer 或 dashboard 人工编排，不经 plot-design）
    A->>DB: MATCH (sec:Section{id}) + 所属章 + 行聚合(LineAudio)<br/>+ includes 的 Event 及其草稿状态 + uses/appears_as 的立绘（只读）
    DB-->>A: 本地状态表
    end

    rect rgb(255, 248, 240)
    Note over A,SV: ② 单节产物链：事件草稿（以事件为单位，Harness 的工具产出，不经 plot-design——洗稿车道：信封 → 轻小说 → Event.status=1 → 洗成事件级 ink → 10 → 人审 11；跑团车道：跑团 → 10 → 人审 11）<br/>→ 定稿（洗稿车道 ink-washer 拼节 / 跑团车道 dialoguer 打磨；写 Section.status=10 定稿待审）→ 人工定稿审（dashboard 批准 10→11，plot-design 停等）→ 拆分进图+配音 → 逐句音频审
    opt 成员事件草稿没全到位（未细化 / 没交轻小说 / 事件级 ink 没洗 / 没出跑团草稿 / 待审）
        A-->>U: 📋 指路后退出，不拉跑团、不出信封、不洗 ink、不替人批：未细化的走 event-design；<br/>没交轻小说的去 dashboard 事件页出信封 / 交稿（或 Harness 推进器 run 批量出信封）；事件级 ink 没洗的去事件页洗 ink（或推进器 run）；跑团草稿没出的交给推进器 run；待审的到 dashboard 事件页批 / 驳
    end
    opt 成员事件的事件级 ink 全 11（洗稿车道），且 sec.status = 0 / -1（待定稿）
        A->>DG: Skill ink-washer sec_id（Harness 的洗稿器拼节；通常由推进器派发，这里是兜底）
        Note right of DG: 校验信封新鲜度 → 把已批的事件级 ink 拼成基线（一份装下全部分支，没批的支线先不写）→ 模型受控润色（硬门禁：结构行不动 / 改动预算 / 既有方言门禁）→ 写 sec.status=10
        DG-->>A: 定稿待审（sec.status=10；人工在定稿查看页对照润色改动批准）
    end
    opt 成员事件草稿全 11 且没有事件级 ink（跑团车道），且 sec.status = 0 / -1（待定稿）
        A->>DG: Skill chapter-dialoguer sec_id
        Note right of DG: 逐事件指纹自检（stale → 该事件 11→-1 撤回，报告后停止）<br/>按事件发生顺序把已批草稿打磨成台词（场景块照拍头 block 契约、分支照图 Choice）→ 产 台词.ink，写 sec.status=10
        DG-->>A: 定稿待审（sec.status=10；人工微调走定稿编辑器保存即 11 免审）
    end
    opt sec.status = 10（定稿待人工审）
        Note over A,U: ⏸ 人工定稿审（dashboard 批准 10→11 / 驳回 10→-1 重做：洗稿车道重拼、跑团车道 dialoguer 重做）<br/>plot-design 停等该节，批准后重跑续推拆分配音
    end
    opt sec.status=11（定稿已批）且（无行 ∨ 行未全 11）
        A->>SV: Skill section-voice-publisher sec_id
        Note right of SV: 拆分对齐进图（幂等）→ 逐句判 emotion / tts_text / 选立绘建 uses 边 + 缺口占位（只提需求，出图归 char-design）<br/>→ Qwen3 克隆 + bind-graph 行 status=10（母带 15_声音/）
        SV-->>A: 待审行 status=10 逐句音频审
        Note over A: ⏸ 逐句音频审（行 10→11，节完成=全部行 11）→ 见 §2 审批流程
    end
    end

    rect rgb(255, 240, 245)
    Note over A,DB: ③ 核对立绘需求（行全 11 后；只汇报不推进——2026-12-03 起选绘只提需求、建占位，出图归 char-design；<br/>appears_as 枚举仅提示）
    opt ①里带回的 used_pending 非空（本节 uses 立绘有未到 11 的）
        A->>DB: 查这些立绘的归属（上游 IllusDesign.status + 角色，只读）
        DB-->>A: 按角色汇总的未就绪立绘清单
        Note over A: 汇报「立绘需求 N 个待 char-design 完成」<br/>上游 IllusDesign≠11 的一并标出（char-design 会先推进上游）
    end
    end

    opt 该节剧情侧就绪（sec.status=11 ∧ 行全 11 ∧ say 行都有 uses 边）
        Note over A,U: ✅ 剧情侧就绪——plot-design 到此为止；本节 uses 立绘全 11 才算该节就绪<br/>chapter-publisher 由用户直接触发（不经 plot-design），发布前先把立绘交 char-design 出齐
    end

    A-->>U: 汇报该节产物链<br/>草稿/定稿/配音/环境音 status + 本节 uses 立绘各 status（未到 11 的按角色汇总，交 char-design）+ 该节就绪状态
```

---

## 全部 Skill 功能概述

> 下表覆盖各生产链的全部 skill + 叙事层 + 基础设施。**纯产出层**（只产文件、不读写图、不写 status）单独标注。四个**编排 Agent**（`char-design` / `scene-design` / `plot-design` / `event-design`）不在此表——它们是调度者，调度的对象就是表里的 skill。

### 叙事层（创作输入 → 叙事图）

| Skill | 功能 | 主要产出 | 读写图 / 写 status |
|-------|------|---------|-------------------|
| event-ideator | 新事件与故事线需求提出（五步：锚点关系查询[`scripts/neighborhood.py`：char×base 连通性→间接路径/不连通判定，单锚退化一跳清单] → 六模式启发[动机链/质感/间隙/后果链/回溯/故事线填充] → 三要素细化 → 一次一问迭代敲定+共识显式确认 → 共识落盘；产 Event + involved/occurs_at 边 + Character/Location 占位（裸节点）+ Info 与 establishes 边[成立承载事件] + 认知条目[Cognition：知情者/偏差者] + StoryArc/comprises[I4 建线，I5 对账更新 description]） | `02_剧情数据/<日期>_<主题>_共识.md` | ✅（零图写入；交 event-stager 消化或纯 I 轮次交 suggest-consumer） |
| event-stager | 事件细化落地（四步：前置核验[`scripts/preflight.py` 双入口：`--consensus` 共识解析+既有 id 验图+占位收集 / 图内 selector 范围解析+入口核验；缺叙事基础实体报错停止不代建，占位实体演出资源为零是预期态] → 拆 SubEvent[对照 `references/微演出模式库.md` 十一种模式，按演出价值判据；description 按 SubEvent.md 节拍级契约] → 占位物化[Spot 无 status 骨架；Scene/CostumeStyle/IllusDesign status=0，命名照 `references/占位命名规范.md`] → 逐 event 拍板；每批交互默认 3 event） | `02_剧情数据/<日期>_<主题>_定稿.md`（共识模式 I 域照抄+S 域追加 / 图模式纯 S） | ✅（零图写入；交 suggest-consumer） |
| suggest-consumer | Schema 守门 + 执行（六步：读文档定来源[共识/定稿/补全三态] → 逐条目严检[撰写契约+机器项+按条目域红线；文档内指称解析] → snowflake id → 组装建议 JSON[先节点后边、语句自包含、混合定稿 I1→S1→I2→S2 依赖序] → 落盘+lint 全 PASS → **执行确认门**：用户明确同意后单事务执行写回+读回验证，不同意留 dashboard 人工通道） | 同名 `_建议.json` → 执行写回 | ✅（默认零图写入；明确同意后执行） |

### 角色美术 + 声音层（Character → IllusDesign / VoiceDesign）

| Skill | 阶段 | 功能 | 主要产出 | 读写图 / 写 status |
|-------|------|------|---------|-------------------|
| char-concept-designer | ① 概念 | 语言风格设计 + 外貌节点建档（只估身高，外貌字段由用户手工维护） | LanguageStyle 字段 + AppearanceStyle 空节点 | ✅ |
| char-costume-designer | ② 着装 | 着装设计 | CostumeStyle 字段 | ✅ |
| char-voice-design | ② 声音设计（与着装并列） | 角色基线音色多候选设计（instruct ≤60 字 + 统一长句 ref_text → 3 候选 ref + 每候选 3 情绪试听，dashboard 试听「采用」固化） | `14_声音设计/<char_id>/candidates/` + `ref.wav`（hexid 目录） | ✅ |
| bgm-designer | 场景 BGM（scene-design 编排，亦可用户直触） | 缺口自行兜底建 BgmTrack + 生成音乐描述文字给用户 → 用户外部工具手动产 wav 归档 `13_BGM/<bgm_id>/<bgm_id>.wav`（hexid 目录）→ 检测置 2（Scene-has_bgm->BgmTrack 1:1） | BgmTrack vibe/prompt + `13_BGM/<bgm_id>/<bgm_id>.md` 文档 + wav | ✅ |
| char-design-sheet | ③ 三视图 | 外貌底图设计（参考图图生图：dashboard 上传的真人参考照片为外貌基准，AppearanceStyle 有值的字段作用户的手工覆盖项压过照片、没值的维度随照片） | DesignSheet prompt + 图 | ✅ |
| char-illus-designer | ④ 立绘设计图（+ 锚点占位） | 着装适配立绘（图生图）；设计图保存后给这套着装**建锚点占位**（`standing_anchor.py ensure`：平静立绘 `static=1`、立绘视频的首帧——只建节点不出图）。认领 stager 建的 IllusDesign 占位不建重复节点；设计图重出时把锚点置 -1 跟着重出。每套着装 1 张付费出图（锚点图归 char-stand-designer） | IllusDesign prompt + 图 + 该着装的锚点占位节点 | ✅ |
| char-stand-designer | ⑤ 立绘（锚点 + 表情变体） | 表情/动作变体（图生图），stand_id 按需模式（变体需求由 section-voice-publisher 配音判断期选绘兜底建占位——选绘只提需求，vibe 含变体调性；锚点占位由 char-illus-designer 建）；2026-12-03 起由 char-design 按角色调度，到待审为止 | StandingIllustration prompt + 图 | ✅（char-design 调度） |
| char-stand-video | ⑤′ 立绘视频（生成） | 锚点 → 立绘的首尾帧视频（本机 ComfyUI + MiniMax H3；首帧是该着装的锚点立绘节点 `static=1`——图由 char-stand-designer 出、dashboard 批准（11 才能用），本 skill 只做前置检查、不出任何图）→ 原片自检（在绿底原片上量指标，人带着复查表去批）→ 复查，**到 status=10 为止**，入参立绘 id / 视频 id / 节 id（沿 uses 展开），调度方待定、目前用户直触 | StandingVideo prompt + 绿底原视频 + 原片（帧与视频不入 git） | ✅ |
| standing-video-finish | ⑤″ 立绘视频（批准之后） | dashboard 批准（10→11）之后：抠像（抠像出来的就是成品帧，不回贴、不替换首尾帧）→ 写 frames_path → 装进正式游戏的雪碧图与清单 → headless 自动检查；顺带把被驳回 / 作废的条目从游戏里下架；入参可选（视频 / 立绘 / 节 id，不给 = 全部），不审批、不改 status | 成品帧 + `99_game/` 立绘动画雪碧图与清单 | ✅（只写 frames_path） |
| char-prompt-assembler | 纯产出 | 组装角色提示词（四种模式：模式A/A-delta/B/C） | prompt 文件 | ❌ |

### 场景美术层（Location → SceneLayer）

| Skill | 阶段 | 功能 | 主要产出 | 读写图 / 写 status |
|-------|------|------|---------|-------------------|
| scene-designer | ① 场景（Location 粒度入口） | 定位 Location → 读 event-stager 建好的 Spot / Scene 占位（归组与 Spot 创建归 event-stager，本 skill 不做）→ 复用/补全 Scene 字段（用户点名加机位时新建）→ 写 build 脚本并读数自检（blend_run.py，至多 3 轮） | Scene 字段 + build 脚本 + Spot.dsl_path | ✅ |
| scene-layer-designer | ② 图层 | 场景图层（文生图/图生图） | SceneLayer prompt + 图 | ✅ |
| scene-prompt-assembler | 纯产出 | 组装场景提示词（模式 A 自由文本——服务 dsl_path 为空的存量；Blender 链的提示词由 blend_run.py 脚本拼出） | prompt 文件 | ❌ |

### 剧情层（Chapter + Section 产物链 → 运行时）

| Skill | 阶段 | 功能 | 主要产出 | 读写图 / 写 status |
|-------|------|------|---------|-------------------|
| chapter-structurer | ① 章级结构（**用户直触**，不经 plot-design） | 建 Chapter + 按情感弧分节建 Section（纯编排容器）+ 各节 `Section-includes->Event`（块 id=scene_id 由 tabletop 现场取用，structurer 不碰块） | Chapter + has_section + Section + includes 边 | ✅ |
| ink-washer | ③ 事件级 ink → 节级定稿（洗稿车道，默认；实现是工作区 `Harness/ink-washer/`，本仓库只有入口说明。信封与交稿在 Harness 的信封工具 / dashboard 事件页，本仓库没有对应 skill） | Harness 的洗稿器两步：按图上的骨架把一个事件的轻小说洗成**事件级 台词.ink**（硬门禁通过才落盘，`--dry-run` 可先看产物；`Event.status` 1 → 10，人在事件页批准）；把成员事件已批的事件级 ink 拼成节级 **台词.ink**（一份装下全部分支，不分周目；没批的选项 / 支线先不写、节标裁剪预览；模型受控润色、改动逐条报告）。plot-design 只在用户直呼推进时兜底调拼节；通常由 Harness 推进器派发或 dashboard 事件页「洗 ink」/ 看板「拼节」按钮直触 | 事件级：工作区 `Harness/26_事件工坊/ink/<事件hexid>.ink` + Event.status 1 → 10；节级：本仓库 `25_剧本/ch<NN>/sec<MM>/台词.ink` + Section 定稿态（0 / -1 → 10；`branch_pruned=true` 是裁剪预览；覆盖前备份旧 ink）；批准 / 驳回在 dashboard | ✅（事件级 ink 审与定稿审，都是 10→11） |
| tabletop-dialoguer | ②″ 事件跑团草稿（跑团车道，可开关；chapter-novelist 已软删 2026-11-20；以事件为单位） | 守护进程脚本跑团（工作区 `Harness/tabletop-dialoguer/` 的独立工具，不依赖本仓库）：一次只演一个事件（受限视角圈定：这个事件的 SubEvent + 相关角色认知集内的 Info[has_cognition→about，forms 锚≤拍时刻取最新；无 forms=前史认知] + 名下固有 Info[has_info]；同节前面的事件已发布的草稿作前情），角色出演与 DM 判定为无状态 LLM 调用、journal 可断点续跑 → 产 **跑团草稿.md**（一个事件一份；拍头 `【场景…｜block】`=拓扑契约 + 头部取材指纹 --target tabletop） | 工作区 `Harness/24_跑团草稿/ch<NN>/sec<MM>/[<分支签名>/]<事件hexid>/跑团草稿.md`（创作土壤归 Harness；路径记在 `Event.draft_path`）+ Event.status 0 / -1 → 10（唯一图写入）；由 Harness 推进器按事件调度或用户直触，不经 plot-design | ✅（事件草稿审 10→11） |
| chapter-dialoguer | ③ 节级定稿（跑团车道） | 从成员事件**已批**的跑团草稿按发生顺序打磨台词（逐事件指纹自检，stale 则把该事件置 -1 撤回重跑；已批的事件草稿是唯一创作土壤）→ 产人读 ink 方言 **台词.ink**（不写演出标注，立绘由配音期选绘判定）；图写入 `SET sec.script_path + sec.status=10` 定稿待审 | `25_剧本/ch<NN>/sec<MM>/台词.ink` + Section 定稿态 | — |
| section-voice-publisher | ④ 节级拆分+选绘+配音 | 定稿已批（Section.status=11）：拆分对齐进图（幂等）→ LLM 逐句判 emotion / tts_text / 选立绘（apply 建 uses 边，缺变体兜底建）→ Qwen3 逐句克隆 → bind-graph 行 status=10；母带即产物，运行时副本由发布期收录 | 图逐句行 + uses 选绘边 + 立绘缺口 + `15_声音/` 母带（master_path） | ✅ |
| ambient-sfx-designer | ⑤ 节级环境音 | 推进单节音频环境行（sfx 点状行走 Freesound CC0 实录检索、bed 音床行走 AudioFly 生成；候选直接 finalize 落母带并写图 ambient_track + status=10，试听在逐句审——驳回重做时 sfx 换检索词、bed 换 seed；不拷运行时副本——发布期按 status=11 收录） | `15_声音/` sfx / bed 母带 + `15_声音/sfx_raw/SOURCES.md` | ✅ |
| chapter-publisher | 章级发布（用户直接触发，不经 plot-design） | 全章各节产物就绪（各节 Section.status=11 ∧ 行全 11）时**从图投影**合并 + 立绘/背景/BGM/已批音频（voices+sfx，voice_bundler publish 按 status=11）到运行时 + 补 manifest.voices / chapter_packs | `99_game/` 资源 + manifest | ✅ |

### 基础设施 & 元工具

| 组件 | 功能 | 说明 |
|------|------|------|
| infra-image-generator | 读 prompt 调 OfoxAI API 出图（纯产出） | 文生图 / 图生图；不写图、不写 status |
| cypher_exec.py | 执行 Cypher（统一图读写入口） | 所有 skill 读写 Neo4j 的唯一脚本，支持 `-c`/`-f`/`--stdin`/`--multi`/`--json` |
| suggest_round.py | ~~建议 JSON 轮次推导（共享计数器）~~ 已停用留档 | 2026-11-17 起建议类文件名去轮次（`<日期>_<主题>_*`，同日同主题重跑覆盖），三个叙事 skill 不再引用；历史归档文件名仍含 round |
| `.claude/skills/section-voice-publisher/scripts/` | 声音链脚本组（收编进 skill） | script_splitter.py（台词.ink 拆分对齐进图：parse_ink + difflib 对齐 + 单事务写图）· voice_clone_runner.py（Qwen3 全家：候选/试听/ref + 逐句配音 publish，env/.venv-qwen）· voice_bundler.py（voice key 单一源 make_voice_key + tasks-from-graph/bind-graph + publish 发布期拷运行时）· paths.py（模型路径配置，读 settings.json）；char-voice-design / chapter-publisher 跨 skill 引用 |

---

## 项目文件夹结构

> 目录前缀的数字是**流水线阶段编号**（创作输入 `00_` → 叙事数据 `01_` → 剧情数据 `02_` → 美术 `06_/07_` → 声音 `13_/14_/15_` → 剧本 `25_` → 成品 `99_`），按编号即可判断某产物在链路中的位置。**id 锚定**：产物目录/文件名/运行时键一律用节点 id 的 **hexid**（`to_hexid(id)` 16 位小写 hex，`snowflake_base62.py`，与 Base62 互逆）——节点 name/title 改名零漂移，显示名查图。`.claude/`（skill / agent / 脚本）在 game-builder 仓，不在本仓；`env/` 是声音链隔离环境（gitignore）。人工治理后台不在本仓库（独立项目 dailian-dashboard，共享同一图数据库）。

```
代恋/
├── （.claude/ 不在本仓：agents / skills / scripts 在 ../game-builder/，见该仓 README）
│
├── .claude/                          # Claude Code 自动化层
│   ├── agents/                       # 编排 agent：char-design / scene-design / plot-design
│   ├── scripts/                      # 公用脚本：cypher_exec.py · snowflake_base62.py（-x hexid 转换）· 场景背景 Blender 链（blend_run.py 驱动 / blend_rules.py / svg_plan.py / scene_kit.py / blend_build.py / blend_check.py / blend_section.py / blend_render.py / prompt_i2i.py）· suggest_round.py · migrate_id_anchoring.py（一次性迁移）
│   └── skills/                       # 全部生产 skill（见 §7 全部 Skill 功能概述）
│
├── 00_init/                          # 创作输入 + Schema（唯一事实来源）
│   ├── Schema/                       # Neo4j Schema：四域目录（剧情/角色美术/场景美术/声音）——每节点一文件 + 各域 边.md
│   ├── Schema总览.md                 # 总纲：结构图 / ID 规则 / 属性撰写总则 / 边全表
│   └── migration/
│
├── 01_叙事数据/                      # 历史：初始建图离线产出
│   └── csv/                          # 实体/关系 CSV + import.cypher
│
├── 02_剧情数据/                      # 事件链文档接力（<日期>_<主题>_共识.md / _定稿.md / _建议.json）+ 历史 novelist 对账补全（_补全_草稿.md → _补全_建议.json）；历史归档文件名含 round<N>
│
├── 06_角色美术/                      # 角色美术产出（目录=图链路径 hexid 段：char→ds→costume→立绘）
│   └── <char_id>/                    # hexid(Character.id)
│       ├── 参考图.jpg                # Character.ref_image_path 锚定
│       └── <ds_id>/                  # hexid(DesignSheet.id)：prompt.md + 设计图.png（多版本各得独立目录）
│           └── <costume_id>/         # hexid(CostumeStyle.id)：prompt.md + 立绘设计图.png
│               ├── 立绘/             # StandingIllustration：<stand_id>.md + <stand_id>.png（运行时立绘键=hexid(stand_id)）
│               ├── 立绘/<hexid>.png|.md  # 表情变体 + 这套着装的锚点立绘（平静 · static=1，立绘视频的首帧；占位 char-illus-designer 建、图 char-stand-designer 出）
│               └── 立绘视频/          # StandingVideo：<video_id>/prompt.md（入库）+ video.mp4 + frames/（不入 git）；没有记录文件，也没有端点图；
                                    #   原片、端点图等中间产物在 .cache/char-stand-video/work/nodes/<video hexid>/（raw/ 与 endpoints/，不入 git）
│
├── 07_场景美术/                      # 场景美术产出（目录=hexid 段：location→spot→scene）；入库的只有平面图、Spot 脚本、各 Scene 的 prompt.md 与 background.png；
│                                     #   目录里没有状态文件，图层的状态在图上的 status
│   └── <location_id>/                # hexid(Location.id)
│       ├── <location_id>.svg          # 平面图，布局真源（楼层、房间、门窗、分区）
│       └── <spot_id>/                # hexid(Spot.id)
│           ├── <spot_id>.build.py     # Spot 脚本，空间事实真源（近场物件、每个 Scene 的灯与相机）
│           └── <scene_id>/           # hexid(Scene.id)（机位）
│               └── background/       # 图层目录：prompt.md + background.png 同层配对；render.png 是这张成图的参考图（不入库）
│
├── .tmp/                             # 临时文件（不入库）；scene-bg/<location_id>/ 是场景背景的工作目录：blend、图上文字事实的导出、读数（check.json）、
│                                     #   机位图 / 剖面图 / 渲染总览，每次运行重画，随时可删
│
├── 13_BGM/                           # BGM 产出（一轨一目录：<bgm_id>/<bgm_id>.md + <bgm_id>.wav；name 是显示名不锚定路径）
│
├── 14_声音设计/                      # char-voice-design 产出（<char_id>/candidates/ 多候选 ref + 情绪试听；采用后固化 <char_id>/ref.wav）
│
├── 15_声音/                          # TTS 逐句母带（<ch_hexid>/<block_hexid>/<行_hexid>.wav = 图行 master_path；requirements/ venv 锁文件；sfx_raw/ Freesound CC0 登记与素材）
│
├── 25_剧本/                          # 定稿产出（节级：洗稿器拼节〔洗稿车道〕或 dialoguer〔跑团车道〕出台词.ink；structurer 零文件产物）。事件草稿不在这里：轻小说与跑团草稿由 Harness 的工具落在工作区 Harness/26_事件工坊/、Harness/24_跑团草稿/
│   ├── ch<NN>/                       # NN=chapter_no：各 sec<MM>/（MM=section_no；台词.ink）
│   └── 自由节/sec<MM>/               # 未组章自由节
│
├── env/                              # 声音链环境（gitignore）：.venv-qwen（Qwen3-TTS）/ .venv-audiofly（AudioFly 声景）
│
└── 99_game/                          # Godot 4.3+ 游戏运行时（chapter-publisher 发布目标）
    ├── assets/                       # portraits / scenes / bgm / voices / sfx（发布期按 status=11 收录；文件名=hexid 键）
    │   └── portraits_anim/           # 立绘动画雪碧图（standing-video-finish 装进来的，不经 chapter-publisher）
    ├── data/chapters/                # 发布后的章节剧本 JSON（<hexid(chapter_id)>.json，ScriptInterpreter 消费）
    ├── data/portrait_anims.json      # 立绘动画清单（独立于 manifest.json；Game.gd 的立绘层 AnimPortraitLayer 读它）
    ├── scenes/                       # Godot 场景
    ├── scripts/                      # autoload / data / scenes / ui / util
    ├── tools/                        # validate_chapter.py（数据校验，无需 Godot）
    └── tests/
```
