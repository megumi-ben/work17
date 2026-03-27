# Generated Research Ideas (Raw)

**Direction**: 面向 Judge Model 偏置的可交换评测协议设计(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Model**: gpt-5.4
**Landscape source**: LANDSCAPE.md (20 篇论文, 8 个研究空白)
**Ideas generated**: 10
**Codex thread ID**: 019d046c-1909-7c80-a2a1-83e68ca2479d

---

## IDEA-01: SymmetryAudit: An Omnibus Exchangeability Test for LLM-as-a-Judge Bias

- **Thesis**: We show that 多种 judge 偏置可以通过一个有限样本检验统一检测，方法是将答案顺序、rubric 顺序、score ID、模型名称和语言标签视为 nuisance-transformation groups，其违反即破坏可交换性
- **Gap addressed**: G1（缺少可交换性检验框架）、G3（跨偏置统一检测）
- **Core mechanism**: 为每个 item 构建 transformation orbit，计算 orbit 内 studentized discrepancy，通过 max-T permutation test 聚合；在 CALM-style 扰动 + 真实 judge 上评估 power
- **Non-obvious because**: 通常认为 omnibus test 会损失过多 power，但 orbit-wise studentization 将同一 transformed call 作为 control 复用，power loss 小于预期
- **Contribution type**: new formulation
- **Risk**: LOW — 统计方法成熟，pilot 只需几百次 API 调用
- **Effort**: 3-4 person-weeks
- **Closest work**: CALM (Ye et al., 2024) — delta: 一个统一 randomization test 替代 12 个独立的 attack-detect 探针

---

## IDEA-02: Half-Swap: Exchangeable Leaderboards at Single-Judge Cost

- **Thesis**: We show that 答案顺序和标签偏置可以近乎免费地消除，通过对每个 item 仅做一次随机变换（而非穷举所有顺序）来估计完全对称化的 leaderboard
- **Gap addressed**: G2（低成本协议）
- **Core mechanism**: 使用 balanced incomplete block 或 Latin-square schedule 分配变换，用 Horvitz-Thompson/Hajek estimator 估计对称化分数；小的重复 anchor set 提供方差估计
- **Non-obvious because**: 通常认为"必须在两个顺序都 judge 才能消除 order bias"，但这只对逐项纠正成立，对数据集级排名在随机分配下不需要
- **Contribution type**: new method
- **Risk**: LOW — 干净的协议论文，可立即在 MT-Bench/Arena 上做 pilot
- **Effort**: 2-3 person-weeks
- **Closest work**: CyclicJudge (Zhu et al., 2026) — delta: 单 judge 随机对称化替代多 judge round-robin 方差分解

---

## IDEA-03: Sequential Exchangeability Audits with Power Guarantees

- **Thesis**: We show that judge-bias 审计可以用远更少的 API 调用达到相同的 accept/reject 决策，通过结合 pilot-estimated effect sizes 和 anytime-valid sequential tests
- **Gap addressed**: G4（统计效力分析）、G2（低成本）
- **Core mechanism**: 先做小规模 pilot 估计方差和 effect size，然后自适应分配后续调用到 power 最高的 transformation，同时通过 e-values 保持 optional stopping 下的 validity
- **Non-obvious because**: adaptive stopping 看起来像 p-hacking，但 e-processes 在自适应分配和提前停止下仍然 valid
- **Contribution type**: diagnostic
- **Risk**: LOW — 即使负面结果（现有审计 underpowered）也可发表
- **Effort**: 3-4 person-weeks
- **Closest work**: FAQ (2026) — delta: active sampling 用于可交换性检验和最小可检测效应认证，而非 latent score estimation

---

## IDEA-04: Biases That Do Not Commute: Testing Interactions Between Pairwise and Scoring Bias

- **Thesis**: We show that pairwise-order bias 和 scoring-template bias 非加性交互，通过测量它们的 symmetry operations 的 commutator
- **Gap addressed**: G5（Scoring bias 与 pairwise bias 交互效应）
- **Core mechanism**: 对每个样本评估四个 cell：`original`、`answer-swap`、`rubric-swap`、`both`，然后检验以不同顺序施加两种扰动是否改变结果分布；非零 commutator 意味着单独去偏是 misspecified
- **Non-obvious because**: 领域隐含假设偏置是加性偏移，但 LLM judge 自回归推理中，第一个扰动会改变第二个扰动看到的 latent reasoning state
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 效应可能较小，但 null result 同样 informative
- **Effort**: 4-5 person-weeks
- **Closest work**: CALM (Ye et al., 2024) — delta: 通过 non-commutativity 测试跨偏置交互，而非独立审计每种偏置

---

## IDEA-05: BiasScope with P-Values: Discovering Unknown Judge Biases via Selective Exchangeability Testing

- **Thesis**: We show that 未知 judge 偏置可以带有 valid significance guarantees 地被发现，通过在一个 split 上搜索 label-preserving transformation 的 grammar，在另一个 split 上做 exchangeability test
- **Gap addressed**: G3（统一检测的理论基础）
- **Core mechanism**: 定义覆盖 names、formatting、verbosity、citations、language markers、rubric structure、answer layout 的 transformation grammar；在 discovery split 上最大化对称性违反，在 held-out split 上做 permutation test 或 cross-fit selective inference
- **Non-obvious because**: 搜索后 p-values 无意义是显然的反对，但 sample splitting 将发现步骤转化为 valid post-selection test
- **Contribution type**: new method
- **Risk**: HIGH — selective inference 可能在 grammar 过丰富时损失 power
- **Effort**: 5-7 person-weeks
- **Closest work**: BiasScope (2026) — delta: 形式化 post-selection significance 和基于可交换性的发现，替代启发式未知偏置挖掘

---

## IDEA-06: Is Self-Preference Just Style? A Conditional Exchangeability Test for Judge Self-Bias

- **Thesis**: We show that 自我偏好可以与 fluency/style 混淆因素分离，通过在 cheap textual difficulty 和 style features 匹配的 strata 内测试可交换性
- **Gap addressed**: G1，直接挑战当前 self-bias 解释
- **Core mechanism**: 在 length、structure、perplexity proxy、citation density、language 等 CPU-cheap features 上匹配或加权 answer pairs，然后在 strata 内交换 model-identity labels 做 conditional randomization test
- **Non-obvious because**: conditioning 会移除真实 quality signal 是显然的反对，但 conditioning set 只针对 nuisance style 变量；如果 identity bias 是真实的，它应该在条件化后存活
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — matching quality 是主要 failure mode，但两种结果都可发表
- **Effort**: 3-4 person-weeks
- **Closest work**: Play Favorites (2025) — delta: 形式化 conditional exchangeability test 分离 identity bias 和 style confounding，替代窄的回归检验

---

## IDEA-07: Bias-Robust Leaderboards: Conformal Rank Intervals Under Judge Exchangeability

- **Thesis**: We show that 许多 judge-based leaderboard 差距在考虑对称性违反后不可识别，通过在 exchangeable randomized evaluation 下构建 win rates 和 ranks 的 finite-sample intervals
- **Gap addressed**: G1、G4
- **Core mechanism**: 在 judging 时随机化 nuisance transforms，使用 transformation residuals 作为 calibration distribution，输出 split-conformal intervals for win rate/Elo/rank 而非单一点估计
- **Non-obvious because**: conformal prediction 通常框架为 predictive uncertainty，但此处 residual distribution 来自 symmetry-respecting perturbations，直接测量由 judge bias 引起的 rank instability
- **Contribution type**: new method
- **Risk**: MEDIUM — 最强结论可能是负面的（现有 leaderboard overconfident）
- **Effort**: 4-6 person-weeks
- **Closest work**: Conformal Prediction for Judge (Sheng et al., EMNLP 2025) — delta: intervals 针对 transformation uncertainty 下的 bias-robust rankings，而非 raw judge scores

---

## IDEA-08: Randomization Is Necessary: Lower Bounds for Exchangeable LLM Evaluation

- **Thesis**: We show that 没有确定性单视角 judge 协议可以同时识别真实排名和认证 order/label bias 的不变性，without repeated randomized evaluations
- **Gap addressed**: G1、G2、G4
- **Core mechanism**: 将 judge 输出形式化为 latent quality + nuisance-symmetry terms，通过 Le Cam/Fano-style arguments 证明单次观测下多种 quality/bias decomposition 是 observationally equivalent；导出任何 ε-bias certificate 所需调用次数的下界
- **Non-obvious because**: 通常直觉是更好的 prompts 可以"免费"消除偏置，但失败的根源是 structural identifiability，不是 prompt engineering
- **Contribution type**: theoretical result
- **Risk**: HIGH — 定理需要一个精确的 model class 才有意义
- **Effort**: 5-8 person-weeks
- **Closest work**: LLM Judge Won't Beat Twice the Data (ICLR 2025) — delta: lower bounds 关于 exchangeability-certified debiasing 和 protocol randomization，而非 human-data efficiency

---

## IDEA-09: Small but Fair: Exchangeability-Aware Protocols Put 7B-14B Judges on the Cost-Reliability Frontier

- **Thesis**: We show that 一旦评测被对称化，小型开源 judge 可以在 bias-adjusted reliability per dollar 上匹配或超越 frontier APIs
- **Gap addressed**: G2、G7
- **Core mechanism**: 在相同 balanced-randomization protocol 下 benchmark 小型 open/API judges，报告 human agreement、exchangeability p-values 和 cost-adjusted rank stability；核心主张是 model size 和 symmetry robustness 的 scaling 不同
- **Non-obvious because**: 大多人假设 larger judges dominate everywhere，但 larger models 可能只是学到了更强的 stylistic priors，对称化后会消失
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 取决于 small-model 可用性和仔细的 cost accounting
- **Effort**: 4-5 person-weeks
- **Closest work**: EIT (Wang et al., 2026) — delta: 无需训练或 RL，仅协议级对称化揭示不同的 cost-bias frontier

---

## IDEA-10: Exchangeability Is Domain-Conditional: Valid Judge Audits for Code and Medical Tasks

- **Thesis**: We show that 朴素的 chat-style swap protocols 在有非对称证据的领域失败，通过将 symmetry group 条件化在 domain-valid invariants 上可恢复 valid bias testing
- **Gap addressed**: G6
- **Core mechanism**: 在代码领域，只允许保持可执行上下文和 reference validity 的 swap；在医疗 QA 中，只允许保持 guideline anchoring 和 evidence order 的变换；比较 generic vs domain-conditional exchangeability tests on HumanEval/MBPP 和 MedQA-style tasks
- **Non-obvious because**: exchangeability 看起来是 universal 的，但在结构化领域中，某些表面 permutations 改变的是 evidence 本身而非其 presentation
- **Contribution type**: new formulation
- **Risk**: MEDIUM — domain-specific invariance design 比较 delicate，但即使展示 generic protocols 的失败也是强结论
- **Effort**: 4-6 person-weeks
- **Closest work**: CyclicJudge (Zhu et al., 2026) — delta: 展示协议 validity 本身是 domain-dependent 的，引入 conditional symmetry groups for non-chat evaluation
