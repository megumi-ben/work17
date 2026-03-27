# Research Proposal: Separable Modeling of Evidence Localization and Utilization Failures in Long-Context LLMs

## Problem Anchor
- **Bottom-line problem**: 长上下文 LLM 的性能退化来自两类不同的失败——"证据定位失败"（找不到相关信息）和"证据使用失败"（找到但无法正确利用）——但现有评测和诊断方法无法区分它们。
- **Must-solve bottleneck**: 仅从 end-task accuracy 观察，两类失败的贡献不可分离。需要理论上证明何时可分离、何时不可分离，并提供实用的黑盒诊断协议。
- **Non-goals**: 不训练新模型；不提出新的长上下文架构；不构建新的基准数据集。
- **Constraints**: CPU/API-only（无GPU训练）；所有实验通过 API logprob 完成；目标会议 ICML。
- **Success condition**: (1) 形式化定理证明不可辨识性和干预下可辨识性；(2) BiPPL 诊断协议在 6+ 模型上产生可重复的两类失败分解；(3) 分解结果可预测修复策略的差异效果。

## Skeleton
- **State A**: 审稿人默认 task score 可直接归因失败类型
- **State B**: 审稿人认识到这在统计上不可辨识，但特定干预下可辨识，且 BiPPL 提供了实用诊断
- **Skeleton Path**: 操作化定义 → 不可辨识性定理 → 干预可辨识性定理 → BiPPL 诊断协议 → 跨模型实证

## Technical Gap
当前方法的失败：
1. **现有基准（Loong, RULER）**: 在 task 级别区分定位和推理，但不提供 instance-level 的自动失败归因。一个模型在 Spotlight Locating 上得分低，可能是因为定位失败，也可能是因为理解了证据位置但无法生成正确格式的输出（使用失败）。
2. **Du et al. 2025 的控制实验**: 证明了两类失败可分离这一现象，但不提供诊断工具——他们使用 perfect retrieval 作为单点对照，不能给出任意模型在任意题目上的分解。
3. **LongPPL (Fang et al.)**: 提供了轻量级的关键 token 识别，但只有单一的 salience 分数，不区分 token 是"定位关键"还是"使用关键"。
4. **为什么 naive fix 不够**: 简单地把 task type 当作 failure type 是错误的——我们将在理论上证明这一点。

## Method Thesis
- **One-sentence thesis**: 我们证明长上下文 LLM 的两类失败（定位 vs 使用）在仅观察 end-task accuracy 时不可辨识，但在引入 oracle-highlight 和 matched relocation 干预后可辨识，并据此设计了 BiPPL——一个 API-only 的双分解诊断协议。
- **Why this is the smallest adequate intervention**: 不需要训练模型，不需要内部访问，不需要新数据集——只需要 logprob API + 两种文本操纵（高亮和重定位）。
- **Why this route is timely**: API logprob 访问在 2025-2026 年成为主流；长上下文模型的评测需求爆发但诊断方法滞后。

## Contribution Focus
- **Dominant contribution**: 可辨识性理论框架——形式化证明何时两类失败可分离、何时不可分离，以及所需的最小干预集。
- **Supporting contribution**: BiPPL 诊断协议——将理论实例化为 API-only 的实用工具。
- **Explicit non-contributions**: 不提出新的长上下文模型或训练方法；不构建新基准（复用 Loong, RULER 等现有基准的子集）。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 被测 LLM（黑盒API）；现有基准（Loong, RULER, BABILong 子集）
- **New components**: (1) 两阶段潜变量模型 + 不可辨识性/可辨识性定理 (2) BiPPL 分解算法
- **Tempting additions intentionally not used**: 不添加 attention head 分析（需要白盒访问）；不做 Shapley 归因（计算成本高）；不做 fine-tuning 实验。

### System Overview
```
输入: 长上下文问答题 (q, context, ground_truth_answer, oracle_evidence_spans)

Step 1: 采集 4 个条件下的 logprob
  C1: Full context → answer logprob (baseline)
  C2: Oracle-short (仅 oracle evidence spans) → answer logprob (pure utilization)
  C3: Full context + oracle-highlight (高亮标记 oracle spans) → answer logprob (localization assisted)
  C4: Full context + evidence relocation (将 oracle spans 移至开头) → answer logprob (position control)
  C5: Full context → evidence anchor logprob (localization probe)

Step 2: 分解计算
  Localization Loss = f(C1, C3, C4, C5)  — 高亮/重定位对性能的提升归因于定位改善
  Utilization Loss = g(C1, C2, C3)        — oracle 短上下文与高亮条件的差异归因于使用改善
  
  具体:
  ΔL = logprob(C3) - logprob(C1)  [高亮消除定位困难后的答案提升]
  ΔU = logprob(C2) - logprob(C3)  [完美上下文相对高亮的额外提升 = 纯使用提升空间]
  Anchor_L = logprob_anchor(C5)   [直接测量定位能力]

Step 3: 理论支撑的分解校验
  验证分解满足可辨识性条件（弱单调性检验）
  输出: 每题的 (P̂(L), P̂(U|L)) 估计值

输出: 每题 + 每模型的两类失败概率估计
```

### Core Mechanism: 可辨识性理论

**定义 1 (两阶段模型)**:
令 X 为长上下文输入，A 为模型答案。定义潜变量：
- L ∈ {0,1}: 模型是否成功定位了相关证据
- U ∈ {0,1}: 给定定位成功，模型是否成功使用了证据

则 P(A = correct | X) = P(L=1|X) · P(U=1|L=1, X)

**定理 1 (不可辨识性)**:
仅观察 P(A = correct | X)，在无额外假设下，P(L=1|X) 和 P(U=1|L=1, X) 不可辨识。具体地，对任意 (p, q) 满足 pq = P(correct)，都存在一个与观测一致的 (P(L=1), P(U=1|L=1)) = (p, q)。

**定理 2 (干预可辨识性)**:
定义干预集 I = {highlight, relocate}。在以下弱单调性假设下：
- (M1) P(L=1 | highlight) ≥ P(L=1 | original) — 高亮不降低定位成功率
- (M2) P(U=1|L=1, highlight) = P(U=1|L=1, original) — 高亮不改变使用能力
- (M3) P(L=1 | oracle-short) = 1 — oracle 短上下文保证定位成功

则 P(L=1|X) 和 P(U=1|L=1, X) 可辨识：
- P(U=1|L=1, X) = P(correct | oracle-short) [由 M3 得]
- P(L=1|X) = P(correct | X) / P(U=1|L=1, X) [由两阶段分解得]

**假设合理性论证**:
- M1: 高亮标记使证据更 salient，直觉上不会降低定位能力。可通过 C3 vs C1 实证验证。
- M2: 这是最强假设。反驳方向：高亮可能改变模型的注意力分配从而间接影响使用。缓解：(a) 使用最小侵入性标记（如 ```evidence``` 而非插入摘要），(b) 实证检验 M2 的近似成立程度。
- M3: oracle-short 只包含 ground truth evidence spans，确保无定位问题。

### BiPPL 诊断协议
BiPPL = Bi-decomposed Perplexity for Localization-Utilization Profiling

**Protocol**:
1. 对每题，构造 4 种上下文条件 (C1-C4)
2. 通过 API 获取每个条件下的 answer token logprob
3. 计算:
   - P̂(U|L) = exp(mean_logprob(C2)) / exp(mean_logprob(gold))  [使用能力]
   - P̂(L) = exp(mean_logprob(C1)) / exp(mean_logprob(C3))      [定位能力的间接度量]
   - Localization Deficit = 1 - P̂(L)
   - Utilization Deficit = 1 - P̂(U|L)
4. 可辨识性校验: 检验 M1 (C3 ≥ C1) 和 M2 的近似成立
5. 输出: 每题/每模型的 (Localization Deficit, Utilization Deficit) 二元诊断

### Modern Primitive Usage
- **LLM as black box**: 被测 LLM 通过 API 访问，只需 logprob 输出。不需要模型内部访问。
- **为什么自然**: 这是最自然的诊断范式——把 LLM 当作被测系统而非被改造系统。

### Failure Modes and Diagnostics
1. **假设 M2 不成立**: 高亮改变了使用能力 → 检测方法: 比较 P(correct|C3) 和理论预测值的偏差。缓解: 使用最小标记格式。
2. **Oracle 泄漏**: oracle evidence spans 包含了答案本身 → 检测: 检查 oracle spans 是否包含 answer string。缓解: 在 oracle spans 中 mask 掉答案字符串。
3. **API logprob 异质性**: 不同 API 的 logprob 归一化方式不同 → 缓解: 使用相对 logprob 差值而非绝对值。

### Novelty and Elegance Argument
- **vs LongPPL**: LongPPL 只有单一 salience 分数；BiPPL 通过理论保证的干预集实现二元分解
- **vs Du et al. 2025**: Du et al. 使用 perfect retrieval 作为单点对照；BiPPL 提供连续的概率估计和跨题/跨模型的系统化诊断
- **vs Loong**: Loong 在 task level 区分；BiPPL 在 instance level 做归因
- **核心新颖性**: 首次给出长上下文失败分解的可辨识性理论，并据此设计 API-only 诊断工具

## Evaluation Sketch
- **验证方式**: 在 Loong (4类任务), RULER (多跳+聚合), BABILong (推理任务) 的子集上运行 BiPPL，测试 6+ 个模型
- **Key metrics**: (1) 可辨识性条件满足率 (M1/M2 检验通过比例) (2) 两类失败比例的跨模型差异 (3) BiPPL 分解是否能预测 CoT/结构手柄等修复策略的差异效果
- **Success**: 不同模型展现显著不同的定位/使用失败比例；BiPPL 预测的"定位瓶颈"模型用结构手柄提升更大，"使用瓶颈"模型用 CoT 提升更大
- **Failure**: M2 假设系统性不成立；所有模型的失败比例相似；BiPPL 对修复策略无预测力

## Resource Estimate
- Scale: MEDIUM (3-4 person-weeks)
- Compute: LOW (API calls only, ~$200-500 budget)
- Data: Available (Loong, RULER, BABILong are all public)
