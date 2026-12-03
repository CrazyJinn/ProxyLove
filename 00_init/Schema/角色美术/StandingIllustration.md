## 立绘（StandingIllustration）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

从立绘设计图拓展出的具体变体——不同表情、动作的单张立绘。每张独立节点。**2026-12-01 双提示词方案起，立绘是「动作完成后的那一帧」也是台词期间长时保持的姿态**：提示词按落定态编写（见 char-prompt-assembler 模式C 编写要点），朝向与动作档位落字段，英文动作规格落伴生文件。

| 字段 | 中文 | 类型 | 必填 | 说明 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 → hexid（2026-12-01 起 id 即 hexid） |
| prompt_path | 提示词文件 | string | 否 | 派生 prompt 文件相对路径 `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘/<stand_id>.md`（hexid 段；文件名=本节点 id）。**伴生动作规格** `立绘/<stand_id>.motion.md` 与之同目录（不入节点字段，路径按同 stem 推导） |
| image_path | 图片路径 | string | 否 | `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘/<stand_id>.png`（hexid 段；文件名=本节点 id——运行时立绘键 = stand_id，与此同源） |
| variant_label | 变体 | string | 是 | 简短自由词（2~4 字，如 慵懒/玩味/挑眉/茫然）；情绪词/动作词；同 IllusDesign 下不重复，不设词表限制。**锚点固定写「平静」**（仅显示名——锚点判据只看 static） |
| static | 锚点 | int | 否 | `1` = 这套着装的**锚点立绘**（见下方「锚点」一节）；缺省 / 0 = 普通表情变体。每套着装（IllusDesign）恰一个 |
| orientation | 身体朝向 | enum | 是 | `front` / `three-quarter` / `side` / `back`——身体面对镜头的朝向，与立绘 md 主体段朝向描述一致；出图时由 char-stand-designer 随 `status=10` 写入（motion_spec 校验与 end_pose 文本比对） |
| motion_tier | 动作档位 | enum | 是 | `S` / `M` / `L`——S 小情绪单部位变化 / M 中等情绪 2~3 部位 / L 强情绪或举手大跨步等大动作；同上由组装产出、出图时写入 |
| frames | 视频帧数 | int | 是 | 由档位派生（motion_spec.frames_of）：S=39 / M=39 / L=73 / L+保持尾巴=90（2026-12-01 试点对比后 S 定 39）；脚本计算，LLM 不手填。视频生成侧硬用此值 |
| vibe | 变体调性 | string | 否 | 该变体的情绪调性（1~2 句），供出图把握表情强度与落定姿态，也是选绘判断贴切与否的依据（按 vibe 的语义与台词对照）；不写台词情境与剧情语境、着装（归 CostumeStyle）、参考图已有的持物、朝向与幅度（归 orientation / motion_tier）。锚点的 vibe 是固定值（建占位时写好） |
| status | 流程状态 | int | 否 | `0` |

**status 枚举**：`0` 待生成 → `10` 待审（图片完成即待审，单轮直推）→ `11` 批准

**变体额度**：每套着装（IllusDesign）下非锚点变体的数量上限按所属 Character 的 `priority` 分档（表见 [Character.md](Character.md) 的 priority 六级表；未评级按 P2）。上限只在选绘兜底建新变体时校验，不按额度备货。**选绘只提需求、建占位**（2026-12-03 用户裁定）：表情变体的需求占位由选绘建（`status=0`，带 `vibe`），锚点占位由 char-illus-designer / event-stager 建；两者的图都由 `char-design` 调度 `char-stand-designer` 出（到待审为止，立绘视频仍由用户直触）。**vibe 是选绘判断贴切与否的依据**：按它的语义与台词对照，`variant_label` 只是显示名（规则见 section-voice-publisher SKILL.md 3b）；同一着装内各变体的 vibe 要在语义上区分得开。

> **历史注记**：`eye / brow / mouth / head_angle / hand / foot` 六个标签字段已于 2026-12-01 退役（双提示词方案：姿势的唯一载体是立绘 md 的落定态姿势段 + 伴生 motion.md，六字段表达不了朝向且与海报式组装耦合）；全部节点已清理。

### 锚点（static=1）

每套「设计图版本 × 着装」（IllusDesign）恰一个的**平静站姿立绘**：角色穿这套衣服、正面、安静看着镜头的自然站姿全身像——**站姿按角色性格写，骨架与硬约束固定**（写法见 char-prompt-assembler 模板「锚点分支」；2026-12-02 起，此前的固定原文画出来是军姿），是这套着装所有立绘视频的首帧（`char-stand-video` 用它对齐合成；把锚点自己的 id 传给它就是首尾帧相同的一段 idle 视频）。

- **它消费同普通立绘**：选绘候选池、`uses` 边、manifest、chapter-publisher、运行时都不区分它——台词要选「平静」这个中性站姿是合法选择。
- **边**：`(:IllusDesign)-[:expands_to {sync:true}]->(锚点)`（与普通变体同款边；上游设计图属性变更时锚点随级联作废）。
- **占位建立**：event-stager 建着装占位时随 IllusDesign 占位一起建（最小启动集 `variant_label='平静'`/`static=1`/`status=0`，suggest_lint R6 守门）；`char-illus-designer` 出设计图时经 `standing_anchor.py ensure` 兜底补建/补齐（vibe + orientation/motion_tier/frames 写节点，伴生 `motion.md` 缺失时补写默认内容——`ANCHOR_POSE_EN` 只是占位期的默认站姿句，出图组装时按角色重写 `end_pose`）。
- **出图**：`char-stand-designer`（与普通变体同流程；站姿按模板「锚点分支」的骨架与三个槽位组装成 md 与 motion.md 的 `end_pose`，`transition` / `motion_tier` 沿用节点已有 motion.md 的值），产物在正常立绘路径 `立绘/<锚点 id>.png`。保存前多过一道机器判据（`standing_anchor.py submit`：1024×1536、人物占画高 ≥92%、透明、找得到眼睛、与同着装已批准立绘取景一致、不偏绿）。
- **审批**：dashboard 图片审，前提比普通变体严——上游 IllusDesign 已批准才可批锚点；驳回 → 0；重出走 `char-stand-designer`（resubmit 被禁）。
- **状态与判据的唯一口径**：`Asset/.claude/scripts/standing_anchor.py`（`check --illus` / `ensure` / `submit` / `reset`）。`char-stand-video` 开跑前用它做前置检查，要求锚点 `status=11`。

---
