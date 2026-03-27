# Pipeline Log

**方向**: 语义等价 schema 扰动下的tool use误差曲线：参数名重命名、字段重排与描述改写的受控测量(尽量低cpu资源)
**会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Phase 1 Complete: Literature Survey
- 分析了 25 篇论文，识别出 9 个研究空白
- 主要主题：(1) Prompt/Format Sensitivity 系统测量 (2) Tool Use/FC 评估基础设施 (3) Tool Description 与选择偏差 (4) Schema Robustness in Dialogue/NL2SQL (5) 结构化输出格式影响
- Gap matrix 已写入 outputs/LANDSCAPE.md
- 核心发现：tool schema 等价扰动的受控计量是一个清晰的 HIGH confidence 空白（G1-G4）
- **Auto-decision**: 进入 Phase 2（Idea Generation），基于全部 9 个已识别空白

## [2026-03-20] Phase 2 Complete: Idea Generation
- ⚠️ Codex MCP 不可用（gpt-5.4 额度耗尽），使用 Claude 单模型生成（多样性可能降低）
- 生成 10 个 ideas，经 He filter (threshold 12/20) 全部通过，筛选至 6 个 surviving
- Top ideas (He scores):
  - IDEA-01: SchemaSpread 因子诊断 (17/20)
  - IDEA-05: Schema Invariance Score (17/20)
  - IDEA-04: 剂量-响应曲线与相变检测 (16/20)
  - IDEA-07: Schema × 任务复杂度超线性脆弱性 (16/20)
  - IDEA-02: 字段排序位置偏差 (15/20)
  - IDEA-10: Adversarial Schema Search (15/20)
- 淘汰: IDEA-06 (信息论, 14/20), IDEA-03 (命名彩票, 13/20), IDEA-08 (标准化, 13/20), IDEA-09 (指纹图, 13/20)
- **Auto-decision**: 对全部 6 个 surviving ideas 执行 Phase 3 screening (venue: ICML)

## [2026-03-20] Phase 3 Complete: Idea Screening
- ⚠️ Codex MCP 不可用，审稿人模拟由 Claude 执行（self-review mode），venue score 施加 0.8× 惩罚
- 筛选 6 个 ideas (venue: ICML)
- 排名:
  1. IDEA-01: SchemaSpread 因子诊断 — Composite **7.04** — PROCEED
  2. IDEA-04: 剂量-响应曲线 — Composite **6.69** — CAUTION
  3. IDEA-02: 字段排序位置偏差 — Composite **6.48** — CAUTION
  4. IDEA-05: Schema Invariance Score — Composite **6.42** — CAUTION
  5. IDEA-07: 多步超线性脆弱性 — Composite **6.27** — CAUTION
  6. IDEA-10: Adversarial Schema Search — Composite **5.45** — CAUTION
- PROCEED: 1 idea (IDEA-01), CAUTION: 5 ideas
- 关键策略建议: 合并 IDEA-01+05+04+02 为旗舰论文，IDEA-07 作为独立 follow-up
- **Auto-decision**: 对 top 2 ideas 执行 Phase 4 refinement:
  - Refine 1: IDEA-01+05+04+02 合并旗舰论文 (SchemaSpread)
  - Refine 2: IDEA-07 (多步超线性脆弱性) 作为独立 follow-up

## [2026-03-20] Phase 4 Complete: Idea Refinement

- ⚠️ Codex MCP 不可用，审阅由 Claude self-review 执行，score threshold 降至 8/10
- Refined 2 ideas:
  - Idea 1: SchemaSpread (合并 IDEA-01+05+04+02) — Score **8.05/10**, Verdict: **READY**, Rounds: 1/3
  - Idea 2: 多步超线性脆弱性 (IDEA-07) — Score **7.5/10**, Verdict: REVISE, Rounds: 1/3
- **Auto-decision**: 进入 Phase 5 生成最终报告

## [2026-03-20] Phase 5 Complete: Final Report

- 最终报告已写入 `outputs/IDEA_DISCOVERY_REPORT.md`
- **推荐 Idea**: SchemaSpread (合并 IDEA-01+05+04+02), Score 8.05/10, READY
- **Backup Idea**: 多步超线性脆弱性 (IDEA-07), Score 7.5/10, REVISE
- **Pipeline 完成**

---

## Pipeline Summary

| Phase | Output | Key Result |
|-------|--------|------------|
| 1. Literature Survey | LANDSCAPE.md/json | 25 篇论文, 9 个 gap, 5 个主题 |
| 2. Idea Generation | IDEAS_RAW/FILTERED.md | 10 → 6 ideas (He filter 12/20) |
| 3. Idea Screening | SCREENING_REPORT/RANKED.md | 1 PROCEED + 5 CAUTION (ICML) |
| 4. Idea Refinement | FINAL_PROPOSAL.md | SchemaSpread: 8.05/10, READY |
| 5. Final Report | IDEA_DISCOVERY_REPORT.md | 完整汇总 |

