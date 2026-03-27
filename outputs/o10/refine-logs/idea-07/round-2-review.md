# Round 2 Review — IDEA-07 Locality-Editability Frontier

**Overall Score**: 7.4/10
**Verdict**: REVISE
**Review Mode**: Claude 自评（自评模式，阈值 8/10）

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 9/10 |
| Method Specificity | 7/10 |
| Contribution Quality | 7/10 |
| Frontier Leverage | 7/10 |
| Feasibility | 7/10 |
| Validation Focus | 8/10 |
| Venue Readiness | 8/10 |
| **Overall** | **7.4/10** |

## 进展

- 架构同质性混淆：已解决（SERAC 作为架构对照）✓
- 关系类型混淆：已解决（偏相关控制）✓
- Editability 定义：已修复（条件局部性）✓
- Pareto 拟合简化：已完成 ✓

## Drift Warning: NONE

## 剩余问题

### IMPORTANT 1: SERAC 训练协议未指定 + 解释预登记缺失

**弱点**：SERAC 需要训练路由分类器，但提案未说明：训练数据来源、样本量、训练时长。更重要的是：未预登记"SERAC 成功"和"SERAC 失败"的解释含义，使结果解读可随实验结果调整（分析后调整，HARKing 风险）。

**修复**：
- 预先登记 SERAC 解释：若 SERAC 的 RippleDensity 对高中心度事实显著低于 ROME/MEMIT → "权重编辑是主要机制；拓扑约束可通过缓存规避"；若 SERAC 也显示高 RippleDensity → "路由分类器也无法隔离高中心度实体，支持内在约束"
- SERAC 训练：使用与测试集关系不相交的训练子集（relation-disjoint，与 BoundaryBench 相同策略）

### IMPORTANT 2: 样本量可行性

**弱点**：600 编辑事实覆盖 10-15 关系类型 × 3 中心度分位 = ~40-60 cells，每个 cell 仅 10-15 条数据。对偏相关分析可能功效不足（检测 r=0.3 需要 ~80 样本；每 cell 10 条不够）。

**修复**：聚焦于 CounterFact 最频繁的 5 个关系类型（确保每个关系类型有 100+ 条编辑）；中心度按连续变量使用（不分位，避免细分导致功效损失）；报告统计功效（G*Power 计算）。

### MINOR 3: Knowledge Circuit 连接未具体化

**修复**：在引言中明确连接知识电路（Knowledge Circuits, NeurIPS 2024）：高中心度实体在模型中对应更密集的知识电路（更多注意力头参与），这提供了"内在约束"的机制理论支撑，不只是经验相关。

## Simplification Opportunities

1. 将 10-15 关系类型削减到 5 个频率最高的（覆盖更充分）
2. 中心度作为连续变量而非分位分组（偏相关分析天然支持连续变量）
3. 不用 t-test 比较 Pareto 位置；改用混合效应模型（编辑事实作为随机效应）

## Modernization Opportunities

1. 引用知识电路密度作为"内在边界密度"的机理支撑（比纯 KG 中心度更 FM-era）
2. SERAC 路由分类器：用轻量 fine-tuned RoBERTa 而非全 SERAC 重实现（减少工程复杂度）
