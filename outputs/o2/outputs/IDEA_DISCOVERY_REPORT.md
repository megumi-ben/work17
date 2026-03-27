# Idea Discovery Report

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**日期**: 2026-03-19
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## 执行摘要

本次 pipeline 从"训练过程中有害样本的在线识别与抑制"方向出发，经过文献调研（25 篇论文）、idea 生成（10 个 ideas via GPT-5.4）、多维筛选（3 个 PROCEED）、迭代精炼（2 个 top ideas × 3 轮），最终推荐 **IDEA-04 Sentinel Subspaces**（精炼 7.9/10, REVISE）为首选方案——提出基于 head-gradient clean principal subspace 残差的在线有害样本检测方法，计算开销 < 5%。**IDEA-09 HARMBENCH-Train**（精炼 7.5/10, REVISE）为互补方案——首个训练时有害样本在线抑制的因子化诊断 benchmark。两者可组合为一篇强 ICML 论文（方法 + benchmark）或分别独立发表。

## 文献景观

**分析 25 篇论文，识别 10 个研究空白，覆盖 6 个主题**：
- 训练数据影响力估计与归因（6篇, active）：OGA (ICML 2025), In-Run Data Shapley (ICLR 2025), TRAK
- 数据集修剪与核心集选择（10篇, mature）：EL2N, Beyond Scaling Laws, D2 Pruning, SWaST
- 在线/动态样本选择与重加权（7篇, active, **核心**）：Learning to Reweight, PDS (ICLR 2025 Oral), UDS
- 噪声标签学习（3篇, mature）
- 数据投毒防御（2篇, active）
- LLM 预训练数据质量（5篇, emerging）

**核心发现**: "在线识别"与"在线抑制"在现有文献中是两条分离的研究线（G1）；样本有害性的动态性未被建模（G2）；超越标签噪声的有害样本类型学缺失（G3）。

详见 `outputs/LANDSCAPE.md`

## Ideas 生成与筛选

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-08 | Cascade Audits: Optimal Compute-Accuracy Tradeoffs | 17/20 | MEDIUM | Phase 3: PROCEED WITH CAUTION (6.1) |
| IDEA-04 | Sentinel Subspaces: Streaming Harm Detection | 16/20 | MEDIUM | Phase 3: PROCEED (7.4) → **Phase 4: 精炼 7.9/10** |
| IDEA-05 | Loss is Not Enough: Impossibility Results | 16/20 | LOW risk | Phase 3: PROCEED (7.1) |
| IDEA-06 | Batch-2 Warning | 16/20 | HIGH risk | Phase 3: PROCEED WITH CAUTION (5.1) |
| IDEA-07 | Type-Conditioned Interventions | 16/20 | MEDIUM | Phase 3: PROCEED WITH CAUTION (5.0) |
| IDEA-09 | HARMBENCH-Train: Benchmark | 16/20 | LOW risk | Phase 3: PROCEED (7.6) → **Phase 4: 精炼 7.5/10** |
| IDEA-01 | Quarantine, Don't Prune | 15/20 | MEDIUM | Phase 2 存活，未进 Phase 3 |
| IDEA-02 | Antagonism Graphs | 15/20 | MEDIUM | Phase 2 存活，未进 Phase 3 |
| IDEA-03 | Counterfactual Auditing | 15/20 | HIGH risk | Phase 2 存活，未进 Phase 3 |
| IDEA-10 | Gradient Firebreaks | 15/20 | MEDIUM | Phase 2 存活，未进 Phase 3 |

## 筛选结果 (会议: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | Recommendation |
|------|------|---------|-------|-----------|-----------|----------------|
| 1 | IDEA-09 HARMBENCH-Train | 8.5 | 6.0 | 7.8 | 7.6 | PROCEED |
| 2 | IDEA-04 Sentinel Subspaces | 7.5 | 6.7 | 7.8 | 7.4 | PROCEED |
| 3 | IDEA-05 Loss is Not Enough | 7.0 | 6.0 | 7.2 | 7.1 | PROCEED |
| 4 | IDEA-08 Cascade Audits | 6.5 | 4.7 | 7.0 | 6.1 | CAUTION |
| 5 | IDEA-06 Batch-2 Warning | 5.5 | 3.3 | 6.6 | 5.1 | CAUTION |
| 6 | IDEA-07 Type-Conditioned | 5.0 | 3.7 | 6.4 | 5.0 | CAUTION |

## 精炼后提案

### Idea 1: IDEA-04 Sentinel Subspaces — RECOMMENDED
- **综合评分**: 筛选 7.4 → 精炼 7.9/10
- **精炼裁决**: REVISE (7.9/10, 3 轮)
- **Method thesis**: Head-gradient 在 clean gradient principal subspace 上的残差是比 loss 更强的在线有害样本代理信号，计算开销 < 5%
- **关键优势**: (1) 在线实时检测，非离线; (2) analytical head gradient 零额外反向传播; (3) class-conditional anti-alignment 防止少数类误抑制; (4) 流式 incremental SVD 维护子空间
- **关键风险**: (1) subspace temporal tracking 可能锁定早期几何; (2) head-only gradient 可能不足以捕捉深层表示级有害性; (3) 需要小型 trusted buffer
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA04.md`

### Idea 2: IDEA-09 HARMBENCH-Train — BACKUP / COMPLEMENTARY
- **综合评分**: 筛选 7.6 → 精炼 7.5/10
- **精炼裁决**: REVISE (7.5/10, 3 轮)
- **Method thesis**: 在线有害样本抑制方法的排名在标准标签噪声之外显著不稳定，需因子化 benchmark 诊断
- **关键优势**: (1) 填补明确空白; (2) 低风险低 effort; (3) 因子化设计支持因果归因
- **关键风险**: (1) 合成-真实差距; (2) Track B 方法数不足; (3) benchmark 被 overfit
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

## 淘汰 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-06 Batch-2 Warning | Phase 3 (venue) | ICML 审稿人认为与 EL2N/GraNd 区分不足，Empiricist Strong Reject |
| IDEA-07 Type-Conditioned | Phase 3 (venue) | Theoretician Strong Reject: hand-crafted taxonomy 缺乏理论原理 |
| IDEA-08 Cascade Audits | Phase 3 (novelty) | 与 PDS/CADS 边界过近，venue 评分 4.7/10 |
| IDEA-01 Quarantine | Phase 2 (ranking) | He 评分 15/20，未进入 top 6 筛选 |
| IDEA-02 Antagonism Graphs | Phase 2 (ranking) | He 评分 15/20，轻度 overly niche |
| IDEA-03 Counterfactual Auditing | Phase 2 (ranking) | He 评分 15/20，HIGH risk |
| IDEA-10 Gradient Firebreaks | Phase 2 (ranking) | He 评分 15/20，与梯度投影文献需确认差异化 |

## 所有输出文件
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-09 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA04.md` — IDEA-04 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-09 精炼过程记录
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
