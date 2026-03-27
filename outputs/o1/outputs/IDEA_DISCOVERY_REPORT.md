# Idea Discovery Report

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**日期**: 2026-03-19
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

在"评测器不确定性建模与风险控制"方向上，通过完整的 idea discovery pipeline 产出了两个经过深度精炼的研究提案。**IDEA-08 (CalibWatch: Anytime-Valid Calibration Monitoring)** 以 8.0/10 的精炼分数位列第一，提出基于 witness-based e-process 的在线校准漂移检测方案，具有 minimax-optimal 检测延迟保证，解决了 LLM Judge 在模型更新后校准静默失效的实际痛点。**IDEA-06 (Adaptive VOI for Budgeted Evaluation)** 以 7.4/10 位列第二，将评测决策从二元信任/升级扩展为多行动 VOI 驱动的约束停止策略，具有 adaptive submodularity 保证。两个提案均需在定理层面做最终打磨后投稿。

## Literature Landscape

基于 28 篇论文的系统性调研，识别出 6 个主题和 10 个研究缺口。

**核心主题**:
1. Conformal Prediction 在 LLM 评测中的应用 (6 篇, active)
2. LLM Judge 不确定性量化方法 (6 篇, active)
3. 统计纠偏与带噪评测推断框架 (4 篇, active)
4. 选择性评测与弃权机制 (3 篇, active)
5. Judge 可靠性诊断与度量 (8 篇, active)
6. LLM 不确定性估计基础理论 (3 篇, mature)

**HIGH 置信度缺口**: G1 (条件覆盖), G2 (多轮传播), G3 (异质偏差)

详见: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-05 | Conformal Critique Sets for Open-Ended Generation Evaluation | 17/20 | HIGH risk | Phase 3: PROCEED WITH CAUTION (6.4) |
| IDEA-08 | Anytime-Calibrated LLM Judges Under Drift (CalibWatch) | 17/20 | MEDIUM risk | Phase 4: Refined → 8.0/10 |
| IDEA-02 | Turnwise Risk Budgets for Multi-Turn Evaluation | 16/20 | HIGH risk | Phase 3: PROCEED WITH CAUTION (5.2) |
| IDEA-04 | When More Judges Hurt: Correlation-Aware Aggregation | 15/20 | LOW risk | Phase 3: PROCEED (7.1) |
| IDEA-06 | VOI Control for Budgeted LLM Evaluation | 15/20 | MEDIUM risk | Phase 4: Refined → 7.4/10 |
| IDEA-09 | Counterfactual Decomposition of Judge Uncertainty | 15/20 | MEDIUM risk | Phase 3: PROCEED WITH CAUTION (5.6) |
| IDEA-01 | Worst-Slice Conformal Calibration | 14/20 | MEDIUM risk | Phase 2: Eliminated (He filter) |
| IDEA-07 | Asymmetric Harm-Conformal Evaluation | 14/20 | LOW risk | Phase 2: Eliminated (A+B stitching) |
| IDEA-03 | Covariate-Conditioned Debiasing | 13/20 | MEDIUM risk | Phase 2: Eliminated (overly trendy) |
| IDEA-10 | Shared Latent Utility Model | 12/20 | MEDIUM risk | Phase 2: Eliminated (A+B stitching) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-06: VOI Control | 8.0 | 8.0 | 7.8 | 7.0 | **7.8** | PROCEED |
| 2 | IDEA-08: CalibWatch | 8.0 | 7.3 | 7.6 | 8.0 | **7.7** | PROCEED |
| 3 | IDEA-04: Correlation-Aware | 7.0 | 6.0 | 7.2 | 9.0 | **7.1** | PROCEED |
| 4 | IDEA-05: Conformal Critique Sets | 8.0 | 5.3 | 6.6 | 6.0 | **6.4** | CAUTION |
| 5 | IDEA-09: Counterfactual Decomp | 7.0 | 3.3 | 6.4 | 7.0 | **5.6** | CAUTION |
| 6 | IDEA-02: Turnwise Risk | 7.0 | 3.7 | 6.0 | 5.0 | **5.2** | CAUTION |

## Refined Proposals

### Idea 1: CalibWatch (IDEA-08) — RECOMMENDED

- **精炼分数**: 8.0/10
- **精炼 verdict**: REVISE (接近 READY)
- **Method thesis**: 在 LLM Judge 校准残差上维护 witness-based e-process，anytime-valid 检测 partition-calibration 失效，alpha-spending 支持无限次重校准，检测延迟 minimax optimal
- **Key strength**: 真实生产痛点 + 理论工具自然匹配 + minimax delay lower bound 提供独立理论贡献
- **Key risk**: minimax lower bound 证明细节需打磨；prompt perturbation 模拟 drift 的真实性
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA08.md`

### Idea 2: Adaptive VOI (IDEA-06) — BACKUP

- **精炼分数**: 7.4/10
- **精炼 verdict**: REVISE
- **Method thesis**: LLM 评测中异构 Judge channels 的信息获取满足 adaptive submodularity，贪心 VOI 策略在预算约束下 (1-1/e)-近似最优
- **Key strength**: 统一多行动决策框架 + 工业价值极高 + 自然推广 selective prediction
- **Key risk**: Bayes error utility 的 adaptive submodularity 证明需更严格处理
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-01 | Phase 2 (He Filter) | 14/20, 与 IDEA-05 在 CP 方向竞争，独特性偏低 |
| IDEA-03 | Phase 2 (He Filter + Anti-pattern) | 13/20, Overly trendy: Judge 去偏差空间已有 5+ 篇竞争论文 |
| IDEA-07 | Phase 2 (He Filter + Anti-pattern) | 14/20, A+B stitching: Conformal Risk Control + 危害矩阵拼接感强 |
| IDEA-10 | Phase 2 (He Filter + Anti-pattern) | 12/20, A+B stitching: Bradley-Terry + 序数模型联合拟合较机械 |
| IDEA-02 | Phase 3 (Venue Reject) | Composite 5.2, ICML 审稿人认为 latent state 不可验证，建议投 ACL/EMNLP |
| IDEA-09 | Phase 3 (Venue Reject) | Composite 5.6, 缺 formal causal model，建议投 EMNLP Findings |
| IDEA-05 | Phase 3 (Venue Caution) | Composite 6.4, 新颖度高但需补 structured coverage 理论区分于 multi-label CP |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成 ideas
- `outputs/IDEAS_FILTERED.md` — 过滤后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-06 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-06 精炼过程
- `refine-logs/FINAL_PROPOSAL_IDEA08.md` — IDEA-08 精炼提案
- `refine-logs/REFINEMENT_REPORT_IDEA08.md` — IDEA-08 精炼过程
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
