# Idea Discovery Report

**方向**: 上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏
**日期**: 2026-03-18
**会议**: ICML
**流水线**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本流水线为"ICL排序敏感性的几何拓扑分析与免训练去偏"方向产出了两个READY级别的ICML提案。**最佳idea: Order Nullspace Projection (ONP)**（综合8.3/10, READY）——首个在表示空间（而非输出logits）进行免训练ICL排序去偏的方法，通过少量swap差异估计低秩nuisance subspace并在alignment层做零空间投影。**备选idea: Permutation Orbit Topology**（综合8.4/10, READY）——首次将persistent homology应用于ICL排列轨道分析，作为诊断/解释性工具揭示拓扑结构对排序敏感性的预测力。推荐先执行ONP的骨架实验（1周内验证正交性假设），同时准备Permutation Orbit Topology作为独立投稿或ONP的配套分析工具。

## 文献景观

基于25篇论文的系统调研（详见 `outputs/LANDSCAPE.md`），识别出5个主题和10个研究空白：

**核心发现**: 位置偏差的架构拓扑理论（因果掩码→Primacy Tail, 残差→Recency Delta, 初始化即存在）、ICL隐状态的两阶段几何（separability→alignment）、以及拓扑数据分析工具三条研究线尚未交叉——这正是本方向的核心机会。

**最关键的Gap**: G3（所有免训练方法仅在输出logits层操作，缺乏表示空间干预）被ONP直接填补。

## Ideas 生成与筛选

| # | Title | He Score | 可行性 | 最终命运 |
|---|-------|----------|--------|----------|
| IDEA-05 | Nullspace Projection Against Order Nuisance | 18/20 | HIGH | ✅ **RECOMMENDED** — 精炼至8.3/10 READY |
| IDEA-01 | Permutation Orbit Phase Transitions | 16/20 | MEDIUM | ✅ **BACKUP** — 精炼至8.4/10 READY |
| IDEA-06 | Adjacent-Swap Holonomy | 16/20 | LOW | ⚠️ Screened 6.15 — 建议融入IDEA-05 |
| IDEA-02 | Alignment Fails Before Separability | 15/20 | HIGH | ✅ 合并入IDEA-05作为诊断动机 |
| IDEA-08 | When Permutation Invariance Hurts | 15/20 | MEDIUM | ⚠️ Screened 6.16 — 独立性不足 |
| IDEA-09 | RoPE Phase Re-centering | 15/20 | HIGH | ⚠️ Screened 6.37 — 理论深度不足 |
| IDEA-10 | Topology-Aware Order Selection | 15/20 | MEDIUM | 未进入深度筛选 |
| IDEA-03 | Dead Zone Rank-Deficient | 14/20 | HIGH | 未进入深度筛选 |
| IDEA-07 | Long-Context Regime Shift | 14/20 | MEDIUM | 未进入深度筛选 |
| IDEA-04 | Permutation Barycenter Steering | 13/20 | MEDIUM | ⚠️ 与I2CL重叠 |
| IDEA-11 | OrderBench | 11/20 | HIGH | ❌ He过滤器淘汰 |

## 筛选结果 (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | 推荐 |
|------|------|---------|-------|-----------|-----------|------|
| 1 | IDEA-05: Nullspace Projection | 8.5 | 5.33* | 7.6 | 6.91 | PROCEED WITH CAUTION |
| 2 | IDEA-02: Alignment Before Sep. | 7.5 | 5.33* | 6.8 | 6.90 | PROCEED WITH CAUTION |
| 3 | IDEA-01: Permutation Orbit PH | 9.0 | 4.80* | 7.2 | 6.77 | PROCEED WITH CAUTION |
| 4 | IDEA-09: RoPE Re-centering | 7.0 | 4.80* | 6.2 | 6.37 | PROCEED WITH CAUTION |
| 5 | IDEA-08: Invariance Hurts | 7.0 | 4.27* | 6.6 | 6.16 | PROCEED WITH CAUTION |
| 6 | IDEA-06: Swap Holonomy | 9.5 | 4.27* | 6.4 | 6.15 | PROCEED WITH CAUTION |

*Venue分数因Codex MCP不可用应用0.8x self-review penalty

## 精炼提案

### Idea 1: Order Nullspace Projection (ONP) — RECOMMENDED

- **综合分数**: 精炼后 8.3/10 (READY)
- **精炼轮次**: 3轮 (6.1 → 7.4 → 8.3)
- **方法论点**: ICL排列偏差在后层形成低秩nuisance subspace，通过无标签校准查询的swap差异估计，零空间投影免训练移除
- **核心优势**: 首个表示空间层面的免训练ICL去偏；零可训练参数；整个方法=1次SVD+1次投影
- **核心风险**: 低秩nuisance能否从局部swap迁移到全排列空间
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Permutation Orbit Topology — BACKUP

- **综合分数**: 精炼后 8.4/10 (READY)
- **精炼轮次**: 3轮 (5.8 → 7.4 → 8.4)
- **方法论点**: 排列轨道的persistent homology作为诊断工具，揭示拓扑结构对逐查询排序敏感性的解释力超越几何展布
- **核心优势**: 全新分析对象（permutation orbit）；正/负结果均可发表
- **核心风险**: PH在小样本高维空间的稳定性
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA01.md`

## 被淘汰的 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-11 OrderBench | Phase 2 (He Filter) | He 11/20 — StaICC已有类似评估框架 |
| IDEA-06 Swap Holonomy | Phase 3 (Screening) | 新颖性最高(9.5)但venue得分低(4.27)、可行性低(5.0) |
| IDEA-08 Invariance Hurts | Phase 3 (Screening) | 独立成文venue竞争力不足 |
| IDEA-09 RoPE Re-centering | Phase 3 (Screening) | 理论深度不足、仅限RoPE模型 |

## 所有输出文件

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — ONP精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA01.md` — Permutation Orbit精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — 流水线状态
