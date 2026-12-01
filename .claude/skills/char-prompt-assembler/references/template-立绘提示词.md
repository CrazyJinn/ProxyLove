# 角色立绘提示词模板（模式C：落定态 + 双产出）

> 立绘通过**图生图**生成，基于 IllusDesign.image_path（立绘设计图）作为参考。提示词描述全身立绘的表情与动作，不重复角色外观和着装。
> **2026-12-01 双提示词方案**：立绘的需求方变了——它不再是静态海报，而是①立绘视频的**末帧**（提示词里 `comes to rest in exactly the pose of <Picture 2>` 的对象）和②台词期间**长时间保持的姿态**。所以姿势必须**落定**：写「动作完成后」的体态，不写「动作过程中」的瞬间。

---

## 变体集合来源

**变体集合由调用方决定**：剧情所需变体由 `section-voice-publisher` 选绘提出（池中无贴切变体时兜底建 `status=0` 缺口节点并写 `vibe`）；`plot-design` 按 uses 引用触发 `char-stand-designer` 出图。本模板只规定单个变体的写法，不规定数量。

---

## 编写要点（逐条纪律）

### 核心原则

1. **落定态（settleable）**：这张图是动作**完成后**的状态。手势已到位；不写「正要 / 快要 / 将…未… / 猛地 / 骤然 / 僵在瞬间」；冻结语义只允许真呆滞类（错愕怔住），且写成**可保持的状态**（「僵立原地」可以，「猛地一僵后仰的瞬间」不行）。
2. **朝向显式**：主体段第一句写明身体面对镜头的朝向（正视镜头 / 3/4 侧身 / 全侧身 / 背影），与 motion.md 的 `orientation` 枚举一一对应（front / three-quarter / side / back），两处必须一致。
3. **深度姿态禁令**：不写「凑近镜头 / 朝镜头前倾 / 逼向镜头」——与视频模板的固定机位句（大小位置不变）互斥，是行业明文反模式。需要前倾就写「上身小幅前倾」；双脚始终落地，不腾空、不踮跳。
4. **嘴部静态口型**：咧嘴笑 / 唇微启 / 抿唇 / 咬牙，不写「正要嚷 / 张开正要连珠斥责 / 嘴唇开合说着」——开口进行时无法落定。角色在说话由视频与配音表达，立绘只管这张脸上的口型。
5. **幅度上限**：可保持 + 手不出画面 + 双脚原地。**旧规则「动作幅度应更大、更有张力」已废除**（2026-12-01 裁定，不留峰值变体例外）——辨识度靠五官张力，不靠挥舞。
6. **默认站姿**：站立体态；坐/卧/跪/躺/腾空仅当 vibe 明确要求。转身/回眸是合法落定态（转身后站定）。
7. **手持物品与交互禁令**：参考图已有的手持物品原样保留、不新增不替换；不描述手持物本身；手部仅限自体姿态（垂放/叉腰/抱臂/插兜/托腮等）；vibe 里的交互情节只领会情绪、不转化为画面动作。
8. **正向措辞**：体态只用正向陈述，禁止否定式（「不驼背」会把驼背喂给模型）。
9. **不重复外观和着装**：图生图以设计图为底，提示词不描述服装、发型、体型、配饰。

### 档位判据（motion_tier）

| 档 | 判据 | 帧数（派生，不写） |
|---|---|---|
| `S` | 小情绪（浅笑/轻快/微蹙类），单部位变化，transition 2 个小变化 | 22 |
| `M` | 中等情绪，2~3 个部位变化 | 39 |
| `L` | 强情绪（雀跃/盛怒/崩泪类）或举手、大跨步、双臂张开等大动作（**在可保持范围内的**） | 73（带 moving_hold 90） |

### transition 写法（motion.md）

表情先变 → 头/上身跟上 → 手到位 → 收在末帧；2~4 个先后小变化一句英文写完；**不写时间词**（quickly/within/…）、**不写走跳踢**、**不朝镜头**；动词落在「到位/收住/settle」上。起点固定是锚点姿势：`standing facing the camera with {her} head level, looking calmly straight into the camera with a neutral closed-mouth expression, arms hanging relaxed at {her} sides, feet apart at shoulder width`（代词按 gender）。

### moving_hold（可选，仅 L 档）

到达末帧后的保持段微动一句：眨眼、呼吸、末姿势上极细微的情绪颤动。S/M 档不写（写了也会被忽略并告警）。

### 锚点分支（static=1）

两份产出都用固定原文，**不创作**：

- md 主体：`[角色名]立绘，全身像，正视镜头——安静面对镜头的中性站姿…`（沿用现行锚点 md 的措辞）；表情四项 = 双眼平静直视 / 眉毛自然舒展 / 嘴唇自然闭合嘴角平和 / 头部端正；动作 = 双臂自然垂于身侧手指放松 / 双脚自然开立与肩同宽重心居中。
- motion.md：`orientation: front`、`motion_tier: M`、`end_pose` = `standing facing the camera with {her} head level, looking calmly straight into the camera with a neutral closed-mouth expression, arms hanging relaxed at {her} sides, feet apart at shoulder width`（代词按 gender）、`transition` = `{she} stays settled in the same calm standing pose, only blinking and breathing evenly`、无 `moving_hold`。

---

## 产出①：立绘 md 固定格式

```
# [角色名]立绘·[变体名]变体提示词

## 主体

[角色名]立绘，全身像，[朝向]——[一句落定态定调：情绪已涨满/已收定，身体是可以保持住的站姿]。

### 表情

- 眼睛：…
- 眉毛：…
- 嘴巴：…（静态口型）
- 头部：…

### 动作与姿态

- 手部：…（已到位、可保持）
- 下肢：…（双脚落地、重心交代清楚）
- 情绪参考：[vibe 的说话情绪侧写，供配音/选绘参照]

## 画风

[从 00_init/美术风格.md 动态提取；分辨率取「立绘」条目]

**背景**：主体完整居中，fully transparent background with alpha channel, no background elements, no cast shadow on background
```

**合格线（自查判据）**：截图即动作**完成后**的状态；无「将蹦未蹦 / 正要 / 挥动中」；朝向与 `orientation` 一致；嘴是静态口型。

## 产出②：motion.md 固定格式

```yaml
orientation: front        # front | three-quarter | side | back（与 md 主体段一致）
motion_tier: L            # S | M | L
end_pose: |
  [末帧姿势英文：朝向显式，头→眼→眉→嘴→手→脚→重心，与 md 姿势段逐项对应]
transition: |
  [锚点姿势 → 末帧的 2~4 个先后小变化，一句写完，收在 end_pose 上]
moving_hold: |
  [可选，仅 L 档：眨眼/呼吸/极细微的情绪颤动]
```

`gen_prompts` 渲染前的校验（`motion_spec.validate`）会拒绝：缺键 / 枚举外 / 空段 / 禁词（时间词、锁头、toward the camera、about to、mid-stride 等）/ 朝向矛盾（front 而 end_pose 写 turned away 等）。

---

## 示例（林梦·居家·雀跃，L 档）

md 动作段（落定态）：

> - 手部：双手在胸前攥成小拳，**收定**在胸口高度，欢腾劲儿收在拳心里
> - 下肢：站姿，双脚前后开立，重心**坐实**前脚，全脚掌贴地
> - 头部：下巴微抬，上身微微前倾

motion.md：

```yaml
orientation: front
motion_tier: L
end_pose: |
  facing the camera, weight settled onto her front foot with the sole flat on the ground, chin lifted,
  upper body tipped slightly forward, eyes shining like stars and curved with joy, brows flying upward,
  a wide open grin with laugh lines, both hands clenched into small fists held still in front of her chest
transition: |
  her eyes light up first and her brows take flight; a wide grin spreads across her face; her chin lifts
  and her upper body tips slightly forward as her weight shifts onto her front foot; both hands come up
  and clench into small fists in front of her chest and settle there
moving_hold: |
  blinking and breathing in the end pose, the clenched fists trembling with the faintest joy
```

（旧版对照：双手攥拳**挥动**、**快要蹦起来**、**凑近镜头**——三处都是已废除的写法。）
