# Idea Discovery Report

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量(从二元冲突到剂量-效应：LLM 何时开始相信上下文而放弃参数知识)
**日期**: 2026-03-20
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次 idea discovery pipeline 从文献调研开始，分析了 25 篇核心论文，识别了 7 个研究空白，生成并筛选了 10 个 ideas，最终将 top 4 ideas 组合为一篇 venue-ready 的 ICML 论文提案。

**最佳 Idea**: "The Flipping Curve: Dose-Response Dynamics of Context-Parametric Knowledge Conflicts in Large Language Models"——首次将药理学剂量-效应框架引入 LLM 知识冲突研究，用 Hill 方程参数化翻转曲线（ED50, Hill 系数），并通过 illusory truth effect 测试和参数锚定强度度量两个支持贡献构成完整的研究论文。

**综合评分**: 筛选综合得分 7.49-7.72（PROCEED），精炼最终得分 8.9/10（READY）。

**推荐下一步**: 在 1 个模型 + 100 个事实上运行骨架实验（~2 天），验证 sigmoid 形状和 logprob 方法，然后扩展到 5 个模型 + 1200 个事实。

## Literature Landscape

分析了 25 篇论文，涵盖 6 个主题领域：

1. **冲突行为表征与分类** (8 篇, active): Xie et al. (ICLR 2024) 首次系统研究冲突行为；ConflictBank (NeurIPS 2024) 建立大规模基准
2. **机制可解释性** (6 篇, active): JuICE (ICML 2025) 发现注意力头 superposition；PH3 识别 memory/context heads
3. **推理时干预方法** (6 篇, active): Context-parametric inversion (ICLR 2025); ContextFocus 激活转向 (2026)
4. **多文档冲突与位置效应** (7 篇, active): Lost in the Middle U 型偏差; DKI 多更新检索偏差
5. **参数知识强度** (4 篇, emerging): 知识流行度的三维度量化
6. **基准与评估** (3 篇, active)

**核心发现**: 所有现有研究以**二元方式**处理知识冲突，缺少**剂量-效应**的系统测量——这是领域中最大的空白。

完整景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | The Flipping Curve (Hill 方程翻转曲线) | 17/20 | FEASIBLE | ✅ 存活 → 组合论文核心 |
| IDEA-02 | Parametric Anchoring Strength Definition (锚定强度定义) | 15/20 | FEASIBLE | ✅ 存活 → 组合论文支持贡献 |
| IDEA-03 | Quality × Quantity Factorial (质量×数量因子) | 14/20 | FEASIBLE | ✅ 存活 → 组合论文 appendix |
| IDEA-04 | Universal Flipping Laws (跨模型普遍规律) | 14/20 | FEASIBLE | ❌ He filter (scale-dependent) |
| IDEA-05 | Mechanistic Anatomy (机制解剖) | 15/20 | FEASIBLE WITH CAVEATS | ⚠️ CAUTION → 后续论文 |
| IDEA-06 | Position-Weighted Dosage (位置×剂量) | 12/20 | FEASIBLE | ❌ He filter (临界) |
| IDEA-07 | Dosage-Calibrated Steering (剂量校准干预) | 15/20 | FEASIBLE WITH CAVEATS | ⚠️ CAUTION → 后续论文 |
| IDEA-08 | Illusory Truth Effect (虚假真实效应) | 17/20 | FEASIBLE | ✅ 存活 → 组合论文关键发现 |
| IDEA-09 | Memory Interference Model (记忆干扰模型) | 13/20 | FEASIBLE | ❌ He filter (niche) |
| IDEA-10 | ConflictDose Benchmark (剂量梯度基准) | 13/20 | FEASIBLE | ❌ He filter (ephemeral) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-08: Illusory Truth Effect | 9.0 | 5.4 | 8.4 | 9.5 | **7.72** | PROCEED |
| 2 | IDEA-01: The Flipping Curve | 8.5 | 5.4 | 8.4 | 9.0 | **7.49** | PROCEED |
| 3 | IDEA-02: Anchoring Strength | 8.0 | 5.4 | 7.8 | 8.0 | **7.05** | PROCEED |
| 4 | IDEA-03: Quality × Quantity | 7.5 | 4.8 | 7.2 | 8.5 | **6.69** | PROCEED |
| 5 | IDEA-05: Mechanistic Anatomy | 7.5 | 4.8 | 7.4 | 7.0 | **6.44** | CAUTION |
| 6 | IDEA-07: Calibrated Steering | 6.5 | 3.8 | 7.0 | 7.0 | **5.75** | CAUTION |

⚠️ Venue scores include 0.8x penalty (Claude self-review mode — Codex MCP unavailable)

## Refined Proposals

### Idea 1: The Flipping Curve — RECOMMENDED

组合论文，整合 IDEA-01 + IDEA-08 + IDEA-02 + IDEA-03(appendix)。

- **综合筛选得分**: 7.49-7.72
- **精炼最终得分**: 8.9/10
- **精炼 Verdict**: READY (2 rounds)
- **Method thesis**: 首次将知识冲突从二元分类重新定义为可参数化的剂量-效应问题，用 Hill 方程提取 ED50 和 Hill 系数，并证明 ED50 可从模型内部状态预测。
- **Key strength**: 药理学-ML 的跨领域框架创新；无论曲线形状如何都可发表；illusory truth 测试双向均有高影响力
- **Key risk**: Hill 方程拟合 R² 可能不够高（已有 tiered analysis fallback）；理论 intuition 非严格证明
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### 后续论文方向 — BACKUP

1. **Paper 2 (IDEA-05)**: 翻转过程的机制解剖——在剂量递增过程中追踪 attention heads 动态，验证是否存在 phase transition
2. **Paper 3 (IDEA-07)**: 剂量校准的激活转向——基于 ED50 和锚定强度动态校准干预强度
3. **Paper 4 (IDEA-04)**: 跨模型 Hill 方程的普遍性——ED50 与 model size 的 scaling law

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-04: Universal Flipping Laws | Phase 2 (He filter) | Scale-dependent——需大量计算测试 8+ 模型；更适合作为 IDEA-01 的扩展 |
| IDEA-06: Position-Weighted Dosage | Phase 2 (He filter) | 得分 12/20 (临界)——Longevity 3, Uniqueness 3；可作为 IDEA-01 的消融实验 |
| IDEA-09: Memory Interference Model | Phase 2 (He filter) | 得分 13/20——Application 2（理论框架的 ICML 应用价值不确定）；overly niche |
| IDEA-10: ConflictDose Benchmark | Phase 2 (He filter) | 得分 13/20——Longevity 3（benchmark 易过时）；更适合作为 IDEA-01 附带产出 |
| IDEA-05: Mechanistic Anatomy | Phase 3 (screening) | 综合 6.44, CAUTION——与 JuICE (ICML 2025) 有中-高重叠；建议作为 Paper 2 |
| IDEA-07: Calibrated Steering | Phase 3 (screening) | 综合 5.75, CAUTION——LITO/CAST 降低新颖性；建议作为 Paper 3 |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后的最终提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 审查摘要
- `refine-logs/skeleton.md` — 论文逻辑骨架
- `refine-logs/score-history.md` — 得分演变
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可用于断点续传）
