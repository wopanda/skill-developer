# Skill Developer - 路由规则

## 核心逻辑：先判路，再选路径

拿到用户需求后，先问"属于哪条路"，不问"在哪一步"。

---

## 第一步：判断任务类型（current_path）

### 用户信号 → 路径判断

| 用户说的 | 判断为 |
|---------|--------|
| "帮我开发一个 skill" / "做个 skill 来处理 XX" | 新建 |
| "把这个做成 skill" / "帮我从头到尾做好" | 新建 |
| "帮我重构一下这个 skill" / "这个 skill 太胖了" | 修改 |
| "帮我评估这个 skill" / "测一下有没有效果" | 评估 |
| "帮我优化触发" / "这个 skill 老误触发" | 优化 |
| "帮我打包这个 skill" / "发到 Gitee" | 打包 |
| 已经有 skill-intake.md / skill-spec.md | 按已有文件判断当前在哪条路径 |

### 按已有文件判断路径

```
没有任何产出文件
  → 新建（阶段0 先查市场）

有 clawhub 调研结论，没有 skill-intake.md
  → 新建（走 idea-to-spec）

有 skill-intake.md，没有 SKILL.md
  → 新建（走 development-superpowers）

有 SKILL.md，没有质量门记录
  → 新建（质量门）

有 SKILL.md，用户说"帮我重构"
  → 修改

有 SKILL.md，用户说"帮我评估"
  → 评估

有 SKILL.md，用户说"帮我打包"
  → 打包

通过质量门，没有 README.md
  → 新建（产品化）

发布完成，没有 feedback-log.md
  → 新建（Feedback Loop）
```

---

## 第二步：按路径选 reference

### 路径 1：新建（从零做 skill）

```
Step 1：先判要不要做（idea-to-spec）
Step 2：Marketplace Reference（clawhub search）
Step 3：定结构（references/skill-architecture.md）
Step 4：起草 skill（development-superpowers）
Step 5：安全检查（skill-vetter，按需）
Step 6：质量门
Step 7：产品化（skill-productizer）
Step 8：发布（repo-publisher，按需）
```

### 路径 2：修改（重构 / 优化已有 skill）

```
Step 1：先分诊——轻优化 / 结构重构 / 完整改造
Step 2a：结构重构（references/skill-architecture.md）
Step 2b：轻优化（修 description / 局部规则）
Step 2c：触发优化（references/description-optimization.md）
Step 3：执行修改（development-superpowers）
Step 4：验证
Step 5：质量门
Step 6：产品化（按需）
```

### 路径 3：评估（skill 输出质量 / 有 skill vs 无 skill / A/B 对比）

```
Step 1：出评估前置提案（references/eval-planning.md）
Step 2：等用户拍板
Step 3：产出正式评估计划
Step 4：执行评估（references/eval-loop.md）
Step 5：交付 review.html + report.html
```

⚠️ 评估是硬门禁：第一次响应只能停在评估前置提案，不能直接跑分/A/B。

### 路径 4：优化（触发描述优化）

```
Step 1：先分诊——结构问题走 2a，触发问题走 2b
Step 2a：结构优化（references/skill-architecture.md）
Step 2b：触发优化（references/description-optimization.md）
Step 3：验证
Step 4：质量门
```

### 路径 5：打包（交付成品）

```
Step 1：确认现在该打包
Step 2：结构检查
Step 3：执行打包（references/package-and-present.md）
Step 4：交付
```

---

## 第三步：分诊判断规则（修改路径专用）

```
主 body 混了长解释 / 多路径但无恢复入口 / 长对话后容易跑偏
  → 结构重构

触发条件本来清楚，但 skill 漏触发或误触发
  → 触发优化

两者都有
  → 先结构重构，再触发优化

只改 description / 局部规则 / 边界 / 示例
  → 轻优化
```

---

## 第四步：路径 3（评估）硬门禁规则

- 只要用户第一次提出评估类请求，第一次响应只能停在"评估前置提案"
- 等用户明确拍板评估方向和标准后，才进入正式评估计划
- 不能直接给分、不能直接 A/B、不能直接进入 eval loop
- 评估完成的硬标准：必须产出 `review.html` + `report.html`，缺失任意一份不算完成

---

## 第五步：阶段内交接规则

每次进入下一动作前，显式维护：

```
current_path：新建 | 修改 | 评估 | 优化 | 打包
current_step：当前步骤
next_action：下一动作（一句话）
```

如果对话变长、插入大量工具输出、或任务目标变化 → 回到 Step 1 重新判路。

每个阶段结束时，必须向用户说明：
1. 当前阶段做了什么、产出了什么
2. 下一阶段要做什么
3. 询问是否继续