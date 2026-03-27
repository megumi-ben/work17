# Filtered Research Ideas

**Direction**: 面向 Judge Model 偏置的可交换评测协议设计(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Pipeline**: Generated 10 ideas → Feasibility filter (10 pass) → Novelty quick-check (10 LIKELY NOVEL) → Impact filter (10 pass) → Prof. He 4-dimension filter (10 pass, threshold 12/20) → 6 surviving (top tier)
**Landscape source**: LANDSCAPE.md (20 篇论文)
**Codex thread ID**: 019d046c-1909-7c80-a2a1-83e68ca2479d

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: SymmetryAudit: An Omnibus Exchangeability Test for LLM-as-a-Judge Bias (IDEA-01)
- **Thesis**: 多种 judge 偏置可以通过一个有限样本 omnibus 检验统一检测，将答案顺序、rubric 顺序、score ID 等视为 nuisance-transformation groups
- **Gap addressed**: G1（可交换性检验框架缺失）、G3（统一检测）
- **Core mechanism**: 构建 per-item transformation orbit，计算 studentized within-orbit discrepancy，max-T permutation test 聚合
- **Non-obvious because**: omnibus test 通常损失 power，但 orbit-wise studentization 复用 transformed calls 作为 control，power loss 远小于预期
- **Contribution type**: new formulation
- **Risk**: LOW — 统计方法成熟，几百次 API 调用即可 pilot
- **Effort**: 3-4 person-weeks
- **Closest work**: CALM — delta: 一个统一 randomization test 替代 12 个独立 attack-detect 探针
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #1**: 直接填补 G1+G3 两个 HIGH confidence gap，理论优雅且实用，低风险高回报。是"可交换评测协议"方向的核心贡献。

---

### Rank 2: Half-Swap: Exchangeable Leaderboards at Single-Judge Cost (IDEA-02)
- **Thesis**: 答案顺序和标签偏置可近乎免费消除，每个 item 仅做一次随机变换即可估计完全对称化的 leaderboard
- **Gap addressed**: G2（低成本协议）
- **Core mechanism**: Balanced incomplete block / Latin-square schedule + Horvitz-Thompson estimator；小 anchor set 提供方差估计
- **Non-obvious because**: "必须在两个顺序都 judge"只对逐项纠正成立，数据集级排名在随机分配下不需要
- **Contribution type**: new method
- **Risk**: LOW — 可立即在 MT-Bench/Arena 上 pilot
- **Effort**: 2-3 person-weeks
- **Closest work**: CyclicJudge — delta: 单 judge 随机对称化替代多 judge round-robin
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #2**: 最实用的协议改进，effort 最低（2-3 周），直接可部署。对 CyclicJudge 有明确的成本优势。

---

### Rank 3: Randomization Is Necessary: Lower Bounds for Exchangeable LLM Evaluation (IDEA-08)
- **Thesis**: 没有确定性单视角 judge 协议可以同时识别真实排名和认证 order/label bias 的不变性
- **Gap addressed**: G1、G2、G4
- **Core mechanism**: Le Cam/Fano-style arguments 证明单次观测下多种 quality/bias decomposition 的 observational equivalence；导出 ε-bias certificate 的调用下界
- **Non-obvious because**: 直觉上更好的 prompts 应该"免费"消除偏置，但失败的根源是 structural identifiability
- **Contribution type**: theoretical result
- **Risk**: HIGH — 定理需要精确的 model class
- **Effort**: 5-8 person-weeks
- **Closest work**: LLM Judge Won't Beat Twice the Data (ICLR 2025) — delta: 关于 exchangeability-certified debiasing 的下界，非 human-data efficiency
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #3**: 理论锚点，为整个"可交换评测协议"方向提供基础性论证。ICML 偏好有理论深度的工作。

---

### Rank 4: Biases That Do Not Commute: Testing Interactions Between Pairwise and Scoring Bias (IDEA-04)
- **Thesis**: Pairwise-order bias 和 scoring-template bias 的交互是非加性的，可通过测量其 symmetry operations 的 commutator 检测
- **Gap addressed**: G5（偏置交互效应）
- **Core mechanism**: 四 cell 实验设计（original × answer-swap × rubric-swap × both），检验两种扰动的施加顺序是否影响结果分布
- **Non-obvious because**: 领域隐含假设偏置是加性偏移，但自回归推理中第一个扰动改变后续 latent state
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 效应可能小，但 null result 同样 informative
- **Effort**: 4-5 person-weeks
- **Closest work**: CALM — delta: 测试跨偏置交互的 non-commutativity，而非独立审计
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #4**: 挑战"偏置加性"这一未经检验的假设，无论正负结果都能产出有影响力的发现。实验设计精巧。

---

### Rank 5: Is Self-Preference Just Style? A Conditional Exchangeability Test for Judge Self-Bias (IDEA-06)
- **Thesis**: 自我偏好可以与 fluency/style 混淆因素分离，通过 CPU-cheap features 匹配后的条件可交换性检验
- **Gap addressed**: G1，直接挑战当前 self-bias 解释（P07 的困惑度假说）
- **Core mechanism**: 在 length/structure/perplexity proxy/citation density 上匹配 answer pairs，strata 内交换 model-identity labels 做 conditional randomization test
- **Non-obvious because**: conditioning 会移除 quality signal，但 conditioning set 只针对 nuisance style 变量
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — matching quality 是主要 failure mode
- **Effort**: 3-4 person-weeks
- **Closest work**: Play Favorites (2025) — delta: formal conditional exchangeability test 替代回归检验
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #5**: 直接挑战领域共识（自我偏好=困惑度偏好），无论结论如何都是高质量 diagnostic。

---

### Rank 6: Bias-Robust Leaderboards: Conformal Rank Intervals Under Judge Exchangeability (IDEA-07)
- **Thesis**: 许多 judge-based leaderboard 差距在考虑对称性违反后不可识别，通过构建 bias-robust rank intervals 可揭示
- **Gap addressed**: G1、G4
- **Core mechanism**: 随机化 nuisance transforms，使用 transformation residuals 作为 calibration distribution，输出 split-conformal intervals for rank/Elo
- **Non-obvious because**: conformal prediction 通常是 predictive uncertainty，但此处 residual 来自 symmetry-respecting perturbations，直接测量 bias-induced rank instability
- **Contribution type**: new method
- **Risk**: MEDIUM — 最强结论可能是"现有 leaderboard overconfident"
- **Effort**: 4-6 person-weeks
- **Closest work**: Conformal Prediction for Judge (EMNLP 2025) — delta: bias-robust rankings 替代 raw judge scores
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: ⚠️ 轻度 A+B 风险（conformal prediction + exchangeability 的组合），但 transformation residuals 作为 calibration distribution 是真正的新 insight
- **Quick novelty**: NEEDS DEEPER CHECK — 已有 conformal ranking 和 reference-anchored Elo 工作，需确认精确差异
- **Why this ranks #6**: 直接影响 leaderboard 实践，但需更仔细地区分于现有 conformal/Elo 工作。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-03 | Sequential Exchangeability Audits with Power Guarantees | He Filter (borderline) | Score 14/20 — Uniqueness 3（e-values 是成熟统计工具，独特性不足）。作为 IDEA-01 的扩展更合适，不独立成篇。 |
| IDEA-05 | BiasScope with P-Values | He Filter (borderline) | Score 14/20 — Uniqueness 3（构建在 BiasScope 之上）。⚠️ 轻度 A+B stitching flag。Selective inference + rich grammar 的 power 风险较高。 |
| IDEA-09 | Small but Fair: 7B-14B Judges on Cost-Reliability Frontier | He Filter (borderline) | Score 14/20 — Longevity 3（依赖当前 model landscape，模型快速更新）。经验性发现，不同实验条件可能导致不同结论。 |
| IDEA-10 | Exchangeability Is Domain-Conditional | He Filter (borderline) | Score 14/20 — Uniqueness 3（domain-specific 工作容易被专攻该领域的团队复制）。建议作为 IDEA-01 的 follow-up，而非独立提交。 |

---

## Risk Distribution of Survivors

| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 1 | IDEA-08 (Randomization Lower Bounds) |
| MEDIUM | 3 | IDEA-04 (Bias Commutativity), IDEA-06 (Conditional Self-Preference), IDEA-07 (Conformal Rank Intervals) |
| LOW | 2 | IDEA-01 (SymmetryAudit), IDEA-02 (Half-Swap) |

---

## Suggested Next Steps

1. Run `/idea-screen` on top 6 ideas for deep multi-dimensional screening（含 ICML 审稿人模拟）
2. 优先推进 **IDEA-01 + IDEA-02** 作为 pair（统一检验框架 + 低成本实现），可组成一篇完整论文
3. **IDEA-08** 作为理论 companion paper，为整个方向提供基础论证
4. **IDEA-04** 作为独立 empirical contribution，风险适中但结论无论正负都有价值

---

## Methodology Notes

- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility → Novelty quick-check → Impact → Prof. He 4-dimension (threshold: 12/20) → Anti-pattern check
- Novelty checks 是快速的（每 idea 2-3 次 web search）；深度 novelty 验证需运行 `/idea-screen`
- Prof. He scores 为 researcher-agnostic 评估（Passion 维度默认 3 分）
- 所有 ideas 均为 CPU/API-feasible，无需 GPU 资源
