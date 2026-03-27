# 筛选报告

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**目标会议**: ICML
**日期**: 2026-03-19
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 执行摘要

对 6 个 top ideas 进行了三模块深度筛选：新颖性交叉验证 (via GPT-5.4)、ICML 审稿人模拟 (via GPT-5.4, 3 审稿人 + meta review)、战略适配评估。

**筛选结果显著重排了 Phase 2 的排名**：Phase 2 的 #1 (Cascade Audits) 下降至 #4，而 Phase 2 的 #6 (HARMBENCH-Train) 跃升至 #1。这主要因为：(1) Cascade Audits 与 PDS/CADS 的边界过近导致 venue 评分偏低；(2) HARMBENCH-Train 的空白最明显，新颖性最高。

**3 个 PROCEED，3 个 PROCEED WITH CAUTION，0 个 ABANDON**：
- PROCEED: IDEA-09 (7.6), IDEA-04 (7.4), IDEA-05 (7.1) — 建议直接进入 `/idea-refine`
- PROCEED WITH CAUTION: IDEA-08 (6.1), IDEA-06 (5.1), IDEA-07 (5.0) — 需要强化后再考虑

**GPT-5.4 独立推荐与综合排名高度一致**：外部模型推荐序 IDEA-09 > IDEA-04 > IDEA-05 ≈ IDEA-08 > IDEA-06 > IDEA-07，与综合排名完全一致。

**最佳组合策略**：IDEA-09 (benchmark) + IDEA-04 (方法) 互补——benchmark 提供评测平台，Sentinel Subspaces 作为其上的 SOTA 方法。若资源允许，IDEA-05 (理论) 可作为独立短论文。

## 综合评分明细

### IDEA-09: HARMBENCH-Train (7.6/10) — PROCEED

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 8.5/10 | 0.25 | 2.13 |
| Venue | 6.0/10 | 0.35 | 2.10 |
| Strategic | 7.8/10 | 0.20 | 1.56 |
| Feasibility | 9.0/10 | 0.20 | 1.80 |
| **Composite** | | | **7.59** |

### IDEA-04: Sentinel Subspaces (7.4/10) — PROCEED

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 6.7/10 | 0.35 | 2.35 |
| Strategic | 7.8/10 | 0.20 | 1.56 |
| Feasibility | 8.0/10 | 0.20 | 1.60 |
| **Composite** | | | **7.38** |

### IDEA-05: Loss is Not Enough (7.1/10) — PROCEED

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 7.0/10 | 0.25 | 1.75 |
| Venue | 6.0/10 | 0.35 | 2.10 |
| Strategic | 7.2/10 | 0.20 | 1.44 |
| Feasibility | 9.0/10 | 0.20 | 1.80 |
| **Composite** | | | **7.09** |

### IDEA-08: Cascade Audits (6.1/10) — PROCEED WITH CAUTION

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 6.5/10 | 0.25 | 1.63 |
| Venue | 4.7/10 | 0.35 | 1.65 |
| Strategic | 7.0/10 | 0.20 | 1.40 |
| Feasibility | 7.0/10 | 0.20 | 1.40 |
| **Composite** | | | **6.07** |

### IDEA-06: Batch-2 Warning (5.1/10) — PROCEED WITH CAUTION

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 5.5/10 | 0.25 | 1.38 |
| Venue | 3.3/10 | 0.35 | 1.16 |
| Strategic | 6.6/10 | 0.20 | 1.32 |
| Feasibility | 6.0/10 | 0.20 | 1.20 |
| **Composite** | | | **5.05** |

### IDEA-07: Type-Conditioned Interventions (5.0/10) — PROCEED WITH CAUTION

| 组件 | 评分 | 权重 | 加权 |
|------|------|------|------|
| Novelty | 5.0/10 | 0.25 | 1.25 |
| Venue | 3.7/10 | 0.35 | 1.30 |
| Strategic | 6.4/10 | 0.20 | 1.28 |
| Feasibility | 6.0/10 | 0.20 | 1.20 |
| **Composite** | | | **5.03** |
