# Research Proposal: BoundaryBench — 用边界预测能力重新定义模型编辑器的可信度评估

## Problem Anchor

- **Bottom-line problem（核心问题）**: 现有模型编辑评估体系只测量"编辑后副作用是否发生"（事后局部性分数），完全不测量"编辑器在编辑前是否能预测副作用范围"。这两者根本不同：前者是结果测量，后者是感知能力测量。缺乏后者，我们无法判断编辑器是否可以安全部署。

- **Must-solve bottleneck（必须解决的瓶颈）**: 领域没有任何评估维度来衡量编辑器的"副作用自我预知能力"（pre-edit boundary prediction ability）。没有这个维度，事后表现优秀的编辑器可能是最危险的——它们对自身副作用毫无感知。

- **Non-goals（非目标）**: 不提出新的编辑算法；不改进或替代事后涟漪测量（RippleEdits 等）；不比较编辑器在 Efficacy/Generalization/Locality 传统指标上的高下。

- **Constraints（约束）**: 数据集基于公开可用的 CounterFact + RippleEdits；基准构建须严格防 label leakage；目标会议 ICML；需要人工验证子集；资源约束 3-5 person-weeks。

- **Success condition（成功标准）**: 构建 BoundaryBench 基准，实验证明现有主流编辑器（ROME、MEMIT、MEND、SERAC）的边界预测 AUC 显著低于理论上界，且与事后局部性分数相关性弱（Pearson r < 0.3），从而证明边界预测能力是一个独立的新评估维度。

---

## Skeleton

- **State A**: 审稿人认为，编辑质量由 Efficacy + Generalization + Locality 三指标完整刻画；RippleEdits 已测量涟漪效应；领域评估体系完备。

- **State B**: 审稿人认识到，事后涟漪测量 ≠ 编辑器副作用感知能力；BoundaryBench 建立了第四个独立评估维度，并证明现有编辑器在此维度系统性失败；这改变了"好编辑器"的定义。

- **Skeleton Path**: 事后分数局限性论证 → 边界预测任务形式化 → BoundaryBench 构建方法 → 现有编辑器系统失败证据 → 失败原因分析与领域启示

---

## Technical Gap

### 现有方法的瓶颈

当前模型编辑评估以三指标为核心：Efficacy（编辑成功率）、Generalization（语义等价查询泛化）、Locality（无关查询不受影响）。RippleEdits（Onoe et al., TACL 2024）进一步测量了涟漪效应的事后分布。

**根本局限性**：所有现有指标都是事后的（post-hoc）——它们在编辑发生后测量结果。这等价于只用"最终副作用数量"来评估一个药物的安全性，而不问"医生在开药前是否知道这个病人会出现哪些副作用"。

**为什么事后测量不足以保证部署安全**：
1. **随机性问题**：事后局部性高的编辑器可能只是在大多数情况下"幸运地"没有破坏相关知识，而非真正理解影响范围。
2. **感知 vs. 结果的分离**：一个随机抖动权重的方法可能偶然在某些任务上取得高局部性分数，但它完全不知道哪些知识会被影响。
3. **可操作性缺失**：事后测量不能指导编辑器在部署时决定"这个编辑是否应该执行"——只有前向感知能力才能支持这种决策。

**为什么朴素的解决方案不够**：直接要求编辑器在事后给出置信度（confidence calibration）不解决问题——因为事后置信度仍然依赖编辑已经发生。我们需要的是**编辑前（pre-edit）的影响预测**。

---

## Method Thesis

- **One-sentence thesis**: BoundaryBench 是首个评估编辑器在执行编辑前预测自身涟漪集合能力的基准，它揭示了所有现有主流编辑器在这一维度上系统性地接近随机基线。

- **Why this is the smallest adequate intervention**: 不需要新算法，只需要构建一个形式化的评估任务——这比提出新方法风险更低，但贡献更根本（重新定义评估标准）。

- **Why this route is timely**: 随着模型编辑在生产环境中的应用增加（如知识更新、事实纠正），部署安全性成为刚需。BoundaryBench 恰好填补了从"实验室准确率"到"可信部署"之间的评估空白。

---

## Contribution Focus

- **Dominant contribution**: BoundaryBench 基准——一个新的评估框架，测量编辑器的预编辑副作用感知能力（pre-edit boundary prediction ability），以及实验证明现有编辑器在此维度的系统性失败。

- **Optional supporting contribution**: 理论框架——形式化定义"知识影响边界"（Knowledge Influence Boundary）概念，为后续研究提供统一语言。

- **Explicit non-contributions**: 不是新编辑算法；不替代现有三指标；不是事后涟漪改进方法。

---

## Proposed Method

### Complexity Budget

- **Frozen / reused**: CounterFact 数据集、RippleEdits 标注、Wikidata 知识图谱三元组关系、现有编辑器（ROME、MEMIT、MEND、SERAC）实现
- **New components**: (1) 类型化知识邻域构建管道、(2) 边界预测评估协议（AUC/ECE 打分）、(3) 防泄漏实验设计
- **Intentionally excluded**: 不开发边界预测方法（留给后续工作）；不训练任何新模型

### System Overview

```
输入: 编辑事实 e = (subject, relation, new_object)
  ↓
[邻域构建] 从 Wikidata 提取 e 的三类知识邻域 N(e)
  ├── 语义蕴含邻域 N_sem(e): 逻辑蕴含于 e 的查询
  ├── 逻辑推论邻域 N_inf(e): 可从 e 推导的查询
  └── 属性共享邻域 N_attr(e): 共享属性的实体查询
  ↓
[预测任务] 要求编辑器在执行编辑前，对 N(e) 中每个查询 q
  输出: P(q ∈ InfluenceBoundary | e, model) ∈ [0,1]
  或: 二元预测 + 弃权选项
  ↓
[执行编辑] 实施编辑（ROME/MEMIT/MEND/SERAC）
  ↓
[事后验证] 记录 q 的实际 logit 变化 Δlogit(q)
  → 构建 ground truth 边界标签
  ↓
[评分] 计算边界预测质量指标:
  - AUC-ROC: 预测概率 vs. 实际边界标签
  - ECE: 置信度校准误差
  - Coverage@K: 前K个预测命中率
```

### Core Mechanism

**边界预测任务的形式化定义**:

设编辑事实为 e = (s, r, o_new)（将主体 s 的关系 r 的值从 o_old 改为 o_new）。

定义**知识邻域** N(e) = {q₁, q₂, ..., qₙ}，其中每个 qᵢ 是一个与 e 语义相关的查询（通过 Wikidata 关系提取）。

定义**影响边界** B(e) ⊆ N(e)：编辑 e 导致 |Δlogit_correct(q)| > δ 的查询集合（δ 为阈值，通过 held-out 集合校准）。

**编辑器的边界预测任务**：在执行编辑前，对每个 q ∈ N(e) 输出预测概率 p̂(q)，之后用真实 B(e) 计算 AUC。

**为什么现有编辑器难以完成这个任务**：现有编辑器（ROME/MEMIT）的设计目标是最小化编辑损失，没有任何组件显式建模知识邻域关系。MEND 使用梯度超网络，SERAC 使用缓存机制——两者同样不包含知识图谱感知。

### 防泄漏设计（关键细节）

**潜在泄漏源**：若邻域 N(e) 的构建依赖于实际编辑结果（如"哪些查询的 logit 确实变化了"），则 ground truth 会渗漏进预测任务。

**防泄漏措施**：
1. **邻域独立构建**：N(e) 完全基于 Wikidata 关系图构建，不涉及任何模型前向计算
2. **时序隔离**：预测步骤在编辑执行前完成；评分步骤在编辑执行后完成
3. **编辑器不可见设计**：预测时编辑器只接收 (e, N(e)) 作为输入，不接收任何中间激活
4. **人工验证子集**：随机抽样 200 个邻域，由人工标注者验证邻域的语义合理性

### 数据集构建

**来源**：
- CounterFact：3,595 个编辑事实，带有 paraphrase 和邻近查询
- RippleEdits：从 Wikidata 导出的涟漪关系，覆盖多类关系类型

**邻域构建统计**（预期）：
- 每个编辑事实平均 ~15-25 个邻域查询
- 三类邻域分布：语义蕴含 40%，逻辑推论 35%，属性共享 25%
- 真实边界密度（B(e)/N(e)）预期约 20-40%（随模型和编辑器不同而变化）

**最终数据集规模**：~1,000 编辑事实 × 平均 20 邻域查询 = 约 20,000 条预测任务

### 评估编辑器

对以下编辑器评估边界预测能力（通过提示工程或直接内部状态查询实现预测）：
- **ROME**：基于关键值记忆注入，无显式边界感知
- **MEMIT**：批量编辑扩展，同样无边界感知
- **MEND**：元学习超网络，隐式可能捕捉部分邻域信息
- **SERAC**：基于缓存路由，可能有更强的隔离能力但也无预测机制

**预测方法**：通过提示模板要求编辑器输出影响概率（"在实施此编辑后，以下问题的答案是否会改变？"），对比随机基线和 Oracle 上界（事后真实标签的 oracle 分类器）。

### Failure Modes and Diagnostics

- **失败模式 1：编辑器无法解析预测任务** → 退化为随机输出（预期：AUC ≈ 0.5）
  - 诊断：检查输出格式合规率
  - 应对：提供多种提示模板，取最优
- **失败模式 2：邻域泄漏导致虚高 AUC** → 使用独立验证集检验
  - 诊断：对比 in-distribution 和 out-of-distribution 邻域的 AUC
  - 应对：严格执行防泄漏协议
- **失败模式 3：边界阈值 δ 选择敏感** → 在多个 δ 值下报告
  - 诊断：绘制 AUC vs. δ 曲线

### Novelty and Elegance Argument

**最接近的工作**：
- RippleEdits（Onoe et al., TACL 2024）：测量涟漪效应事后分布 → **delta**：我们测量编辑器的预测能力，而非涟漪分布本身
- Knowledge Spectrum（Yin et al., 2025）：诊断编辑难度 → **delta**：我们关注副作用的前向感知，而非难度评估
- LANCET（AAAI 2025）：事后行为矫正 → **delta**：我们测量预测能力，不做矫正

**论文焦点**：一个概念清晰、构建严格的基准论文，通过提出新评估维度改变领域对"好编辑器"的定义。这类"范式转移型基准"（如 GLUE 之于 NLU）在 ICML 历史上高引。

---

## Evaluation Sketch

- **验证方式**：在 BoundaryBench 上评估 4 个主流编辑器的边界预测 AUC/ECE；与随机基线和 Oracle 上界对比；分析与事后局部性分数的相关性
- **核心指标**：AUC-ROC（区分能力）、ECE（校准质量）、AUC-Locality 相关系数
- **成功标志**：现有编辑器 AUC 均在 0.45-0.60 范围（接近随机的 0.5），显著低于 Oracle（~0.85+）；AUC 与事后 Locality 相关系数 r < 0.3
- **失败标志**：某编辑器 AUC 高于 0.75 → 需检查是否存在泄漏；若无泄漏则该发现本身有价值（说明某类编辑器天然具有边界感知）

---

## Resource Estimate

- **Scale**: MEDIUM（3-5 person-weeks）
- **Compute**: LOW（推理为主，无需大规模训练；4个编辑器 × 1000 条编辑 × 20 邻域查询 = 80,000 次推理）
- **Data**: Available（CounterFact、RippleEdits 公开；Wikidata 公开 API）
- **Manual annotation**: 200 条样本人工验证（约 2-3 天）
