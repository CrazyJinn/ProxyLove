## 立绘（StandingIllustration）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

从立绘设计图拓展出的具体变体——不同表情、动作的单张立绘。每张独立节点。表情和动作参考角色的 LanguageStyle 生成。

| 字段 | 中文 | 类型 | 必填 | 说明 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 |
| prompt_path | 提示词文件 | string | 否 | 派生 prompt 文件相对路径 `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘/<stand_id>.md`（hexid 段；文件名=本节点 id） |
| image_path | 图片路径 | string | 否 | `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘/<stand_id>.png`（hexid 段；文件名=本节点 id——运行时立绘键 = hexid(stand_id)，与此同源） |
| variant_label | 变体 | string | 是 | 简短自由词（2~4 字，如 慵懒/玩味/挑眉/茫然）；情绪词/动作词；同 IllusDesign 下不重复，不设词表限制。**锚点固定写「平静」**（见下） |
| static | 锚点 | int | 否 | `1` = 这套着装的**锚点立绘**（见下方「锚点」一节）；缺省 / 0 = 普通表情变体。每套着装（IllusDesign）恰一个 |
| eye | 眼部 | string | 否 | 标签 |
| brow | 眉毛 | string | 否 | 标签 |
| mouth | 嘴部 | string | 否 | 标签 |
| head_angle | 头部角度 | string | 否 | 标签 |
| hand | 手部动作 | string | 否 | 标签 |
| foot | 脚部动作 | string | 否 | 标签 |
| vibe | 变体调性 | string | 否 | 该变体的情绪调性（1~2 句），供出图把握表情强度/朝向/张力；不写台词情境与剧情语境、着装（归 CostumeStyle）、参考图已有的持物（2026-11-13 自 description 更名；四问见 [Schema总览.md](../Schema总览.md)「属性撰写总则」）。锚点的 vibe 是固定值（建占位时写好） |
| status | 流程状态 | int | 否 | `0` |

**status 枚举**：`0` 待生成 → `10` 待审（图片完成即待审，单轮直推）→ `11` 批准

### 锚点（static=1）

每套「设计图版本 × 着装」（IllusDesign）恰一个的**平静站姿立绘**：角色穿这套衣服、正面、安静看着镜头的全身像，是这套着装所有立绘视频的首帧（`char-stand-video` 用它对齐合成；把锚点自己的 id 传给它就是首尾帧相同的一段 idle 视频）。

- **它消费同普通立绘**：选绘候选池、`uses` 边、manifest、chapter-publisher、运行时都不区分它——台词要选「平静」这个中性站姿是合法选择。
- **边**：`(:IllusDesign)-[:expands_to {sync:true}]->(锚点)`（与普通变体同款边；上游设计图属性变更时锚点随级联作废）。
- **占位建立**：event-stager 建着装占位时随 IllusDesign 占位一起建（最小启动集 `variant_label='平静'`/`static=1`/`status=0`，suggest_lint R6 守门）；`char-illus-designer` 出设计图时经 `standing_anchor.py ensure` 兜底补建/补齐固定姿势（vibe + 六个姿势标签一次写进节点，常量在该脚本里）。
- **出图**：`char-stand-designer`（与普通变体同流程；姿势照节点上的固定值组提示词），产物在正常立绘路径 `立绘/<hexid(锚点 id)>.png`。保存前多过一道机器判据（`standing_anchor.py submit`：1024×1536、人物占画高 ≥92%、透明、找得到眼睛、与同着装已批准立绘取景一致、不偏绿）。
- **审批**：dashboard 图片审，前提比普通变体严——上游 IllusDesign 已批准才可批锚点；驳回 → 0；重出走 `char-stand-designer`（resubmit 被禁）。
- **状态与判据的唯一口径**：`Asset/.claude/scripts/standing_anchor.py`（`check --illus` / `ensure` / `submit` / `reset`）。`char-stand-video` 开跑前用它做前置检查，要求锚点 `status=11`。

---
