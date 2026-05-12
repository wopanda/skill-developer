# skill-developer

把“开发 / 修改 / 评估 / 优化 / 打包”这五类 skill 工作，统一接成一条可执行主链。

---

## 一句话说明

你不需要先判断自己“在哪个阶段”。
只要说清楚想做什么，`skill-developer` 会先判定你属于哪条路径，再带你走到下一步。

它的核心不是“固定 7 阶段流水线”，而是：

> **先判路，再执行。**

---

## 它负责什么

`skill-developer` 当前是一个**路径型总控 orchestrator**，覆盖 5 条主路径：

| 路径 | 适用场景 | 典型结果 |
|---|---|---|
| 新建 | 从零做一个 skill | spec、实现、验证、产品化、按需发布 |
| 修改 | 重构 / 优化已有 skill | 修结构、修规则、补验证 |
| 评估 | 评测 skill 输出质量 / A-B 对比 | 评估计划、review.html、report.html |
| 优化 | 专门解决结构或触发问题 | 结构优化 / description 优化 |
| 打包 | skill 已基本稳定，需要交付成品 | 打包结果、交付说明 |

---

## 最常见的触发方式

你可以直接这样说：

```text
帮我开发一个 skill
把这个做成 skill
帮我重构一下这个 skill
帮我评估这个 skill
帮我打包这个 skill
帮我优化这个 skill 的触发
```

它会先判断当前属于哪条路径，而不是先追问你“现在在第几步”。

---

## 当前工作方式

每次推进时，它都会显式维护这三个状态：

```text
current_path：新建 | 修改 | 评估 | 优化 | 打包
current_step：当前步骤
next_action：下一动作
```

这三个字段的作用是：

- 防止长对话里主线漂移
- 防止多路径任务串线
- 让“继续 / 接着做 / 往下推进”有可恢复的落点

---

## 五条路径怎么分

### 1) 新建
适合：从零开发一个新 skill。

典型流程：
- 判断值不值得做
- 查有没有现成参考
- 定结构
- 开发实现
- 按需安全检查
- 质量门
- 产品化
- 按需发布

### 2) 修改
适合：已有 skill，但要重构、修边界、补规则、改写法。

典型流程：
- 先分诊：轻优化 / 结构重构 / 完整改造
- 执行修改
- 验证
- 质量门
- 按需产品化

### 3) 评估
适合：你要看 skill 有没有用、和不用 skill 有什么差别、两个版本谁更好。

这个路径有硬门禁：
- 第一次响应只能先出**评估前置提案**
- 不能一上来直接跑分或直接 A/B

正式完成的交付物应包含：
- `review.html`
- `report.html`

### 4) 优化
适合：重点不是重写，而是解决“结构问题”或“触发问题”。

它会先分诊：
- 结构问题 → 先修结构
- 触发问题 → 先修 description / trigger
- 两者都有 → 先结构，再触发

### 5) 打包
适合：skill 已基本稳定，准备形成对外或对内交付版本。

典型流程：
- 确认现在确实适合打包
- 结构检查
- 执行打包
- 交付结果

> 注意：这里的“打包”默认是生成交付包（例如 `.skill`），**不等于自动发布到 GitHub / Gitee**。
> 如果要发到 GitHub / Gitee，应单独明确说“发布”，那会进入发布动作。

---

## 它不负责什么

以下场景通常不必走 `skill-developer` 主链：

- 只改一小段代码 → `development-superpowers`
- 只做 description / trigger 优化 → `skill-creator`
- 只做安全检查 → `skill-vetter`
- 只整理产品化文档 → `skill-productizer`
- 只发仓库 → `repo-publisher`

---

## 依赖的子 skill / reference

| 类型 | 名称 | 用途 |
|---|---|---|
| 子 skill | `idea-to-spec` | 新建路径前置定义 |
| 子 skill | `development-superpowers` | 实现、修改、验证 |
| 子 skill | `skill-vetter` | 安全检查 |
| 子 skill | `skill-productizer` | 产品化整理 |
| 子 skill | `repo-publisher` | 发布 |
| reference | `references/skill-architecture.md` | 结构重构 / 结构设计 |
| reference | `references/eval-planning.md` | 评估前置提案 |
| reference | `references/eval-loop.md` | 正式评估执行 |
| reference | `references/description-optimization.md` | 触发优化 |
| reference | `references/package-and-present.md` | 打包交付 |

---

## 当前版本定位

- version: 1.2.0
- 定位：**路径型 skills 开发总控**
- 状态：可继续试用与迭代中

它已经不再把 skills 开发硬写成一条单线阶段流水线，而是把不同类型任务拆到更稳定的 5 条路径里。
