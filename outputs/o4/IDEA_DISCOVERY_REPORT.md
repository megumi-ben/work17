# Idea Discovery Report

**方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**日期**: 2026-03-18
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

在"不确定性感知的 LLM-as-a-Judge 评测"方向上，通过完整的 idea discovery pipeline（文献调研 25 篇论文 → 生成 10 个 ideas → 筛选 6 个 → 多维度 ICML 审稿模拟 → 精炼 top 2），最终产出两个 venue-ready 提案：

1. **IDEA-03: Pooled Conformal Uncertainty for LLM Judges Is Misleading** (精炼分 **8.2/10**, REVISE) — 证明 pooled marginal conformal 在异质 judge 下掩盖严重子群欠覆盖，提出基于可观测 strata 的 Mondrian 重校准修复方案。这是最高分的提案，审稿人模拟中 R3 (理论家) 给予 Accept。

2. **IDEA-01: Decision-Conformal Leaderboards** (精炼分 **7.6/10**, REVISE) — 将 conformal 校准目标从 per-score 移到 leaderboard promotion decision，为 top-k 晋级提供 finite-sample risk certificates。问题定义新颖，具有强工业价值。

**推荐下一步**: 优先执行 IDEA-03（更高分、更快可实现），同时并行精炼 IDEA-01 的 certification predicate 理论。两个 idea 可独立发表，也可合并为一篇更强的论文（"先证明 pooled CP 失败，再提出 decision-level 修复"）。

---

## 文献景观

在 25 篇论文的系统调研中识别了 5 个主题和 10 个研究空白。核心发现：

- **LLM-as-a-Judge 的不确定性量化**正从诊断阶段走向解决方案阶段（EMNLP 2025 首次 conformal → SCOPE 2026 扩展到 pairwise）
- **选择性评测**（Trust or Escalate, ICLR 2025 Oral）是里程碑工作，但仅处理 binary/pairwise 场景
- **Judge 异质性**是 2026 年初的热点（两篇独立的 judge-aware BTL 论文同时出现）
- **最大空白**: 端到端不确定性传播（G1）、多维度联合 UQ（G2）、judge 异质性下的 conformal 保证（G3）

完整景观: [`outputs/LANDSCAPE.md`](outputs/LANDSCAPE.md)

---

## Ideas 生成与筛选

| # | 标题 | He 评分 | 可行性 | 最终状态 |
|---|------|---------|--------|----------|
| IDEA-01 | Decision-Conformal Leaderboards | 17/20 | FEASIBLE | ✅ 精炼 (7.6/10) |
| IDEA-02 | Rubric Copulas: Joint Uncertainty Sets | 14/20 | FEASIBLE | ❌ He 过滤 (copula A+B 风险) |
| IDEA-03 | Hidden Heterogeneity Breaks Conformal | 16/20 | FEASIBLE | ✅ 精炼 (8.2/10) |
| IDEA-04 | Decompose-or-Escalate | 15/20 | FEASIBLE | ⚠️ 筛选通过 (ICML 理论深度不足) |
| IDEA-05 | Counterfactual Uncertainty Attribution | 15/20 | FEASIBLE | ⚠️ 筛选通过 (ICML 理论深度不足) |
| IDEA-06 | Regret-per-Dollar Evaluation | 17/20 | FEASIBLE | ⚠️ 筛选通过 (novelty 需更深检查) |
| IDEA-07 | Cross-Lingual UQ Transfer | 12/20 | FEASIBLE | ❌ He 过滤 (持久性低) |
| IDEA-08 | Adversarial UQ Stress Testing | 14/20 | FEASIBLE | ❌ He 过滤 (与 Harness 重叠) |
| IDEA-09 | Training Judges to Abstain | 14/20 | FEASIBLE | ❌ He 过滤 (与 SelectLLM 重叠) |
| IDEA-10 | JudgeUQ-Bench | 15/20 | FEASIBLE | ⚠️ 筛选通过 (ICML 理论深度不足) |

---

## 筛选结果 (会议: ICML)

| 排名 | Idea | 新颖性 | 会议评分 | 战略性 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|--------|--------|--------|------|
| 1 | IDEA-01: Decision-Conformal Leaderboards | 7.0 | 5.3 | 7.6 | 8.0 | **6.7** | PROCEED WITH CAUTION |
| 2 | IDEA-04: Decompose-or-Escalate | 8.0 | 4.3 | 6.8 | 9.0 | **6.7** | PROCEED WITH CAUTION |
| 3 | IDEA-05: Counterfactual Attribution | 8.0 | 4.3 | 7.2 | 8.0 | **6.5** | PROCEED WITH CAUTION |
| 4 | IDEA-03: Hidden Heterogeneity | 6.0 | 6.0 | 7.2 | 7.0 | **6.4** | PROCEED WITH CAUTION |
| 5 | IDEA-06: Regret-per-Dollar | 6.5 | 6.0 | 6.8 | 6.0 | **6.3** | PROCEED WITH CAUTION |
| 6 | IDEA-10: JudgeUQ-Bench | 6.5 | 5.7 | 6.2 | 7.0 | **6.3** | PROCEED WITH CAUTION |

---

## 精炼提案

### Idea 1: IDEA-03 — Pooled Conformal Uncertainty Is Misleading — **推荐**
- **综合精炼分**: 8.2/10
- **精炼裁决**: REVISE (达到 MAX_ROUNDS，最佳分数 8.2)
- **方法论点**: Pooled marginal conformal 在异质 LLM judges 下掩盖严重子群欠覆盖；Mondrian 重校准修复
- **核心优势**: 问题清晰、贡献聚焦（audit + repair）、实验设计扎实（within-judge test 避免 trivial 结论）
- **核心风险**: within-judge effect 强度待验证；learned difficulty proxy 质量
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA03.md`

### Idea 2: IDEA-01 — Decision-Conformal Leaderboards — **备选**
- **综合精炼分**: 7.6/10
- **精炼裁决**: REVISE (达到 MAX_ROUNDS，最佳分数 7.6)
- **方法论点**: 将 conformal 从 per-score 转移到 top-k promotion decision，提供 finite-sample risk certificates
- **核心优势**: 问题定义新颖、强工业价值、三路分割保证 validity
- **核心风险**: certification predicate 需更精确对齐到 mean margin；conformal vs concentration 优势论证
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

---

## 淘汰的 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-02: Rubric Copulas | Phase 2 (He 过滤) | 14/20 — copula-based CP 在多目标回归中已有大量工作，A+B stitching 风险 |
| IDEA-07: Cross-Lingual UQ Transfer | Phase 2 (He 过滤) | 12/20 — 持久性低（跨语言重要性可能随多语模型提升下降） |
| IDEA-08: Adversarial UQ Stress Testing | Phase 2 (He 过滤) | 14/20 — 与 Judge Reliability Harness (RAND, 2026) 差异化不够 |
| IDEA-09: Training Judges to Abstain | Phase 2 (He 过滤) | 14/20 — 与 SelectLLM (NeurIPS 2025) 重叠度高 |
| IDEA-04: Decompose-or-Escalate | Phase 3 (ICML 模拟) | 会议 meta: Weak Reject — ICML 理论深度不足，更适合 EMNLP/NAACL |
| IDEA-05: Counterfactual Attribution | Phase 3 (ICML 模拟) | 会议 meta: Weak Reject — 缺 structural causal model，更适合 ACL/EMNLP |
| IDEA-06: Regret-per-Dollar | Phase 3 (未精炼) | 综合分 6.3 — novelty 需更深检查，可能与已有 bandit 工作重叠 |
| IDEA-10: JudgeUQ-Bench | Phase 3 (未精炼) | 综合分 6.3 — 更适合 NeurIPS D&B track |

---

## 所有输出文件
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-01 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA03.md` — IDEA-03 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-01 精炼过程记录
- `refine-logs/skeleton.md` — IDEA-01 骨架
- `refine-logs/score-history.md` — 评分演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
