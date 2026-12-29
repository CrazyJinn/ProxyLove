# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 协作纪律

1. **记忆写入先征得同意**:写入任何长期记忆(自动记忆目录、MEMORY.md 索引等)之前,必须先征得用户明确同意,不自行存档。
2. **不写更新日志**:文档、SKILL.md、代码注释等一切文件里不写更新日志、变更记录(「某日新增/修改了…」类内容)——历史由 git 追溯。
3. **名词解释进字典,不散落正文**:不要在名词后面跟一长串括号解释;需要解释的术语集中写进专门的字典文档,正文只保留名词本身。
4. **不擅自 commit / push**:除非用户明确表示,否则不 commit、不 push;汇报时也**不必**每次声明「未 commit」。

## 这个仓库是什么

「代恋」的数据仓：创作输入、剧情数据、美术与声音产物、节级剧本，以及 Godot 工程 `99_game/`。

生产用的 skill、脚本与 Claude Code 的项目配置在同工作区的 game-builder 仓。**Claude Code 在那边跑**，经 `gamebuilder.paths.asset_root()` 指回本仓读写。在本仓能改的是数据；Schema 在 game-builder 的 `schema/`；要跑生产命令去 game-builder。流水线怎么走见那边的 CLAUDE.md 与本仓的 [README.md](README.md)。

## 目录

目录前缀的数字是流水线的阶段编号，按编号就能判断一个产物在链路中的位置。

| 目录 | 放什么 | 谁写 |
|---|---|---|
| `00_init/` | 创作输入，游戏概览与美术风格两份 | 人 |
| `01_叙事数据/`、`02_剧情数据/` | 叙事与剧情的文档 | `event-ideator`、`event-stager` |
| `06_角色美术/` | 设计图、立绘、立绘视频 | 角色链的 skill |
| `07_场景美术/` | 平面图、Spot 脚本、各机位的背景图 | 场景链的 skill |
| `13_BGM/` | BGM 的描述文档与音频 | `bgm-designer`，音频由人放入 |
| `14_声音设计/`、`15_声音/` | 声音候选、配音母带、依赖清单 | `char-voice-design`、`section-voice-publisher` |
| `25_剧本/` | 节级 `台词.ink` | Harness 的洗稿器，或 `chapter-dialoguer` |
| `99_game/` | Godot 工程与发布工具 | 发布链；整体不入库 |
| `env/` | 声音与环境音两条链的独立环境；不入库 | 人，清单在 `15_声音/requirements/` |

产物目录树与图上节点的 `rel_path` 同构：Dashboard 按它定位文件。目录名是节点 id 的 hexid，所以节点改名不影响任何路径。

## Schema

Schema 在 game-builder 的 `schema/`，本仓没有它。它是节点、边、字段、方向、基数、sync 的唯一事实来源，写任何 Cypher 之前先读。

- **Schema 变更须用户确认**。节点、边、字段的任何增删改都是设计决策，先单独列出变更项请用户裁定。
- 字段的中文名由 Dashboard 经 `gamebuilder/schema.py` 从字典派生。字典里改了词，带括注的字段要同步 Dashboard `app/services/node_fields.py` 的 `FIELD_ZH_DIFF`。

## 99_game

整体不入库，以本机这份为准。它有自己的 [README.md](99_game/README.md)。**改运行时代码之前先备份**，放 `.tmp/99_game-backup-<日期>/`。

### 运行时

- 集中式的 `ScriptInterpreter` 消费纯 JSON 的章剧本。章 JSON 的文件名是章 id 的 hexid。
- Web 版是全量主包：主 pck 含全部章的资源，一次加载进游戏。资源键与章 stem 一律用 hexid。
- 按章分包与按节分包两种模式的代码都在，总开关 `ChapterPackLoader.WEB_PACKS_ENABLED` 关着。重新启用要同时翻开关，并恢复 Web 导出预设的 `exclude_filter`。
- 运行时的分支：玩家在 `choice` 行的选择记进选择状态，跨章存活并进存档；`gate` 行按顺序求值，跳到第一条为真的去向；带 `next` 的选项接下一章。
- 立绘动画是一份独立的 side manifest，`data/portrait_anims.json`，由 `standing-video-finish` 写。`data/manifest.json` 只认固定的七段，不要往里加动画段。

### 发布

发布之前每一节要满足：`Section.status=11`，全部行 `LineAudio=11`，并且节不带 `branch_pruned`。裁剪预览的节不能正式发布，章合并工具只在没有 `--preview` 时拒绝它。

```bash
# 在 99_game/tools 下，用全局 Python（tools 未纳入 uv，自带 requirements.txt）
pip install -r requirements.txt
python validate_chapter.py ../data/chapters/<章 hexid>.json ../data/剧本.schema.json   # 数据校验，不需要 Godot

# 发布到 R2。先关 Godot 编辑器：导出时字体会被临时子集覆盖
python publish_web.py      # 字体子集化、headless 导出、恢复字体
python deploy_r2.py        # 上传；--dry-run 只看计划
```

`99_game/tools` 里有几个脚本还按本仓的 `.claude/scripts` 找共享脚本，而那个位置已经没有脚本。`portrait_key.py`、`manifest_builder.py`、`merge_sections_to_chapter.py` 导入即失败；`generate_portrait_map.py` 与 `init_portrait_scales.py` 运行时找不到 `cypher_exec.py`；多个测试文件收集不到。`chapter-publisher` 依赖前三个，所以发布链目前跑不起来。待办记在 game-builder 的 `TODO.md`。

### Godot 的坑

- 根 viewport 的 `size` 是物理像素。手动铺满界面用 `get_viewport().get_visible_rect().size`。
- 背景的 `TextureRect` 用 `STRETCH_KEEP_ASPECT_COVERED`，默认的拉伸会把图拉变形。
- Web 端的 `HTTPRequest` 只认绝对 URL，自动解压只支持 gzip。游戏端下载的对象在 R2 上不能设 `Content-Encoding: br`。
- 立绘层是 `AnimPortraitLayer`。装进游戏的立绘动画要让 Godot 导入一次，没导入的图运行时不算存在，会悄悄回退成静态图。

## 本机文件

以下都不入库。

- `settings.json`：只剩 R2 部署凭证，`deploy_r2.py` 读它，环境变量 `R2_*` 优先。图库凭证在 game-builder 根。
- `env/`：`.venv-qwen` 与 `.venv-audiofly`，各自钉一个 torch 大版本，不进任何 uv 项目。调用方式见 game-builder 的 README。
- `.tmp/`：临时文件，用后即删。
- `.cache/char-stand-video/`：立绘视频的固定工作区，存着原片、端点图与着装档案。不是临时文件，不得清理。
- `06_角色美术/*/参考图.*`：用户私有的参考照片。
