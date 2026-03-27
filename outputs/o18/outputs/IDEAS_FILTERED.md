# Filtered Research Ideas

**Direction**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Pipeline**: Generated 10 ideas -> Feasibility filter (10 pass) -> Novelty quick-check (10 pass, 0 ALREADY DONE) -> Impact filter (10 pass, 0 LOW) -> Prof. He 4-dimension filter (10 pass, threshold 12/20) -> Top 6 recommended
**Landscape source**: outputs/LANDSCAPE.md (22 papers, 10 gaps)
**Codex thread ID**: 019d046d-f752-7e01-b981-9fb9052d1dec

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: BiPPL: Dual Logprob Decomposition of Localization and Utilization Failures (IDEA-01)
- **Thesis**: 通过对比证据锚点 logprob 和答案 logprob 在 full/oracle-short/oracle-highlight 条件下的差异，将长上下文退化分解为定位损失和使用损失
- **Gap addressed**: G1(缺统一诊断框架), G3(缺轻量级方法), G4(基准无自动归因)
- **Core mechanism**: API-only；采集 3-4 个条件下的 logprob（原始长上下文/oracle 短上下文/高亮 oracle/证据 relocation）；证据锚点 logprob 差估计定位损失，答案 logprob 在高亮条件下的残差估计使用损失
- **Non-obvious because**: 证据锚点 logprob 不是 copyability——若目标是行号/anchor 且只对 relocation 敏感，测的是可定位性
- **Contribution type**: diagnostic + new method
- **Risk**: LOW — 只需 logprob API 和现有 benchmark
- **Effort**: 3-4 人周
- **Closest work**: LongPPL (Fang et al. 2024) — delta: LongPPL 只有单一 salience 分数，BiPPL 用 oracle 条件暴露分离两类损失
- **He Score**: Longevity 5 + Passion 4 + Application 5 + Uniqueness 4 = **18/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无 logprob 双分解的相关工作
- **Why this ranks #1**: 同时满足三个 HIGH 置信度 gap（G1/G3/G4），完全 API-only，effort 低，风险低，且无论结果正负都有价值。是整个方向的"基础设施"型贡献——后续所有诊断工作都可以建立在这个分解框架上。

---

### Rank 2: The Evidence Channel Capacity of Long-Context Language Models (IDEA-10)
- **Thesis**: 长上下文退化可刻画为从证据阅读到答案生成的低带宽信道，通过测量可同时定位和使用的独立证据 bit 数量化
- **Gap addressed**: G1(缺统一诊断框架), G5(know-but-don't-tell未量化)
- **Core mechanism**: 构造 hybrid task，嵌入受控 bit/code 字段；先测模型能否恢复 bit/行号（定位容量），再测能否对已恢复信息做简单函数计算（使用容量）；画出容量曲线
- **Non-obvious because**: accuracy 把所有失败压成标量；如果"定位容量远高于使用容量"，则 know-but-don't-tell 变成可量化的通信瓶颈
- **Contribution type**: theoretical-empirical result
- **Risk**: HIGH — synthetic 味道较重，但若能预测真实 benchmark 退化形状则很强
- **Effort**: 5-7 人周
- **Closest work**: Lu et al. 2024 — delta: 他们证明 hidden state"知道位置"，我们把"知道但不会用"刻画成可测通道容量
- **He Score**: Longevity 5 + Passion 4 + Application 4 + Uniqueness 5 = **18/20**
- **Anti-pattern flags**: ⚠️ Scale-dependent — synthetic 构造的 bit 数量和真实任务的对应关系需要验证
- **Quick novelty**: LIKELY NOVEL — 信息论框架未被用于 locate-vs-use 分离
- **Why this ranks #2**: 提供了全新的信息论视角，有潜力成为该方向的理论锚点；如果成功，将 "know but don't tell" 从描述性现象升级为可量化的通信瓶颈。

---

### Rank 3: Identifiability of Localization and Utilization Failures from Black-Box Outputs (IDEA-09)
- **Thesis**: 仅从 end-task accuracy 无法辨识两类失败的分解，但在 oracle-highlight + matched relocation 干预集下可辨识
- **Gap addressed**: G1(缺统一诊断框架), G4(基准无自动归因), G7(位置偏差混淆)
- **Core mechanism**: 两阶段潜变量模型：L=定位成功？U=使用成功？先证明仅观察答对/答错时 P(L),P(U) 不可辨识；再证明加入干预后在弱单调性下可辨识
- **Non-obvious because**: 大家默认 task type = failure type；这个理论直接说明该默认做法在统计上站不住
- **Contribution type**: theoretical result + diagnostic formulation
- **Risk**: MEDIUM — 定理本身可控，难点在于假设的弱化
- **Effort**: 4-6 人周
- **Closest work**: Buchmann & Gurevych 2025 — delta: 他们经验分离 citation/response failure，我们给出何时"能分、何时不能分"的形式化条件
- **He Score**: Longevity 5 + Passion 4 + Application 3 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: ⚠️ Overly niche — 理论贡献在该领域罕见，需确保 ICML 审稿人认可
- **Quick novelty**: LIKELY NOVEL — 无形式化可辨识性分析
- **Why this ranks #3**: 为整个方向提供理论基础——如果没有可辨识性保证，所有经验分解方法都可能是 artifact。ICML 重视理论支撑。

---

### Rank 4: Search-or-Solve? Hierarchical Sampling for Failure Decomposition (IDEA-04)
- **Thesis**: 黑盒采样方差可分解为搜索不确定性和求解不确定性，通过嵌套采样证据选择和答案实现层次方差分解
- **Gap addressed**: G1(缺统一诊断框架), G3(缺轻量级方法)
- **Core mechanism**: API-only；高温采样 K 次证据 span 预测，每个 span 采样 M 次答案；跨 span 方差=定位不稳定，固定 span 后方差=使用不稳定
- **Non-obvious because**: sampling noise 通常是 nuisance；这里反而是信号——两层采样拆出两个随机变量
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 风险在于 locator prompt 的 faithful 程度
- **Effort**: 3-4 人周
- **Closest work**: Du et al. 2025 — delta: 他们用 perfect retrieval 做单点对照，我们用层次采样估计每题的两阶段不确定性
- **He Score**: Longevity 4 + Passion 4 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 层次方差分解未被用于长上下文失败诊断
- **Why this ranks #4**: 优雅地把 sampling noise 转化为诊断信号，完全 API-only 且与 IDEA-01 互补（logprob 分解 vs 方差分解，两种独立的度量方式）。

---

### Rank 5: Addressability, Not Length: Structural Handles Reveal the True Bottleneck (IDEA-05)
- **Thesis**: 大部分看似长上下文"检索失败"在添加结构化可寻址手柄后消失，而使用失败保持不变
- **Gap addressed**: G7(位置偏差混淆), G10(干预目标不清楚), G1
- **Core mechanism**: API-only；对同一文档施加正交干预：搜索辅助（行号/section anchors/stable IDs）vs 使用辅助（证据摘要/operator hints）；比较 quote 指标和 answer 指标的提升
- **Non-obvious because**: 不只是 prompt hack——如果结构手柄只修定位、不修使用，且跨模型稳定，说明碰到的是真 bottleneck
- **Contribution type**: empirical finding
- **Risk**: LOW — 1-2 周即可完成，直接挑战 "length = failure" 默认叙事
- **Effort**: 1-2 人周
- **Closest work**: Lost in the Middle (Liu et al. 2024) — delta: 他们描述 U-shape，我们用正交干预分离"不可寻址"与"不会使用"
- **He Score**: Longevity 3 + Passion 5 + Application 5 + Uniqueness 3 = **16/20**
- **Anti-pattern flags**: ⚠️ 可能被视为"prompt engineering"而非 research contribution。需要跨模型一致性和定量分离度来提升
- **Quick novelty**: LIKELY NOVEL — 正交结构干预用于失败分离未被做过
- **Why this ranks #5**: 最快最便宜的实验（1-2周），可作为整套工作的"钩子"发现——如果成立，则为 IDEA-01/04 等分解方法提供动机。

---

### Rank 6: Head Relay Failure: From Retrieval Heads to Reasoning Heads (IDEA-07)
- **Thesis**: 定位成功但使用失败对应 retrieval heads 到晚层 reasoning heads 的信息接力断裂
- **Gap addressed**: G2(注意力头未用于诊断), G5(know-but-don't-tell与retrieval head未桥接)
- **Core mechanism**: 单张 3090 + 7B-8B 模型；标注三类样本（定位失败/定位OK但使用失败/全成功）；计算早层 retrieval heads 与晚层 reasoning heads 的跨层 relay score，看是否专门预测第二类失败
- **Non-obvious because**: head 功能分布式——但测的是跨头群接力，不是单头对应
- **Contribution type**: empirical finding + diagnostic
- **Risk**: MEDIUM — 需 mechanistic analysis
- **Effort**: 5-6 人周
- **Closest work**: Wu et al. ICLR 2025 "Retrieval Head Mechanistically Explains Long-Context Factuality" — delta: 他们研究 retrieval head 缺失→幻觉，我们研究 retrieval→reasoning head 接力断裂→使用失败
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无。注意与 Wu et al. ICLR 2025 区分度需在论文中充分论述
- **Quick novelty**: NEEDS DEEPER CHECK — Wu et al. ICLR 2025 非常接近，但 focus 不同（retrieval head→factuality vs relay→utilization failure）
- **Why this ranks #6**: 桥接两大研究线（"know but don't tell" + retrieval head 类型学），但需要 GPU 且与 Wu et al. 区分度需要仔细把握。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-02 | TwinBench: Matched Minimal Pairs | He Filter (排名) | Score 15/20 (Uniqueness 3: benchmark 构造可被复制)；作为独立贡献略弱，更适合与 IDEA-01 组合 |
| IDEA-03 | When CoT Repairs the Wrong Failure | He Filter (排名) | Score 15/20 (Longevity 3: CoT 可能被新推理范式取代)；结论窄，更适合作为 IDEA-01 的 case study |
| IDEA-06 | StageShapley | He Filter (排名) | Score 14/20 (Uniqueness 3: 直接扩展 TokenShapley)；⚠️ A+B stitching 风险（TokenShapley + 两阶段效用） |
| IDEA-08 | Phase-Specific Head Knockout | He Filter (排名) | Score 14/20 (Passion 2: 需 GPU + 复杂实现)；HIGH 风险 + 最大 effort (6-8周)；与 IDEA-07 部分重叠 |

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 1 | IDEA-10 |
| MEDIUM | 3 | IDEA-04, IDEA-09, IDEA-07 |
| LOW | 2 | IDEA-01, IDEA-05 |

---

## Suggested Next Steps
1. Run `/idea-screen` on all 6 surviving ideas for deep multi-dimensional screening (novelty verification + venue reviewer simulation + strategic assessment)
2. Run `/idea-refine` on top 2 ideas (IDEA-01 BiPPL + IDEA-10 Channel Capacity) to iteratively sharpen into venue-ready proposals
3. Consider combining IDEA-01 + IDEA-05 as a single paper: IDEA-05 provides the motivating "discovery" (addressability fixes localization), IDEA-01 provides the diagnostic framework

---

## Methodology Notes
- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility -> Novelty quick-check -> Impact -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- All 10 ideas passed feasibility (all CPU/API or single 3090)
- All 10 ideas passed novelty (0 ALREADY DONE, 1 NEEDS DEEPER CHECK)
- All 10 ideas passed impact (0 LOW IMPACT)
- All 10 ideas passed He filter (min score 14/20); top 6 kept as recommended, bottom 4 listed as eliminated by ranking
- Novelty checks are quick (2-3 searches per idea); run `/idea-screen` for deep novelty verification
- Prof. He Passion 维度考虑了用户"CPU/API 优先"的约束
