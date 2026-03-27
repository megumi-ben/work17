# Research Proposal: The Locality-Editability Frontier — 架构多样性与关系控制下的知识拓扑内在约束

**目标会议**: ICML
**精炼轮次**: 3 / 3（MAX_ROUNDS 达到，最终分数 7.9/10，Claude 自评模式）
**贡献类型**: 诊断型实证研究 + 可证伪假说检验

---

## Problem Anchor

- **Bottom-line problem**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性"与"知识拓扑内在约束"引起的涟漢。如果后者存在，则局部性存在内在 Pareto 下界，编辑算法优化无法无限改进。

- **Must-solve bottleneck**: 没有任何工作通过架构多样性 + 关系类型控制来提供可分离的因果证据，区分这两种机制。

- **Non-goals**: 不提出更好的编辑算法；不声明严格的理论不可能性；不比较编辑器传统三指标；接受"软 Pareto 曲线"作为可发表结果。

- **Constraints**: ROME/MEMIT/SERAC + CounterFact/RippleEdits/Wikidata；ICML；5-7 person-weeks；HIGH RISK。

- **Success condition**: 偏相关（控制关系类型）r > 0.3，且 ROME/MEMIT/SERAC 三种架构不同编辑器的偏相关结果一致（95% CI 重叠），支持内在约束假说（预登记矩阵场景 A）。

---

## Skeleton

- **State A**: 涟漢 = 编辑器算法弱；改进算法可无限改进局部性；所有知识理论上可安全编辑。
- **State B**: 高中心度事实在控制关系类型后仍独立预测高涟漢密度，且跨三种架构不同编辑器一致；这是知识拓扑约束的可分离证据，不是算法缺陷。
- **Skeleton Path**: 内在边界密度概念 + 知识电路机理 → Pareto 形式化（条件局部性）→ 三编辑器自然实验设计 + 预登记解释矩阵 → 偏相关实证分析 → "软不可能性"与领域优先级讨论

---

## Technical Gap

### 隐含假设与两种混淆

模型编辑文献默认"局部性是可无限优化的工程目标"。检验这个假设面临两个核心混淆：

**混淆 1：架构同质性**
若只用 ROME + MEMIT（均为 FFN 权重注入），相似的涟漢模式同样可以解释为"共享架构弱点"，而非内在约束。

**修复**：加入 SERAC（路由缓存，不修改模型权重）作为架构对照——若 SERAC 也无法降低高中心度事实的涟漢密度，则"权重修改是问题根源"这一替代解释被排除。

**混淆 2：关系类型**
高入度实体（如国家首都）往往对应特定关系类型（capital-of），该关系类型本身可能是涟漢密度的真正预测变量。

**修复**：在同一关系类型内检验中心度的独立预测力（偏相关分析）。

**知识电路机理支撑**：高入度实体对应更密集的知识电路（Knowledge Circuits, NeurIPS 2024），编辑时涉及更多电路节点，副作用范围更广——这提供了"内在约束"的机理解释。

### 预登记可证伪假说

**实验前锁定的解释矩阵**（防止 HARKing）：

| 场景 | SERAC 偏相关 r | ROME/MEMIT 偏相关 r | 结论 |
|------|--------------|-------------------|------|
| A | > 0.3 | > 0.3 | **内在拓扑约束**：三架构一致，中心度独立效应 |
| B | ≈ 0 | > 0.3 | **权重纠缠机制**：缓存隔离可规避，约束来自权重修改 |
| C | ≈ 0 | ≈ 0 | **关系类型主导**：中心度是代理，真正预测变量是关系语义密度 |
| D | > 0.3 | ≈ 0 | **异常**：SERAC 路由分类器异常，需单独分析 |

场景 A、B、C 均是可发表的高价值结论。

---

## Method Thesis

我们通过架构多样性（三种编辑器）+ 关系类型偏相关控制，提供首条考虑混淆分离的局部性-可编辑性 Pareto 曲线。Wikidata 入度是内在边界密度的操作性代理；知识电路提供机理支撑；预登记解释矩阵确保结果可证伪且可解释。

---

## Contribution Focus

- **Dominant**: 首个通过架构多样性 + 关系类型控制的混淆分离检验，以及预登记解释矩阵下的"软不可能性"经验估计
- **Supporting**: 将知识图谱中心度与知识电路密度连接，为未来更精细的内在约束测量提供框架
- **Non-contributions**: 不是新编辑算法；不替代传统指标；不是严格理论证明

---

## Proposed Method

### 数据

**关系类型选择**（5 类最频繁，各 ≥ 100 条）：

| 关系类型 | Wikidata ID | 预期样本量 |
|---------|------------|----------|
| place of birth | P19 | ~150 |
| country of citizenship | P27 | ~120 |
| occupation | P106 | ~130 |
| located in admin territory | P131 | ~100 |
| country | P17 | ~100 |
| 合计 | | ~600 |

**中心度指标**: `log(in_degree(s) + 1)` — Wikidata SPARQL 提取

**邻域查询**: RippleEdits 涟漢候选查询；实体层级答案翻转标签（与 BoundaryBench 统一）

### 编辑器设计

| 编辑器 | 架构 | 关键差异 |
|--------|------|---------|
| ROME | 秩-1 FFN MLP 权重注入 | 权重修改 |
| MEMIT | 多层低秩 FFN 权重注入 | 权重修改（批量）|
| SERAC | 外部缓存 + BERT 路由分类器 | **不修改模型权重** |

**SERAC 训练协议（防泄漏）**：
- 训练集：与测试关系类型不相交（relation-disjoint）的 CounterFact 子集
- **负样本**：来自**无关编辑事实**的随机查询（语义上无关），NOT 同一编辑事实的涟漢查询（避免训练分类器将涟漢查询路由出缓存）
- 正样本：编辑事实的语义等价查询（paraphrases）
- 质量控制：训练集 F1 > 0.7 后进入主实验

### 系统流程

```
对每个编辑事实 e ∈ E（600 条）:
  deg(s) = SPARQL 查询 s 的 Wikidata 入度

  对每个编辑器 M ∈ {ROME, MEMIT, SERAC}:
  - 记录 SuccessRate(e, M): 编辑后目标查询 Top-1 正确率（Efficacy）
  - 仅在 SuccessRate=1 的子集中:
    - 计算 RippleDensity(e, M) = |{q ∈ N(e): y(q)=1}| / |N(e)|
  - 记录 (log_deg, RippleDensity) 对

统计分析:
  1. Spearman r: log_deg vs. RippleDensity（每个编辑器，汇总）
  2. 偏相关: PartialCorr(log_deg, RippleDensity | relation_type)
     方法: 线性偏相关 + 1000× bootstrap CI
  3. 关系类型内部 Spearman r（每个关系类型 × 每个编辑器）
  4. 跨编辑器一致性: 三个编辑器偏相关 r 的 95% CI 重叠度
  5. 混合效应模型: RippleDensity ~ log_deg + relation_type + (1|edit_fact)
     （用于控制编辑事实级别的随机效应）

可视化:
  - Pareto 点云图: (SuccessRate, 1-RippleDensity)，三编辑器颜色，log_deg 大小
  - 偏相关汇总图: 每个关系类型内的 r，三编辑器分别
```

### 统计功效

- 目标：偏相关 r = 0.3，α = 0.05，power = 0.8 → 需要 N ≈ 84
- 每个关系类型 N ≥ 100（各类别内功效足够）
- 总体 N = 600（汇总分析功效充足）

### Failure Modes and Diagnostics

| 场景 | 含义 | 应对 |
|------|------|------|
| 场景 A（三曲线一致）| 内在约束主导 | 报告"软不可能性"证据 |
| 场景 B（SERAC 低 r）| 权重纠缠主导 | 报告方向性发现：缓存方法可规避约束 |
| 场景 C（全体 r ≈ 0）| 关系语义密度主导 | 有价值负结果：中心度是代理，建议关系密度度量 |
| 功效不足（样本稀缺）| CI 过宽 | 报告骨架结果 + 规模估计，建议更大研究 |

---

## Evaluation Sketch

**核心图（2 个）**：
1. Pareto 点云图（3 编辑器 × log_deg 颜色编码）
2. 关系类型内部偏相关汇总图

**关键结果表**：

| 编辑器 | 总体 Spearman r | 偏相关 r (关系控制) | 95% CI | 场景匹配 |
|--------|----------------|---------------------|--------|---------|
| ROME   | （待实验）      | （待实验）           | （待实验）| （待实验）|
| MEMIT  | ...            | ...                 | ...    | ... |
| SERAC  | ...            | ...                 | ...    | ... |

**成功标志**：全部三个编辑器偏相关 r > 0.3，场景 A 成立
**有价值的失败**：场景 B 或 C 同样具有新颖性，均为可发表结论

---

## Resource Estimate

- **Scale**: LARGE（5-7 person-weeks，HIGH RISK）
- **Compute**: MEDIUM（600 × 3 编辑器 × ~12 查询 ≈ 21,600 推理；SERAC 训练约 3h GPU；总计约 2-3 天 GPU）
- **Data**: Available（CounterFact、RippleEdits、Wikidata SPARQL API 均公开）
- **主要风险**：骨架实验（ROME 仅）需 1 周，若中心度 vs. 涟漢密度 r < 0.1，提前评估假说可行性
