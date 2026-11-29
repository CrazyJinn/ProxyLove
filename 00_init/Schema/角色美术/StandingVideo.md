## 立绘视频（StandingVideo）

> 字段全集以本表为准；skill 写入前 Read 本节，不凭记忆写字段。

一张立绘的视频：**第 0 帧是该着装的锚点立绘**（正面、安静地看着镜头的中性站姿；每套着装一个 StandingIllustration 节点 `static=1`、`variant_label='平静'`，图由 `char-stand-designer` 出、dashboard 批准），**末帧是这张立绘本身**。游戏里立绘区播的就是这组帧——每句台词角色从锚点过渡到这句的表情，播完停在立绘上。每张立绘至多 1 个；立绘批准（`status=11`）之后才推进。终端节点。

生成与后续处理分两段、以人审批为界：`char-stand-video` 用本机 ComfyUI + MiniMax H3 生成，到 `status=10` 为止（交出绿底原视频）；人工在 dashboard 看原视频审批；批准后 `standing-video-finish` 抠像、写入 `frames_path` 并装进 `99_game`。

| 字段 | 中文 | 类型 | 必填 | 说明 |
|------|------|------|------|------|
| id | 编号 | string | 是 | snowflake Base62 |
| prompt_path | 视频提示词文件 | string | 否 | `06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘视频/<video_id>/prompt.md`（hexid 段；目录名 = 本节点 hexid） |
| video_path | 原视频路径 | string | 否 | `…/立绘视频/<video_id>/video.mp4`（绿底原视频，给人看的可播放副本，dashboard 审批看它；逐帧无损原片在同目录 `raw/<运行名>/`，每次生成留一份） |
| frames_path | 成品帧目录 | string | 否 | `…/立绘视频/<video_id>/frames`（透明底 PNG 帧序列 `f_00001_.png …`，1024×1664、24 帧/秒；进游戏用这一份。**批准并抠像之后才写入**；生成 / 重出时置空，此时这个属性不存在） |
| status | 流程状态 | int | 否 | `0` |

**status 枚举**：`0` 待生成 → `10` 待审（绿底原视频生成完即待审，在 dashboard 批复）→ `11` 批准（批准后由 `standing-video-finish` 抠像、进游戏，status 保持 11）。作废 `-1`（人工驳回 10→-1、上游级联；重新生成后回到 10）。

> 帧数、种子、对齐口径、锚点与立绘的指纹等生成参数不进字段，写在产物目录的 `run.json`；指标在 `report.json`（生成后是原片自检版，批准抠像后换成抠像版）。产物目录里 `prompt.md` / `run.json` / `report.json` 入库，帧与视频不入 git（体积大，可按 `run.json` 重跑）。
>
> 换锚点不会自动作废该着装下的视频（视频的首帧在产物里已锁死）：要重出时手动把这些节点置回 `-1`。已有立绘视频的着装不自动重出锚点（`standing_anchor.py check` 单列只报告）。

---
