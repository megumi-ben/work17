# Screening Report

**Direction**: Shift-Aware Selective Conformal Prediction
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

经过三模块（新颖性评估 + ICML 审稿模拟 + 战略适配度）的全面筛选，6 个 idea 中有 **2 个达到 PROCEED 标准** (composite ≥ 7.0)，**4 个为 PROCEED WITH CAUTION** (composite 5.0-6.9)。

**最重要的发现**: Phase 2 的 #1 (IDEA-09 Trimming) 和 #5 (IDEA-02 Clipping) 在深度筛选后分别成为 Rank 2 和 Rank 1。IDEA-02 的排名跃升归因于其极高的可行性 (10/10) 和一致的 Weak Accept 审稿结果，而 IDEA-09 的理论深度使其在 Theoretician 审稿人处获得 Accept。

**最大风险发现**: IDEA-01 (N_eff Gating) 的新颖性评分大幅下降至 5.0/10，因为 RLCP (Hore & Barber, JRSSB 2025) 和 Localized CP (Guan, Biometrika 2023) 已在使用类似的局部 ESS 概念。建议不作为独立工作发表。

**建议的最佳路线**: IDEA-02 + IDEA-09 合为一篇论文（策略 A），以 IDEA-02 的简洁定理作为 warm-up，IDEA-09 的范式级公式化作为主体。

## Per-Idea Reports

### IDEA-02: Weight Clipping Becomes Valid When It Is an Abstain Policy — PROCEED (7.6/10)

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 裁剪区域可作为拒判集恢复精确选择性覆盖 — Novelty: HIGH — Closest: CLISF (2025), 做 inflation correction 而非 subset validity
  2. 在 accepted 点上加权 CP 给出精确选择性有效性 — Novelty: MEDIUM — Closest: Weighted CP (Tibshirani 2019), 但无选择性设置
  3. 方差-拒判前沿在 τ 中显式可得 — Novelty: HIGH — 无直接先驱

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| CLISF | 2025 | OpenReview | 方法论 | CLISF 裁剪是方差 reduction + inflation；本工作裁剪是决策规则 |
| Weighted CP | 2019 | NeurIPS | 框架 | 无选择性设置，全局加权 |
| SCRC | 2025 | Preprint | 选择性 CP | 两阶段框架，不涉及裁剪-拒判对应 |

- **Key differentiator**: 将广泛使用的 heuristic (weight clipping) 重新概念化为有效的选择性预测规则
- **Suggested positioning**: "从 heuristic 到 theorem：权重裁剪作为选择性 conformal 预测"

#### Module B: Venue Reviewer Simulation (ICML)
**R1 (应用研究者) — Tier 2 — Weak Accept**
- Strengths: (1) 极其简单，可直接 retrofit 进现有 WCP/CLISF pipeline (2) 拒判分数有明确物理含义
- Weaknesses: (1) 会拒掉最难但最重要的 tail 样本 (2) ratio estimator 误差仍影响 accept set (3) 缺 business cost 分析
- "怎样才能Accept": 给出 coverage-variance-rejection frontier 和业务成本讨论

**R2 (实验主义者) — Tier 2 — Weak Accept**
- Strengths: (1) Baseline 清晰结果稳定 (2) 结果应该高度可复现
- Weaknesses: (1) 必须和 CLISF inflation 修正正面打 (2) 需要报 selective coverage 而非 marginal (3) 多 shift 类型验证
- "怎样才能Accept": 多数据集、多 shift、明确 selective metrics

**R3 (理论家) — Tier 2 — Weak Accept**
- Strengths: (1) 定理干净结论可记忆 (2) 把 heuristic 变成 valid selective rule 很优雅
- Weaknesses: (1) 纯理论深度未必够 Tier 1 (2) 需要加 optimality 或 frontier characterization
- "怎样才能Accept": 给出 near-optimal variance-rejection frontier

**Meta Review**: 三位审稿人一致 Weak Accept。核心共识是"简洁优雅且实用"。争议点在于理论深度是否够 ICML 主会。最终裁决：**Weak Accept**。如果和 IDEA-09 合并为一篇，可冲击 Accept。

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.6/10
- Longevity 7 | Roadmap 6 | Application 9 | Uniqueness 6 | Iteration 10

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 7.6 | 0.20 | 1.52 |
| Feasibility | 10.0 | 0.20 | 2.00 |
| **Composite** | | | **7.62** |

---

### IDEA-09: Exchangeability by Trimming: Abstention as Distribution Repair — PROCEED (7.0/10)

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 选择性 CP = 修剪到可交换的最大子集 — Novelty: HIGH — 无直接先驱
  2. IPM 对偶性给出 witness-based 拒判得分 — Novelty: MEDIUM — OT-CP (2025) 用类似工具但目标不同
  3. 覆盖松弛 O(ε) — Novelty: MEDIUM — 类似 Barber et al. 的 slack 分析

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| WR-CP | 2025 | ICLR | Wasserstein + CP | 全局膨胀 vs 选择性修剪 |
| OT-CP | 2025 | NeurIPS | OT + 无标签 | 全局 reweight vs subset trimming |
| RLCP | 2025 | JRSSB | 局部 CP | 局部 randomization vs IPM-based trimming |

- **Key differentiator**: "abstention = distribution repair" 的范式转换
- **Suggested positioning**: 不要包装成 "another OT paper"，强调修复 ≠ 重加权

#### Module B: Venue Reviewer Simulation (ICML)
**R1 — Tier 2 — Weak Accept**: 无标签即可工作，拒判分数可部署；IPM 估计成本和 ε 调参是弱点。
**R2 — Tier 2 — Weak Reject**: 必须打满 WR-CP/OT-CP/RLCP/CLISF 四个强 baseline；需 witness 误估鲁棒性。
**R3 — Tier 1 — Accept**: Primal-dual 叙事优美，O(ε) 覆盖松弛有理论味；需等价定理和有限样本版本。
**Meta Review**: **Weak Accept**。R3 拉高分但 R2 拉低。争议："新范式还是 OT+selection 的重写？" 等价定理的完成度决定最终结果。

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 8.0/10
- Longevity 9 | Roadmap 9 | Application 7 | Uniqueness 7 | Iteration 8

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5 | 0.25 | 1.88 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 8.0 | 0.20 | 1.60 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **6.98 ≈ 7.0** |

---

### IDEA-04: When Do Conformal Scores Suffice? — CAUTION (6.0/10)

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5 | 0.25 | 1.88 |
| Venue | 4.7 | 0.35 | 1.65 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **6.0** |

**审稿结论**: Weak Reject (R1, R2) / Weak Accept (R3)。"高智商低安全边际"——iff 定理做到完美才能翻盘。

---

### IDEA-03: Phase Transition / Necessary Rejection — CAUTION (6.0/10)

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 4.3 | 0.35 | 1.51 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **5.99 ≈ 6.0** |

**审稿结论**: Reject (R1) / Weak Reject (R2) / Weak Accept (R3)。新颖性最高 (8.0) 但 venue score 最低——ICML 应用/实验审稿人会严重压分。需要 tight upper bound 配对。

---

### IDEA-08: RC Curve Transport Warps — CAUTION (6.0/10)

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.5 | 0.25 | 1.63 |
| Venue | 4.0 | 0.35 | 1.40 |
| Strategic | 7.0 | 0.20 | 1.40 |
| Feasibility | 8.0 | 0.20 | 1.60 |
| **Composite** | | | **6.03 ≈ 6.0** |

**审稿结论**: 三位审稿人一致 Weak Reject。好的诊断工具但不够 ICML 主会。建议嵌入更大论文。

---

### IDEA-01: N_eff Gating — CAUTION (5.7/10)

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 5.0 | 0.25 | 1.25 |
| Venue | 3.7 | 0.35 | 1.30 |
| Strategic | 6.6 | 0.20 | 1.32 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **5.67 ≈ 5.7** |

**审稿结论**: Reject/Weak Reject。⚠️ 新颖性风险——RLCP (2025) 和 Localized CP (2023) 已在用类似概念。不建议独立投稿。
