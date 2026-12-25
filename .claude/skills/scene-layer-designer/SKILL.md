---
name: scene-layer-designer
description: |
  推进 SceneLayer 图节点（场景背景：渲染参考图 → 提示词 → 图生图 → 产物写入；V1 仅 background 层，floor/decor/mask 留 V2）。
  出图分流：源 Spot 的 dsl_path 以 .build.py 结尾走 Blender 链（build 脚本 → 渲染 → 提示词 → 带参考图出图）；为空走 scene-prompt-assembler 自由文本链（存量回退）。
  在需要生成场景背景图、推进或重做 SceneLayer 节点、或发现场景缺背景产物时使用（由 scene-design agent 编排触发，亦可用户直触）。
argument-hint: <scene_id>
arguments:
  - scene_id
allowed-tools: Read, Bash, Write, Edit
---

> **status=-1 = 作废重做**：当 SceneLayer 被 sync 级联重置为 `status=-1`（Scene 被编辑），或改了空间脚本后指纹门把它置 -1 时，即使 `prompt_path`/`image_path` 已存在，也**必须重新生成并覆盖**。`-1` 与 `0` 都视为「需生成」起点；`-1` 明确表示有旧产物要覆盖，**禁止因文件已存在而跳过**，**禁止读旧 prompt / 旧图**。

# 场景图层（SceneLayer）

为场景的每个所需图层生成背景图，推进 SceneLayer 节点并绑定 `has_layer` 边（Scene → SceneLayer）。图层组合由 Scene.scene_type 决定。

空间脚本是空间事实的真源，本 skill **不改脚本**：脚本报错、没相机、渲染尺寸不对，回去找 scene-designer。读数与自检循环见 [scene-designer 的 v2 速查](../scene-designer/references/blend-build-v2.md)。

## 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| scene_id | 场景节点 ID（图上 `n.id`，hexid 形态） | 必传 |

## 流程（三段式：查状态 → 完成任务 → 保存结果）

> 本 skill 是 status 的唯一写入点。Blender 链上渲染、提示词、出图都由 `.claude/scripts/blend_run.py` 做——提示词由脚本拼，不经 LLM；出图那一步它调 `infra-image-generator` 的脚本。

### 1. 查询目标节点状态

通过 `${CLAUDE_SKILL_DIR}/../../scripts/cypher_exec.py` 查询上游 Location/Scene + 已有图层：

```cypher
MATCH (l:Location)-[:part_of]->(sp:Spot)-[:realizes]->(s:Scene {id: '<scene_id>'})
OPTIONAL MATCH (s)-[:has_layer]->(sl:SceneLayer)
WITH l, sp, s, collect(sl) AS layers
RETURN l, sp, s, layers;
```

> Spot 的 name/kind/description 是空间语义来源；Scene 的 vibe/deco/time_of_day 驱动查图导出，由 `blend_run.py` 自己取，不用手传。

- **前驱校验**：`s.status >= 1`（Scene 已由 scene-designer 设计），否则停止并提示先推进场景设计。
- **所需图层**：按 scene_type 查映射表（定义见 [场景美术/边.md](../../../00_init/Schema/场景美术/边.md)「scene_type 与所需图层」，以该表为准不复述）。
- **目标节点判定**：对比所需图层与已有图层（layers）；为缺失的 layer_type 生成新 snowflake id：
  ```bash
  python "${CLAUDE_SKILL_DIR}/../../scripts/snowflake_base62.py" -n <缺几个> -q
  ```
  已有图层按 status 决定推进起点（`-1`/`0` 需生成，`10` 待审不可推进，`11` 已完成跳过）。
- 记录 `l.id`/`sp.id`/`s.id`（产物路径段用，图上 `n.id` 就是 hexid；name 仅展示，目录不锚 name）。
- **分流看源 Spot 的 `sp.dsl_path`**（Scene 节点不持有 dsl_path）：
  - 以 `.build.py` 结尾 → **Blender 链**（本文件的主流程）；
  - 为空 → **模式 A**（自由文本链，没建模的存量回退面）；
  - 以 `.yml` 结尾 → 没迁移的旧链：停止，汇报「Spot 未迁移，先跑迁移工具」，不读不写 room.yml。

> **V1 限制**：当前仅实现 `background` 层。命中 `floor`/`decor`/`mask` 时记日志「TODO：V2 实现」并跳过，不生成产物、不建节点。

#### 前置门（Blender 链，出图前必跑）

```bash
D:/python/python.exe ${CLAUDE_SKILL_DIR}/../../scripts/blend_run.py status --loc <l.id>
```

在输出里找本机位那一行 `STATUS <scene_id> <名> gate=… fp=… render=… layer=… spot=<sp.id> migrated=…`：

| 字段 | 取值 | 怎么办 |
|---|---|---|
| `migrated` | `1` | Spot 脚本带迁移标记，物件没补完。**停下，返回 `ENRICH_NEEDED <sp.id>`**——由 scene-design agent 先派 scene-designer 补家具，再回来出图。不改脚本、不出图、不写图 |
| `gate` | `FAIL` | 执行类的错挡住这个机位（相机跑不出来、脚本里没相机、渲染尺寸不对）。停下，把它的 `CHECK_ FAIL` 行原样写进汇报，回去找 scene-designer 修脚本。`WARN` 不挡出图，由 scene-designer 看图裁 |
| `gate` | `NOCHECK` | 还没跑过门禁，或 `render` 是 `missing` / `stale`：先跑下面的 `all` |
| `fp` | `FP_DIFF` | 构图变了、批准失效：这个图层应已是 -1，照常重出 |

（Windows 上用 `D:/python/python.exe`：PATH 上的 `python` 是 Dashboard 的虚拟环境，没有 requests、numpy、PIL；别的系统用带这几样的 `python3`。）

### 2. 完成任务

**先读字段表**：Read [SceneLayer.md](../../../00_init/Schema/场景美术/SceneLayer.md)——字段全集以该表为准，不凭记忆写字段。

按当前 status 单轮直推到图片完成（待审 10），逐个所需图层推进（V1 仅 background）：

#### Blender 链：渲染与提示词

```bash
D:/python/python.exe ${CLAUDE_SKILL_DIR}/../../scripts/blend_run.py all --loc <l.id>     # build → check → plan → render → prompt，不花钱
```

组装 → check → 平面图叠机位 → 渲染 → 提示词一次跑完，产物目录 `07_场景美术/<l.id>/<sp.id>/<s.id>/background/`。读输出：

- `CHECK_DONE … FAIL 0`：继续。有 FAIL 时挑出本机位的 `CHECK_ FAIL` 行——是本机位就停下汇报，不是本机位的不影响。WARN 不挡出图。
- `PROMPT_OK <s.id>`：提示词已落 `prompt.md`。`PROMPT_SKIP` 说明这个图层已是 10 / 11（那张图审过或待审），本 skill 不会被派到这种状态；遇到了就停下汇报。
- **主审**（交互式直呼时）：把 `render_slots.png` 交给用户看——构图、机位、立绘三槽是否安全、要给人看的东西在不在对话框和立绘的后面。**用户点头才出图**；主审意见（「右边太挤」「视平线低了」）属于平面图或空间脚本，转回 scene-designer 改，本 skill 不改脚本。无人值守（推进器运行内）时跳过主审，没有 FAIL 就出图。

#### Blender 链：出图（付费）

交互式直呼：用户看过参考图点头之后才出。无人值守：推进器运行内的出图自动出，不加付费闸。

```bash
D:/python/python.exe ${CLAUDE_SKILL_DIR}/../../scripts/blend_run.py i2i --loc <l.id> --scene <s.id> --yes
```

以 `render.png` 为参考、`prompt.md` 为提示词出成图 `background.png`，另存一张叠了界面区的 `background_slots.png`，并把这次的指纹记进 `07_场景美术/<l.id>/<l.id>.fp.json`。读输出：

- `I2I_OK`：成图落盘，进段 3。
- `I2I_PLAN`：没有真出图——不带 `--yes` 是 dry-run，或环境变量 `SCENE_BG_NO_I2I=1` 关着出图。**不写图、不建节点**，汇报「出图被挡住（dry-run）」。
- `I2I_ERROR`：出图失败。**不写图**，由调用方决定重试或报告。

出图只走这一条命令（它内部调 `infra-image-generator` 的 `ofoxai_api.py`，一张参考图、1536×1024），不绕过它手调接口。

#### 模式 A（dsl_path 为空——没建模的存量回退面）

使用 Skill 工具调用 `scene-prompt-assembler`，参数 `background '<data_json>'`（自由文本组装）：

```json
{
  "scene": {
    "id": "<scene_id>",
    "scene_type": "<scene_type>", "name": "<scene_name>",
    "time_of_day": "...", "vibe": "...",
    "deco": "..."
  },
  "location": {"name": "<loc_name>"},
  "node": {"id": "<layer_id>"},
  "output_path": "07_场景美术/<l.id>/<sp.id>/<s.id>/background/prompt.md"
}
```

scene 字段的值从步骤 1 查询的 Scene 节点属性读取。在 data 中声明 `output_path`；scene-prompt-assembler 写入该路径并返回 `PROMPT_PATH`。再用 Skill 工具调用 `infra-image-generator`，参数 `<PROMPT_PATH> <OUTPUT_PATH>`（文生图，无参考图），返回 `IMAGE_PATH`。

### 3. 保存结果（校验产物 → MERGE 兜底 → 推进 status）

**先校验产物**：`background.png` 在、能打开、1536×1024。不在或打不开就不写图（图与文件系统不漂移）：

```bash
D:/python/python.exe -c "from PIL import Image; im = Image.open(r'07_场景美术/<l.id>/<sp.id>/<s.id>/background/background.png'); print(im.size)"
```

`PROMPT_PATH` 与 `IMAGE_PATH` 都在 `07_场景美术/<l.id>/<sp.id>/<s.id>/background/`（同层配对）。对每个 background 图层一次性写入（节点不存在则兜底创建）：

```cypher
// 兜底建节点+边（ON CREATE 仅初始化，不覆盖已推进的 status）
MERGE (sl:SceneLayer {id: '<layer_id>'})
  ON CREATE SET sl.status = 0, sl.layer_type = 'background';
MATCH (s:Scene {id: '<scene_id>'}), (sl:SceneLayer {id: '<layer_id>'})
MERGE (s)-[r:has_layer]->(sl) SET r.sync = true;
// 写产物 + 推进 status
MATCH (sl:SceneLayer {id: '<layer_id>'})
SET sl.name = '<scene_name>-背景',   // ← SET 字段清单以 00_init/Schema/场景美术/SceneLayer.md 字段表为准，表外不加
    sl.prompt_path = '<PROMPT_PATH>',
    sl.image_path  = '<IMAGE_PATH>',
    sl.status = 10;                      // 图片完成即待审（直写，不经 submit）
```

**status 写入**：固定 `10`（待审，等待 dashboard 审批）。SceneLayer 是终端节点，无下游。人在 dashboard 批准时，dashboard 把当时的指纹记进状态文件——之后脚本改了、构图变了，批准自动失效。

## 参考文档

- [平面图与登记层速查 v2](../scene-designer/references/blend-build-v2.md) — 读数与报警、命令、自检循环
- 场景背景出图链的规矩与设计：[实施文档](../../../02_剧情数据/2026-12-25_场景背景出图链_实施文档.md)
- [场景美术 Schema](../../../00_init/Schema/场景美术/) — Scene/SceneLayer 字段、dsl_path 契约（挂 Spot）
- 图片生成：[infra-image-generator](../infra-image-generator/SKILL.md)（经 `blend_run.py i2i` 调用）
- id 锚定与 hexid：[snowflake_base62.py](../../../.claude/scripts/snowflake_base62.py)（`-x` 转换）+ [Schema总览](../../../00_init/Schema总览.md) ID 规则节
