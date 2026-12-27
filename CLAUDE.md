# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 这个项目是什么

「代恋」（ProxyLove）是一个**以 Neo4j 图数据库为唯一事实来源、由 Claude Code skills/agents 驱动的 AI 游戏生产流水线**，最终产物是一个 Godot 2D Galgame（`99_game/`），Web 版托管在 Cloudflare R2。整条链路把"世界观文字 → 叙事图 → 美术提示词 → 文生图/图生图 → 剧本 JSON → 游戏成品"自动化，人工只审关键产物（Section 定稿、行级音频、立绘、美术与声音设计；Chapter 无 status——章级无审批）。

项目级文档，动手前按需读：
- [README.md](README.md) — **编排流程视角**：四个编排 Agent（`char-design` / `scene-design` / `plot-design` / `event-design`）的时序图、叙事事件生产流程（event-ideator 共识 → event-stager 定稿 → suggest-consumer 确认执行 → design 链 → plot-design）、独立审批流程、全部 Skill 功能概述、项目文件夹结构。
- 节点 status 流转 / 审批规则 / sync 级联的权威源：[00_init/Schema/](00_init/Schema/) 与治理后台 dailian-dashboard（独立项目，见下）的 `app/services/status.py`（`NODE_STATUS`）、`app/services/cascade.py`。**改任何节点/边/status 逻辑前必读。**

子项目 [99_game/README.md](99_game/README.md)（Godot 工程）有自己的指南。人工治理后台不在本仓库——已外迁为独立项目 **dailian-dashboard**（gitee `crazyjinn/dailian-dashboard`，本地克隆 `D:\project\ProxyLove\Dashboard\`，与本仓库同处一个工作区，指南见该仓库 CLAUDE.md）。

## 协作纪律(用户裁定)

1. **记忆写入先征得同意**:写入任何长期记忆(自动记忆目录、MEMORY.md 索引等)之前,必须先征得用户明确同意,不自行存档。
2. **不写更新日志**:文档、SKILL.md、代码注释等一切文件里不写更新日志、变更记录(「某日新增/修改了…」类内容)——本仓库有 git 管理,历史由 git 追溯。
3. **名词解释进字典,不散落正文**:不要在名词后面跟一长串括号式解释;需要解释的术语集中写进专门的字典文档,正文只保留名词本身。
4. **不擅自 commit / push**:除非用户明确表示,否则不 commit、不 push;汇报时也**不必**每次声明「未 commit」。

## 三大子系统

| 子系统 | 位置 | 职责 |
|-------|------|------|
| **Skills + Agents** | `.claude/skills/`、`.claude/agents/` | 自动化生产：组装 prompt、调 OfoxAI 出图、推进节点 `status` |
| **人工治理后台** | 独立项目 dailian-dashboard（不在本仓库） | FastAPI 应用（审批中心/生产看板/叙事图浏览/Cypher 控制台/CSV 快照），与 skills 共享同一个图数据库（Neo4j/Memgraph 双后端） |
| **游戏运行时** | [99_game/](99_game/) | Godot 4.3+ Galgame，集中式 `ScriptInterpreter` 消费纯 JSON 剧本 |

目录前缀的数字是**流水线阶段编号**（创作输入 `00_` → 叙事数据 `01_` → 剧情数据 `02_` → 美术 `06_/07_` → 声音 `13_/14_/15_` → 剧本 `25_` → 成品 `99_`），并非每个阶段都已落地，按编号即可判断某产物在链路中的位置。

## 核心架构（必须跨文件理解的大图）

### 1. Neo4j 是数据脊柱，`cypher_exec.py` 是唯一读写入口

所有 skill / 后台 / 脚本对图数据库的读写都收敛到 [.claude/scripts/cypher_exec.py](.claude/scripts/cypher_exec.py)（治理后台 dailian-dashboard 内的 `app/repo/graph_repo.py` 层是它在图访问上的等价物）。它只执行调用方（LLM）即时生成的 Cypher 并结构化返回，本身不含业务逻辑。连接 `bolt://localhost:7687`，user `neo4j`。

```bash
# skills 内部用相对 skill 的路径引用：
python "${CLAUDE_SKILL_DIR}/../../scripts/cypher_exec.py" -c "MATCH (n:Character) RETURN n.name AS name LIMIT 10" --json
# 项目根等价写法：
python .claude/scripts/cypher_exec.py -c "..." --json          # JSON 输出
python .claude/scripts/cypher_exec.py -f path/import.cypher --multi   # 多语句单事务（导入场景）
python .claude/scripts/cypher_exec.py -c "..." --raw           # 裸标量，供管道取 id
echo "MATCH (n) RETURN count(n) AS c" | python .claude/scripts/cypher_exec.py --stdin --json

# ── 场景背景出图链（Blender 5.2 LTS；用 D:/python/python.exe——PATH 上的 python 是 Dashboard 的 venv，缺 requests / numpy / PIL）──
D:/python/python.exe .claude/scripts/blend_run.py all --loc <loc_hexid>       # build → check → plan → section → render → prompt，不花钱
D:/python/python.exe .claude/scripts/blend_run.py build,check,plan,section --loc <loc_hexid>   # 不渲染：按平面图组装、读数与报警、平面图叠机位、剖面图
D:/python/python.exe .claude/scripts/blend_run.py status --loc <loc_hexid>    # 逐机位：门禁结论、参考图新旧、图层状态
D:/python/python.exe .claude/scripts/blend_run.py i2i --loc <loc> --scene <scene> --yes   # 付费出图，缺省只 dry-run；归 scene-layer-designer
# 产物目录 07_场景美术/<loc>/ 只放平面图、Spot 脚本与各 Scene 的产物（prompt.md / background.png / render.png），没有状态文件（图层的状态在图上的 status）；
# blend、图上文字事实的导出、读数与诊断图（机位图、剖面图、渲染总览）在工作目录 .tmp/scene-bg/<loc>/，每次运行重画、不入库、随时可删
D:/python/python.exe -m pytest .claude/scripts/ -q   # 纯逻辑单测（假 bpy，不进 Blender、不连图库）
```

### 2. Schema 是唯一事实来源

节点/边的英文名、字段、方向、基数、sync 属性全部定义在 [00_init/Schema/](00_init/Schema/)（四域目录：剧情 / 角色美术 / 场景美术 / 声音——**每节点一文件 + 各域 边.md**，skill 按需针对性 Read），总览见 [00_init/Schema总览.md](00_init/Schema总览.md)。**写 Cypher 前必须先 Read 对应 Schema**，按其中的英文标签/属性名生成；**写任何自由文本属性（vibe/description/content/prompt 等）时，写法纪律与正反例就在对应字段表说明列/表下契约节**（易错字段附真实正反例就地判别），跨域总则见 [Schema总览.md](00_init/Schema总览.md)「属性撰写总则」。后台展示用字段中文名硬编码在 dailian-dashboard 的 `app/services/node_fields.py`（抄自 Schema，无自动加载）——**改 Schema 字段中文名时须跨仓库手工同步该文件**。

**Schema 变更须用户确认**：任何节点/边/字段的增删改（含边属性、枚举值、中文名）都是设计决策——单独列出变更项请用户裁定后再动，非必要不加字段。

### 3. 生产链 = DAG + status + sync 级联

每条生产链是有向无环图（如角色美术：`Character → AppearanceStyle → DesignSheet → IllusDesign → StandingIllustration ─produces→ StandingVideo`，**目录树 = 图链路径的 hexid 段**：`06_角色美术/<char_id>/<ds_id>/<costume_id>/立绘/<stand_id>`、立绘视频 `…/立绘视频/<video_id>/`（帧与视频不入 git）——节点 name/title 改名零漂移；角色声音设计：`Character →has_voice_design→ VoiceDesign`，由 `char-voice-design` 产、`char-design` 管（status 10 生产完成即待审→11，无 submit 步，下游配音要求 11），下游供 `section-voice-publisher` 节级配音；剧情节级链（**最薄图**）**事件草稿有两条互斥的车道，以事件为单位，都由 Harness 的工具产出、人在 dashboard 审，不经本仓库的编排 agent**；靠成员 Event 的 status 取值与草稿路径区分：`1` / `2` 只有洗稿车道用，`10` / `11` 两条车道同值——`draft_path` 在事件工坊下的是事件级 ink，在 `24_跑团草稿/` 下的是跑团草稿；洗稿车道不挂条件的成员事件级 ink 全 `11`〔成员全是挂条件的支线时至少一个 `11`〕= 可拼节，跑团车道草稿全 `11` = 可打磨，混着或含 `0` / 空 / `-1` / `10` = 未就绪。
  - **洗稿车道（默认）**：Harness 的信封工具（`event-enveloper`）给每个事件出信封（给写作 Agent 的提示词；挂条件的支线照常出——按事件自己的条件那条线出，不看周目）→ 外部写作 Agent 写轻小说（**可以在别的机器上写**：信封里只写要存的文件名 `<事件id>.md`、不写路径；整批的用信封工具 `export` 把信封平铺进一个文件夹拿走、`import` 把写完的 `<事件id>.md` 整包收），在 dashboard 事件页交稿或按这个文件名交回（信封工具登记交稿：`Event.status` 0 → **1 轻小说已交**，同时写 `draft_path`——它对图的写入就这一处；换稿时连带作废所在节已有的定稿）。**创作土壤归 Harness**：事件工坊 `Harness/26_事件工坊/` 按类型分文件夹、文件名就是事件 id——`信封/<事件id>.md`（给写作 Agent 的提示词）与 `轻小说/<事件id>.md`（交来的稿；不分章节，一个事件只有一份；末尾一行是写作 Agent 的引用页脚，不是正文；图快照不落盘），图上 `Event.draft_path` 记的就是轻小说相对 Harness 根的路径。成员事件全是 1 的节不再直接出定稿，**洗稿分两段**。第一段：轻小说已交的事件由 **Harness 的洗稿器 `ink-washer`** 按图上的骨架洗成事件级 `台词.ink`（块 = 拍的机位 Scene、说话人 = 在场人物与其灵魂、分支与 stitch 名是定好的；写到事件工坊 `26_事件工坊/ink/<事件hexid>.ink`，路径不进图），硬门禁通过才落盘——**图写入 = 落盘后置 Event.status 1 / 2 → 10**，人在 dashboard 事件页批准 11 / 驳回 -1；人在事件页改过事件级 ink、存了修订稿的事件是 `2` 修订稿待重洗，洗稿器以修订稿为底稿重洗、落盘后置 10。第二段：不挂条件的成员事件的事件级 ink 全是 11 的节（成员全是挂条件的支线的节至少一个 11），由同一个洗稿器**拼**成节级 `台词.ink`——**一份装下全部分支，不分周目**：选择行带 `choice:<ChoiceId>[<n>]` 尾注（玩家选了什么由运行时记下来），去向在同章别的节的直接写它的 stitch、在别的章的写 `-> END // next`，挂条件的支线成组（组前条件分流行、每个事件各占一个 stitch、末尾汇流）；去向还没有已批 ink 的选项不写进选择行、挂条件的支线没有已批 ink 的先不写（节标 `Section.branch_pruned=true`「裁剪预览」，改动报告点名裁了哪些，发布链拒绝正式发布）。拼成基线后模型只做受控润色、改动逐条报告，硬门禁（结构行不动、改动预算、既有方言门禁）通过才落盘——**图写入 = 落盘后置 Section.status 0 / -1 → 10 并记 script_path 与 branch_pruned**，人在 dashboard 定稿查看页对照改动批准。两段都先校验信封新鲜度——信封过期的（契约层变了，或事实层变了而要重核）、信封重出后轻小说没重新交稿的，洗事件拒洗、拼节拒绝入场，事实层变了而稿没用到的（漂移）不拦；覆盖前把旧 ink 备份进它的状态仓。两段都由 Harness 推进器派发，或 dashboard 事件页「洗 ink」、看板「拼节」与入口 skill `ink-washer` 直触。节批准 / 驳回不动事件；事件作废重写（1 / 2→-1）、事件级 ink 被驳回 / 撤回、从已批改出修订稿或换稿时，所在节已有的定稿一并作废。**信封过期只报告、人手动处理**：进了信封的图料分契约、事实、素材、模板四层，只有前两层进了判据——契约层变了就过期；事实层变了按稿的引用页脚判，稿没用到变了的条目的只是漂移、不拦；素材与信封的写法变了只报不拦。Harness 推进器每趟开跑前查一遍、报告点名，洗稿器拒洗事件级 ink、拼节拒绝入场；dashboard 的事件编辑入口不改状态，事件 / 演出节拍表单保存成功后会查这一个事件的信封新鲜度，过期弹确认卡——人点「作废重写」或「原稿可用」才先重出信封、再改状态（没有哪个工具自动重出信封或改状态；等轻小说的事件信封只差素材或写法时，批量出信封顺手重出）；也可以稍后处理，由人到 dashboard 事件页重出信封、核对轻小说后重新交稿（原稿可用点「原稿重新交稿」——只动了事实层或前因后果的不重洗事件级 ink，要重写就作废重写后交新稿）；信息 / 认知 / 因果表单保存后出影响卡。
  - **跑团车道（可开关）**：跑团草稿.md 一个 Event 一份（`tabletop-dialoguer` 产——守护进程脚本 `tabletop_runner.py run --event <id>`，实现是工作区 `Harness/tabletop-dialoguer/` 下的独立工具、不依赖本仓库（本仓库的 skill 只是入口说明）：角色出演与 DM 判定都是无状态 LLM 调用、上下文由磁盘文件拼出，同节前面的事件已发布的草稿作「前情」进 prompt，状态在该工具自己的状态仓 `<事件 hexid>/journal.jsonl`，可断点续跑；**创作土壤（跑团草稿.md）归 Harness**——`Harness/24_跑团草稿/ch<NN>/sec<MM>/[<分支签名>/]<事件hexid>/`；正文拍头 `【场景…｜block <scene_block_id>】` 行承载拓扑契约；**唯一图写入 = 落盘草稿后置 Event.status 0 / -1 → 10 并记 draft_path**；头部取材指纹，dialoguer 入场逐事件同源自检）→ **人在 dashboard 审事件草稿**（事件页批准 10→11 / 驳回 10→-1、撤回 11→-1；驳回与撤回会把所在节的定稿一并作废）→ 台词.ink（`chapter-dialoguer` 从成员事件**已批**的草稿按发生顺序打磨）。
  两条车道在节定稿之后汇合：定稿 `台词.ink` 在本仓库的 `25_剧本/`，dashboard 定稿审 10→11 / 驳回 10→-1。status 各用通用值（Event 草稿态——洗稿车道 **空 未入管线（未细化）→ 0 待写稿 / -1 作废重写 → 1 轻小说已交 → 10 事件级 ink 待审 → 11 已批**（10 / 11 → 2 修订稿待重洗 → 10），跑团车道 **空 → 0 待跑团 / -1 作废重跑 → 10 草稿待审 → 11 已批**；Section 定稿态 **0 待定稿→10 待审→11 已批**，-1 作废（含人工驳回）↔洗稿器 / dialoguer 重写回 10，2026-12-06 前的 1 / 2（跑团待消费 / 已消费）已退役；LineAudio 逐句行：say 行 0→10→11 行级音频审、非 say 行拆分即 11），sync 级联——节属性变更自动作废全部行，重拆时 text_sha1 匹配且 wav 在的未变句恢复 10 只重配被改句）。**台词双轨分离**：`台词.ink`（ink 方言，规范的唯一出处是 `.claude/skills/section-voice-publisher/references/ink方言规范.md`，行型、写法、分支、舞台、过场记号与量化门禁的规则只在那里写）是人读/人改的唯一定稿格式（ink 方言 v4：选择行带 `choice:<ChoiceId>[<n>]` 尾注、条件分流行 `* {<条件>} -> <stitch>`、跳转行 `-> <stitch>`、续章去向 `-> END // next`；去向在同章别的节的 stitch 由拆分器从图上算好放行、章合并时核；分支落点的 stitch 名规则也在解析器里——机器可解析，script_splitter.parse_ink——解析、舞台校验与占位门禁的实现在同目录的 `ink_parser.py`，行分类与量化规则在同目录的 `ink_line_rules.py`，都纯标准库；工作区 Harness 的洗稿器逐字节拷贝这两个文件与规范里的「写法速览」做门禁与系统提示，**两边必须保持字节一致**，有一致性测试锁着、`.gitattributes` 把它们钉成 LF）；图行是结构化真相——行身份=节点雪花 id（voice_key = **hexid(行id)**，插入/删除行不漂移；母带唯一权威 = 行属性 `master_path` = `15_声音/<ch_hexid>/<block_hexid>/<行_hexid>.wav`，dashboard 试听/发布/清理全读它）、顺序=produces 边 order（大间距 ×1000，句间插入取中点）。**同机位多段**（同 scene_block_id 切走再切回，ink `===` 同 id 块再现）合法——merge 投影为**同 id 多区间**（背景切回），跨节复用块 id 由章级拼接自动加 `secNN-` 前缀去重。章合并工具 `merge_sections_to_chapter.py` 另做章级分支校验：标签名章内唯一、每个跳转去向都落得到标签上；`Section.branch_pruned=true` 的节（裁剪预览）拒绝正式发布，`--preview` 才放行（预览产物不能当发布物）。两个核心机制：

- **`status` 字段**跟踪节点状态，统一语义：`-1` 作废重做 / `0` 待处理 / `1` 已完成（数据节点；BgmTrack 中间态=描述已产出）/ `2` 归档态（BgmTrack 音频归档；Event 上是修订稿待重洗）/ `10` 待审 / `11` 批准。各标签的到位态不同（`NODE_STATUS`：Scene / 三个风格节点 = 1，BgmTrack = 2，其余生产节点 = 11）；Event 的 status 是草稿状态（洗稿车道 0 待写稿 → 1 轻小说已交 → 10 事件级 ink 待审 → 11 已批（10 / 11 → 2 修订稿待重洗 → 10）/ -1 作废重写；跑团车道 0 待跑团 → 10 草稿待审 → 11 已批），Section 的只管定稿（2026-12-06 起）。规则在 dailian-dashboard（治理后台，独立项目）`app/services/status.py` 的 `NODE_STATUS` 显式定义（**刻意不解析 .md**，.md 是散文式说明、格式不稳）。
- **`sync` 边属性**：上游节点属性变更后，沿 `sync=true` 出边 BFS，把可达下游 `status` 重置为 **`-1`**（作废重做）；`sync=false` 阻断（如叙事边 `appears_as`、`relation`）。级联实现在 dailian-dashboard 的 `app/services/cascade.py`（dashboard 审批动作不触发级联，级联只由 Cypher 控制台/节点编辑确认卡触发）。

### 4. Web 运行时与发布（全量主包模式）

Web 版当前为**全量主包**：主 pck 含全部章资源（当前 ~360MB：全部章音频/立绘/BGM + 子集字体），一次加载直接进游戏。运行时全部资源键与章 stem = **hexid**（manifest 五段键 / 章 JSON 文件名 `<hexid(chapter_id)>.json` / `<stem>.pck`；chapter_packs 条目内嵌 title/chapter_no 供 Title 章下拉显示排序；`manifest_builder.py --rebuild` 全量重建清旧键）。存档格式 v2（旧档护栏明示废弃）。`ChapterPackLoader.WEB_PACKS_ENABLED = false` 短路了按章分包；分包全套工具保留着（`build_chapter_packs.gd` 按 chapter_packs.json 产 `<stem>.pck`、挂载测试 `test_chapter_pack_mount.gd`），重新启用需同时翻开关 + 恢复 Web preset 的 `exclude_filter`（两处由 `publish_web.py`/`deploy_r2.py` 读开关联动）。发布链固定两条命令（**必须先关 Godot 编辑器**，字体会被子集临时覆盖）：

```bash
python 99_game/tools/publish_web.py   # 字体子集化(含关键标点断言)→headless 导出→章包(按开关)→finally 恢复字体
python 99_game/tools/deploy_r2.py     # 上传 R2：index.wasm/pck brotli+Content-Encoding:br；章包必须原样(Godot HTTPRequest 只解 gzip)
```

### 5. 每个 skill 内部是三段式【查状态 → 完成任务 → 保存结果】

读各 `SKILL.md` 的 frontmatter 与流程节即可。`char-prompt-assembler` / `infra-image-generator` 是**纯产出层**——只产 prompt/图片文件，**不读写图、不写 status**；节点字段与 status 一律由调用方的生产 skill 在「保存结果」步用 MERGE 兜底统一写入。

- **先产出物再写图**：凡产物由外部生成脚本产出（图片/音频/大文件），必须先落盘并校验成功，才允许在「保存结果」步写图与 status；生成失败禁止写 status（避免图与文件系统漂移）。LLM 直产文本（prompt/设计描述）随写图语句内联交付，不受此限。

### 6. 编排 agent 是纯分发层，有铁律

`char-design` / `scene-design` / `event-design` agent 的入口决策**只做**：解析角色/场景/事件入口 → 只读查 status（事件链为文档存在性查证） → 据 status 决策 → 用 `Skill` 工具加载生产 skill → 复查 → 汇报。**严禁**在入口决策阶段：亲自写 Cypher 写入、亲自调生成脚本、绕过生产 skill 直接调用纯产出子 skill（`char-prompt-assembler`/`infra-image-generator`）。**Skill 工具是扁平的**：加载某生产 skill 后，agent 即在该 skill 流程内继续执行其三段式，**包括按其指示调用其声明的子 skill**——这是预期行为，不是越界。真正越界 = ①未先加载生产 skill 就凭空直调子 skill；②调子 skill 产出文件后不走该生产 skill 的「保存结果」步写 status。详见 [.claude/agents/char-design.md](.claude/agents/char-design.md)（事件链编排见 [.claude/agents/event-design.md](.claude/agents/event-design.md)——其写图只经 suggest-consumer 的执行确认门，agent 不代答）。

## 写 Cypher 的硬约束

来自 [cypher_exec.py](.claude/scripts/cypher_exec.py) 顶部 docstring，违反会导致静默错误：

1. **先读 Schema** 再写 Cypher，按英文标签/属性名/方向生成。
2. **直接内联值，不用 `$param`**——CLI 下 `$param` 会被 Shell 解析。字符串用单引号、转义内部单引号；长语句用 `-f` 文件或 `--stdin`。
3. **写操作用 `MERGE`** 保证幂等。
4. **必须指定标签**：`MERGE (n:DesignSheet {id:'...'})`，不要裸 `MERGE (n {id:...})`。
5. **属性名严格按 Schema 英文名**：`prompt_path`、`image_path`、`status`、`sync` 等。
6. **查询加 `LIMIT`**，避免全表扫描。
7. **多语句按依赖排序**：先建节点再建边；`--multi` 在单事务内顺序执行。
8. **status 白名单**：仅 `-1/0/1/2/10/11`。
9. **`--multi` 只按 `;` 分割语句**：仅换行分隔的多条 `MATCH...SET` 会被拼接为单条查询（变量复用使后续 MATCH 退化为过滤条件），**每批只有首条生效且退出码为 0——静默丢失**。批量写图语句必须 `;` 分隔，且写后必须读回验证。
10. **Cypher map 字面量键用裸标识符**（本版 Neo4j 不接受双引号字符串键）：`SET n += {name: 'x'}` 而非 `{"name": ...}`。
11. **双后端（Memgraph/Neo4j）聚合兼容**：多段 `OPTIONAL MATCH` 后**禁止直接 `RETURN` 聚合**（collect/count/sum 跨段引用 → Memgraph `Unbound variable` 崩，Neo4j 正常）。每段后紧跟 `WITH <锚>, collect(...) AS ...` 物化再进下一段；聚合后 `ORDER BY` 只用 RETURN 别名（`ORDER BY t`，禁 `ORDER BY e.start_time`）；collect 物化后计数/过滤用列表推导并显式滤 null 项（`x IS NOT NULL`）。段数 ≥3 或混合行粒度时优先拆多条简单查询，Python/LLM 侧汇总。（仅读查询；建议 JSON 写语句仍禁 WITH，见 suggest_lint.py R5）
12. **禁 pattern comprehension** `[(a)-[:r]->(b) | expr]`（Neo4j 独有，Memgraph 不支持）——改 `OPTIONAL MATCH` + `WITH ... collect(...)`，或拆查询。
13. **谓词/CASE 内避免 `IN` 字面量列表**（Memgraph 对 IN+负数列表 parse 崩；字符串字面量列表未验证不赌）：常量多值判断用 `=` + `OR`；动态 id 集合的 IN 可保留（服务器 Memgraph 验证清单项）。计数用 collect 物化 + `size([x IN l WHERE ...])`。
14. **属性值禁备忘/解释性文字**：不写日期注记（「2026-11-10 修改」）、编号引用推导（「I31+I39→…」）、归属标注（「（归属林梦）」）——属性只存当下有效值，变更历史不落图。占位文字（如「内容待补」）允许。

## Event 图拓扑铁律（图结构契约，写边/建节点前必读）

- **Event 定位一律 `occurs_at → Location`**（一跳；N:N——跨地点事件多挂）；细化 `Event ─refines{sync:true}→ SubEvent`（1:N，event-stager 产生；sub 是机位层演出物化，只挂 `anchored_at → Scene` 与 `appears_as → IllusDesign` 两边——**Event 直挂这两边为违规**；删父 Event 连带删 sub；时间轴/分节查询只碰 Event label）。`SubEvent.type` 是拍的展示方式（必填四值：normal 普通演绎 / video 视频过场 / comic 连环画 / narration 旁白过场）——非 normal 的拍是过场拍，过场拍本身就是过场本体（产物以它为锚，不另建节点）：不写进小说与事件级 ink 的正文，ink 里只留一行记号 `cutscene: 类型 // 拍 id`。
- 节成员 `Section ─includes{order}→ Event`（order=事件 time 序）；空间链统一父→子：`Location ─part_of→ Spot ─realizes→ Scene`。
- **事件细化入库即入管线**：建 SubEvent 的那条语句必须同时 `SET e.status = coalesce(e.status, 0)`——事件一有 SubEvent 就是已细化，`Event.status` 此刻起是 `0`（两条车道的共同起点）；父事件还没有 status 才写，已有值不动。`.claude/scripts/suggest_lint.py` 的 R7 锁着缺这句的（Dashboard 的 `cypher_lint.py` 同规格，改规则两侧同改）。**建拍的语句必须同时把 `SubEvent.type` 写成四值之一**（展示方式 normal / video / comic / narration，Schema `剧情/SubEvent.md`，必填；写法固定在建拍语句的 `ON CREATE SET` 里 `sub.type='<值>'`），护栏 R8 锁着没写或值在四值外的（同样两侧同改）；非 normal 的拍是过场拍：不写进小说、不占机位，事件级 ink 里在它该出现的位置只留一行记号 `cutscene: <类型> // <拍 id>`（进图是 `op=cutscene` 的行，`kind`=展示方式、`sub_id`=拍 id，运行时跳过）。建事件时（还没有 SubEvent）不写 status；推进器不代置 0。
- **Event 间禁建 `evt_relation`**（先后时序由 `Event.start_time` 字符串序承载），事件因果一律 `leads_to`（仅 `Event→Event` 单向）。**Info 无出边，只有一个 `Info` 标签、按何时为真分两类、挂靠边互斥**：**固有 Info**（开篇前就已为真）挂 `(Character|Location) ─has_info→ Info`（title 写「维度：值」不带宿主名）——开篇前的事实不建前史事件；**事件 Info**（故事内某动作使之成立）挂 `Event ─establishes→ Info`（成立轴：该事件使事实成立，恰 1；成立动作在已建的这场戏里发生），成立动作在戏外或那场戏不建的改挂 `(Character|Location) ─origin_of→ Info`（出处轴；开始为真的时刻记在 Info 的 `start_time`，留空 = 任意时刻）。知晓分布挂认知四边 `Character ─has_cognition→ Cognition ─about→ Info` + `Event ─forms→ Cognition` + `来源 ─source_of→ Cognition`（forms 与 source_of 可选；来路 `Cognition.channel`：SELF / WITNESS / TOLD / REMOTE / INFERRED，`TOLD` 必带 source_of）。forms 可选：有 forms=在该锚事件得知；无 forms=开篇前就知道的前史认知，只能指向固有 Info；**forms 锚不得早于事实的成立时刻**（establishes 事件的 start_time，或 Info 自己的 `start_time`）；「参与即知情」已废止——involved 不推导任何知情；宿主（has_info / origin_of 的挂靠方）默认自知名下的事实——事件与信息之间不走因果边。节点一律 `Info` 标签，固有 / 事件按挂靠边判别。**分支事件（挂 condition）照常建 Info/认知**——图是 run 无关的：跑团端按周目已选支线过滤（非本支的事件与锚在其上的认知对其他支线的 run 不可见，跨支不泄漏），运行时按玩家选择状态分流（节级 ink 的条件分流行），洗稿车道的节定稿不分周目（全部分支都在一份 ink 里）；仅 Choice 兑现事件（选项本体）不提 Info——选项兑现归玩法层，口径与例外见 event-ideator §3 分支纪律。
- **人物时空/关系区间边**：`Character ─at→ Location`（type=居住|工作|暂驻）与 `relation` 的 start_time/end_time **必填**；久远/无法推导写哨兵 `开篇前`、持续中写 `至今`（哨兵不参与字符串序比较，区间查询须特判）。事件时人物所在地 = 覆盖该事件 start_time 的 at 区间（多条覆盖取最短，常态长区间兜底）；远程在场事件（电话/连麦）各参与人各自查 at 边，与 occurs_at 机位端解耦。
- Event 激活条件写 `Event.condition`（`choice:<id>[<n>]` 表达式，序号 = option 按 label 字典序的 1 基编号，`|` 为或，语法见 [00_init/Schema/剧情/](00_init/Schema/剧情/)；节级 ink 里挂条件的支线成组分流，拼节器给它们取 stitch 名）。
- **占位节点**由 event-ideator（叙事基础域：Character/Location）与 event-stager（演出域：Spot/Scene/CostumeStyle/IllusDesign + 随 IllusDesign 占位同建的锚点占位 StandingIllustration `static=1`）经建议 JSON 创建——Character/Location/Spot 为裸节点（**无 status**，缺口由内容缺失/结构表达）；Scene/CostumeStyle/IllusDesign/StandingIllustration（锚点）为流水线 status=0 起点。实现 agent 入口查询圈占位消化（裸节点按结构判据，如占位 Character=缺 has_appearance）。**占位 Character 的细化（priority/常驻地/基础固有 Info）由 entity-refiner 承担**：共识/定稿条目就地追加「细化：」块（event-design agent 调度，ideator/stager 不感知），物化随 suggest-consumer 建议 JSON——常驻地一律新增带人名后缀的保留名占位「居住地点占位·<人名>」「工作地点占位·<人名>」（后缀即消歧，同名查重照常）+ `at` 边，工作地与居住地同地点时只写居住；豁免口=退休/无业类事实进基础固有 Info（`has_info`）。**priority 生产链准入**：Character P0~P5（P5 纯提及不进）/ Location P0~P3（**占位恒 P3=锚点级，不进空间化生产链**，需要时提案改级）——各排除自己最低级，无值=未评级。P5 角色的台词在 ink 里不写说话行，写成代述行 `旁白:【角色名】:原话`——不上台、不选绘、不配音，写法见 section-voice-publisher 的方言规范「不出图的角色的台词」。

## 容易踩的坑（status / 级联 / 分发 / Godot 运行时）

- **`status=-1` 与 `status=0` 都视为"需生成/需推进"**。查待办时**禁止**在 WHERE 加 `status >= 0` 把 `-1` 滤掉——这是最常见的失误源。调度判据**只看 status，不看产物文件是否存在**；`-1` 必须重新生成并**覆盖**旧产物，禁止因文件已存在而跳过，也禁止读旧 prompt/旧图。
- **判断"节点有无 status"必须用 `is not None`**——`status=0`（待处理）是合法 falsy，真值判断会误隐藏。
- **写边严格按 Schema 方向（上游→下游）**。方向写反会让 MATCH 静默返回空，进而误报"节点未创建"。例如 `IllusDesign` 是 `outfit_for`/`produces` 的**入边目标端**，不是源。
- **级联下游重置为 `-1`**（不是 `0`；design.md 验收标准里写 `0` 是笔误，以代码为准）。
- **root viewport 的 `size` 是物理像素，Control 布局要逻辑坐标**：手动铺满 UI 一律用 `get_viewport().get_visible_rect().size`。Web hidpi / stretch expand 下两者不同（曾致根 Control 随窗口形状 ±5~10% 错位、子层溢出裁切）。同理背景 `TextureRect` 默认 STRETCH 会无视纵横比拉变形，galgame 背景用 `STRETCH_KEEP_ASPECT_COVERED`。
- **文件名/目录名/manifest 键禁用裸 Base62 id**——NTFS 大小写不敏感，同批雪花 id 共享前缀仅末位大小写异（如 `QZXoBBWJMG`/`QZXoBBWJMg`）会同目录撞名。凡进文件系统/运行时键一律 `to_hexid`（见「ID 约定」），图内部 join 用裸 Base62。
- **Web 端 `HTTPRequest` 只认绝对 URL**（裸相对路径报 `Invalid URL scheme`），且自动解压只支持 gzip 不支持 br——所以 R2 上章包类"游戏端下载"的对象不能设 `Content-Encoding: br`，只有浏览器侧加载的 index.wasm/index.pck 可以。
- **正式场景的立绘层是 `AnimPortraitLayer`（2026-11-29 起）**：`Game.gd` 建的立绘层是 `scripts/ui/AnimPortraitLayer.gd`（继承 `PortraitLayer.gd`），并把 `ScriptInterpreter.line_ready` 接到它上面（这根线只对旧格式条目有用；立绘视频 **同键保持、换键才播**——2026-12-03 用户裁定，起播由 `portrait_changed` 完成）。立绘动画是一份独立的 side manifest `99_game/data/portrait_anims.json` + 雪碧图 `99_game/assets/portraits_anim/`，由 skill `standing-video-finish` 的 `install.py` 写，不经 chapter-publisher——发布章不会重装或摘掉它。**别往 `data/manifest.json` 里加动画段**（`Manifest.gd` 只认固定 7 段，`--rebuild` 会重写整份）。装完要让 Godot 导入一次：没导入的图运行时不算存在，那段会悄悄回退静态。
- **运行时的分支**（`99_game/scripts/autoload/ScriptInterpreter.gd`，不入 git——改之前先备份到 `.tmp/99_game-backup-<日期>/`）：玩家在 `choice` 行选定选项即记选择状态 `choices`（Choice id → 选项序；选项带 `cond` 时），跨章存活、进存档（存档版本号不动，旧档没有这个键当作空）、新游戏清零；`gate` 行按序求值、跳第一条为真的去向，全假落到下一行；选项与 `jump` 的 `to` 在章内跨场景段找标签（切到那个段再进入）；带 `next` 的选项发 `chapter_next`，`Game.gd` 按 `chapter_no` 接下一章（`GameManager.next_chapter_stem`），没有下一章回标题。

## 凭证（settings.json，已 gitignore）

`settings.json`（项目根，已在 `.gitignore`）持有 `neo4j_password`、`ofox_api_key`，以及 R2 部署凭证 `cloudflare_account_id` / `cloudflare_access_key_id` / `cloudflare_secret` / `cloudflare_bucket`（桶 `proxy-love`，token 限单桶无 ListBuckets 权限；[deploy_r2.py](99_game/tools/deploy_r2.py) 读，env `R2_*` 优先）。密码优先级：`--password` 参数 > `NEO4J_PASSWORD` 环境变量 > 向上搜索到的 `settings.json`。OfoxAI key 由 [infra-image-generator](.claude/skills/infra-image-generator/scripts/ofoxai_api.py) 从同一 `settings.json` 读。跑团守护进程（`Harness/tabletop-dialoguer/`，独立工具）的凭证在 Harness 根的 `settings.json`，不读本文件；键名与这里相同（`neo4j_password`、`tabletop_llm`：provider / base_url / model / api_key，两协议 anthropic / openai 兼容；`tabletop`：各项上限、`graph_python`、`draft_root`）——**Neo4j 改密这里和 Harness 那份都要改**。草稿默认写 Harness 根的 `24_跑团草稿/`（那边 `tabletop.draft_root` 可改）；Harness 的全图推进器 `pipeline-driver` 读同一份 `settings.json` 的 `pipeline_driver` 节（不配走默认值）；环境变量 `NEO4J_*`、`TABLETOP_LLM_*`、`TABLETOP_CYPHER_PYTHON` 优先；说明见 `Harness/tabletop-dialoguer/references/运维.md`。**治理后台凭证在 dailian-dashboard 仓库根的 `settings.json` 管理（env `NEO4J_*` 优先，模板见其 settings.example.json）——`neo4j_password` 与本项目根仍是两份，Neo4j 改密两处都要改**。

## 临时文件（.tmp/，已 gitignore）

一切**临时要执行的文件**——一次性 .py 脚本、批量 .cypher 文件（`cypher_exec.py -f` 用）、任务/中间 JSON、候选下载、skill 工作区——一律放仓库根 `.tmp/` 下，禁止散落项目根或其他生产目录污染 git status。skills 已有约定子目录（`.tmp/novelist/`、`.tmp/ambient/` 等）与命名前缀（`.tmp/voice-tasks-<stem>-sec<MM>.json` 这类），沿用既有模式。临时文件用后即删（skill 收尾步约定），不留跨轮残留；需要长期保留的产物不进 `.tmp/`，写不进 git 的东西也不要指望它长期存在。跑团守护进程的状态仓不在这里：它随工具走，在 `Harness/tabletop-dialoguer/.tmp/tabletop/`（`<事件 hexid>/journal.jsonl` 是断点续跑的唯一真相，运行中与待续跑的事件不得手工清理；丢了只是重跑，不丢图状态）。

**例外——立绘视频（StandingVideo）的固定工作区在 `.cache/char-stand-video/`，不放 `.tmp/`**（2026-11-30 用户裁定）：里面有几样要跨会话长期留着、又不入 git 的东西——还没装进游戏的原片（`work/nodes/<视频 hexid>/raw/<运行名>/`，批准之后的抠像、重抠、复查都要它）、每段必留的端点图（`work/nodes/<视频 hexid>/endpoints/`：透明底参照 ×2 + `align.json`，复查与进游戏都要它，原片清掉之后也留着）、手写的着装档案 `outfits/`、动作表 `motions*.tsv`、安装报告 `install_report.json`。不得当临时文件清理；原片和端点图都不在产物目录里，产物目录里也没有任何记录文件（只有 `prompt.md`、`video.mp4` 与批准后的 `frames/`）；原片唯一的清理入口是 skill `standing-video-finish` 的 `finish.py clean`（只清已装进游戏且成品帧没变过的段的 `raw/`，不清 `endpoints/`），时机由用户定。

## ID 约定（id 锚定）

节点 ID 用雪花算法 Base62 编码（如 `Nv93TkkkgC`），全局唯一、**无前缀**；节点 name/title 是纯显示名，**不锚定任何目录/文件名/运行时键**（改名零漂移）。两种形态按用途严格区分：

- **图内部 join / MERGE 锚**：裸 Base62 id（`MATCH (c:Character {id:'…'})`）
- **文件系统路径段 / manifest 键 / voice_key / 章 stem**：**hexid**（`to_hexid(id)` = 16 位小写 hex，与 Base62 互逆；NTFS 大小写脱敏——裸 Base62 进文件名会同批撞名）

```bash
python "${CLAUDE_SKILL_DIR}/../../scripts/snowflake_base62.py" -n 1 -q        # 生成新 id
python .claude/scripts/snowflake_base62.py -x <id1> <id2>                     # 批量 id → hexid
```

引用已有叙事节点时通过**名称查 ID**（`MATCH (c:Character {name:'陆择'}) RETURN c.id`），不靠前缀推断。六域目录规范：`06_角色美术/<char>/<ds>/<costume>/立绘/<stand>`、`06_角色美术/<char>/<ds>/<costume>/立绘视频/<video>`、`07_场景美术/<loc>/<loc>.svg`（平面图，布局真源）与 `07_场景美术/<loc>/<spot>/<spot>.build.py`（Spot 脚本）及 `…/<scene>/<layer_type>/`、`13_BGM/<bgm>/<bgm>.md|.wav`、`14_声音设计/<char>/ref.wav`、`15_声音/<ch>/<block>/<行>.wav`、`25_剧本/ch<NN>/sec<MM>/`（编号目录——人读区例外，title 改名零漂移）。

## 常用命令速查

```bash
# ── 图数据库（需本地 Neo4j 运行于 bolt://localhost:7687）──
python .claude/scripts/cypher_exec.py -c "MATCH (n:Character) RETURN n.name AS name LIMIT 10" --json

# ── Godot 游戏（需 Godot 4.3+；Godot 4.7.1 在 D:\godot\）──
#   编辑器导入 99_game/project.godot，F5 从标题→「开始游戏」进首章（chapter_packs 中 chapter_no 最小章，stem=hexid）
cd 99_game/tools && pip install -r requirements.txt       # 数据校验（无需 Godot）
cd 99_game/tools && python validate_chapter.py ../data/chapters/04d61c7518000000.json ../data/剧本.schema.json   # 章 JSON 文件名=hexid(Chapter.id)
cd 99_game/tools && python -m pytest test_validate.py -v   # 预期 3 用例通过 + CLI 输出 OK
godot --headless -s addons/gut/gut_cmdln.gd -gdir=res://tests -gexit   # GUT 单测（需装 Gut）

# ── Web 发布到 R2（先关 Godot 编辑器！字体会被临时子集覆盖）──
python 99_game/tools/publish_web.py    # 子集化→headless 导出→(按开关)章包→恢复字体；产物在 Desktop/export
python 99_game/tools/deploy_r2.py      # brotli 上传 R2；--dry-run 只看计划
```

无全局 lint / formatter；Python 用系统解释器（开发环境 3.14）。声音链用隔离环境 `env/.venv-qwen`（gitignore）；其余目录无 `.venv`。

## 何时用 skill / agent

- 要走事件叙事链的任一段或全链（新事件启发到建议 JSON 执行写回的编排分发）→ `event-design` agent（强交互编排层：入口四态分诊——新想法/锚点→ideator、共识文档→stager、图中事件→stager 图模式、待消费文档→consumer；stager 定稿后同轮连推 consumer；**consumer 执行确认门必停等用户本人**；不跨链调 char/scene/plot）。
- 要产出新 Event、构建/对账故事线（StoryArc）或补全叙事基础（六模式启发：动机链/质感/间隙/后果链/因果回溯/故事线填充；一次一问+每问附推荐答案，迭代到共识后显式确认；产 Event+involved/occurs_at 边+Character/Location 占位+Info（事件 Info 挂 establishes，成立动作在戏外或那场戏不建的挂 origin_of；开篇前已为真的固有 Info 挂 has_info）+全量认知条目（Cognition：知情者/偏差者——故事内得知的给 forms 锚与来路 channel、开篇前就知道的标前史，被告知的挂 source_of，封闭世界漏建=不知情）+StoryArc 与 comprises 边[I4 建线/扩线，I5 对账更新 description——唯一允许改既有节点属性的例外]，零图写入）→ `event-ideator`（事件启发传 char 和/或 base event，arc 故事线单独给则走建线/填充/对账支线；产 `02_剧情数据/<日期>_<主题>_共识.md`——默认交 event-stager 消化拆解，纯 I 轮次[仅 I4/I5 或明示不拆]交 suggest-consumer 直消；存量图缺口发现用 dashboard 体检页，补全同走本 skill）。
- 要做存量 Info/认知盘点（全量/按章/分支段重盘/知情补全）→ `event-ideator` 盘点支线（传「盘点范围」单独触发，流程与执行口径在 skill §6，陷阱与判例在 references/Info盘点判例.md；产 `<日期>_Info盘点<范围>_共识.md` 交 suggest-consumer）。
- 要细化事件到机位层（SubEvent）并占位物化演出缺口 → `event-stager`（双入口：**共识文档**——消化共识产合并定稿[I 域照抄+S 域追加]，或**图中事件** id/title 列表/时间窗——存量细化产纯 S 域定稿；四步：前置核验[preflight.py `--consensus`/图内 selector：缺叙事基础实体报错停止，占位实体演出资源为零是预期态] → 拆 SubEvent → 占位物化[Spot/Scene/CostumeStyle/IllusDesign status=0] → 逐 event 拍板产 `<日期>_<主题>_定稿.md` 交 suggest-consumer；每批交互默认 3 event）
- 要严检消费共识/定稿/补全文档并组装建议 JSON → `suggest-consumer`（严检 Schema+组装 cypher+lint 全 PASS；**执行确认门**——用户明确同意后单事务执行写回+读回验证，不经 dashboard；不同意留 dashboard 建议弹窗人工备选）
- 要推进某角色的整条美术链 → 调 `char-design` agent（传角色名或 ID）。**2026-12-03 起立绘归它**：锚点立绘与选绘提的表情变体占位（`section-voice-publisher` 选绘只提需求、建 `status=0` 占位）都由它调度 `char-stand-designer` 出到待审为止；plot-design 不再出立绘的图，只核对本节 uses 立绘并汇报。立绘视频仍由用户直触。
- 要给已批准的立绘出「锚点 → 立绘」的视频（StandingVideo）、或重做被级联作废 / 在 dashboard 被驳回的立绘视频 → `char-stand-video`（传立绘 id、视频 id 或节 id；立绘 `status=11` 才推进，视频节点不存在时兜底建；**只给 priority 为 P0 / P1 的角色出**（未评级按 P2，不出；门只管生成，已有的视频不受影响）；**流程到 `status=10` 为止**——不抠像、不进游戏，人在 dashboard 看绿底原视频审批；**不出任何图**：锚点（平静立绘 `static=1`，图由 char-stand-designer 出、dashboard 批准）只做前置检查，不是「已批准（11）且合格」的着装跳过并给出对应命令；调度方待定，目前用户直触）。
- 锚点立绘（每套着装一张平静站姿，立绘视频的首帧）：占位 → `char-illus-designer`（出设计图时 ensure 兜底；也可直跑 `standing_anchor.py ensure --illus <id,…>`）；出图 → `char-stand-designer <锚点立绘 id,…>`（批量可并发；过机器判据后 status=10，dashboard 批准）。状态与判据的口径在 `.claude/scripts/standing_anchor.py`（`check --pending` 会直接给出该出的立绘 id）。已有立绘视频的着装不自动重出锚点，只报告。
- 立绘视频在 dashboard 批准之后要抠像并装进正式游戏、被驳回 / 作废的要从游戏里下架、抠像算法变了要重做抠像 → `standing-video-finish`（入参可选：视频 / 立绘 / 节 id，不给 = 全部；只动已批准的段，对图的唯一写入是 `frames_path`，不审批、不改 status；重做抠像不用重新审批）。
- 要推进某场景的美术或 BGM → 调 `scene-design` agent（BgmTrack 缺口由其编排 `bgm-designer` 兜底建并产描述；wav 由用户手动生成归档）。**场景背景出图走 Blender 链**：真源是 Location 的平面图（`07_场景美术/<loc>/<loc>.svg`，布局只在这里写）与 Spot 脚本（`<spot>/<spot>.build.py`，Spot 的 `dsl_path` 以 `.build.py` 结尾），脚本与平面图冲突时改脚本（门默认闭合，平面图上写了 `data-open` 的才是通道；体块只给没人刻画的分区）；`blend_run.py` 按平面图出外壳并跑各脚本组装 → 读数与报警（只报不拦，FAIL 只有执行类的错；`CHECK_LOC` 另查全量物件的出房 / 悬空 / 穿层 / 挡门）→ 平面图叠机位 → 俯视剖面图 → 渲染参考图 → 脚本拼提示词 → 以渲染图为参考出图；自检读数为主、读数过了才看图，至多 3 轮；平面图改过之后按 scene-designer 规程第 8 节对齐脚本。写脚本前必读 scene-designer 的 `references/blend-build-v2.md`——整条链、用户定的规矩（不要再问）、读数表、新机器自检、已知缺口与术语都在里面，房间太空怎么补家具见同目录的 `furnish.md`，江边、桥上、山顶这类开放大场景的机位与远景也在规程里（机位朝纵深、栏杆透空让落差露出来、远景建成有名字的登记件）；**这条链没有实施文档，也没有交接文档**，现状不靠文档交接：图上查 `Scene` / `SceneLayer` 的 status，Blender 侧跑 `blend_run.py status`（不带 `--loc` 是全库）。推进器不推 P3 地点，要让某个地点进场景链先提它的优先级。推进器运行内的出图自动出，此外手动出图先说明；环境变量 `SCENE_BG_NO_I2I=1` 可把关掉出图（只 dry-run）。产物目录 `07_场景美术/<loc>/` 只放平面图、Spot 脚本和各 Scene 的产物，没有状态文件（图层的状态在图上的 `status`）；blend、读数与诊断图在工作目录 `.tmp/scene-bg/<loc>/`，每次运行重画，不入库。改了机位构图的人（物件、门窗、相机）把该机位的图层置 -1，待审的和已批的都置，只改灯不算。
- 要推进某一节的定稿 / 配音 / 环境音 → 调 `plot-design` agent（传节 id；节在待定稿时按成员事件的草稿状态分流：**洗稿车道不挂条件的成员事件级 ink 全是 11 调入口 skill `ink-washer` 拼节（没批的支线先不写，节标裁剪预览），跑团车道的跑团草稿全是 11 调 chapter-dialoguer 定稿**；没全到位它只指路——没交轻小说的去 dashboard 事件页出信封 / 交稿，轻小说已交而事件级 ink 没洗的去事件页洗 ink，待审的（事件级 ink 或跑团草稿）去事件页批，没出的交给推进器；洗稿器报信封过期 / 重出后没重新交稿的，去事件页重出信封、核对轻小说后重新交稿；plot-design 不拉跑团、不出信封、不洗 ink、不替人批、不替人重出信封或重新交稿）。
- 要为某个已细化的事件产跑团草稿（跑团车道）、查看跑团进度或上线前自检 → `tabletop-dialoguer`（本仓库里的 skill 只是入口说明，实现是工作区 `Harness/tabletop-dialoguer/` 下的独立工具；守护进程脚本 `tabletop_runner.py`：`run --event <事件id>`（`--dry-run` 零 LLM 先看结构）/ `consume` / `status` / `pick` / `abort` / `doctor`。**agent 只拉起命令并转述 JSON，不自己演**；产 跑团草稿.md（落盘工作区 `Harness/24_跑团草稿/`）并置 Event.status 0 / -1 → 10、记 draft_path（唯一图写入），草稿要人在 dashboard 审；通常由 Harness 推进器按事件调度，直触亦可）。
- 要把不挂条件的成员事件级 ink 已全批的节拼成台词、看哪些节能拼、或洗稿器报错 → `ink-washer`（本仓库里的 skill 只是入口说明，实现是工作区 `Harness/ink-washer/`；`ink_runner.py status` / `assemble --section <节id> [--dry-run]` / `check --section <节id>`；**agent 只拉起命令并转述 JSON，不自己写 ink**；拼成后节置 10 定稿待审，人在 dashboard 定稿查看页对照润色改动审。通常由 Harness 推进器派发或 dashboard 看板「拼节」按钮直触）。洗事件级 ink（`wash --event <事件id>`）同理，入口在 dashboard 事件页「洗 ink」；出信封、交稿在 dashboard 事件页或 Harness 推进器，本仓库没有对应的 skill。
- 要把全图往前推一轮（人物 / 场景 / 剧本一起，或只推某几个）→ Harness 全图推进器 `python ../Harness/pipeline-driver/scripts/pipeline_driver.py plan --format md`（只读看计划）→ `run`（无头 Claude Code 会话在 Asset 根下跑 char-design / scene-design / plot-design；事件车道默认是洗稿——开跑前批量出信封、登记交稿，轻小说已交的事件调洗稿器洗成事件级 ink（挂条件的支线一样洗），不挂条件的成员事件 ink 全批的节调洗稿器拼节（没批的支线先不写，节标裁剪预览），两步之间隔着事件级 ink 的人审；跑团车道可开关；推到审核状态就停，人审完再 `run`）。本仓库里没有它的 skill——入口就是这条命令，说明见根 CLAUDE.md 与 `Harness/pipeline-driver/README.md`。
