# 评估执行循环

当正式评估计划已锁定，需要执行评估时，读这份文档。

## 进入条件

- `current_path = 评估`
- `current_step = Step 3`
- 正式评估计划已由用户拍板确认

## 执行过程中始终显式维护

```
current_path：评估
current_step：当前步骤
next_action：下一动作（一句话）
```

## 执行原则

- **不要拿 description 优化去替代结构改造**
- **不要跳过 eval-planning 直接跑分**
- **不要在还没拍板时就进入 A/B 或 benchmark**

## Step 1：确认评估计划

读已锁定的正式评估计划，确认：
- 评估维度
- 测试案例
- 比较方式
- 权重分配

## Step 2：执行评估

按正式评估计划执行 benchmark 或 compare。

## Step 3：分析结果

- 看 pattern，不只看最高分
- 看 train/test 差异
- 看哪些维度确实领先/落后

## Step 4：交付

产出 `review.html` + `report.html`：
- `review.html`：基础证据工作台（所有原始数据）
- `report.html`：完整报告（计划/案例/回答/评分/结论）

缺失任意一份，不算正式评估完成。

## 如果需要触发描述优化

走 `references/description-optimization.md`，但要记住：
- description 优化解决"会不会触发"，不解决"触发后会不会沿正确主线执行"
- 结构问题优先于触发问题