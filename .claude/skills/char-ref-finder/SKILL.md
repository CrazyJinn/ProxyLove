---
name: char-ref-finder
description: |
  为角色节点自动取材最多 10 张真人参考照片候选（10 个不同的人、多样性铺开），经逐张 vision 目检筛选后落盘 `Asset/.cache/ref-image-candidates/<char_hexid>/` 并生成 `candidates.json` 与 `审阅单.md`，供用户在 Dashboard「🖼 参考图…」弹窗预览并一键选用。
  零图写入、不放正式 `参考图.jpg`、不改 `Character.ref_image_path`。
  在用户说「补参考」「找参考图」「参考图候选」「给<角色>找参考照」或角色缺参考图导致 DesignSheet 阻塞时使用。
argument-hint: <char_name_or_id>
arguments:
  - char
allowed-tools: Read, Bash, Write, WebSearch
---

# 角色参考图自动取材（char-ref-finder）

参考图不是 mood board，也不是姿态/场景参考，而是 `char-design-sheet` 首版三视图**图生图的单张真人外貌基准照片**（`06_角色美术/<char_hexid>/参考图.jpg`）。照片服装会被换成基础压缩衣、场景与姿态无关；`AppearanceStyle` 有值的字段压过照片，没值的维度随照片。本 skill 为用户铺开 **10 个不同面孔**的高质量候选，疏通参考图缺失阻塞。

> **红线**：本 skill **零图数据库写入**、**不触碰 `06_角色美术/<char_hexid>/参考图.jpg`**。启用参考图必须由用户在 Dashboard 生产看板点击「🖼 参考图…」弹窗两段确认完成。

---

## 流程（四步：只读查图 → 双渠道取池 → 逐张目检 → 固化交付）

### 1. 只读查 Character（取 `id / name / vibe` + `has_info` 固有 Info）

通过 `D:/python/python.exe .claude/scripts/cypher_exec.py`（在 `Asset/` 根下执行）只读查询角色基础信息与固有 Info（按 Schema，职业/家世/身份事实不进 `vibe`，必须顺带查 `has_info` 才不会漏掉关键气质线索）：

```cypher
MATCH (c:Character)
WHERE c.id = '<入参>' OR c.name = '<入参>'
OPTIONAL MATCH (c)-[:has_info]->(i:Info)
WITH c, collect(i.title) AS infos
RETURN c.id AS id, c.name AS name, c.vibe AS vibe, c.ref_image_path AS ref_image_path, infos
LIMIT 5
```

- 从 `name + vibe + infos` 提炼弱约束：性别、年龄段印象、社会身份/阶层感与气质基调。
- **性别无法推出时停止询问**：若仅凭 `name + vibe + infos` 无法可靠判断性别，先问用户一句再继续，禁止硬猜。
- 若 `ref_image_path` 非空，明确告知用户该角色已有参考图，本次**只产出候选与审阅单、不动现有 `ref_image_path` 与正式 `参考图.jpg`**。

### 2. 双渠道抓取待检池（pakutaso 5~7 + Pexels 2~4）

目标终选 10 张，先按 ~2~3 倍冗余抓取待检池到 `Asset/.tmp/ref-finder/<char_hexid>/pool/`（自动校验短边 ≥ 800px 与 SHA1 去重）：

1. **主力渠道 pakutaso（目标终选 5~7 张，先拉 15~22 张备选）**
   - 拼 2~4 组日文检索词（按硬标准 + 性别/年龄段，例如年轻女性：`正面 ポートレート 若い女性`、`笑顔 ポートレート 女性`、`全身 女性 ポートレート`；中年男性：`正面 ポートレート 男性`、`中年 男性 ポートレート`、`スーツ 男性 正面`）。
   - 执行脚本：
     ```bash
     D:/python/python.exe .claude/skills/char-ref-finder/scripts/fetch_candidates.py pakutaso \
       --char-id <char_id> \
       --queries "<词1>" "<词2>" "<词3>" \
       --limit 20 --max-per-series 2
     ```
   - 脚本自动排除 AI 图、按摄影师/系列轮询采样、下载 `_TP_V.jpg`（1600px 量级）高清图。

2. **补充渠道 Pexels（目标终选 2~4 张，先拉 8~12 张备选）**
   - 用 `WebSearch` 搜 1~2 组 `site:pexels.com/photo ...`（例如 `site:pexels.com/photo portrait front view young woman standing`、`site:pexels.com/photo asian middle aged man portrait standing`）。
   - 从搜索结果标题/摘要先排除明显黑白（black and white）、闭眼（closed eyes）、背影（from behind）、侧面（profile）、多人（couple/group）。
   - 把筛出的照片页 URL 交给脚本直接从 `images.pexels.com` CDN 下载高清图：
     ```bash
     D:/python/python.exe .claude/skills/char-ref-finder/scripts/fetch_candidates.py pexels \
       --char-id <char_id> \
       --urls "<url1>" "<url2>" ...
     ```

> **禁止 AI 生成底图**：生成底图配额为 0，图生图基准必须为真人实拍质感。

### 3. 逐张 Vision 目检与 10 个不同人筛选

**禁止只看标题/alt/搜索摘要定案**（搜索摘要常撒谎）。必须用 `Read` 工具逐张打开 `Asset/.tmp/ref-finder/<char_hexid>/pool/*.jpg` 亲眼目检：

- **5 条硬标准（任一不符直接淘汰）**：
  1. **单人入镜**：无他人入镜，无明显前景遮挡物叠加。
  2. **面部清晰可提取**：五官不糊、不逆光过暗、无墨镜/口罩/手部遮脸、刘海不盖眼。
  3. **正面或微侧（≤45°）**：三视图需要正脸基准；纯背影/纯侧面/过度仰俯拍不合格。
  4. **体型可读**：全身最佳，至少大半身（能看出肩宽、头身比、体态）；仅大头/肩部以上特写淘汰。
  5. **分辨率、真实度与转绘友好光影**：短边 ≥ 800px（脚本已兜底），彩色实拍照片（淘汰黑白照与明显 AI 生成图）；**优先柔和/平光商业棚拍、面部干净清晰**，淘汰强顶侧光、重法令纹/抬头纹/眼袋粗糙肌理的纪实硬照（防图生图把写实纹路描成密集黑线导致与赛璐璐画风割裂）。
- **软标准（vibe 弱约束）**：性别、年龄段印象、气质基调与 `name + vibe` 不冲突即可，不强求精确命中。
- **明确不筛**：场景（无关）、服装（会被换成压缩衣）、姿态（无关）、族裔精确性（选中即定样）。
- **多样性优先（10 个不同的人）**：
  - 用户最终只挑 1 张脸，因此 10 张候选必须是 **10 个不同的人**。
  - 交叉比对全部入选照片的面孔，同一模特若出现多次只保留最佳 1 张。
  - 尽量铺开面相、发型、气质梯度（如 pakutaso 5~7 + Pexels 2~4）。
- **凑不满 10 张的预案**：首轮淘汰后不足 10 张时换检索词再补拉一轮；若仍不足 10 张，**交付实有数量**并在 `shortfall` 说明缺口维度，绝不硬凑不合格图。

### 4. 固化落盘与汇报

1. 将选出的至多 10 张（按推荐度从高到低排序）写成暂存选片清单 `Asset/.tmp/ref-finder/<char_hexid>/selection.json`：
   ```json
   {
     "query_note": "从 name+vibe+固有 Info 提炼的弱约束与实际使用的检索词",
     "shortfall": "",
     "items": [
       {
         "pool_id": "pk_01",
         "model_hint": "pakutaso模特A",
         "readability": "正面清晰、无遮挡、大半身站姿体型清楚",
         "vibe_fit": "气质相符点；若有小冲突一并写明",
         "rating": 5,
         "note": "一句话推荐理由"
       }
     ]
   }
   ```
   - **`pool_id` 必须是看过那张图的编号**：一次并行 `Read` 多张图时，返回顺序不保证与调用顺序一致——按「第几个结果」记 pool_id 会张冠李戴，且不报错。拿不准就单独 `Read` 那一张确认。
   - **续改单张**：要沿用上一批定稿里的某张，条目加 `"reuse": true`（按 `pool_id` 从上一批 `candidates.json` 取图）；只给要换的图重新抓图。暂存池清空后重新抓图的编号接着上一批排、不重号。
2. 执行固化命令（写入 `01.jpg`~`10.jpg`、生成 `candidates.json` 与 `审阅单.md`，并清理 `.tmp/ref-finder/<char_hexid>/`；先全部写好再整体替换，中途失败不动上一批）：
   ```bash
   D:/python/python.exe .claude/skills/char-ref-finder/scripts/fetch_candidates.py finalize \
     --char-id <char_id> \
     --char-name "<char_name>" \
     --spec Asset/.tmp/ref-finder/<char_hexid>/selection.json
   ```
3. **拼对比图自查（汇报前必做）**：用 Pillow 把 `01.jpg`~`10.jpg` 缩成带文件名标签的十宫格（放 `Asset/.tmp/`，看完即删），`Read` 这一张图，逐格核对「文件 ↔ 评语 ↔ 推荐度」对得上。对不上就改清单重新 finalize（沿用的标 `reuse`，不要重抓整池）。
4. **向用户汇报**：
   - 简要交代候选数量（pakutaso / Pexels 各几张）、10 人不重脸核对情况、缺口说明（如有）；
   - 贴出审阅单表格摘要（文件名、渠道、可读性、vibe 贴合点、推荐度）；
   - 指明存放目录 `Asset/.cache/ref-image-candidates/<char_hexid>/`，并指引用户：在 Dashboard 生产看板（`http://localhost:8502/board?tab=char&sel=<char_id>`）点击该角色的 `Character` 或 `AppearanceStyle` 节点 → 点击「🖼 参考图…」弹窗即可看大图并一键选用（剩余候选自动留档备胎）。
   - 若用户都不满意，根据用户否决理由（如太老/太年轻/气质不对）换检索词重跑一轮。
   - 用户选中并启用了参考图之后的设计图由 `char-design` 出；如果用户说设计图「画风不对」，先对照已批设计图的参考照与 prompt 画风段：参考照要平光面部干净，prompt 画风段比例行只写 `7.5头身`，不要把 `美术风格.md` 的「动画风 80% + 写实风 20%」写进去。
