# Idea Discovery Report

**Direction**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**Date**: 2026-03-19
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的五阶段 pipeline（文献调研 25 篇论文 → GPT-5.4 生成 12 个 ideas → 多维筛选至 6 个 → 精炼 top 2），**IDEA-11 (Trajectory Support Decay)** 以综合分 7.4/10（筛选）和精炼分 8.0/10 成为首推方案。其核心洞察是：推理增强导致的幻觉可归因于中间推理状态偏离预训练分布（base model prior decay），这是一个可测量的信号（TSD），在时间上先于幻觉出现，且可通过 TSD-gated logit interpolation 缓解。该方案在 ICML 审稿模拟中获得 2/3 审稿人 Accept。

备选方案 **IDEA-01 (Critical Error Propagation Model)** 精炼分 7.45/10，提出用 latent Markov model 预测推理链何时 factual collapse，但理论深度（R>1 临界条件的严格性）仍需加强。

## Literature Landscape

分析了 25 篇 2023-2026 年论文，识别 6 个主题和 10 个研究空白。核心发现：

- **推理增强与幻觉存在因果关系**（P05, P06）——RL 增强推理能力会 proportionally 增加幻觉
- **错误在推理链中超线性积累**（P02）——信息损失可超线性增长
- **Test-time scaling 在知识任务上失效**（P04）——更多推理甚至加剧幻觉
- **中间推理步骤事实准确率仅约 82%**（P18）——5 步链至少一步出错概率约 63%
- **CoT 检测悖论**（P09）——降低幻觉频率但掩盖检测信号

完整调研: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Risk | Status |
|---|-------|----------|------|--------|
| IDEA-01 | Hallucination Percolation in CoT Graphs | 16/20 | MEDIUM | ✅ Phase 4 精炼 (BACKUP) |
| IDEA-02 | Factuality Margin / Knowledge Boundary | 16/20 | LOW | ⚠️ Phase 3: Venue Reject |
| IDEA-03 | Breakability Frontier of Tradeoff | 15/20 | MEDIUM | Phase 3: CAUTION |
| IDEA-04 | Residual Dynamics Detection | 14/20 | MEDIUM | ❌ Phase 2: Anti-pattern (overly trendy) |
| IDEA-05 | Counterfactual Step Editing | 16/20 | LOW | ⚠️ Phase 3: Venue Reject (→ ACL/EMNLP) |
| IDEA-06 | Optimal Stopping for Reasoning | 17/20 | MEDIUM | Phase 3: CAUTION (综合 6.4) |
| IDEA-07 | Reasoning-Length Sensitivity Benchmark | 15/20 | LOW | ❌ Phase 2: 相关工作存在 |
| IDEA-08 | Domain-Specific Cascade Regimes | 14/20 | MEDIUM | ❌ Phase 2: 低唯一性 |
| IDEA-09 | Sparse Verification Is Enough | 16/20 | MEDIUM | Phase 3: CAUTION (综合 6.3) |
| IDEA-10 | Self-Correction as Prefix Rewriting | 15/20 | HIGH | Phase 2: 额外 surviving |
| IDEA-11 | Reasoning Depth as Distribution Shift | 17/20 | HIGH | ✅ Phase 4 精炼 (**RECOMMENDED**) |
| IDEA-12 | Anti-Overthinking Curriculum | 12/20 | MEDIUM | ❌ Phase 2: 双反模式 |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-11: Distribution Shift | 8.5 | 7.3 | 7.4 | 6.0 | **7.4** | **PROCEED** |
| 2 | IDEA-01: Percolation | 7.0 | 6.0 | 7.4 | 7.0 | **6.7** | CAUTION |
| 3 | IDEA-06: Optimal Stopping | 6.5 | 5.3 | 7.4 | 7.0 | **6.4** | CAUTION |
| 4 | IDEA-09: Sparse Verification | 6.5 | 5.3 | 7.0 | 7.0 | **6.3** | CAUTION |
| 5 | IDEA-05: Counterfactual Editing | 5.5 | 3.3 | 6.6 | 9.0 | **5.7** | CAUTION |
| 6 | IDEA-02: Knowledge Boundary | 4.5 | 3.3 | 6.2 | 8.0 | **5.1** | CAUTION |

## Refined Proposals

### Idea 1: IDEA-11 — Trajectory Support Decay — **RECOMMENDED**

- **综合分**: 7.4/10（筛选）
- **精炼评分**: 8.0/10, Verdict: REVISE, Rounds: 3/3
- **Method thesis**: 推理链越深，base model 对中间推理内容的似然系统性衰减（TSD）；TSD 在时间上先于幻觉出现；TSD-gated logit interpolation 优于 matched baselines
- **Key strength**: 新颖性最高（8.5/10）；统一解释 training-time 和 test-time 幻觉；ICML 审稿 2/3 Accept
- **Key risk**: pretraining support proxy 可能被 difficulty confound; pseudo-novelty risk
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`
- **Key evolution**: 3 proxies → 1 proxy (TSD); 增加 temporal precedence (k* < h*); 增加 3 matched baselines

### Idea 2: IDEA-01 — Critical Error Propagation Model — **BACKUP**

- **综合分**: 6.7/10（筛选）
- **精炼评分**: 7.45/10 (best), Verdict: REVISE, Rounds: 3/3
- **Method thesis**: 推理链错误传播服从 latent Markov model，R = λ/μ 作为 error-persistence ratio 预测 factual collapse
- **Key strength**: 理论优雅；R-based stopping 有实用价值
- **Key risk**: R>1 "supercritical" 在 2-state Markov 下不严格; 标注成本
- **Key evolution**: percolation/graph → latent Markov model; 聚焦单一 claim; 增加 held-out prediction

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-04 (Residual Dynamics) | Phase 2 (anti-pattern) | Overly trendy: 5+ papers on hidden state geometry (Geometry of Truth, ICR Probe, HARP, TDGNet) |
| IDEA-07 (Benchmark) | Phase 2 (相关工作) | "Limited Reasoning Space" (2602.19281) 和 ReasonBENCH (2512.07795) 部分覆盖 |
| IDEA-08 (Domain-Specific) | Phase 2 (低唯一性) | 跨域标注成本高，任何有资源团队可复制 |
| IDEA-12 (Anti-Overthinking) | Phase 2 (双反模式) | "Don't Overthink It" (2505.17813) 高度相似 + overly trendy |
| IDEA-05 (Counterfactual) | Phase 3 (venue reject) | ICML 审稿: ceiling 太低，更适合 ACL/EMNLP Findings |
| IDEA-02 (Knowledge Boundary) | Phase 3 (venue reject) | EKBM (2503.02233) 等大量重叠，被视为 A+B+C detector |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 12 个生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-11 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — IDEA-11 逻辑骨架
- `refine-logs/score-history.md` — 评分演变
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
