# Round 1 Refinement — IDEA-07 Locality-Editability Frontier

## Problem Anchor（照抄不变）

- **Bottom-line problem**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性引起的涟漪"和"知识拓扑内在约束引起的涟漪"。如果后者存在，则编辑算法优化存在一个由知识图谱结构决定的内在下界——即局部性-可编辑性 Pareto 前沿。

- **Must-solve bottleneck**: 没有任何经验或理论工作区分"这个事实涟漪效应大因为编辑器弱"与"这个事实涟漪效应大因为它是知识图谱中的高中心度节点"。

- **Non-goals**: 不提出更好的编辑算法；不声明所有知识都不可安全编辑；不建立严格的理论证明；不比较编辑器传统三指标。

- **Constraints**: 基于 ROME/MEMIT/SERAC 和 CounterFact/RippleEdits/Wikidata；目标 ICML；5-7 person-weeks；接受"软 Pareto 曲线"。

- **Success condition**: 提供证据：Wikidata 中心度能在控制关系类型后独立预测涟漪密度（偏相关 r > 0.3），且这个预测在架构上显著不同的编辑器（ROME 权重注入 vs. SERAC 路由缓存）间具有一致性，支持"内在限制"假说而非"架构共同弱点"假说。

---

## Anchor Check

- **原始瓶颈**：无法区分内在拓扑约束与算法局限性引起的涟漪。
- **修订方法是否仍解决**：是——添加 SERAC 解决了架构同质性混淆；添加关系类型控制解决了第二个混淆变量。
- **被拒绝的建议**：无漂移风险。

---

## Simplicity Check

- **修订后主导贡献**：首条考虑架构多样性和关系类型控制的经验 Pareto 曲线 + 偏相关分析
- **删除/合并**：取消分位回归（改为分组均值 + bootstrap CI，更简单直观）；Editability 改为"编辑成功子集的 Locality 分布"（更精确）
- **为何当前机制是最小充分干预**：三个编辑器 + 关系类型控制是分离混淆的最小充分设计，无需更复杂的统计模型

---

## Top-2 Issues Diagnosed

### Issue 1: ROME + MEMIT 架构同质性（CRITICAL）

- **读者体验**：读者看到两条 Pareto 曲线（ROME vs. MEMIT）重合时，立刻产生疑问："这两个方法都是 FFN 权重注入，相同的曲线完全可以解释为它们共享同一个工程弱点（如相同的梯度方向偏差），而非知识图谱结构的约束。你的结论无法排除这个解释。"
- **敌对审稿人批评**："你的实验设计是 P1 只和 P2 比较，P1 和 P2 是双胞胎。若发现它们的 Pareto 曲线一致，结论不是'内在约束'，而是'双胞胎的共同基因'。"
- **骨架步骤破坏**：破坏 Step 4（跨编辑器一致性检验）——如果只有架构相似的编辑器，一致性检验不能区分"内在限制"与"架构共同缺陷"。

### Issue 2: 关系类型混淆变量（CRITICAL）

- **读者体验**：读者思考"高 Wikidata 入度 → 高涟漪"时，会想到一个替代解释：Wikidata 入度高的实体（如国家首都）往往对应特定语义关系类型（如 capital-of），而这些关系类型可能本身就在 LLM 中更难局部编辑（因为训练文本中大量一致性上下文）。中心度效应可能只是关系类型效应的代理。
- **敌对审稿人批评**："你声称中心度预测涟漪密度，但你没有控制关系类型。高入度实体几乎全是国家首都/重要机构/著名人物，这些对应的关系类型（capital-of, headquartered-in）本身在预训练文本中的密度就很高。你测量的可能是关系类型难度，不是中心度效应。"
- **骨架步骤破坏**：破坏 Step 3（中心度代理论证）——若偏相关分析（控制关系类型）显示 r 退化到接近 0，则中心度无独立预测力，核心假说不成立（但这是有价值的负结果）。

---

## Skeleton Gap Check

| 骨架步骤 | 覆盖？ | 评估 | 行动 |
|---------|------|------|------|
| Step 1: 内在边界密度概念 | 是 | 充分 | 保持 |
| Step 2: Pareto 空间形式化 | 是 | 需修复 Editability 定义 | 修复乘积定义 |
| Step 3: KG 中心度代理论证 | 是 | 需添加偏相关控制 | 添加关系类型控制 |
| Step 4: 跨编辑器一致性检验 | 是 | 需添加 SERAC（架构多样性）| 添加 SERAC |
| Step 5: 领域优先级讨论 | 弱 | 基本提及 | 加强"软不可能性"叙事 |

---

## Changes Made

### 1. 添加 SERAC 作为架构对照（解决 Issue 1）

**SERAC 的架构差异**：
- ROME/MEMIT：直接修改 FFN MLP 权重（"locate-and-edit"范式）
- SERAC：使用外部缓存 + 路由分类器，不修改模型权重。编辑事实存入缓存，推理时路由分类器决定是否使用缓存

**修订后的可证伪假说**：
"若 KG 中心度预测的涟漪密度模式在 ROME（权重注入）、MEMIT（批量权重注入）和 SERAC（路由缓存，不修改权重）三种架构不同的编辑器间均保持一致，则三种独立架构共同失败的解释只剩'内在约束'（概率最高）。若 SERAC 表现显著不同（低涟漪），则说明权重修改是关键，SERAC 的隔离机制能绕过内在约束——这本身也是高价值的方向性发现。"

**SERAC 的额外解释力**：若 SERAC 在高中心度事实上也显示高涟漢（即便它不修改权重），则涟漢的来源不是权重修改引起的参数空间污染，而是路由分类器的泛化失败——这揭示了"内在约束"的机制（路由器也无法隔离高中心度事实的涟漣效应）。

### 2. 关系类型偏相关控制（解决 Issue 2）

**统计设计**：
```
主要分析 1（关系类型控制）:
  偏相关: PartialCorr(deg(s), RippleDensity(e) | relation_type)
  方法: 线性偏相关（relation_type 独热编码为协变量）
  报告: 偏相关系数 + 95% bootstrap CI

  诠释规则:
  - 若偏相关 r > 0.3 且 CI 不跨零: 中心度有独立预测力 → 支持"内在约束"
  - 若偏相关 r ≈ 0: 关系类型是混淆变量 → 中心度效应是关系类型效应的代理
  - 两者均是可发表的结论

主要分析 2（关系类型内部一致性）:
  对每个关系类型分别计算 Spearman r（deg vs. RippleDensity）
  报告: 每个关系类型的 r，关注"在同类关系中，更中心的实体涟漢更多吗"
  这控制了关系类型混淆，测试中心度在同类关系内的独立效应
```

**中心度与关系类型的区别**：
- 关系类型（如 "capital-of"）描述了知识的**类型**
- 中心度（如 "法国首都" vs. "小国首都"）描述了**该实体的全局重要性**
- 若在同一关系类型（"capital-of"）内，大国首都（高中心度）比小国首都（低中心度）有更高涟漢密度，则中心度效应独立于关系类型

### 3. 修复 Editability 定义

**原定义问题**：`Editability = Efficacy × Generalization`——若编辑失败（Efficacy=0），Editability=0 无论 Generalization。

**修订定义**：
```
两步分析:
1. 编辑成功率: SuccessRate(e, M) = P(model correctly answers target query after edit)
2. 条件局部性: ConditionalLocality(e, M) = Locality 仅在成功编辑的子集中计算

Pareto 空间: (SuccessRate, ConditionalLocality)
  这样 Pareto 曲线回答的是: "在编辑已经成功的情况下，局部性代价是多少？"
  这比"可编辑性 × 局部性"更能体现权衡关系
```

### 4. 简化 Pareto 曲线拟合

取消分位回归（实现复杂，解释不直观），改为：
- 对每个中心度分组（5 个 decile）计算均值点 (mean_SuccessRate, mean_ConditionalLocality)
- 可视化这 5 × 3 个点（5 decile × 3 editors）的散点图
- 在图上标注 Pareto 下界（用分段线性连接各 decile 的最优点）

---

## Revised Proposal（完整锚定提案）

# Research Proposal: The Locality-Editability Frontier — 架构多样性与关系控制下的知识拓扑内在约束证据

## Problem Anchor

- **Bottom-line problem**: 模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性"与"知识拓扑内在约束"引起的涟漪。如果后者存在，则局部性存在内在 Pareto 下界，编辑算法优化无法无限改进。
- **Must-solve bottleneck**: 没有工作通过架构多样性 + 关系类型控制来区分这两种机制。
- **Non-goals**: 不提出新编辑算法；不声明严格不可能性；接受"软 Pareto"。
- **Constraints**: ROME/MEMIT/SERAC + CounterFact/RippleEdits/Wikidata；ICML；5-7 person-weeks。
- **Success condition**: 偏相关（控制关系类型）r > 0.3，且三个架构不同编辑器的 Pareto 点云一致性可见（无显著架构差异）。

---

## Skeleton

- **State A**: 涟漢 = 编辑器算法弱；改进算法可无限改进局部性；知识可无限安全编辑。
- **State B**: 高中心度事实存在内在涟漢下界——三种架构不同编辑器和关系类型控制后，中心度仍独立预测涟漢密度；这是知识拓扑约束，不是算法缺陷。
- **Skeleton Path**: 内在边界密度概念 → Pareto 空间形式化（条件局部性）→ 架构多样性设计 + 关系类型控制 → 实证 Pareto 曲线 → "软不可能性"讨论

---

## Technical Gap

### 当前领域的隐含假设与两种混淆

领域假设局部性是可无限优化的工程目标，从未检验内在拓扑约束。测试内在约束面临两个混淆：

1. **架构同质性混淆**：若只用 ROME + MEMIT（均为 FFN 权重注入），相似的 Pareto 曲线无法排除"共享架构弱点"解释
2. **关系类型混淆**：高中心度实体对应特定关系类型（如国家首都），关系类型本身可能是真正的预测变量

**本研究的核心贡献**：通过引入 SERAC（路由缓存，不修改权重）和关系类型偏相关控制，提供比现有工作更严格的内在约束检验。

**修订后的可证伪假说**：

"若在控制关系类型（偏相关 r > 0.3）并且使用三种架构不同的编辑器（ROME, MEMIT, SERAC）均观察到一致的中心度-涟漢密度关系，则支持内在拓扑约束假说。任何单一条件不满足，均能区分主导机制，均为高价值发现。"

---

## Proposed Method

### System Overview

```
Step 1 — 数据准备:
  E = CounterFact ∩ RippleEdits 覆盖子集（~600 条编辑事实）
  N(e) = RippleEdits 涟漢候选查询（平均 ~12 条）
  答案翻转标签 y(q): 实体层级（与 BoundaryBench 统一）
  Wikidata 入度 deg(s): 通过 SPARQL API 提取主体实体入度

Step 2 — 关系类型分组:
  按 CounterFact 的 relation（约 10-15 类）对 E 分组
  在每个关系类型内按 deg(s) 分为 3 个分位（低/中/高）
  目标: 每个关系类型 × 中心度分组有 ≥ 20 条编辑（总计 ~600 条）

Step 3 — 三编辑器评估（M ∈ {ROME, MEMIT, SERAC}）:
  对每个 e ∈ E:
  SuccessRate(e, M): 编辑后目标查询 Top-1 答案是否正确
  RippleDensity(e, M): 仅在编辑成功的子集中，N(e) 内答案翻转的比例
    = |{q ∈ N(e) : y(q)=1}| / |N(e)|，仅计算 SuccessRate=1 的编辑

Step 4 — Pareto 曲线:
  对每个编辑器，在 (SuccessRate, 1-RippleDensity) 空间绘制各中心度分位的均值点
  3 条曲线（3 个编辑器）× 5-6 个中心度分位组

Step 5 — 统计检验:
  A. Spearman r: deg(s) vs. RippleDensity（每个编辑器，汇总）
  B. 偏相关: PartialCorr(deg(s), RippleDensity | relation_type)（每个编辑器）
  C. 关系类型内部 r: 在每个关系类型内，deg(s) vs. RippleDensity（控制关系类型）
  D. 跨编辑器一致性: 三个编辑器的 r 值 95% bootstrap CI 重叠度
  E. SERAC vs. {ROME, MEMIT} 的 Pareto 位置差异（t-test 每个中心度分位组）
```

### 关键设计决策

**为什么包含 SERAC**：
- SERAC 不修改 FFN 权重，用外部缓存 + 路由分类器处理编辑
- 若 SERAC 也显示高中心度 → 高涟漢：路由分类器也无法隔离高中心度事实的涟漢效应，说明这是更深层的知识依赖结构约束
- 若 SERAC 突破 Pareto 前沿（高中心度事实涟漢密度低）：缓存隔离机制能绕过内在约束，说明约束是权重纠缠而非不可绕过的——这自己就是重要发现

**为什么关系类型控制是必要的**：
- 若偏相关 r ≈ 0（控制关系类型后中心度无效）：中心度效应是关系类型的代理，内在约束可能由关系类型的语义密度决定，而非实体中心度
- 若偏相关 r > 0.3（中心度独立于关系类型有效）：说明中心度捕捉了超越关系类型的独立效应（实体的全局知识连接度）

### 数据规格

| 项目 | 规格 |
|------|------|
| 编辑事实 | ~600（CounterFact ∩ RippleEdits，覆盖 10-15 关系类型）|
| 涟漢查询 | RippleEdits，平均 ~12 条/编辑 |
| 中心度指标 | Wikidata 入度（SPARQL API）|
| 关系类型分组 | 按 CounterFact 的 relation 字段（~10-15 类）|
| 编辑器 | ROME + MEMIT + SERAC |

### Failure Modes and Diagnostics

| 失败模式 | 诊断 | 结论 |
|---------|------|------|
| 偏相关 r ≈ 0 | 关系类型是主导因素 | 有价值负结果：内在约束由关系类型语义密度决定，非实体中心度 |
| SERAC 突破 Pareto 前沿 | SERAC 不修改权重，隔离效果好 | 方向性发现：权重纠缠是主要机制，缓存方法可规避 |
| 三编辑器一致（r 值 CI 重叠）| 支持内在约束 | 主要正向结论 |
| ROME/MEMIT 一致但 SERAC 不同 | 权重修改引入特定弱点 | 内在约束不完全，权重编辑加剧了问题 |

### Novelty and Elegance Argument

**核心 delta**：
- vs. The Mirage of Model Editing（ACL 2025）：批评评估伪影 → 我们识别知识拓扑的内在边界并提供可分离的因果证据
- vs. RippleEdits（TACL 2024）：描述涟漢分布 → 我们联系 KG 中心度并通过架构多样性+偏相关控制寻找结构性解释

**本研究的方法论贡献**：通过架构多样性（ROME/MEMIT/SERAC 的"自然实验"）和关系类型控制，将"内在拓扑约束"假说推向可分离检验——这是比现有"描述性涟漢测量"更有解释力的贡献。

---

## Evaluation Sketch

**核心图**：
1. Pareto 点云图（三编辑器 × 5-6 中心度分位组的 15-18 个点，颜色区分编辑器）
2. 偏相关汇总图（每个关系类型内的 r，对三个编辑器分别报告）

**关键统计表**：

| 编辑器 | 总体 Spearman r | 偏相关 r（控制关系类型）| Bootstrap 95% CI |
|--------|----------------|----------------------|-----------------|
| ROME   | ?              | ?                    | [?, ?] |
| MEMIT  | ?              | ?                    | [?, ?] |
| SERAC  | ?              | ?                    | [?, ?] |

**成功标志**：三个编辑器偏相关 r > 0.3 且 CI 不跨零，三条曲线相似 → 内在约束
**失败标志**：偏相关 r ≈ 0 → 关系类型主导；SERAC r 显著低于 ROME/MEMIT → 权重纠缠主导

---

## Resource Estimate

- **Scale**: LARGE（5-7 person-weeks，HIGH RISK）
- **Compute**: MEDIUM（600 × 3 编辑器 × ~12 查询 ≈ 21,600 推理 + SERAC 路由评估；ROME 因果追踪额外 3x）
- **Data**: Available（CounterFact、RippleEdits 公开；Wikidata SPARQL API 公开）
- **SERAC 额外工作量**：SERAC 需要训练路由分类器（约 1 周额外工作）
