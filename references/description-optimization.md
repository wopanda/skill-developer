# 触发描述优化

当用户关心的是"这个 skill 会不会在对的请求上触发"，而不是普通输出质量时，读这份文档。

## 进入条件

- `current_path = 优化`
- `current_step = Step 2b`（触发优化路径）

## 执行过程中始终显式维护

```
current_path：优化
current_step：当前步骤
next_action：下一动作（一句话）
```

## 前提条件

这条路径解决的是"会不会触发"，不是"该不该先按主蓝图重写"。

**如果怀疑问题不只是 description，而是 skill 本体太散/太长/太难恢复方向：**
→ 先回 `references/skill-architecture.md` 把结构拉回主蓝图，再继续触发优化。

## 什么时候该走这条路径

满足下面任一条时使用：
- skill 明显漏触发或误触发
- 用户想验证 frontmatter description 是否真的在发挥作用
- 触发行为的重要性足够高，值得反复跑 eval

**不要对每个 skill 都自动做这一步。** 先确认 skill 本体结构已经站得住。

## Step 1：构造真实的 trigger eval set

准备大约 20 条 eval，分两类：
- should-trigger（应该触发）
- should-not-trigger（不应该触发）

写法规则：
- 要真实，不要写成抽象练习题
- 保留自然语言里的噪音：模糊表达、错别字、口语化、真实任务细节
- 负例要选"近似场景"，不要选一眼就毫不相关的垃圾负例
- 正例要覆盖多种说法，不只是换几个同义词

目标：测试"用户意图路由"，不是关键词匹配。

## Step 2：和用户一起看 eval set

让用户在真实场景里调整 eval set，确保质量。

## Step 3：运行优化循环

执行触发优化循环，用 train/held-out 表现筛 description。

## Step 4：看 report，不只看分数

看 pattern、看 train/test 差异，不只盯最高分。

## Step 5：谨慎应用结果

把最佳 description 写回目标 skill 前，先确认：
- 它真的符合 skill 的真实边界
- 它没有退化成又臭又长的关键词表
- 它仍然清晰、紧凑、可读

## 触发机制的现实限制

description 再好，也只有在请求足够"值得用 skill"时才会显出效果。极简单、一步就能做完的请求，可能即使 description 完美也不会触发 skill。

真正适合做 trigger test 的，是多步、复杂、专业化的请求。

## 什么时候要同时考虑 `# 索引`

description 优化解决"会不会触发"，不解决"触发后会不会沿正确主线执行"。

如果看到：
- 目标 skill 有多条路径分流，但正文里缺少恢复方向的入口
- 目标 skill 有很多 `references/` / `agents/` / `scripts/` 指针，长对话里容易忘

→ 不要只改 description，回主 SKILL.md 重新判断是否需要紧凑 `# 索引`。