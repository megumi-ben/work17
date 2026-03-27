# Screening Results: Ranked Ideas

**Direction**: 面向 Judge Model 偏置的可交换评测协议设计
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Rankings

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-01 SymmetryAudit | 7.5 | 6.0 | 7.6 | 9.0 | 7.3 | PROCEED |
| 2 | IDEA-07 Conformal Rank Intervals | 8.0 | 6.7 | 7.6 | 7.0 | 7.3 | PROCEED |
| 3 | IDEA-08 Randomization Lower Bounds | 8.5 | 6.0 | 6.8 | 7.0 | 7.0 | PROCEED |
| 4 | IDEA-02 Half-Swap | 6.5 | 4.7 | 7.2 | 9.0 | 6.5 | CAUTION |
| 5 | IDEA-06 Conditional Self-Preference | 6.0 | 4.7 | 6.6 | 8.0 | 6.1 | CAUTION |
| 6 | IDEA-04 Bias Commutativity | 5.5 | 3.7 | 5.8 | 9.0 | 5.6 | CAUTION |

## Detailed Per-Idea Reports

### Rank 1: SymmetryAudit — PROCEED (7.3/10)

#### Module A: Novelty (7.5/10)
- **Key differentiator**: 首个将 per-item transformation orbit + max-T permutation test 统一应用于 LLM judge bias 检测的框架
- **Closest prior work**: CALM (2024) — 12 种偏置分别检测 vs 统一 omnibus randomization test
- **Core claims**: (1) orbit-wise studentization 在 omnibus 设置下 power loss 小于预期 — HIGH novelty; (2) 统一检验框架替代逐一探测 — HIGH novelty; (3) finite-sample validity — MEDIUM novelty（经典统计保证）
- **Suggested positioning**: finite-sample auditing framework for judge symmetry violations，避免"another bias benchmark"

#### Module B: Venue Simulation (ICML) — Venue Score: 6.0/10
- **R1 (Applied)**: Weak Accept — 统一审计接口可挂到现有 leaderboard，但 orbit 会放大 API 成本，只能 detect 不能 fix
- **R2 (Empiricist)**: Weak Accept — omnibus p-value 干净，ablation 可按 transformation group 展开；需合成偏置注入实验
- **R3 (Theoretician)**: Weak Accept — group-invariance framing 有数学味道；但 studentization/max-T 不是新统计学，需 power 理论结果
- **Meta-review**: Weak Accept — 争议焦点："统计包装" vs "真正统一了 judge bias 检验范式"
- **Top risk**: 变换集设计主观、power 不足、orbit 成本过高

#### Module C: Strategic Fit (7.6/10)
- Longevity: 8/10 — Judge bias 检测是 LLM 评测存在即长期存在的基本问题
- Roadmap Viability: 8/10 — Paper 2: sequential/adaptive 版本; Paper 3: domain-specific 扩展
- Application Grounding: 8/10 — 直接应用于任何 LLM 评测 pipeline
- Execution Uniqueness: 5/10 — 新角度但标准统计工具，他人可复制
- Iteration Readiness: 9/10 — 纯 API 调用，快速迭代

---

### Rank 2: Bias-Robust Leaderboards (Conformal Rank Intervals) — PROCEED (7.3/10)

#### Module A: Novelty (8.0/10)
- **Key differentiator**: 将 transformation residuals 作为 conformal calibration distribution 构建 bias-robust rank/Elo intervals —— 不是"又一个不确定性区间"，而是将对称性违反直接投射到排名决策层
- **Closest prior work**: Conformal Prediction for Judge (EMNLP 2025) — score intervals vs bias-robust leaderboard intervals
- **Suggested positioning**: trustworthy benchmarking / uncertainty for leaderboards，核心 message: "many rank gaps are not identifiable"

#### Module B: Venue Simulation (ICML) — Venue Score: 6.7/10
- **R1 (Applied)**: Accept — 部署价值极高，直接改变 leaderboard 解读方式；如果区间太宽可能"没法用"
- **R2 (Empiricist)**: Weak Accept — 可验证性强，coverage 好查；model/item 依赖性会伤 conformal validity
- **R3 (Theoretician)**: Weak Accept — 方法有味道；rank/Elo 不是 iid scalar target，证明要小心
- **Meta-review**: Weak Accept — 争议："validity 能否在 leaderboard dependence 下站住"
- **Top risk**: exchangeability 假设破裂、区间过宽、Elo/rank 映射复杂

#### Module C: Strategic Fit (7.6/10)
- Longevity: 8/10 — Leaderboard 可靠性是持久问题
- Roadmap Viability: 8/10 — Paper 2: 实用 leaderboard 系统; Paper 3: multi-judge 扩展
- Application Grounding: 9/10 — 直接影响 leaderboard 解读方式
- Execution Uniqueness: 6/10 — 组合 conformal + exchangeability insights
- Iteration Readiness: 7/10 — 需搭建 conformal 框架

---

### Rank 3: Randomization Is Necessary (Lower Bounds) — PROCEED (7.0/10)

#### Module A: Novelty (8.5/10)
- **Key differentiator**: 首个证明 deterministic single-view judge protocol 不可能同时识别真实排名并认证 bias invariance 的理论结果
- **Closest prior work**: LLM Judge Won't Beat Twice the Data (ICLR 2025) — label efficiency 下界 vs exchangeability-certified debiasing 必需随机化下界
- **Suggested positioning**: impossibility theorem for bias-certifiable evaluation，最好配 randomized upper bound（由 IDEA-01/02 承接）

#### Module B: Venue Simulation (ICML) — Venue Score: 6.0/10
- **R1 (Applied)**: Weak Reject — 解释了 heuristic 为何注定不稳，但短期落地弱
- **R2 (Empiricist)**: Weak Accept — 可用 synthetic world 做 clean falsification
- **R3 (Theoretician)**: Accept — 如果 separation sharp，这是 ICML 理论好题
- **Meta-review**: Weak Accept — 争议："理论漂亮" vs "现实 judge API 是否满足模型"
- **Top risk**: 模型过抽象、假设不贴近真实 judge、没有 matching upper bound

#### Module C: Strategic Fit (6.8/10)
- Longevity: 9/10 — 不可能定理是永久性的
- Roadmap Viability: 7/10 — 更紧的 bounds、matching algorithms、新 settings
- Application Grounding: 5/10 — 理论性，间接应用
- Execution Uniqueness: 7/10 — 理论 paper 需要 insight，难以快速复制
- Iteration Readiness: 6/10 — 定理证明迭代周期较长

---

### Rank 4: Half-Swap — PROCEED WITH CAUTION (6.5/10)

#### Module A: Novelty (6.5/10)
- **Key differentiator**: 在"每 item 只评一次"预算下用 Latin-square/BIBD + Horvitz-Thompson 做 exchangeable leaderboard
- **Closest prior work**: CyclicJudge (2026) — 多 judge round-robin vs 单 judge 随机对称化
- **审稿人会认为**: 边界型——应用价值强但理论是"经典工具新应用"

#### Module B: Venue Simulation (ICML) — Venue Score: 4.7/10
- **R1**: Weak Accept — 部署友好; **R2**: Weak Reject — HT 可能高方差; **R3**: Weak Reject — BIBD/HT 太经典
- **Meta-review**: Weak Reject — "非常有用"但"理论新意不够厚"
- **建议**: 与 IDEA-08 绑成 lower bound + upper bound 组合论文

#### Module C: Strategic Fit (7.2/10)
- 最高分: Application Grounding 9/10 + Iteration Readiness 9/10
- 最低分: Execution Uniqueness 5/10

---

### Rank 5: Conditional Self-Preference Test — PROCEED WITH CAUTION (6.1/10)

#### Module A: Novelty (6.0/10)
- **Key differentiator**: strata-matched conditional randomization test on model identity，label-light
- **Closest prior work**: Play Favorites (2025) — 统计回归框架 vs 条件可交换性检验
- **审稿人会认为**: 中等偏边界——与 Play Favorites 区分度不够厚

#### Module B: Venue Simulation (ICML) — Venue Score: 4.7/10
- **R1**: Weak Accept; **R2**: Weak Reject — 未观测混杂击穿结论; **R3**: Weak Reject — feature sufficiency 难自证
- **Meta-review**: Weak Reject — 核心争议是否只是 Play Favorites 的 test-style 变体

#### Module C: Strategic Fit (6.6/10)
- 最高分: Iteration Readiness 8/10
- 最低分: Execution Uniqueness 5/10

---

### Rank 6: Bias Commutativity — PROCEED WITH CAUTION (5.6/10)

#### Module A: Novelty (5.5/10)
- **Key differentiator**: 用 2×2 factorial 检验 LLM judge bias 的非交换性
- **Closest prior work**: CALM (2024) — 独立审计 vs 交互检验
- **审稿人会认为**: 不够——除非交互效应很大且推翻现有 debiasing pipeline 的可组合性

#### Module B: Venue Simulation (ICML) — Venue Score: 3.7/10
- **R1**: Weak Reject; **R2**: Weak Reject; **R3**: Reject — commutator 表述像包装
- **Meta-review**: Reject — "现象可能真实，但论文新意太薄"
- **建议**: 更适合作为更大论文（如 IDEA-01）的一节，不建议单独冲 ICML 主会

#### Module C: Strategic Fit (5.8/10)
- 最高分: Iteration Readiness 8/10
- 最低分: Execution Uniqueness 4/10

---

## Next Steps

### For PROCEED ideas (IDEA-01, IDEA-07, IDEA-08):
- Run `/idea-refine` 进行详细研发计划、实验设计和论文大纲开发
- **推荐组合**: IDEA-08 (theory) + IDEA-01 (method) 可组成一篇完整的 ICML submission
- **备选组合**: IDEA-07 单独成篇，或与 IDEA-01 的 audit 框架结合

### For PROCEED WITH CAUTION ideas (IDEA-02, IDEA-06, IDEA-04):
- IDEA-02: 建议与 IDEA-08 绑定为 lower bound + upper bound 论文
- IDEA-06: 需解决未观测混杂问题；建议补充人类标注验证
- IDEA-04: 建议并入 IDEA-01 的 framework 论文作为 case study
