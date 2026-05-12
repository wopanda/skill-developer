# Skill Developer - 子 Skill 调用指南

## 总览（按路径）

| 路径 | Step | 调用 |
|------|------|------|
| 新建 | 1 | `idea-to-spec` |
| 新建 | 2 | clawhub（直接执行） |
| 新建 | 3 | references/skill-architecture.md（直接读） |
| 新建 | 4 | `development-superpowers` |
| 新建 | 5 | `skill-vetter`（按需：有文件/网络/脚本） |
| 新建 | 7 | `skill-productizer` |
| 新建 | 8 | `repo-publisher`（按需） |
| 修改 | 3 | `development-superpowers` |
| 评估 | 1 | `references/eval-planning.md`（直接读） |
| 评估 | 4 | `references/eval-loop.md`（直接读） |
| 优化 | 2a | `references/skill-architecture.md`（直接读） |
| 优化 | 2b | `references/description-optimization.md`（直接读） |
| 打包 | 3 | `references/package-and-present.md`（直接读） |

---

## 新建路径

### Step 1：idea-to-spec

**何时调用**：路径1（新建）Step 1

**做什么**：判断值不值得做，产出 `skill-intake.md` + `skill-spec.md`

**边界**：不负责实际开发、产品化、发布

**完成标志**：`skill-intake.md` + `skill-spec.md` 产出，且结论是"值得做"

---

### Step 2：Marketplace Reference

**何时调用**：路径1（新建）Step 2

**执行方式**：直接执行 `clawhub search {关键词}`

**做什么**：搜索相似 skill，分析是否有可复用/二开的

**边界**：
- ✅ 负责：搜索、分析、给出复用/二开/自研建议
- ❌ 不负责：直接下载或安装找到的 skill

**完成标志**：产出参考 skill 清单（或"未找到"结论），明确下一步走复用/二开/自研

---

### Step 3：定结构（references/skill-architecture.md）

**何时调用**：路径1（新建）Step 3

**执行方式**：直接读取 `references/skill-architecture.md` 并按其 Step 1–5 执行

**做什么**：回答五个核心问题，把内容分层到正确位置，起草最小可用 body

**完成标志**：结构已定，可以进入 Step 4 起草

---

### Step 4：development-superpowers

**何时调用**：路径1（新建）Step 4 / 路径2（修改）Step 3

**做什么**：搭目录结构 → 写 SKILL.md → 实现核心逻辑 → Sandbox Test

**边界**：
- ✅ 负责：代码实现、测试验证
- ❌ 不负责：前置定义、产品化文档、发布

**完成标志**：核心功能测试通过，SKILL.md 存在且清晰

---

### Step 5：skill-vetter（按需）

**何时调用**：路径1（新建）Step 5

**触发条件**：skill 有文件/网络/脚本操作时

**做什么**：完整安全检查，产出 `security-vetting-report.md`

**风险等级处理**：
- 🟢 LOW → 直接继续
- 🟡 MEDIUM → 告知用户，可继续
- 🔴 HIGH → 必须用户确认
- ⛔ EXTREME → 停止，不允许继续

**完成标志**：`security-vetting-report.md` 产出，风险等级明确

---

### Step 7：skill-productizer

**何时调用**：路径1（新建）Step 7

**做什么**：补 README / first-success-path / examples / productize-checklist

**边界**：
- ✅ 负责：产品化整理
- ❌ 不负责：功能实现、安全检查、发布执行

**完成标志**：productize-checklist.md 全部通过

---

### Step 8：repo-publisher（按需）

**何时调用**：路径1（新建）Step 8

**触发条件**：用户明确说要发布到 Gitee / GitHub

**发布前必须确认**：仓库名 / public 或 private / Gitee / GitHub / 双发

**做什么**：建仓、绑定 remote、推送、返回 URL

**完成标志**：返回可访问的 Gitee / GitHub URL

---

## 修改路径

### Step 1：分诊

**执行方式**：skill-developer 直接判断（不调用子 skill）

**做什么**：判断这次属于 轻优化 / 结构重构 / 完整改造，再决定走哪条 reference

**分诊规则**：
- 主 body 混了长解释 / 多路径无恢复入口 / 长对话后跑偏 → 结构重构
- 触发条件清楚但漏触发/误触发 → 触发优化
- 两者都有 → 先结构重构，再触发优化
- 只改 description / 局部规则 / 边界 / 示例 → 轻优化

---

### Step 2a：结构重构

**调用**：`references/skill-architecture.md`（直接读）

---

### Step 2b：轻优化

**执行方式**：skill-developer 直接执行

**做什么**：修 description / 局部规则 / 边界 / 示例，顺手删不承重的累赘

---

### Step 2c：触发优化

**调用**：`references/description-optimization.md`（直接读）

---

## 评估路径

### Step 1：评估前置提案

**调用**：`references/eval-planning.md`（直接读）

**硬门禁**：第一次响应只能停在"评估前置提案"，等用户拍板，不能直接跑分/A/B

---

### Step 4：执行评估

**调用**：`references/eval-loop.md`（直接读）

**前提**：正式评估计划已由用户拍板确认

**完成标志**：产出 `review.html` + `report.html`，缺失任意一份不算完成

---

## 优化路径

### Step 2a：结构优化

**调用**：`references/skill-architecture.md`（直接读）

---

### Step 2b：触发优化

**调用**：`references/description-optimization.md`（直接读）

---

## 打包路径

### Step 3：执行打包

**调用**：`references/package-and-present.md`（直接读）

---

## Feedback Loop（仍在新建路径末尾）

**触发条件**：skill 正式使用一段时间后，或用户反馈问题时

**执行方式**：skill-developer 直接执行

**做什么**：
1. 记录真实使用中发现的问题、边界偏差、改进建议
2. 产出 `feedback-log.md`
3. 评估是否需要版本升级，列出 improvement-backlog

**边界**：
- ✅ 负责：记录反馈、形成改进清单
- ❌ 不负责：代替用户做产品判断