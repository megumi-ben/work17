# Round 1 Review — IDEA-07 Locality-Editability Frontier

**Overall Score**: 6.1/10
**Verdict**: REVISE
**Review Mode**: Claude 自评（Codex MCP 超出配额，降级为 Claude 自评；评分阈值降至 8/10）
**Warning**: ⚠️ Codex MCP 不可用。评审由 Claude 执行（自评模式——客观性降低）。评分阈值从 9 降至 8。

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 7/10 |
| Method Specificity | 5/10 |
| Contribution Quality | 5/10 |
| Frontier Leverage | 7/10 |
| Feasibility | 8/10 |
| Validation Focus | 6/10 |
| Venue Readiness | 7/10 |
| **Overall** | **6.1/10** |

## Drift Warning: NONE

## CRITICAL Issues

### CRITICAL 1: 架构同质性导致混淆无法分离（Method Specificity, Contribution Quality）

**具体弱点**：ROME 和 MEMIT 都是"定位-编辑"范式（Locate-and-Edit），均通过修改 FFN MLP 权重实现编辑。如果两者的 Pareto 曲线相似，这与"内在拓扑限制"和"两个编辑器共享相同的架构弱点"都完全相容。审稿人可以轻易攻击："你只是证明了 FFN 权重编辑这一类方法的共同弱点，而非知识拓扑的内在约束。"

**具体修复**：必须加入至少一个架构上显著不同的编辑器：
- **SERAC**（Murty et al., 2022）：基于路由/缓存，不修改模型权重，将编辑事实存入外部缓存
- 若 SERAC 也表现出与 ROME/MEMIT 相同的 Pareto 模式（高中心度 ≈ 高涟漪），则"三种不同架构均失败"的论证力大幅增强
- 若 SERAC 突破 Pareto 前沿（低涟漪），则说明限制是算法性的，SERAC 的缓存机制能规避它——这本身也是高价值发现

**修订后可证伪假说**：
"若 KG 中心度预测的涟漪密度模式在 ROME（权重注入）、MEMIT（批量权重注入）、SERAC（路由缓存）三种架构不同的编辑器间均保持一致，则支持内在拓扑约束假说。"

**优先级**：CRITICAL

### CRITICAL 2: 混淆变量——关系类型与中心度相关（Contribution Quality, Method Specificity）

**具体弱点**：高入度（high in-degree）的 Wikidata 实体往往对应特定的关系类型（如国家首都、主要机构、著名历史人物的出生地等）。这些关系类型本身可能在模型中更难局部编辑（例如"首都"关系在训练文本中的语义关联极为密集）。若关系类型是混淆变量，则"中心度 → 高涟漪"的相关性可能是虚假的——实际上是"特定关系类型 → 高涟漪"。

**具体修复**：在统计分析中控制关系类型：
- 在每个关系类型内部分别计算中心度 vs. 涟漪密度的 Spearman r
- 报告偏相关系数（partial correlation：控制关系类型独热编码后的中心度 vs. 涟漪密度）
- 若偏相关系数仍显著（r > 0.3），则中心度提供了关系类型之外的独立预测力

**优先级**：CRITICAL

## IMPORTANT Issues

### IMPORTANT 3: RippleDensity 和 N(e) 定义不精确

**弱点**：提案混用 CounterFact 的"neighborhood"和 RippleEdits 的涟漪查询，两者覆盖范围不同。

**修复**：统一使用 RippleEdits 提供的涟漪候选查询作为 N(e)（与 IDEA-10 BoundaryBench 保持一致）；答案翻转定义也与 BoundaryBench 保持一致（实体层级）。

### IMPORTANT 4: Editability 定义中 Efficacy × Generalization 乘积有问题

**弱点**：若 Efficacy = 0（编辑失败），则 Editability = 0 无论 Generalization 如何。在 Pareto 分析中，这会将"编辑失败"和"编辑成功但泛化差"混在一起。

**修复**：更换为简单的"编辑成功"二元标记（编辑后目标查询概率排名提升到前 1），然后分析"编辑成功的子集"中的 Locality（涟漪密度）分布。这样 Pareto 曲线只考虑编辑已成功的情况下的 Locality 损失。

## Simplification Opportunities

1. 不需要分位回归；可以用更简单的分组均值 + bootstrap CI 展示 Pareto 点，视觉上更直观
2. CounterFact 1,000 条中，按关系类型和中心度分层采样（每个 decile × 5 个主要关系类型 = 50 个 cells），保证各组样本量充足
3. 主要统计量简化为：分层 Spearman r（5 个关系类型 × 2 编辑器）+ 跨编辑器一致性指数

## Modernization Opportunities

1. 知识电路（Knowledge Circuits, NeurIPS 2024）：高中心度实体的知识电路密度更高，可作为比 Wikidata 入度更直接的"内在边界密度"理论支撑
2. 使用 SERAC 的路由架构展示"绕过权重编辑"能否改变 Pareto 位置——这比单纯测量更有机制解释力
