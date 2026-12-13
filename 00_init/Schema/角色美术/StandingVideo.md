## 立绘视频（StandingVideo）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

一张立绘的视频：**第 0 帧是该着装的锚点立绘**（正面、安静地看着镜头的自然站姿；每套着装一个 StandingIllustration 节点 `static=1`、`variant_label='平静'`，图由 `char-stand-designer` 出、dashboard 批准），**末帧是这张立绘本身**。游戏里立绘区播的就是这组帧——台词换到这张立绘时角色从锚点过渡到这张的表情，播完停在这张上；后面几句仍选它时保持不动、不重播。每张立绘至多 1 个；立绘批准（`status=11`）之后才推进。只给 P0 / P1 角色的立绘生成（未评级按 P2，口径见 [Character.md](Character.md) 的 priority 表）。终端节点。

生成与后续处理分两段、以人审批为界：`char-stand-video` 用本机 ComfyUI + MiniMax H3 生成，到 `status=10` 为止（交出绿底原视频）；人工在 dashboard 看原视频审批；批准后 `standing-video-finish` 抠像、写入 `frames_path` 并装进 `99_game`。

| 字段 | 中文 | 类型 | 必填 | 说明 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 |
| prompt_path | 视频提示词文件 | string | 否 | `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘视频/<video_id>/prompt.md`（hexid 段；目录名 = 本节点 hexid） |
| video_path | 原视频路径 | string | 否 | `…/立绘视频/<video_id>/video.mp4`（绿底原视频，给人看的可播放副本，dashboard 审批看它；逐帧无损原片是中间产物，不在产物目录里，在 `.cache/char-stand-video/work/nodes/<video_hexid>/raw/<运行名>/`） |
| frames_path | 成品帧目录 | string | 否 | `…/立绘视频/<video_id>/frames`（透明底 PNG 帧序列 `f_00001_.png …`，24 帧/秒；2026-11-30 起生成的段 768×1344，存量段 1024×1664；进游戏用这一份。**批准并抠像之后才写入**；生成 / 重出时置空，此时这个属性不存在） |
| status | 流程状态 | int | 否 | `0` |

**status 枚举**：`0` 待生成 → `10` 待审（绿底原视频生成完即待审，在 dashboard 批复）→ `11` 批准（批准后由 `standing-video-finish` 抠像、进游戏，status 保持 11）。作废 `-1`（人工驳回 10→-1、上游级联；重新生成后回到 10）。所属角色不是 P0 / P1 的视频不生成，`-1` 的也不再重出。

> 生成参数与质量指标都不进字段，也**不落记录文件**（2026-11-30 起产物目录里没有 `run.json` / `report.json`）：帧数、对齐口径等要从产物本身看——原片目录下唯一的那个子目录就是当前版（运行名里带立绘 id 与帧数），对齐口径在工作区的 `work/nodes/<video_hexid>/endpoints/align.json`，指标由 `review.py` 按需拿原片或成品帧现算；种子每次随机，不记录、不复现。产物目录里只有 `prompt.md` 入库，帧、视频不入 git（体积大）；原片与端点图（对齐口径、透明底参照图）只在本机 `.cache/char-stand-video/` 工作区（端点图 2026-11-30 深夜也按用户裁定挪了进去，产物目录里不再有 `endpoints/`），清掉后只能重新生成。
>
> 换锚点不会自动作废该着装下的视频（视频的首帧在产物里已锁死）：要重出时手动把这些节点置回 `-1`（`graph.py redo`，只对 P0 / P1 角色的视频执行）。已有立绘视频的着装不自动重出锚点（`standing_anchor.py check` 单列只报告）。

---
