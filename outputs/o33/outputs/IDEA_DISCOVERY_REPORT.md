# Idea Discovery Report

**Direction**: 语义等价 schema 扰动下的 tool use 误差曲线：参数名重命名、字段重排与描述改写的受控测量(尽量低cpu资源)
**Date**: 2026-03-20
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的 idea discovery pipeline（文献调研 25 篇论文 → 生成 10 个 idea → 筛选至 6 个 → ICML 多维评估 → 精炼 top 2），我们推荐的最强 idea 是 **SchemaSpread**：一个受控因子实验框架，首次隔离并量化三种语义等价 tool schema 扰动维度（参数名重命名、字段重排、描述改写）对 LLM tool-calling 准确率的影响。该提案合并了 4 个互补的 idea（因子实验 + SIS 指标 + 剂量-响应曲线 + 位置偏差分析），精炼后得分 8.05/10 (READY)。核心优势：填补 4 个 HIGH confidence 研究空白，纯推理评估无需 GPU 训练，计算成本约 $500-1000。建议的下一步是执行 IDEA-02（位置偏差）作为 2-3 周的先导实验，快速获得信号。

## Literature Landscape

分析了 25 篇论文，覆盖 5 个主题：Prompt/Format Sensitivity (5 篇)、Tool Use 评估基础设施 (9 篇)、Tool Description 与选择偏差 (5 篇)、Schema Robustness in Dialogue/NL2SQL (5 篇)、结构化输出格式影响 (1 篇)。

**核心发现**: Tool schema 等价扰动的受控计量是一个清晰的 HIGH confidence 空白。三条证据线索（Sclar 的 prompt 敏感性、Faghih 的 description 操纵、SGD-X 的 schema 变体）均指向同一结论：LLM 对表面形式高度敏感，但在 tool calling schema 上从未被系统测量。

完整报告: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | SchemaSpread 因子诊断 | 17/20 | FEASIBLE | ✅ Rank 1 → 合并入旗舰论文 |
| IDEA-05 | Schema Invariance Score (SIS) | 17/20 | FEASIBLE | ✅ Rank 4 → 合并入旗舰论文 |
| IDEA-04 | 剂量-响应曲线与相变检测 | 16/20 | FEASIBLE | ✅ Rank 2 → 合并入旗舰论文 |
| IDEA-07 | Schema × 任务复杂度超线性脆弱性 | 16/20 | FEASIBLE | ✅ Rank 5 → Backup (独立 follow-up) |
| IDEA-02 | JSON Schema 字段排序位置偏差 | 15/20 | FEASIBLE | ✅ Rank 3 → 合并入旗舰论文 |
| IDEA-10 | Adversarial Schema Search | 15/20 | FEASIBLE (caveat) | ✅ Rank 6 → 降低优先级 |
| IDEA-06 | Description 改写信息论分析 | 14/20 | FEASIBLE | ❌ He Filter — 风险 HIGH, 理论界可能太松 |
| IDEA-03 | 命名风格彩票 | 13/20 | FEASIBLE | ❌ He Filter — Uniqueness 低, scope 有限 |
| IDEA-08 | Schema Canonicalization | 13/20 | FEASIBLE | ❌ He Filter — 过于简单, A+B stitching |
| IDEA-09 | Schema Sensitivity 指纹图 | 13/20 | FEASIBLE | ❌ He Filter — 训练方法论关联无法验证 |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | Recommendation |
|------|------|---------|-------|-----------|-----------|----------------|
| 1 | IDEA-01: SchemaSpread | 8.0 | 4.8 | 7.8 | **7.04** | PROCEED |
| 2 | IDEA-04: 剂量-响应 | 7.5 | 5.3 | 6.8 | **6.69** | CAUTION |
| 3 | IDEA-02: 位置偏差 | 7.5 | 4.0 | 6.0 | **6.48** | CAUTION |
| 4 | IDEA-05: SIS | 7.5 | 4.3 | 7.2 | **6.42** | CAUTION |
| 5 | IDEA-07: 多步脆弱性 | 7.0 | 4.8 | 7.2 | **6.27** | CAUTION |
| 6 | IDEA-10: 对抗搜索 | 7.0 | 3.7 | 6.0 | **5.45** | CAUTION |

*注: Venue score 因 Codex MCP 不可用施加了 0.8× self-review penalty*

## Refined Proposals

### Idea 1: SchemaSpread — RECOMMENDED

- **Composite score**: 7.04/10 (screening) → 8.05/10 (refined)
- **Refinement verdict**: READY (score: 8.05/10, 1 round)
- **Method thesis**: 提出 SchemaSpread 因子实验框架，通过三维正交 schema 扰动（参数名重命名 × 字段重排 × 描述改写）+ SIS 指标 + 剂量-响应曲线 + 位置偏差分析，首次系统量化了 LLM tool-calling 对 schema 表面形式的敏感性结构。
- **Key strength**: 填补 4 个 HIGH confidence gap (G1-G4)；纯推理评估，零 GPU；正负结果均可发表
- **Key risk**: 结果可能不够 dramatic（模型已对 schema 鲁棒），但可重新框架为正面发现
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: 多步超线性脆弱性 — BACKUP

- **Composite score**: 6.27/10 (screening) → 7.5/10 (refined)
- **Refinement verdict**: REVISE (score: 7.5/10, 1 round)
- **Method thesis**: 量化 schema 扰动在 multi-step tool calling 链中的误差放大系数，检验是否超线性。
- **Key strength**: Multi-step agent 是热门部署场景，发现直接影响可靠性设计
- **Key risk**: 可能只发现线性增长；multi-step 场景的 confound 较多
- **Proposal**: `refine-logs/round-0-idea2-proposal.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-06: Description 信息论 | Phase 2 (He Filter 14/20) | 风险 HIGH: 理论界可能太松。适合作为旗舰论文的理论扩展 |
| IDEA-03: 命名风格彩票 | Phase 2 (He Filter 13/20) | Uniqueness 2/5, Longevity 3/5。建议纳入 IDEA-01 的 naming 维度 |
| IDEA-08: Schema Canonicalization | Phase 2 (He Filter 13/20) | Uniqueness 2/5, A+B stitching。适合作为 future work |
| IDEA-09: Sensitivity 指纹图 | Phase 2 (He Filter 13/20) | 训练方法论关联无法验证。适合作为讨论章节 |
| IDEA-10: Adversarial Schema Search | Phase 3 (Composite 5.45) | Venue score 低 (3.7), brute-force 方法论, API 成本高 |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 10 个生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 6 个 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后的旗舰提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 审阅摘要
- `refine-logs/skeleton.md` — 论文骨架
- `refine-logs/score-history.md` — 评分演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
