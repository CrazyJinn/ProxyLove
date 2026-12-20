## 节（Section）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

编排容器 + 定稿态载体，**可先于章存在**：自由节 = 无 has_section 入边的 Section（创建时圈定 event 建 includes）；组章后为该章组成部分。节级产物为纯文件：定稿 `台词.ink`（本节点 `script_path` 指向，在本仓库 `25_剧本/ch<NN>/sec<MM>/`）。定稿来自成员事件的草稿——草稿不挂在节上，每个事件各有一份（`Event.draft_path`，在工作区 `Harness/` 的事件工坊或跑团草稿目录）与自己的草稿状态（`Event.status`）。事件草稿有两条互斥的车道（见 [Event.md](Event.md)）：**洗稿车道**（默认）成员事件是轻小说（status = 1），节定稿由 Harness 的洗稿器 ink-washer 从成员事件**已交**的轻小说洗出；**跑团车道**成员事件是跑团草稿，节定稿由本仓库的 chapter-dialoguer 从**已批**（11）的草稿按成员事件的 `start_time` 顺序打磨。节定稿是 run 无关的：成员事件全算，不按本周目的分支落子过滤。

| 字段 | 中文 | 类型 | 必填 | 说明 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 |
| section_no | 节序号 | int | 是 | `0`（组章后 = 章内从 0 起，排序权威 + 文件名 `<MM>` 来源；自由节期 = 全局递增占位，组章时重写） |
| title | 标题 | string | 是 | `酒店清晨` |
| script_path | 定稿路径 | string | 否 | `25_剧本/ch<NN>/sec<MM>/台词.ink`（编号目录：ch=chapter_no、sec=section_no 零填充；人读/人改定稿，ink 方言；确认与拆分均以它为准） |
| status | 定稿状态 | int | 否 | `0` |

> 节不存时间字段：取材=includes 物化成员、时间由成员事件推导。**成员事件的顺序一律用 `Event.start_time`**（`includes.order` 只是创建序，不是时间序——dashboard 建节与 event-stager 写入的 order 都不保证按时间）。

**status 枚举**（只管定稿；草稿状态在成员 Event 上）：`0` 待定稿（structurer/dashboard 建节直写；成员事件草稿全部到位后出定稿——洗稿车道由 Harness 推进器派发洗稿器，跑团车道由 plot-design 调 dialoguer 打磨）→ `10` 定稿待审（洗稿器 / dialoguer 产出直写；dialoguer 填充模式写回同置 10）→ `11` 已批（dashboard 批准；定稿编辑**保存即 11**——人工编辑免审）。`-1` 作废（素材 stale / 级联 / **人工驳回定稿** / **成员事件草稿被作废、驳回、撤回或换稿**）→ 洗稿器 / dialoguer 重新定稿恢复 `10`。合法值 `0/10/11/-1`；`=11` 是拆分/配音/环境音/立绘的唯一放行条件。`1` / `2`（跑团待消费 / 已消费）是退役值，由迁移一并归 `0`。

---
