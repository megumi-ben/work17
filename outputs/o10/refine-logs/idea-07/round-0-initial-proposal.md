# Research Proposal: The Locality-Editability Frontier — 知识图谱中心度预测知识事实的内在可编辑性极限

## Problem Anchor

- **Bottom-line problem（核心问题）**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性引起的涟漪"和"知识拓扑内在约束引起的涟漪"。如果后者存在，则编辑算法优化存在一个由知识图谱结构决定的内在下界——即局部性-可编辑性 Pareto 前沿。

- **Must-solve bottleneck（必须解决的瓶颈）**: 没有任何经验或理论工作区分"这个事实涟漪效应大因为编辑器弱"与"这个事实涟漪效应大因为它在知识图谱中是高度中心的节点，修改它必然引发连锁更新"。不做这个区分，研究社区可能在一个错误的假设下无限优化算法。

- **Non-goals（非目标）**: 不提出更好的编辑算法；不声明所有知识都不可安全编辑；不建立严格的理论证明（这是经验性研究）；不比较编辑器在传统三指标上的高下。

- **Constraints（约束）**: 基于 ROME/MEMIT 和 CounterFact/RippleEdits/Wikidata；目标 ICML；HIGH 风险（5-7 person-weeks）；接受"软 Pareto 曲线"作为结果。

- **Success condition（成功标准）**: 拟合出首条经验性局部性-可编辑性 Pareto 曲线，并提供证据：Wikidata 中心度能预测事实在 Pareto 空间的位置（相关性 r > 0.4），且这个预测在至少两个不同编辑器（ROME、MEMIT）间具有一致性（两条 Pareto 曲线接近重合），支持"内在限制"假说。

---

## Skeleton

- **State A**: 涟漪效应 = 编辑器算法不完善；改进算法可无限改进局部性；所有知识理论上都可局部编辑。

- **State B**: 存在内在边界密度高的知识——高中心度的事实在任何编辑器下都表现出更高涟漪，这是知识拓扑约束而非算法缺陷；首条 Pareto 曲线提供了可证伪的经验估计。

- **Skeleton Path**: 内在边界密度概念 → 局部性-可编辑性空间形式化 → KG 中心度代理论证 → 跨编辑器 Pareto 曲线与一致性检验 → 领域优先级重新思考

---

## Technical Gap

### 当前领域的隐含假设

模型编辑文献（ROME、MEMIT、MEND、SERAC）共享一个隐含假设：**局部性是优化目标**——给定足够好的算法，我们可以无限减少涟漪效应。这个假设从未被系统性检验。

**为什么这个假设可能是错的**：

知识的一致性约束（knowledge coherence constraint）：若模型"知道" A 是 B 的首都，且该知识通过大量训练文本内化（"A 是欧洲城市 B 的核心城市"，"A 的市场指数代表 B 的经济"……），则成功将"A 不再是 B 的首都"这一事实编辑到模型中，意味着需要更新大量相关知识以维持一致性。这个更新需求来自**训练数据的一致性结构**，不来自编辑算法的弱点。

**知识图谱中心度与边界密度的关系**：

在 Wikidata 知识图谱中，节点的入度（in-degree，指向该实体的三元组数量）反映了"有多少其他知识依赖于这个实体"。PageRank 类似地反映了全局连通性。高中心度的实体（如国家首都、重要历史人物、主要机构）在模型训练文本中出现频率高、共现关系密集。当我们编辑这类实体的某个属性时，所有依赖于这个属性的推论查询都可能受影响——这是模型知识表示的内在结构，不是编辑器算法问题。

**为什么这是可证伪的假说**：

若假说成立：不同编辑器（ROME、MEMIT）在 Pareto 空间中的曲线应收敛到类似的下界（高中心度事实在所有编辑器下局部性都差）。若假说不成立：不同编辑器的 Pareto 曲线会显著不同（说明限制主要来自算法，某些算法能突破）。

**两种结果均有价值**：
- 曲线收敛 → 内在局限存在，需要转向"知识可编辑性评估"研究
- 曲线不收敛 → 某些编辑器存在突破空间，这本身是高价值方向性发现

---

## Method Thesis

- **One-sentence thesis**: 我们拟合首条局部性-可编辑性经验 Pareto 曲线，提供可证伪证据：Wikidata 中心度能预测事实的"内在涟漪下界"，且这个预测在不同编辑器间具有一致性，揭示了模型知识表示的拓扑约束——而非编辑算法局限。

- **Why this is the smallest adequate intervention**: 使用现有编辑器和现有数据集，无需新算法；只需系统性扫描不同中心度事实的编辑结果并拟合曲线。

- **Why this route is timely**: ICML 2026 理论-实验双轨道对范式转移型实证发现友好；The Mirage of Model Editing（ACL 2025）已质疑评估有效性，但没有提供"内在可编辑性极限"的结构化分析。

---

## Contribution Focus

- **Dominant contribution**: 首条局部性-可编辑性 Pareto 曲线 + 跨编辑器一致性检验 + KG 中心度作为内在边界密度预测器的经验验证。

- **Optional supporting contribution**: 可编辑性评估框架——"哪类知识可安全编辑，哪类不可"的轻量评分方案（基于 Wikidata 中心度）。

- **Explicit non-contributions**: 不是新编辑算法；不替代 Efficacy/Locality 指标；不声称严格的理论不可能性（这是经验性"软 Pareto"）。

---

## Proposed Method

### Complexity Budget

- **Frozen / reused**: ROME、MEMIT 代码库；CounterFact 编辑事实；RippleEdits 涟漪查询；Wikidata 节点度数/PageRank
- **New components**: (1) 局部性-可编辑性 Pareto 曲线拟合管道；(2) KG 中心度提取与分组；(3) 跨编辑器一致性度量
- **Intentionally excluded**: 不使用 LocFT/MEMOIR（降低实现复杂度）；不开发新编辑算法；不构建新的数据集

### System Overview

```
输入: 编辑事实集合 E（来自 CounterFact），Wikidata KG 中心度特征

Step 1 — KG 中心度分组:
  对每个 e ∈ E:
  - 提取主体 s(e) 的 Wikidata 入度 deg(s)
  - 可选: 提取 PageRank(s)
  → 按 deg(s) 将 E 分为 5 个十分位分组（D1=低中心度 ... D5=高中心度）

Step 2 — 多编辑器评估:
  对每个编辑器 M ∈ {ROME, MEMIT}:
  对每个编辑事实 e ∈ E:
  - 计算可编辑性: Editability(e, M) = Efficacy(e, M) × Generalization(e, M)
  - 计算局部性: Locality(e, M) = 1 - RippleDensity(e, M)
    其中 RippleDensity(e, M) = |{q ∈ N(e) : 答案在编辑前后改变}| / |N(e)|
  → 在 (Editability, Locality) 空间记录每个 (e, M) 对应的点

Step 3 — Pareto 曲线拟合:
  对每个编辑器 M:
  - 计算每个十分位组的均值点 (mean_edit, mean_locality)
  - 拟合 Pareto 前沿（分位回归 quantile regression 在 Editability 轴的 90th 百分位）
  → 获得 5 个十分位 × 2 编辑器的 Pareto 点云

Step 4 — 跨编辑器一致性检验:
  - 对比 ROME 和 MEMIT 的 Pareto 曲线形状和位置
  - 若两条曲线统计上不可区分（bootstrap CI 重叠），则支持"内在限制"假说
  - 若显著不同，则记录方向（哪个编辑器更能突破前沿）

Step 5 — 中心度预测能力:
  - 计算 deg(s) vs. RippleDensity(e, M) 的 Spearman 相关系数
  - 对 ROME 和 MEMIT 分别报告

```

### 核心形式化

**局部性-可编辑性 Pareto 空间**：

- x 轴: Editability(e, M) = P(model correctly answers e's related queries after edit) —— 编辑后相关查询的正确率
- y 轴: Locality(e, M) = P(model correctly answers unrelated queries after edit) —— 编辑后无关查询的保持率（注意：这里"无关"指 N(e) 外的查询；"相关"指 N(e) 内的查询）

**Pareto 前沿的直觉**：完美编辑对应 (Editability=1, Locality=1)。现实中，对于高中心度事实，成功编辑（高 Editability）往往以大量涟漪（低 Locality）为代价——这两者之间的权衡构成 Pareto 前沿。

**内在 vs. 算法限制的分离**：

- 若对所有编辑器，高中心度事实的 Pareto 点都落在低 Locality 区域，则该限制是内在的（来自知识拓扑）
- 若只有某个特定编辑器的点在低 Locality 区域，则该限制是算法性的

**中心度代理**：

使用 Wikidata 主体实体的入度（in-degree = 指向该实体的三元组数量）作为轻量代理。入度高 → 更多相关知识依赖于该实体 → 编辑时需要更多一致性更新 → 更高涟漪密度。

### 数据与计算规格

- **编辑事实**: CounterFact 前 1,000 条（跨越多个关系类型）
- **涟漪查询**: RippleEdits 或 CounterFact 的 neighborhood 查询（平均 ~15 条/编辑）
- **编辑器**: ROME（作为基础），MEMIT（作为验证）
- **Wikidata 中心度**: 使用 Wikidata Query Service API 提取主体实体入度（约 2 天工作量）
- **Pareto 拟合**: 分位回归（Python statsmodels，开箱即用）

### Failure Modes and Diagnostics

- **失败模式 1：Pareto 曲线平坦**（高中心度和低中心度事实的 Locality 无差异）→ 假说不成立；报告 KG 中心度与涟漪密度 r ≈ 0；这是有价值的负结果（"中心度不是边界密度的好预测器"）
- **失败模式 2：两个编辑器 Pareto 曲线差异显著**→ 算法限制主导；识别是哪个编辑器能"突破"，分析其机制；提供"方向性发现"
- **失败模式 3：方差过大，无法区分"内在"与"噪声"**→ 增加分组 N（使用更多编辑事实），或报告置信区间较宽的"初步证据"

### Novelty and Elegance Argument

**核心 delta**：
- vs. The Mirage of Model Editing（ACL 2025）：批评评估伪影 → **我们识别知识拓扑的内在约束**（不是评估问题，是模型表示问题）
- vs. RippleEdits（TACL 2024）：测量涟漪分布 → **我们拟合 Pareto 前沿并连接到 KG 中心度**（结构性原因而非描述性统计）
- vs. MEMIT（NeurIPS 2022）：提出更好的编辑算法 → **我们质疑"更好算法能无限改进"的假设**（范式级挑战）

**ICML 适配性**：ICML 对"可证伪假说 + 经验证据"的论文友好；范式转移型实证发现（即使是"软"不可能性）在 ML 顶会历史上有高引案例（如 lottery ticket hypothesis）。

---

## Evaluation Sketch

- **核心图**: Pareto 曲线图（5 个中心度分组的点 + 分位回归曲线，ROME 和 MEMIT 分别一条）
- **核心统计**: deg(s) vs. RippleDensity(e, M) 的 Spearman r（对两个编辑器分别报告）
- **一致性检验**: 两条 Pareto 曲线的 bootstrap CI 重叠程度
- **成功标志**: r > 0.4，两条曲线统计不可区分（内在限制成立）
- **失败标志**: r < 0.2（中心度无预测力，假说不成立——仍是有价值的负结果）

---

## Resource Estimate

- **Scale**: LARGE（5-7 person-weeks，HIGH RISK）
- **Compute**: MEDIUM（1,000 × 2 编辑器 × ~15 涟漪查询 = ~30,000 推理；ROME 还需因果追踪；估计 2-3 天 GPU 时间）
- **Data**: Available（CounterFact、RippleEdits 公开；Wikidata API 公开）
- **主要风险**: "软 Pareto 曲线"可能只有弱信号，需要足够大的样本量才能区分内在限制与算法噪声
