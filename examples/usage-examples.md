# skill-developer - 使用示例

---

## 示例 1：从零做一个 skill（新建路径）

**用户说：**
```text
帮我开发一个 skill，用来把确认值得沉淀的原始资料写入知识库
```

**路径判断：**
```text
current_path：新建
current_step：Step 1
next_action：先判断值不值得做，并补前置定义
```

**会发生什么：**
- 先做需求 intake
- 判断是否值得做成 skill
- 产出前置定义
- 再进入结构设计和实现

**预期结果：**
- `skill-intake.md`
- `skill-spec.md`
- 后续进入开发实现

---

## 示例 2：已有 skill，要重构（修改路径）

**用户说：**
```text
帮我重构一下这个 skill，它现在太胖了，而且长对话里容易跑偏
```

**路径判断：**
```text
current_path：修改
current_step：Step 1
next_action：先分诊这次属于结构重构还是轻优化
```

**进一步判断：**
- 主 body 太胖
- 长对话易跑偏
- 多路径无恢复入口

=> 这属于**结构重构**，会优先走 `references/skill-architecture.md`。

---

## 示例 3：只想看 skill 效果（评估路径）

**用户说：**
```text
帮我评估一下这个 skill，到底有没有明显效果
```

**路径判断：**
```text
current_path：评估
current_step：Step 1
next_action：先出评估前置提案，等用户拍板
```

**第一轮不会直接做的事：**
- 不会直接跑分
- 不会直接 A/B
- 不会直接下最终结论

**第一轮会先给的东西：**
- 推荐评估方向
- 可选方向
- 建议比较方式
- 建议测试样本类型

---

## 示例 4：skill 结构没问题，但总是误触发（优化路径）

**用户说：**
```text
这个 skill 老误触发，帮我优化一下
```

**路径判断：**
```text
current_path：优化
current_step：Step 1
next_action：先判断是结构问题还是触发问题
```

**如果诊断结果是：**
- skill 结构清楚
- 主要问题在 description / trigger

那么就会进入：
```text
current_step：Step 2b
next_action：走 references/description-optimization.md
```

---

## 示例 5：skill 已稳定，准备交付（打包路径）

**用户说：**
```text
帮我把这个 skill 打包好，准备交付
```

**路径判断：**
```text
current_path：打包
current_step：Step 1
next_action：先确认现在是否真的适合打包
```

**通常会检查：**
- 主 body 是否足够干净
- references 是否已经归位
- 有没有垃圾文件 / 绝对路径 / 无关元数据
- 是否已经过最基本验证

---

## 示例 6：用户其实只想改一点文案（不一定触发 skill-developer）

**用户说：**
```text
把这个 skill 的 description 改得更容易触发
```

**判断：**
这可能不需要整条 skills 开发主链，直接走 `skill-creator` 可能更合适。

这也是 `skill-developer` 的职责之一：

> **不是所有和 skill 有关的请求，都要强行拉进主链。**

---

## 示例 7：长任务中恢复推进

**用户说：**
```text
继续推进这个 skill
```

**正确动作：**
不是凭聊天记忆猜，而是先恢复：

```text
current_path：上一轮所在路径
current_step：上一轮停下的步骤
next_action：当前最该继续的一步
```

这样才能保证：
- 不串线
- 不重跑
- 不把评估、修改、打包混成一条线
