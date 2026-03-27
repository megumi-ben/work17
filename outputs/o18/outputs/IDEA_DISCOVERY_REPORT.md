# Idea Discovery Report

**Direction**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

**推荐首选方案: IDEA-09+01 合并论文** "When Can We Separate Localization from Utilization Failures in Long-Context LLMs?"。该方案结合了可辨识性理论（证明黑盒场景下两类失败何时可分离）和 BiPPL 诊断协议（API-only 的实用工具），精炼分数 8.4/10，是6个候选中唯一在 ICML 审稿模拟中获得 Accept 裁决的方案。全程 CPU/API 可完成，预计 3-4 人周、$300-600 API 费用。

**备选方案: IDEA-10** "Evidence Access-Use Frontier"，提供信息论视角的行为分解框架，精炼分数 8.1/10，新颖性最高（8.5/10）但 synthetic 风险较大。

## Literature Landscape

文献调研分析了 22 篇论文（2024-2026），横跨 6 个主题领域，识别出 10 个研究空白（5个HIGH置信度）。

核心发现:
- Du et al. (EMNLP Findings 2025): 即使完美检索，性能仍退化 13.9%-85% → 证明两类失败可分离
- Lu et al. (EMNLP Findings 2024): "know but don't tell" → 隐层知道位置但输出失败
- DuoAttention/HeadKV-R2: Retrieval heads 已被发现但仅用于 KV 压缩，未用于失败诊断
- 最大空白 (G1, HIGH): **缺乏统一诊断框架，能分别量化两类失败**

完整景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | BiPPL: Dual Logprob Decomposition | 18/20 | API-only | ✅ 与IDEA-09合并为首选 |
| IDEA-10 | Evidence Channel Capacity | 18/20 | API-only | ✅ 备选（独立精炼） |
| IDEA-09 | Identifiability Theory | 17/20 | CPU (theory) | ✅ 与IDEA-01合并为首选 |
| IDEA-04 | Search-or-Solve Hierarchical Sampling | 16/20 | API-only | ❌ Phase 3 淘汰 (Venue 3.3) |
| IDEA-05 | Addressability, Not Length | 16/20 | API-only | ❌ Phase 3 淘汰 (Novelty 4.5) |
| IDEA-07 | Head Relay Failure | 16/20 | Single GPU | ❌ Phase 3 淘汰 (Venue 4.7) |
| IDEA-02 | TwinBench Matched Pairs | 15/20 | API-only | ❌ Phase 2 淘汰 (He排名) |
| IDEA-03 | When CoT Repairs Wrong Failure | 15/20 | API-only | ❌ Phase 2 淘汰 (He排名) |
| IDEA-06 | StageShapley | 14/20 | API-only | ❌ Phase 2 淘汰 (A+B stitching) |
| IDEA-08 | Phase-Specific Head Knockout | 14/20 | Single GPU | ❌ Phase 2 淘汰 (Passion 2, HIGH effort) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | Recommendation |
|------|------|---------|-------|-----------|-----------|----------------|
| 1 | IDEA-09 Identifiability | 8.0 | 7.3 | 7.4 | **7.6** | PROCEED |
| 2 | IDEA-01 BiPPL | 7.5 | 4.7 | 7.6 | **6.8** | CAUTION |
| 3 | IDEA-10 Channel Capacity | 8.5 | 5.3 | 7.2 | **6.8** | CAUTION |
| 4 | IDEA-07 Head Relay | 7.0 | 4.7 | 6.4 | **5.9** | CAUTION |
| 5 | IDEA-05 Addressability | 4.5 | 3.3 | 6.0 | **5.5** | CAUTION |
| 6 | IDEA-04 Search-or-Solve | 6.0 | 3.3 | 5.8 | **5.4** | CAUTION |

## Refined Proposals

### Idea 1: IDEA-09+01 合并 — RECOMMENDED
**"When Can We Separate Localization from Utilization Failures in Long-Context LLMs?"**

- **Composite score**: 7.6/10 (screening) → 8.4/10 (refinement)
- **Refinement verdict**: REVISE (8.4/10, 3 rounds)
- **Method thesis**: 证明长上下文两类失败在黑盒观测下不可辨识，但在可检验干预假设下可近似辨识（误差界显式可控），并据此设计 BiPPL — API-only 诊断协议
- **Key strengths**:
  - 唯一提供形式化理论保证的工作（定理2': 近似可辨识性）
  - 完全 API-only，无 GPU 需求
  - MCQ-first 设计消除 logprob 语义问题
  - 包含 mandatory abstain 和 partial identification 机制
- **Key risks**:
  - A0 假设（失败=猜测）需显式化
  - M2 假设（高亮不改变使用）的经验验证
  - 跨 API logprob 异质性
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: IDEA-10 — BACKUP
**"Evidence Access-Use Frontier: Two Separable Dimensions of Long-Context Degradation"**

- **Composite score**: 6.8/10 (screening) → 8.1/10 (refinement)
- **Refinement verdict**: REVISE (8.1/10, 3 rounds)
- **Method thesis**: 长上下文退化可分解为 evidence access 和 evidence use 两个可分离的退化维度，通过 synthetic 测量的 A_L/A_U frontier 预测真实 benchmark 退化
- **Key strengths**:
  - 新颖性最高 (8.5/10)
  - 全新的行为分解框架
  - 干净的 dissociation 验证设计
- **Key risks**:
  - Synthetic 测量与自然任务的迁移
  - 模型数量有限导致统计功效受限
  - "separable" vs "independent" 的措辞需谨慎
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA10.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-02 TwinBench | Phase 2 (He排名) | Score 15/20, Uniqueness 3: benchmark构造可被复制 |
| IDEA-03 CoT Wrong Failure | Phase 2 (He排名) | Score 15/20, Longevity 3: CoT可能被新推理范式取代 |
| IDEA-06 StageShapley | Phase 2 (He排名) | Score 14/20, A+B stitching风险(TokenShapley+两阶段效用) |
| IDEA-08 Phase Knockout | Phase 2 (He排名) | Score 14/20, Passion 2(需GPU), HIGH effort(6-8周) |
| IDEA-04 Search-or-Solve | Phase 3 (Venue) | ICML审稿Reject: "统计bookkeeping"，理论深度不足 |
| IDEA-05 Addressability | Phase 3 (Novelty) | Novelty 4.5: R&R, LongCite已有类似工作 |
| IDEA-07 Head Relay | Phase 3 (Venue) | Venue 4.7: 白盒单模型，与Wu et al. ICLR 2025区分度不足 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图 (22 papers, 6 themes, 10 gaps)
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 10 个生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 6 个 ideas + 4 个被淘汰
- `outputs/SCREENING_REPORT.md` — 筛选摘要报告
- `outputs/SCREENING_RANKED.md` — 详细排名和分析
- `refine-logs/FINAL_PROPOSAL.md` — 首选提案 (IDEA-09+01)
- `refine-logs/FINAL_PROPOSAL_IDEA10.md` — 备选提案 (IDEA-10)
- `refine-logs/REFINEMENT_REPORT.md` — 首选提案精炼过程
- `refine-logs/skeleton.md` — 备选提案 skeleton
- `refine-logs/skeleton_IDEA09_01.md` — 首选提案 skeleton
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
