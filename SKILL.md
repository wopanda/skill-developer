---
name: skill-developer
version: 1.2.0
description: "当用户说'帮我开发一个 skill'、'把这个做成 skill'、'用 skills 开发流程'、'开发 skill 流程走一遍'、'把这个 skill 重构一下'、'帮我评估一下这个 skill'、'帮我打包这个 skill' 时使用。这是 skills 开发主链的统一入口和路径型总控 orchestrator，负责先判断任务类型，再协调所有子 skill 完成完整交付。"
---

# Skill Developer

Skills 开发主链的统一入口和路径型总控。

用户只需要说清楚"想做什么"，这个 skill 负责判断任务类型、协调子 skill，带着用户从想法走到可交付的 skill 产品。

## 核心原则

- **先判路，再执行**：不先问"在哪一步"，而是先问"属于哪条路"
- **状态三字段**：每次进入下一动作前，显式维护 `current_path` / `current_step` / `next_action`
- **主 body 只放耐久规则和 workflow 分支**：长解释、详细指引全部下沉到 `references/`
- **评估是硬门禁**：只要用户提到"评估/测评/评测"，第一次响应只能停在"评估前置提案"，不能直接跑分、不能直接 A/B
- **结构问题和触发问题分开处理**：先诊断问题类型，再决定走哪条 reference

## 执行过程中始终显式维护

```
current_path：新建 | 修改 | 评估 | 优化 | 打包
current_step：当前步骤
next_action：下一动作（一句话）
```

- 每次切换分支、进入重型操作、或上下文变长时，先复述这三个字段，再继续
- 对话变长、插入大量工具输出、或任务目标变化时 → 回到 Step 1 重新判路

## 何时使用

### 触发场景
- 帮我开发一个 skill
- 把这个做成 skill
- 用 skills 开发流程走一遍
- 我想做个 skill 来处理 XX
- 这值不值得做成 skill
- 把这个 prompt / workflow / 脚本封装成 skill
- 帮我把这个 skill 从头到尾做好
- 帮我重构一下这个 skill
- 帮我评估这个 skill
- 帮我打包这个 skill

### 不触发场景
- 只是改一段已有 skill 的代码（→ `development-superpowers`）
- 只是优化 skill 的 description / trigger（→ `skill-creator`）
- 只是上传仓库（→ `repo-publisher`）
- 只是安全检查（→ `skill-vetter`）
- 只是整理产品化文档（→ `skill-productizer`）

## 五条路径

### 路径 1：新建（从零做 skill）
```
Step 1：先判要不要做（Demand Intake + 经验型判断）
Step 2：先查有没有现成的（Marketplace Reference）
Step 3：定结构（走 references/skill-architecture.md）
Step 4：起草 skill（调用 development-superpowers）
Step 5：判断要不要做安全检查（skill-vetter，按需）
Step 6：质量门
Step 7：产品化（skill-productizer）
Step 8：发布（repo-publisher，按需）
```

### 路径 2：修改（重构 / 优化已有 skill）
```
Step 1：先分诊——这次属于 轻优化 / 结构重构 / 完整改造
Step 2：根据分诊结果决定走哪条 reference
Step 3：执行修改
Step 4：验证
Step 5：质量门
Step 6：产品化（按需）
```

### 路径 3：评估（skill 输出质量 / 有 skill vs 无 skill / A/B 对比）
```
Step 1：先出评估前置提案（走 references/eval-planning.md）
Step 2：等用户拍板评估方向和标准
Step 3：产出正式评估计划
Step 4：执行评估（eval-loop）
Step 5：交付 review.html + report.html
```

### 路径 4：优化（触发描述优化）
```
Step 1：先确认问题类型——结构问题走 Step 2a，触发问题走 Step 2b
Step 2a：先修结构（references/skill-architecture.md）
Step 2b：触发优化（references/description-optimization.md）
Step 3：验证
Step 4：质量门
```

### 路径 5：打包（交付成品）
```
Step 1：确认现在真的该打包
Step 2：结构检查
Step 3：执行打包（references/package-and-present.md）
Step 4：交付
```

## 路径 1（新建）详细 workflow

### Step 1：先判要不要做
- 设置：`current_path = 新建`，`current_step = Step 1`
- 判断输入类型：
  - 直接 skill 需求 → 继续 Step 1
  - 经验型输入（业务经验、方法论、复盘）→ 先提示用户做知识沉淀，再继续
- 判断值不值得做：调用 `idea-to-spec` 产出 `skill-intake.md`
- 判断边界是否清晰，可以进入 spec

### Step 2：Marketplace Reference
- 设置：`current_step = Step 2`
- 执行：`clawhub search {关键词}`
- 分析结果：有没有现成的可复用 / 二开？
- 决定：复用 / 二开 / 自研

### Step 3：定结构
- 设置：`current_step = Step 3`
- 走 `references/skill-architecture.md` 的 Step 1–2

### Step 4：起草 skill
- 设置：`current_step = Step 4`
- 调用 `development-superpowers`
- 搭目录结构 → 写 SKILL.md → 实现核心逻辑 → Sandbox Test

### Step 5：安全检查（按需）
- 设置：`current_step = Step 5`
- 调用 `skill-vetter`（触发条件：skill 有文件/网络/脚本操作）

### Step 6：质量门
- 设置：`current_step = Step 6`
- 检查项：核心功能通过 / description 清晰 / 触发条件准确 / 边界明确 / 错误处理正常
- 通过 → 进入 Step 7；打回 → 返回 Step 4 修复

### Step 7：产品化
- 设置：`current_step = Step 7`
- 调用 `skill-productizer`：补 README / first-success-path / examples

### Step 8：发布（按需）
- 设置：`current_step = Step 8`
- 用户明确说要发布时，调用 `repo-publisher`
- 确认：仓库名 / public 或 private / Gitee / GitHub / 双发

## 路径 2（修改）详细 workflow

### Step 1：先分诊
- 设置：`current_path = 修改`，`current_step = Step 1`
- 判断这次属于哪种力度：
  - **轻优化**：skill 基本站得住，只补 description / 局部规则 / 边界 / 示例
  - **结构重构**：skill 太胖 / 太散 / 多路径易漂移，需要把主 body 和 bundled resources 重排
  - **完整改造**：既做结构重构，又要做评估或触发优化
- 判断问题类型：
  - **结构问题**：触发后容易跑偏、长上下文中丢主线、主 body 混了长解释
  - **触发问题**：边界本来清楚，但 skill 漏触发或误触发
  - **混合型**：两者都有，先处理结构，再处理触发

### Step 2a：走结构重构
- 设置：`current_step = Step 2a`
- 走 `references/skill-architecture.md` 的 Step 1–4
- 把旧 skill 当素材和脏输入，不当格式约束

### Step 2b：走轻优化
- 设置：`current_step = Step 2b`
- 修 description / 局部规则 / 边界 / 示例
- 顺手删掉不承重的累赘

### Step 2c：走触发优化
- 设置：`current_step = Step 2c`
- 走 `references/description-optimization.md`

### Step 3：执行修改
- 调用 `development-superpowers` 执行修改

### Step 4：验证
- 执行 `quick_validate.py`
- 做少量 sanity check

### Step 5：质量门
- 同路径 1 Step 6

### Step 6：产品化（按需）
- 调用 `skill-productizer`

### Step 7：发布（强制收口）
- 设置：`current_step = Step 7`
- **重要：修改完成 ≠ 交付完成。用户一旦说「上传」「发布」「推到 GitHub/Gitee」，必须走 `repo-publisher`，不做完不宣布结束。**
- 调用 `repo-publisher`：确认仓库名 / public 或 private / Gitee / GitHub / 双发
- 如果用户要在确认修改是否正确后发布，先确认修改正确，再进入本步骤

## 路径 3（评估）详细 workflow

### ⚠️ 硬门禁：第一次响应只能停在评估前置提案

只要用户提到"评估 / 测评 / 评测 / 测一下 / 比较效果 / 有 skill 和没 skill / 两个 skill 谁更好"：
- `current_path = 评估`
- `current_step = Step 1`
- 第一次响应只能出"评估前置提案"，等用户拍板
- 不能直接给分、不能直接 A/B、不能直接进入 eval loop

### Step 1：出评估前置提案
- 设置：`current_path = 评估`，`current_step = Step 1`
- 走 `references/eval-planning.md` 的 Step 1–3
- 判型：落地效果型 / 模仿还原型 / 混合型
- 出评估前置提案：推荐方向 + 其他可选方向 + 建议比较方式
- 等用户拍板

### Step 2：写正式评估计划
- 设置：`current_step = Step 2`
- 用户明确拍板后，产出 `正式评估计划`
- 锁定：主方向 / 次方向 / 权重 / 不看项 / 比较方式 / 测试案例类型

### Step 3：执行评估
- 设置：`current_step = Step 3`
- 走 `references/eval-loop.md`
- 执行 benchmark / compare

### Step 4：交付
- 设置：`current_step = Step 4`
- 产出 `review.html`（基础证据工作台）+ `report.html`（完整报告）
- 缺失任意一份，不算正式评估完成

## 路径 4（优化）详细 workflow

### Step 1：先分诊问题类型
- 设置：`current_path = 优化`，`current_step = Step 1`
- 诊断：
  - 结构问题 → Step 2a
  - 触发问题 → Step 2b
  - 两者都有 → 先 2a 再 2b

### Step 2a：结构优化
- 设置：`current_step = Step 2a`
- 走 `references/skill-architecture.md`

### Step 2b：触发优化
- 设置：`current_step = Step 2b`
- 走 `references/description-optimization.md`

### Step 3：验证
- 执行 `quick_validate.py` + sanity check

### Step 4：质量门
- 同路径 1 Step 6

## 路径 5（打包）详细 workflow

### Step 1：确认现在该打包
- 设置：`current_path = 打包`，`current_step = Step 1`
- skill 已经足够稳定，值得进入交付阶段

### Step 2：结构检查
- 设置：`current_step = Step 2`
- 主 body 只剩耐久规则和工作流程
- 低频细节已移出
- skill 通过校验
- 无垃圾文件 / 绝对路径 / 不必要的元数据

### Step 3：执行打包
- 设置：`current_step = Step 3`
- 走 `references/package-and-present.md`

### Step 4：交付
- 设置：`current_step = Step 4`
- 把结果清楚地交给用户

## 索引

如果上下文变长、刚看完大段工具输出、或需要重新找回方向，先复述：
- `current_path`
- `current_step`
- `next_action`

然后按当前路径直达对应材料：

| 当前路径 | 对应 reference |
|---------|---------------|
| 新建 / 修改（结构） | `references/skill-architecture.md` |
| 评估 | `references/eval-planning.md` |
| 优化（触发） | `references/description-optimization.md` |
| 打包 | `references/package-and-present.md` |
| 任何路径的子 skill 协同 | `references/sub-skills-guide.md` |

## 子 skill 调用总览

| 路径 | 调用什么 |
|------|---------|
| 新建 Step 1 | `idea-to-spec` |
| 新建 Step 2 | clawhub（直接） |
| 新建 Step 4 | `development-superpowers` |
| 新建 Step 5 | `skill-vetter`（按需） |
| 新建 Step 7 | `skill-productizer` |
| 新建 Step 8 | `repo-publisher`（按需） |
| 修改 Step 3 | `development-superpowers` |
| 修改 Step 7 | `repo-publisher`（强制收口，用户说发布即执行） |
| 评估 Step 1 | `references/eval-planning.md`（直接读） |
| 评估 Step 3 | `references/eval-loop.md`（直接读） |
| 优化 Step 2b | `references/description-optimization.md`（直接读） |
| 打包 Step 3 | `references/package-and-present.md`（直接读） |

## 分诊判断规则（修改路径专用）

```
信号 → 判断
主 body 混了长解释 / 多路径但无恢复入口 / 长对话后容易跑偏
  → 结构重构

触发条件本来清楚，但 skill 漏触发或误触发
  → 触发优化

两者都有
  → 先结构重构，再触发优化

只改 description / 局部规则 / 边界 / 示例
  → 轻优化
```
