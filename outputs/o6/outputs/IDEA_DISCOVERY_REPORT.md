# Idea Discovery Report

**Direction**: 机器遗忘中的"低成本遗忘质量评估"：机器遗忘的代理评测与快速诊断（Cheap Diagnostics for Machine Unlearning）
**Date**: 2026-03-19
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的五阶段 idea discovery pipeline，从 25 篇文献、11 个研究空白出发，通过 gpt-5.4 外部 LLM 头脑风暴生成 10 个候选 idea，经多维筛选（新颖性验证、ICML 审稿人模拟、战略评估）后，最终推荐两个 ICML 竞争力最强的研究方向：

1. **IDEA-09: Minimax Proxy Certificates** (推荐) — 证明黑盒遗忘验证存在信息论下界，并构造 LoRA adapter-space Fisher subspace witness 作为白盒最小证书。理论审稿人给出 Strong Accept，精炼后评分 7.9/10。适合追求 spotlight 级理论突破的团队。

2. **IDEA-06: The Metric Jury** (推荐) — 通过偏序公理约束（单调一致性 + nuisance 不变性 + 负控制验证）在无 oracle 条件下排名遗忘指标可靠性。实验审稿人给出 Accept，精炼后评分 7.9/10。适合追求稳健实证贡献的团队。

**关键发现**: 初筛排名第一的 IDEA-04 (Counterfactual Basin Stability) 在深度新颖性检查中被发现与 benign relearning attack 文献（ICLR 2025, ICML 2025）重叠 80-90%，从 PROCEED 降至 ABANDON。这验证了多阶段筛选的必要性。

## Literature Landscape

从 25 篇核心论文中识别出 5 个主题和 11 个研究空白。详见 `outputs/LANDSCAPE.md`。

**核心主题**:
1. 评测基准与统一框架（MUSE, OpenUnlearning, KLoM）— active
2. 评估指标设计与可靠性分析（conformal prediction, CUD, G-effect）— active
3. 遗忘验证与审计（backdoor, IAM, 对抗脆弱性）— active
4. 基准缺陷与理论不可能性（retrain equivalence impossibility）— emerging
5. 轻量化遗忘方法中的评估启示（Fisher info, gradient, feature geometry）— active

**核心空白**: G1(缺统一低成本诊断), G2(代理指标不可靠), G6(验证方法脆弱), G10(跨模态碎片化), G11(内部信号未系统探索)

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-04 | Counterfactual Basin Stability | 17/20 | FEASIBLE | ❌ ABANDON (novelty 2/10, 与 relearning attack 重叠 80-90%) |
| IDEA-06 | The Metric Jury | 17/20 | FEASIBLE | ✅ PROCEED → Refined (7.9/10) |
| IDEA-08 | Fisher Residuals as Leak Detectors | 16/20 | FEASIBLE | ⚠️ CAUTION (novelty 4/10, 与 info-geometry 工作重叠) |
| IDEA-07 | Stage-Resolved Diagnostics | 16/20 | FEASIBLE WITH CAVEATS | ⚠️ CAUTION (venue score 4.0, 需解决 identifiability) |
| IDEA-09 | Minimax Proxy Certificates | 16/20 | FEASIBLE | ✅ PROCEED → Refined (7.9/10) |
| IDEA-01 | Residual Dependency Graphs | 15/20 | FEASIBLE | ⚠️ CAUTION (venue score 4.3, 需 ground truth 验证) |
| IDEA-02 | Linearized IAM | 15/20 | FEASIBLE | 未进 top 6 (对 IAM 增量改进) |
| IDEA-10 | Residual Influence Kernels | 15/20 | FEASIBLE WITH CAVEATS | 未进 top 6 (范围过大) |
| IDEA-03 | Depth-Coverage Mismatch | 14/20 | FEASIBLE | 未进 top 6 (强依赖 CUD) |
| IDEA-05 | Latent Conformal Witness Sets | 14/20 | FEASIBLE | 未进 top 6 (已有 conformal 工作) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | Recommendation |
|------|------|---------|-------|-----------|-----------|----------------|
| 1 | IDEA-09: Minimax Proxy Certificates | 7.0 | 8.0 | 7.0 | 7.2 | PROCEED |
| 2 | IDEA-06: The Metric Jury | 7.0 | 6.7 | 7.4 | 7.2 | PROCEED |
| 3 | IDEA-01: Residual Dependency Graphs | 6.0 | 4.3 | 6.4 | 5.7 | CAUTION |
| 4 | IDEA-07: Stage-Resolved Diagnostics | 6.0 | 4.0 | 6.6 | 5.2 | CAUTION |
| 5 | IDEA-08: Fisher Residuals | 4.0 | 3.3 | 6.4 | 5.0 | CAUTION |
| 6 | IDEA-04: Counterfactual Basin Stability | 2.0 | 2.7 | 6.0 | 4.2 | ABANDON |

## Refined Proposals

### Idea 1: IDEA-09 Minimax Proxy Certificates — RECOMMENDED

- **Composite score**: 7.2/10 (screening) → 7.9/10 (refined)
- **Refinement verdict**: REVISE (near READY), 3 rounds
- **Method thesis**: 证明有限查询黑盒遗忘验证在 minimax 意义下必然可被欺骗（下界 ≥ 1/2 - O(√(mQ/p))），并构造 LoRA adapter-space Fisher subspace discrepancy witness 作为受限白盒证书
- **Key strength**: 唯一提供理论壁垒的 idea，获 ICML 理论审稿人 Strong Accept
- **Key risk**: 定理假设需贴近实际 LoRA 设定；白盒证书的充分性证明需严格信息几何论证
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md` (第一部分)

### Idea 2: IDEA-06 The Metric Jury — BACKUP

- **Composite score**: 7.2/10 (screening) → 7.9/10 (refined)
- **Refinement verdict**: REVISE (borderline accept), 2 rounds
- **Method thesis**: 通过偏序公理约束（OVR + nuisance stability + 负控制）在无 oracle 条件下排名遗忘指标可靠性，以预测迁移能力作为核心验证
- **Key strength**: 风险最低，effort 最小（6-8周），positive/negative result 都可发表，实验审稿人给出 Accept
- **Key risk**: "oracle-free" 声称需谨慎表述（retrain anchor 不完全 oracle-free）；指标排名的迁移稳定性
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md` (第二部分)

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-04 Counterfactual Basin Stability | Phase 3 (Novelty) | 与 benign relearning attack 文献重叠 80-90%（Hu et al. ICLR 2025, Fan et al. ICML 2025, Yoon et al. ICLR 2026） |
| IDEA-08 Fisher Residuals | Phase 3 (Venue) | ICML 审稿人一致认为新意不足（Fisher 工具箱直接迁移），venue score 3.3/10 |
| IDEA-07 Stage-Resolved Diagnostics | Phase 3 (Venue) | 阶段归因可识别性不足，三位审稿人均 Weak Reject |
| IDEA-01 Residual Dependency Graphs | Phase 3 (Venue) | Witness graph 过于启发式，理论审稿人 Reject |
| IDEA-02 Linearized IAM | Phase 2 (He Filter) | 通过所有 filter 但对 IAM 增量改进，排名第7未进 top 6 |
| IDEA-10 Residual Influence Kernels | Phase 2 (He Filter) | 跨模态范围大，验证成本高，排名第8 |
| IDEA-03 Depth-Coverage Mismatch | Phase 2 (He Filter) | 强依赖 CUD 稳健性，排名第9 |
| IDEA-05 Latent Conformal Witness Sets | Phase 2 (He Filter) | 已有 conformal unlearning 工作，增量差异化需精心论证，排名第10 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图（25篇论文，11个研究空白）
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 10 个生成 idea
- `outputs/IDEAS_FILTERED.md` — 过滤后 6 个 idea
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后最终提案（2个 idea）
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — IDEA-09 逻辑骨架
- `refine-logs/round-0-initial-proposal.md` — IDEA-09 初始提案
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
