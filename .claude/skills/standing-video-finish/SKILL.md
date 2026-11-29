---
name: standing-video-finish
description: |
  把已批准（status=11）的立绘视频（StandingVideo）做完后半程：从原片抠像出透明底成品帧 → 写 frames_path → 归一化拼雪碧图装进正式游戏 99_game → Godot 导入 + headless 自动检查；顺带把游戏里已不再有效（被驳回 / 作废）的立绘视频条目下架。
  入参可选：视频 id / 立绘 id / 节 id（逗号分隔）；不给就处理图里全部立绘视频。
  在需要把批准的立绘视频装进游戏、用户说「立绘视频抠像 / 进游戏 / 发布立绘视频 / 重做抠像 / 立绘视频下架」，或 dashboard 里审批完立绘视频之后使用。不生成视频（归 char-stand-video），不审批（归 dashboard）。
argument-hint: [<视频id|立绘id|节id,...>]
arguments:
  - ids: 可选；视频 id / 立绘 id / 节 id，逗号分隔；不给 = 全部立绘视频
allowed-tools: Read, Bash, Write, Edit
---

# 立绘视频后半程（StandingVideo：抠像 → 进游戏）

一张立绘的视频分两段做，**以人审批为界**：

```
char-stand-video            对齐首尾帧 → 生成 → 原片自检 → 落盘 → StandingVideo.status = 10
dashboard（人工）            看绿底原视频：批准 10 → 11，驳回 10 → -1
standing-video-finish（本 skill）  抠像 → frames/（透明底成品帧）→ 写 frames_path → 雪碧图 + 清单 → 进正式游戏
```

本 skill 只做最后一段。它拿到的是**批准过的绿底原片**（`raw/<运行名>/` 里的无损帧），交出去的是游戏能播的雪碧图。视频模型不出透明通道，所以原片是绿底的，要在这里抠掉背景；抠出来的帧就是成品帧，之后不再改动（不回贴、不替换首尾帧，游戏里播完停在末帧上——用户 2026-11-29 裁定）。

## 判定

一段视频该怎么处理，看的是**文件和报告**，再对照图里的 status。`finish.py show` 会把范围内每一段列出来：

| 情况 | 动作 |
|---|---|
| 11、还没抠像 | 抠像 → 写 `frames_path` → 复查 → 装进游戏 |
| 11、已抠像、没装 | 装进游戏（上次装到一半失败、换机器缺雪碧图、重做过抠像） |
| 11、已抠像、已装 | 已完成，跳过 |
| 不是 11、游戏清单里还挂着 | 从游戏里摘掉、雪碧图删掉——**驳回 / 级联作废之后靠这一步下架** |
| 不是 11、不在清单里 | 不动 |
| 异常（立绘不是 11、原片不在盘上、缺 `run.json`） | 跳过并报告 |

- 「已抠像」= `report.json` 是抠像版（`stage` 为 keyed）∧ 它的运行名与 `run.json` 一致 ∧ `frames/` 帧数 = 报告帧数 = 原片帧数。**不拿图里的 `frames_path` 当判据**——那只是本 skill 写出去的结果，上次可能没写上；文件已经抠好而图里是空的，就只补写图、不重抠。
- 「已装」= 游戏清单里有该条目 ∧ 安装报告里记的成品帧指纹与现在的一致 ∧ 雪碧图都在。
- 只有已批准（11）的才进游戏；已批准但立绘不是 11 的不装（立绘还会重做）。

## 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| ids | 视频 id / 立绘 id / 节 id，逗号分隔 | 不给 = 全部立绘视频 |

## 怎么跑脚本

所有命令在**项目根**执行，解释器用系统 Python 的隔离模式（本机 Git Bash 下裸 `python` 会解析到 Dashboard 的虚拟环境，缺 numpy、opencv）：

```bash
PY=D:/python/python.exe; S="${CLAUDE_SKILL_DIR}/scripts"
$PY -I "$S/finish.py" show [--ids <ids>]
```

本 skill 的脚本共用上游 `char-stand-video/scripts/` 里的 `common.py` / `graph.py` / `key_frames.py` / `review.py`（Cypher 只在 `graph.py` 里出现），工作区也共用 `.tmp/char-stand-video/`（着装档案 `outfits/`、安装报告 `install_report.json`、验证日志 `verify/`）。不需要 ComfyUI。

## 流程（三段式：查状态 → 完成任务 → 保存结果）

> 本 skill 对图的唯一写入是 `frames_path`（抠像完成之后）；status 一个字不动——批准是人的事，重做抠像不用重新审批（用户 2026-11-29 裁定：批准的是绿底视频，原片没变）。

### 1. 查状态

```bash
$PY -I "$S/finish.py" show [--ids <ids>] [--rekey] [--reinstall]      # 只读
```

向用户复述汇总（抠像后装几段、待装几段、已完成几段、摘掉几个、异常几段），有异常的先说异常。

### 2. 完成任务

```bash
$PY -I "$S/finish.py" run [--ids <ids>] [--rekey] [--reinstall]        # 抠像 → 写图 → 装进游戏 → 摘掉失效条目
```

每一段约 20 秒（抠像）加上拼雪碧图的时间；几十段放后台跑，输出写文件。脚本自动做：

1. **抠像**（`key_frames.py`）：从 `raw/<运行名>/` 的原片抠出透明底成品帧到 `frames/`，顺带量首尾帧与给定端点图的差距（只量不改）、出三张预览。上一版成品帧留在 `raw/<运行名>/frames_prev/`。
2. **保存结果**（`graph.py frames`）：写 `frames_path`，见下。
3. **复查**（`review.py`）：对这一轮抠过像的段出判定。**标红的照装**——内容指标在生成阶段就算过、人带着复查表去批的，批准了就装；标红的放在汇报最前面提示，要下架由用户去 dashboard 驳回后再跑一次本 skill。
4. **装进游戏**（`install.py`）：成品帧归一化到游戏里静态立绘的坐标、拼雪碧图、写清单；把清单里已不再有效的条目摘掉。

参数：

- `--rekey`：已抠像的也重做抠像（抠像算法或着装的去溢色设置变了）。原片没变，所以不用重新审批。
- `--reinstall`：已装的也重装、不重新抠像（换机器后雪碧图缺失、安装报告丢了）。
- `--dry-run`：只打印判定，不抠像、不改任何文件。拿不准会动哪些段时先跑它。
- `--no-graph`：拷一份到工作区里试抠，不写图、不进游戏（改抠像参数时先这样试一段）。

装完之后让 Godot 导入新雪碧图并跑自动检查（**先关 Godot 编辑器**；都是 headless，不开窗口）：

```bash
$PY -I "$S/verify_install.py"          # 覆盖检查 → 导入 → 接线 → 对位（左中右三槽）→ 头顶余量 → 冒烟
```

导入必须在接线检查之前：没导入的图运行时不算存在，那段会悄悄回退成静态立绘。`verify_install.py` 自己按这个顺序做。日志在 `.tmp/char-stand-video/verify/`。

**自动检查只管数据和接线，不管画面**：每句是不是从锚点自然过渡到表情、播完停住时对不对，由用户自己进游戏看。不要自己写抓图脚本来代替（2026-11-29 用户裁定：验证他自己做，需要自动化验证时会另行要求写代码）。汇报时把进游戏的命令给用户：

```bash
PROXYLOVE_CHAPTER=<章hexid> PROXYLOVE_SCENE=<游戏场景id> godot --path 99_game res://scenes/Game.tscn
```

### 3. 保存结果

每段抠像完成、成品帧落盘并核对过帧数之后才写图（先产物后写图）：

```cypher
MATCH (v:StandingVideo {id: '<video_id>'}) SET v.frames_path = '<产物目录>/frames';
```

`graph.py frames` 在写之前再核一遍：节点是 11、`frames/` 里有帧且帧数等于原片；写后读回。路径是项目根相对路径。**status 不动**。

## 驳回与下架

用户在 dashboard 驳回一段（10 → -1）之后：

- 它如果已经装进游戏，**跑一次本 skill 就下架**（`finish.py run`，不带 `--ids` 才会扫到全部清单条目）。
- 重新生成归 `char-stand-video`（-1 会重新生成并覆盖），批了之后再回到本 skill。

对已批准的段要重做：`char-stand-video` 的 `graph.py redo --ids <视频id>` 置回 -1，之后同上。

## 产物

本 skill 往视频节点的目录里加：

```
frames/                                  成品帧：透明底 PNG，1024×1664，24 帧/秒（不入库）
preview.gif、sheet.png、compare.png      抠像后的预览（不入库）
report.json                              换成抠像版：stage = keyed（入库）
raw/<运行名>/frames_prev/                重做抠像时换下来的上一版成品帧，只留最近一版（不入库）
```

游戏里写两处：雪碧图 `99_game/assets/portraits_anim/<立绘键>_vid*.png`、清单 `99_game/data/portraits_anim.json`。进游戏只写这两处，不改运行时代码。

## 边界

- 不生成、不重出视频；不审批、不改 status。
- 进游戏由 `install.py` 直接写 `99_game/`，和 `chapter-publisher` 的发布步骤互不相干：发布章不会重装、也不会摘掉立绘视频。立绘被重做（视频节点被级联成 -1）之后，要跑一次本 skill 才会从游戏里下架。
- 原片、成品帧、雪碧图都不入 git：换机器后原片不在，要按 `run.json` 用 `char-stand-video` 重跑生成；只有雪碧图缺（原片还在）时跑 `finish.py run` 即可重装。
- 不做游戏内的实拍验证；用户要求自动化实拍时再另写代码。

## 参考文档

- 抠像的判据与步骤、首尾帧还原度、预览文件：[references/抠像.md](references/抠像.md)
- 怎么装进游戏、运行时怎么播、装完怎么验证：[references/进游戏与运行时.md](references/进游戏与运行时.md)
- 踩过的坑：[references/踩坑.md](references/踩坑.md)
- 上游：[char-stand-video](../char-stand-video/SKILL.md)（生成到 status=10；指标与复查表在它的 [references/后处理与指标.md](../char-stand-video/references/后处理与指标.md)）
