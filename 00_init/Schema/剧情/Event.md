## 事件（Event）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

最小粒度：某时某刻发生的某件事。一个事件 = 一个有明确时间点的具体动作或状态变化。

> **Event 记「发生」，Info 记「事实」**——需要在故事时间轴上被演出、直接推进剧情的事建 Event；故事内某个动作使之成立的事实建事件 Info（`establishes`）；在故事开始时为真的事实建固有 Info（`has_info` 宿主），不为它建成立事件（判定测试见 [Info.md](Info.md)）。

| 字段 | 中文 | 类型 | 必填 | 示例 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 |
| title | 标题 | string | 是 | `陆择加入星耀电竞`。一句话可独立成立的事实句（主谓宾）；检验：能否直接当「已发生的事」陈述出来 |
| start_time | 开始时间 | string(datetime) | 是 | `yyyy-MM-dd HH:mm:ss`（如 `2024-06-14 19:00:00`），**自时间锚点推算**（锚点见 [游戏概览.md](../游戏概览.md) 基本信息）；事件起点，字符串序即时间序（排序/时间窗查询一律用本字段），计算用 `datetime(e.start_time)` 现场转换 |
| end_time | 结束时间 | string(datetime) | 是 | 同 start_time 格式；点事件与 start_time 同值，跨时段事件填终止时刻（如 连麦复盘 19:30~23:00）。Event 恒为已发生事实，不使用哨兵值。**事件不跨天**：end_time 日期 = start_time 日期；长期/持续性事实不建 Event——在故事开始时为真的事实归固有 Info（`has_info`，判例：陈默长期做代练）、双边关系区间用 `relation` 边；前史事件只在真要演回忆（闪回）时才建，建则用**同日点事件** |
| description | 描述 | string | 否 | title 装不下的钉子细节 1~3 句（数字/物件/氛围摘句）；只记**行为与名义**（发生了什么、以什么名义/由头进行）；不复述 title、不写后果（后果是另一 Event + leads_to）、不写认知解读（归 Info——事实成立/知晓变化/意图误信的上移分流与承载二择一铁则见 [Info.md](Info.md) 分界契约：改 description 剥信息要素前先查 Info/Cognition 承接，两头不在=事实从图世界抹除）、**零时间措辞**——时序定位词（周X/周末/当晚/当天/次日/隔天/今晚/明晚/深夜等）与相对时长词（N 天后/N 天前）一律不写，时间唯一承载是 `start_time`/`end_time` 字段（「当初/首次/那天」类回指与序数属叙事内容，不算时间措辞）。正例：`陈念进门数落着塞满冰箱、炖上排骨汤；碗底压现金三千`、`陈念来电，从吃穿住唠到个人感情问题；末了以家庭聚餐为名约陈默出门吃饭`（名义=行为层合法入 description，实为相亲则上移 Info）；反例：`原文「清晨六点半」`（摘录注记）、`ink choice「跳下去」分支；与 E5 互斥`（拓扑注记——Choice/option 边的职责）、`林梦穿居家慵懒着装`（着装越界——appears_as 边的职责）、`自学四天后坐上面试桌`（时间措辞——改写为`自学一段时间后`或直接删） |
| type | 类型 | enum | 否 | `行动` |
| ending_kind | 结局类型 | enum | 否 | `BE` / `TE` / `HE` / `NE`（非结局留空） |
| condition | 条件判断 | string | 否 | 条件表达式（语法见下方「condition 条件表达式」）；空/缺省 = 无条件，主线默认可激活 |
| status | 草稿状态 | int | 否 | 跑团以事件为单位后的草稿态（枚举见下方「status 枚举」）；由跑团守护进程（tabletop-dialoguer）与 dashboard 审批写入——**叙事 skill 建事件时不写** |
| draft_path | 跑团草稿路径 | string | 否 | 相对 Harness 根（创作土壤根）：入节 `24_跑团草稿/ch<NN>/sec<MM>/[<分支签名>/]<事件hexid>/跑团草稿.md`，未入节 `24_跑团草稿/自由节/sec00/<事件hexid>/跑团草稿.md`；跑团守护进程发布草稿时写入，人工不填 |

**status 枚举**（草稿状态；2026-12-06 起跑团以事件为单位，草稿要人审）：

- 空（无 status）= **未入管线**：未细化（没有 SubEvent）的事件，或迁移前的存量——不进调度。
- `0` **待跑团** → 跑团守护进程按事件跑团、落盘草稿后直写 `10` → **草稿待审** → dashboard 审批中心批准 `11` → **已批**。
- `-1` **作废重跑**：dashboard 驳回（10→-1）/ 撤回已批（11→-1），或 chapter-dialoguer 指纹自检报 stale；下次运行跑团守护进程 / Harness 推进器时重跑并**覆盖**草稿（同 status=0 的处理）。**不做 sync 级联**——Event 的入边全是 `sync=false`，图级联本就触达不到；自动重置会破坏人工已批。
- 入管线判据 = 有 SubEvent（已细化）；分支事件另受周目落子门禁（`choice:` 条件未落子的支线不跑）。
- **草稿经人审（11）后才可供所在节的定稿使用**。事件被驳回 / 撤回时，含它的节若已有定稿（10 / 11）一并作废（节 → -1、其行 → -1）——「定稿只能用已批草稿」的逆否。
- 草稿不设「已出草稿、未送审」的中间态：落盘即待审，`2` 为保留值、不写。

**type 枚举**：
- `行动`：具体的物理行为，如跳江、转账、报警
- `交流`：对话、发帖、聊天记录等沟通行为
- `转折`：改变事态走向的关键节点
- `状态变化`：人物状态或关系状态的改变，如分手、确诊

**ending_kind 枚举**（结局事件标记，可选）：`BE` Bad Ending / `TE` True Ending / `HE` Happy Ending / `NE` Normal Ending。非结局事件不填。结局事件由下文 `Choice -[option {leads_to_ending:true}]-> Event` 指向。

**condition 条件表达式**（选填；空 = 无条件，主线默认可激活）：

值为一个字符串，表达「玩家选择史」上的布尔条件——本 Event 仅当条件求值为真才可激活。典型用途：分支汇合点的软门控（玩家做过某选择后，另一条线上的后续事件才解锁）。

```
condition := ε | expr
expr      := term ( "|" term )*
term      := factor ( "&" factor )*
factor    := "!" factor | atom
atom      := "choice:" choice_id "[" n "]"
           | "knows:" info_id
           | "knows:" char_id ":" info_id
choice_id := [0-9A-Za-z]+        （雪花 Base62）
info_id   := [0-9A-Za-z]+        （雪花 Base62）
char_id   := [0-9A-Za-z]+        （雪花 Base62）
n         := [1-9][0-9]*         （1 基正整数）
```

**求值口径**（condition 的两类原子）：

- `choice:` 对玩家选择史求值：跑团语境 = 本 run 绑定周目的已落子选择（branch_state，悬置拍当拍落——`choice:<id>[<n>]` 非本周目所落即假）；盘点/静态分析语境 = 给定支线假设。**挂 condition 的分支事件照常建 Info/认知**——图是 run 无关的，跑团端按周目过滤，跨支不泄漏。
- `knows:` 是**世界状态断言**（Event 上的硬触发，典型用途：角色因先前经历得知某事后才触发的特殊对话/事件变体）：`knows:<InfoId>` = 任一角色知道（持有指向该 Info 的有效认知，或为其宿主）；`knows:<CharId>:<InfoId>` = 指定角色知道。跑团端在拍调度时按事件时刻求值（查询侧不判）：判为假的事件对本 run 不入节——没发生就没拍。

- **原子**：`choice:<choice_id>[<n>]` —— 语义：「玩家在 Choice `<choice_id>` 选择了第 `n` 个选项」为真；`knows:<info_id>` / `knows:<char_id>:<info_id>` —— 世界状态断言（语义见上方求值口径）。
- **组合**：优先级 `!` > `&` > `|`，圆括号分组。例：`choice:RGj3o4sKsD[2] & !choice:RGcLQj1YBt[1]` = 「在 RGj3o4sKsD 选了第 2 项，且在 RGcLQj1YBt 没选第 1 项」。
- **选项序号 n 的定义**：该 Choice 全部出边 `option` 按 `label` 字典序（Unicode 升序）排列的 **1 基序号**。书写/校验时的可复现查询：
  ```cypher
  MATCH (c:Choice {id:'<choice_id>'})-[o:option]->(:Event)
  RETURN o.label ORDER BY o.label
  ```
- 注意：
  - **字典序 ≠ 叙事呈现顺序**。例：「三选一」三个选项 label 为 选林梦/选苏晓禾/选沈暮雪，字典序 林 < 沈 < 苏，故 `[1]`=选林梦、`[2]`=选沈暮雪、`[3]`=选苏晓禾。**写 condition 必须现查上表，不靠记忆**。
  - 同一 Choice 的 option.label **不得重复**（否则序号歧义）；改 label 等于改全部序号——凡被 condition 引用的 Choice，调整选项 label 前必须排查引用。
  - 求值输入 = 玩家选择史（运行时状态）；图上 option 边全集只提供序号基准，不承载「玩家实际选了什么」。
- **校验**（人工/工具自检，非法不落库）：choice_id 在图中存在；`n` ≤ 该 Choice 的 option 总数；括号配对；无空原子。
- Choice 节点与 presents/option 边定义见下文；condition 与 option 的分工（硬跳转 vs 软门控）见 option 边节。

---
