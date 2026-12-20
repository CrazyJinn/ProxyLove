---
name: ink-washer
description: |
  洗稿器的入口说明（实现是工作区 Harness/ink-washer/ 下的独立工具，不依赖本仓库）。把一个节（Section）成员事件各一份的轻小说（Event.status = 1，draft_path 指的文件）按图上的骨架洗成一份节级 台词.ink：
  硬门禁（解析、块、说话人、舞台、分支契约）通过才落盘——写到本仓库的 25_剧本/ch<NN>/sec<MM>/台词.ink，并把 Section.status 0 / -1 置 10（定稿待审，人在 dashboard 审）。
  通常由 Harness 推进器派发或 dashboard 看板「洗稿」按钮直触；本 skill 供 plot-design 在用户直呼推进一个成员轻小说已齐的节时兜底调用。
  **agent 只拉起命令并转述 JSON，不自己写 ink**。在需要把某一节的轻小说洗成台词、看哪些节能洗、或洗稿器报错时使用。
argument-hint: <section_id>
arguments:
  - section_id
allowed-tools: Read, Bash
---

# 洗稿器（ink-washer）

> **不要自己写 ink。** ink 由 Harness 的洗稿器按骨架调模型洗出来、过硬门禁才落盘。本 skill 的职责只有三件：拉起命令、读它返回的 JSON、如实汇报。
> 它是工作区里与本仓库并列的独立工具：说明见 `../Harness/ink-washer/README.md`（相对本仓库根）。

## 0. 入场

- **单位是节**。成员事件的轻小说要全部已交（`Event.status = 1`），节在待定稿（`0` / `-1`）且已组章。
- 拒绝入场、门禁没过、让路各是什么意思、该做什么：见 Harness 的 `ink-washer/SKILL.md`。常见的四种——
  `novel_missing`（轻小说没到齐：回 dashboard 事件页出信封 / 交稿）、`envelope_stale`（信封过期——图在出信封之后变过：只指路，
  到 dashboard 事件页点「出信封」按新图重出、对照新信封核对轻小说，不要替人重出）、`novel_unconfirmed`（信封重出过、轻小说没重新交稿：
  只指路，人核对后重新交稿——原稿可用就事件页「原稿重新交稿」）、
  `gate_blocked`（洗了几遍仍有硬门禁问题，没有落盘：把留档目录给用户，不要自己改 ink 去凑门禁）。

## 1. 怎么跑

```bash
# 在本仓库根执行；python ≥ 3.10，图访问需 neo4j driver（Harness 下的脚本用 D:/python/python.exe）
R=../Harness/ink-washer/scripts/ink_runner.py

python $R status                                 # 节的清单：成员事件的轻小说到了几个、能不能洗
python $R wash --section <section_id> --dry-run   # 试洗：照常调模型，产物只落洗稿器的状态仓，不写本仓库、不写图
python $R wash --section <section_id>             # 洗：过硬门禁才落盘，Section 0 / -1 → 10 待审
python $R check --section <section_id>            # 对节现有的 ink 跑门禁（零 LLM）
```

- stdout 只有一个 JSON 对象，原样转述；过程日志走 stderr。一次洗稿通常一两分钟（调模型，可能重试几遍）。
- 退出码：0 完成（含 dry_run）/ 2 用法或配置 / 3 图库不可达 / 5 拒绝入场 / 6 门禁没过或写图后读回不对 / 7 已有洗稿在跑、限流或网络错误。
- **同一时刻只有一个洗稿在跑**；它占 1 路大模型额度（与编排会话共用套餐）。拿到 7 不要重试，等它结束。

## 2. 读结果

| 字段 | 含义 | 该做什么 |
|---|---|---|
| `outcome=published` | ink 已落盘（`ink_path`）、`Section.status` 已是 10 | 报 `stats`（几块、几句台词几句旁白）与 `autofixed_hides`（洗稿器按舞台回放自动补的下台行数）；转述 `placeholders`（哪几条选项的去向不在本节）与 `warnings`（软门禁：旁白超长、内心轨偏多之类）；提醒到 dashboard 定稿查看页批准或驳回 |
| `outcome=dry_run` | 试洗，产物在 `ink_path`（洗稿器状态仓） | 把路径给用户过目；满意再真洗 |
| `outcome=gate_blocked` | 洗了 `attempts` 遍仍有硬门禁问题，没有落盘、没有写图 | 逐条转述 `errors`，把 `run_dir` 给用户（里面有每一版的 ink、门禁结果、骨架与请求留档） |
| `outcome=refused` | 入场被拒 | 按 `reason` 指路（见上），原样转述 `detail` |
| `outcome=busy` / `error` | 已有洗稿在跑 / 配置、图库、模型端点问题 | 转述 `error`；`reason=status_changed` 是 ink 已落盘但图上没写成（洗的这一会儿里节的状态变了） |

## 3. 行为准则

- **不手写、不手改 ink 来过门禁**：硬门禁拦下的是结构问题，要么让洗稿器再洗一遍，要么是骨架 / 轻小说的问题（报给用户）。
- **不改图**：节的状态与 script_path 只由洗稿器写。批准、驳回在 dashboard。
- **重洗的前提**：节在 `10` / `11` 时洗稿器会拒绝——要重洗先由人在 dashboard 驳回。
- **通常不用本 skill**：成员轻小说齐的节由 Harness 推进器派发洗稿（或看板「洗稿」按钮）。plot-design 只在用户直呼推进这种节时调它兜底。
