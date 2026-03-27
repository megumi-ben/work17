# Round 2 Refinement — IDEA-07 Locality-Editability Frontier

## Problem Anchor（照抄不变）

- **Bottom-line problem**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性"与"知识拓扑内在约束"引起的涟漢。
- **Must-solve bottleneck**: 无工作通过架构多样性 + 关系类型控制来区分这两种机制。
- **Non-goals**: 不提出新编辑算法；不声明严格不可能性；接受"软 Pareto"。
- **Success condition**: 偏相关（控制关系类型）r > 0.3，且三个架构不同编辑器的 Pareto 模式一致。

---

## Anchor Check: 保持 ✓

---

## Changes Made

### 1. SERAC 解释预登记（解决 IMPORTANT 1）

在实验执行前，显式预登记以下解释框架（在论文 Method 节中列出，作为"我们的预测"）：

**预登记解释矩阵**：

| SERAC RippleDensity 模式 | ROME/MEMIT 模式 | 结论 |
|--------------------------|----------------|------|
| 高中心度 ≈ 高涟漢（与 ROME/MEMIT 相似）| 高中心度 ≈ 高涟漢 | **内在约束主导**：即使不修改权重，路由分类器也无法隔离高中心度实体的涟漢效应 |
| 高中心度 ≈ 低涟漢（显著低于 ROME/MEMIT）| 高中心度 ≈ 高涟漢 | **权重纠缠机制**：缓存隔离能规避约束，说明权重修改是关键机制 |
| 所有中心度 ≈ 低涟漢（SERAC 整体优）| 高中心度 ≈ 高涟漢 | **架构优势**：SERAC 整体上隔离效果更好，但不能断定中心度的内在约束消失——需检验 SERAC 本身的路由泛化误差 |

预登记这个矩阵使结果解读在实验前就被固定，防止 HARKing。

**SERAC 训练协议**（简化版）：
- 训练数据：与测试关系类型不相交的 CounterFact 编辑事实（relation-disjoint）
- 路由分类器：使用 SERAC 官方代码库的 fine-tuned BERT 分类器（约 3 小时 GPU 时间）
- 用 RippleEdits 涟漢查询对作为路由负样本（"这些查询不应路由到编辑缓存"）
- 确认：路由分类器在训练集上 F1 > 0.7 后才进入主实验

### 2. 样本量优化 + 连续中心度（解决 IMPORTANT 2）

**关系类型聚焦**：选择 CounterFact 中频率最高的 5 个关系类型，确保每类 ≥ 100 条编辑事实：
- `P19`（出生地 / place of birth）
- `P27`（国籍 / country of citizenship）
- `P106`（职业 / occupation）
- `P131`（所在行政区 / located in administrative territory）
- `P17`（国家 / country）

**中心度作为连续变量**：不按分位分组，直接用 log(deg(s)+1) 作为连续预测变量（偏相关分析天然支持连续变量，避免分组导致信息损失）

**统计功效计算**：
- 目标：检测偏相关 r = 0.3，α = 0.05，功效 = 0.8
- 需要 N ≈ 84 个观察值（G*Power 计算）
- 每个关系类型 100 条 × 5 类 = 500 条，功效充足
- 对整体数据集（N=500）和每个关系类型内部（N≥100）分别报告

### 3. 知识电路机理连接（解决 MINOR 3）

在引言理论动机节中添加：

"知识电路（Meng et al., NeurIPS 2024）的研究发现，不同知识在 LLM 中对应不同复杂度的计算回路（circuits）。我们假设：高 Wikidata 入度的实体（更多知识依赖于它）对应更密集的知识电路——更多注意力头和 MLP 层参与其知识表达。这提供了一个机理解释：编辑这类实体的某个属性时，涉及的电路节点更多，副作用范围更广。这个机理假说可以未来用电路密度直接验证，但本研究使用 Wikidata 入度作为轻量代理。"

---

## Revised Proposal（完整锚定提案，Round 2 最终版）

# Research Proposal: The Locality-Editability Frontier — 架构多样性与关系控制下的知识拓扑内在约束

## Problem Anchor

- **Bottom-line problem**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未通过架构多样性 + 关系类型控制来区分"算法局限性"与"知识拓扑内在约束"引起的涟漢。
- **Must-solve bottleneck**: 没有工作提供可分离的因果证据区分这两种机制。
- **Non-goals**: 不提出新编辑算法；不声明严格不可能性；接受"软 Pareto"。
- **Success condition**: 偏相关（控制关系类型）r > 0.3，且 ROME/MEMIT/SERAC 三种架构不同编辑器的偏相关结果一致，支持内在约束假说。

---

## Skeleton

- **State A**: 涟漢 = 编辑器算法弱；可无限优化；所有知识可安全编辑。
- **State B**: 高中心度事实在控制关系类型后仍独立预测高涟漢密度，且跨三种架构不同编辑器一致；这是知识拓扑约束的可分离证据。
- **Skeleton Path**: 内在边界密度概念 + 知识电路理论支撑 → Pareto 形式化（条件局部性）→ 三编辑器自然实验设计 + 预登记解释矩阵 → 偏相关实证分析 → "软不可能性"与领域优先级讨论

---

## Technical Gap

**两种混淆的系统分离**：

通过架构多样性（ROME 权重注入 vs. MEMIT 批量权重注入 vs. SERAC 路由缓存）和关系类型偏相关控制，本研究提供了比现有描述性涟漢测量更有解释力的证据。

**预登记可证伪假说**（在实验执行前）：

若偏相关 r > 0.3 在所有三个编辑器中成立 → 内在约束主导（算法和架构无法完全解释）
若 SERAC 偏相关 r ≈ 0 而 ROME/MEMIT r > 0.3 → 权重纠缠机制主导（SERAC 的缓存机制能规避）
若偏相关 r ≈ 0 对所有编辑器 → 关系类型主导（中心度是代理变量，真正的预测变量是关系语义密度）

**知识电路机理**（理论支撑）：高 Wikidata 入度实体对应更密集的知识电路（更多注意力头参与知识表达），提供了"编辑高中心度实体涉及更广泛电路节点"的机理解释。

---

## Proposed Method

### 数据准备

**关系类型选择**（5 类最频繁，各 ≥ 100 条）：

| 关系类型 | Wikidata ID | 预期样本量 |
|---------|------------|----------|
| 出生地 (place of birth) | P19 | ~150 |
| 国籍 (citizenship) | P27 | ~120 |
| 职业 (occupation) | P106 | ~130 |
| 所在地 (administrative territory) | P131 | ~100 |
| 国家 (country) | P17 | ~100 |
| **合计** | | **~600** |

**中心度特征**：
- 主指标：`log(in_degree(s) + 1)`（Wikidata SPARQL 提取）
- 副指标：`log(PageRank(s) + ε)`（Wikidata dump 计算，可选）

**涟漢评估**：RippleEdits 涟漢候选查询，实体层级答案翻转（与 BoundaryBench 统一）

### 编辑器架构

| 编辑器 | 架构类型 | 机制 |
|--------|---------|------|
| ROME | 权重注入 | 秩-1 FFN MLP 更新 |
| MEMIT | 批量权重注入 | 多层低秩 FFN 更新 |
| SERAC | 路由缓存 | 外部缓存 + BERT 路由分类器，**不修改模型权重** |

**SERAC 训练协议**：
- 训练集：与测试关系类型不相交的 CounterFact 子集（relation-disjoint）
- 负样本：RippleEdits 涟漢查询（不应路由到编辑缓存）
- 确认：路由分类器训练集 F1 > 0.7

**预登记解释矩阵**（实验前锁定）：

| 场景 | SERAC 偏相关 | ROME/MEMIT 偏相关 | 结论 |
|------|------------|-----------------|------|
| A | r > 0.3 | r > 0.3 | 内在拓扑约束（三架构一致）|
| B | r ≈ 0 | r > 0.3 | 权重纠缠机制（SERAC 缓存可规避）|
| C | r ≈ 0 | r ≈ 0 | 关系类型主导（中心度无独立效应）|
| D | r > 0.3 | r ≈ 0 | 异常（需要进一步分析）|

### 统计分析

```
主要分析（功效充足：N=500+, r=0.3, α=0.05, power=0.8）:

1. 总体 Spearman r: log(deg(s)) vs. RippleDensity（每个编辑器）
2. 偏相关: PartialCorr(log(deg), RippleDensity | relation_type)
   方法: 线性偏相关 + 95% bootstrap CI（1000 次 bootstrap）
3. 关系类型内部 Spearman r（每个关系类型 × 每个编辑器）
4. 混合效应模型（可选）: RippleDensity ~ log(deg) + relation_type + (1|edit_fact)
5. 跨编辑器一致性: 三个编辑器偏相关 r 值的 95% CI 重叠度
```

### 评估指标

**核心图**：Pareto 点云图（x = SuccessRate, y = 1 - ConditionalRippleDensity，3 种编辑器颜色，5 个中心度十分位大小）

**关键统计表**：

| 编辑器 | 总体 r | 偏相关 r | 95% CI | 解释（预登记矩阵匹配） |
|--------|------|---------|--------|---------------------|
| ROME   | -    | -       | -      | -（填实验结果）|
| MEMIT  | -    | -       | -      | -（填实验结果）|
| SERAC  | -    | -       | -      | -（填实验结果）|

### Failure Modes and Diagnostics

| 场景 | 含义 | 应对 |
|------|------|------|
| 偏相关 r ≈ 0 全体 | 关系类型主导；中心度是代理 | 如实报告，建议"关系语义密度"作为未来内在约束测量 |
| SERAC r ≈ 0，ROME/MEMIT r > 0.3 | 权重纠缠主导 | 报告"缓存机制能规避约束"的方向性发现，提供 SERAC 扩展实验建议 |
| 功效不足（样本量问题）| CI 太宽，结论不确定 | 报告骨架结果 + 未来更大规模研究需求 |

---

## Evaluation Sketch

- **Main figure**: Pareto 点云图（三编辑器，中心度颜色编码）
- **Main table**: 偏相关统计汇总 + 预登记矩阵匹配结论
- **Supporting**: 每个关系类型内部 r（图 + 表）；bootstrap CI 可视化

**成功标志**：场景 A 成立（全体偏相关 r > 0.3，三曲线相似）→ "软不可能性"
**有价值的负结果**：场景 B 或 C 同样有新发现

---

## Resource Estimate

- **Scale**: LARGE（5-7 person-weeks，HIGH RISK）
- **Compute**: MEDIUM（600 × 3 编辑器 × ~12 查询 = ~21,600 推理；SERAC 训练约 3 小时 GPU；总计约 2-3 天 GPU 时间）
- **Data**: Available（CounterFact、RippleEdits、Wikidata SPARQL API 均公开）
