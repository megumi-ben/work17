# Idea Discovery Report

**方向**: 小模型偏好学习中的主动数据选择：主动偏好学习与奖励建模的数据效率（Active Preference Learning for Small-scale Alignment）
**日期**: 2026-03-18
**目标会议**: ICML
**管线**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

在"小模型主动偏好学习"方向上，经过系统的文献调研（25篇论文）、idea 生成（11个→6个）、多维筛选（ICML 审稿人模拟）和迭代精炼，我们推荐两个互补的研究方向：

**首选推荐 — IDEA-05: Active Preference Sampling Hurts Small Models（覆盖偏移诊断）**
- 综合评分 7.2/10（筛选）→ 精炼评分 7.9/10（**READY**）
- LOW 风险，2-3 人周，正负结果均可发表
- 诊断主动采样对 1-3B 小模型的隐藏伤害，提供后分层校正
- 建议**优先启动**此方向（快速验证，建立实证基础）

**备选推荐 — IDEA-07: Policy-Leverage Active Preference Sampling（策略杠杆采样）**
- 综合评分 7.2/10（筛选）→ 精炼评分 7.6/10（REVISE，仍需迭代）
- MEDIUM 风险，4-6 人周，方法论贡献天花板更高
- 将主动 RM 采样目标从"RM 精度"重新定义为"策略改进"
- 建议在 IDEA-05 初步结果确认后启动

## Literature Landscape

基于 25 篇论文的系统调研，识别了 5 大主题和 10 个研究 gap。

**核心发现**: 所有现有主动偏好学习工作（APO, ADPO, ActiveDPO, PILAF, Active Reward Modeling）均在 7B+ 模型上验证，缺乏对 1-3B 小模型的系统研究。这构成了本方向的核心创新角度。

**主要主题**: (1) 主动偏好查询策略 (8篇), (2) 偏好数据选择与过滤 (5篇), (3) 在线/迭代偏好学习 (4篇), (4) 数据增强与标注效率 (3篇), (5) 细粒度偏好优化 (3篇)

**Top-3 Gap**: G1-小模型系统性研究缺失 (HIGH), G2-主动查询与数据选择统一框架缺失 (HIGH), G3-容量感知主动采样 (HIGH)

完整景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | 可行性 | 状态 |
|---|-------|----------|--------|------|
| IDEA-07 | Policy-Leverage Active RM | 17/20 | FEASIBLE | ✅ Top 2 → 精炼 (7.6/10 REVISE) |
| IDEA-01 | Capacity-Calibrated Active Sampling | 16/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.5/10) |
| IDEA-05 | Distribution-Shift Diagnostic | 15/20 | FEASIBLE | ✅ Top 2 → 精炼 (7.9/10 READY) |
| IDEA-08 | Capacity-Saturation Stopping | 15/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.1/10) |
| IDEA-09 | Token-Leverage Active Queries | 15/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.6/10) |
| IDEA-06 | Capacity Misspecification Bounds | 14/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.7/10) |
| IDEA-02 | Bilevel Preference Data Valuation | 13/20 | FEASIBLE | 未进入 Top 6 |
| IDEA-03 | Budget Allocation Across Pipeline | 14/20 | FEASIBLE | 未进入 Top 6 |
| IDEA-10 | Feedback Modality Choice | 12/20 | FEASIBLE | 未进入 Top 6 |
| IDEA-11 | Capacity-Banded Exploration | 14/20 | FEASIBLE | 未进入 Top 6（与 IDEA-01 重叠） |
| IDEA-04 | Phase-Transition Curricula | 11/20 | FEASIBLE | ❌ He 过滤淘汰（Curry-DPO 已存在） |

## Screening Results (venue: ICML)

| 排名 | Idea | 新颖性 | 会议 | 战略 | 可行性 | 综合 | 建议 |
|------|------|--------|------|------|--------|------|------|
| 1 | IDEA-07: Policy-Leverage Active RM | 8.0 | 6.7 | 7.2 | 7.0 | **7.2** | PROCEED |
| 2 | IDEA-05: Distribution-Shift Diagnostic | 7.5 | 6.0 | 7.0 | 9.0 | **7.2** | PROCEED |
| 3 | IDEA-06: Capacity Misspecification Bounds | 8.5 | 6.7 | 6.0 | 5.0 | **6.7** | CAUTION |
| 4 | IDEA-09: Token-Leverage Queries | 7.5 | 6.7 | 7.0 | 5.0 | **6.6** | CAUTION |
| 5 | IDEA-01: Capacity-Calibrated Sampling | 7.0 | 5.3 | 6.8 | 7.5 | **6.5** | CAUTION |
| 6 | IDEA-08: Saturation Stopping | 6.0 | 4.3 | 6.6 | 9.0 | **6.1** | CAUTION |

## Refined Proposals

### Idea 1: Active Preference Sampling Hurts Small Models (IDEA-05) — RECOMMENDED

- **综合评分**: 7.2/10 (筛选) → 7.9/10 (精炼)
- **精炼裁决**: READY（2 轮达到）
- **Method thesis**: 主动 prompt 选择集中了 1-3B 模型 DPO 训练的支持集；后分层重加权在 overlap 假设下部分恢复未覆盖区域泛化
- **核心优势**: 
  - LOW 风险：正负结果均可发表（退化存在→诊断论文；退化不存在→验证安全性）
  - 极快迭代：2-3 人周，~80 GPU-hours
  - 控制实验设计严谨：冻结 response bank，一次性选择，多项混淆变量控制
- **核心风险**: OOD 评估与机制对齐（测的是"未覆盖簇"，非通用 OOD）
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`（IDEA-05 版本）

### Idea 2: Policy-Leverage Active Preference Sampling (IDEA-07) — BACKUP

- **综合评分**: 7.2/10 (筛选) → 7.6/10 (精炼)
- **精炼裁决**: REVISE（3 轮 MAX_ROUNDS 达到）
- **Method thesis**: 用方向性策略增益评分（probe-set gradient alignment）替代 RM 不确定性评分进行主动偏好采样
- **核心优势**:
  - 方法论天花板更高：重新定义主动 RM 采样的优化目标
  - 一阶推导清晰：基于 Taylor 展开的 probe-loss improvement
  - 实验设计: compute-matched + mechanism checks (MC1-MC3)
- **核心风险**: pseudo-orientation 自确认偏差；probe 方向退化为泛化 helpfulness 信号
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`（IDEA-07 版本）

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-04: Phase-Transition Curricula | Phase 2 (He 过滤) | He 评分 11/20；Curry-DPO (2403.07230) 和 Curriculum-DPO++ 已存在，独特性低 |
| IDEA-02: Bilevel Preference Valuation | Phase 2 (Top 6 筛选) | He 13/20；bilevel 优化框架已有先例 (2510.07624)，"A+B stitching" 风险 |
| IDEA-03: Budget Allocation | Phase 2 (Top 6 筛选) | He 14/20；"Labels or Preferences?" 和 "Balancing the Budget" 部分覆盖 |
| IDEA-10: Feedback Modality Choice | Phase 2 (Top 6 筛选) | He 12/20 边界；长期性和独特性一般 |
| IDEA-11: Capacity-Banded Exploration | Phase 2 (Top 6 筛选) | He 14/20；与 IDEA-01 高度重叠 |
| IDEA-08: Saturation Stopping | Phase 3 (ICML 审稿) | 综合 6.1/10；ICML 审稿人认为更适合 AISTATS/COLM |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成 idea
- `outputs/IDEAS_FILTERED.md` — 筛选后 idea
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — 逻辑骨架
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — 管线状态（用于恢复）
