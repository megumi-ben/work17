# Pipeline Log: 面向意图遗漏型幻觉的约束覆盖建模

**方向**: 面向意图遗漏型幻觉的约束覆盖建模
**会议**: ICML
**启动时间**: 2026-03-19T23:00:00Z

---

## [2026-03-19T23:25:00Z] Phase 1 完成: 文献调研
- 分析了 22 篇论文，识别出 8 个研究空白
- 核心主题:
  1. 意图幻觉与遗漏检测 (P01, P02, P03, P10, P12) — active
  2. 多约束指令分解与满足 (P04, P05, P06, P13, P15, P17, P20, P21) — active
  3. 约束感知解码与生成控制 (P08, P09, P11, P13) — emerging
- Gap矩阵已写入 outputs/LANDSCAPE.md
- HIGH置信度差距: G1(约束覆盖形式化缺失), G2(预测性检测缺失), G3(约束依赖未建模)
- **自动决策**: 进入 Phase 2 (Idea 生成)，使用全部已识别差距

## [2026-03-19T23:50:00Z] Phase 2 完成: Idea 生成
- 生成 10 个 ideas，经何炳生4维过滤（阈值12/20）后存活 6 个
- 存活 ideas（按综合得分）:
  1. IDEA-01: Soft Set-Cover Decoding for Intent Coverage (17/20)
  2. IDEA-06: Counterfactual Recoverability Search (16/20)
  3. IDEA-02: Constraint Hazard Functions for Early Omission Warning (15/20)
  4. IDEA-04: The Budgeted Coverage Frontier (15/20)
  5. IDEA-10: Prefix-Only Impossibility of Omission Detection (15/20)
  6. IDEA-03: Closure-Aware Constraint Graphs (14/20)
- 淘汰: IDEA-05(13/20), IDEA-07(13/20), IDEA-08(14/20,未进前6), IDEA-09(14/20,未进前6)
- 风险分布: HIGH×2, MEDIUM×2, LOW×2
- **自动决策**: 对全部 6 个存活 ideas 进入 Phase 3 筛选 (venue: ICML)

## [2026-03-20T00:20:00Z] Phase 3 完成: 多维筛选
- 筛选 6 个 ideas，venue: ICML
- 排名（综合得分 = novelty×0.25 + venue×0.35 + strategic×0.20 + feasibility×0.20）:
  1. IDEA-10: Prefix-Only Impossibility (7.4) — PROCEED
  2. IDEA-02: Constraint Hazard Functions (7.4) — PROCEED
  3. IDEA-04: Budgeted Coverage Frontier (7.0) — PROCEED
  4. IDEA-01: Soft Set-Cover Decoding (6.9) — CAUTION
  5. IDEA-03: Closure-Aware Graphs (6.2) — CAUTION
  6. IDEA-06: Counterfactual Recoverability (5.4) — CAUTION
- PROCEED: 3 个, CAUTION: 3 个, ABANDON: 0 个
- 最高新颖性: IDEA-10 (9.0/10), IDEA-02 (8.5/10)
- 最高会议得分: IDEA-10 (8.0/10, R3给出Strong Accept)
- **自动决策**: 精炼 top 2 ideas (IDEA-10, IDEA-02) 在 Phase 4

## [2026-03-20T01:00:00Z] Phase 4 完成: Idea 精炼
- 精炼了 2 个 ideas (REFINE_TOP_N=2)
- IDEA-10: The Prefix Locality Barrier — 得分 7.5/10, 裁决: REVISE, 轮次: 3/3
  - 核心升级: Le Cam下界 + 终态遗漏预测目标 + 单一构造族
  - 剩余问题: 定理形式化精度（检测器访问模型、生成法则完全指定）
- IDEA-02: Online Omission Forecasting via Hidden-State Probes — 得分 8.1/10, 裁决: REVISE, 轮次: 3/3
  - 核心升级: 目标改为终态遗漏概率 + 共享双线性探针 + 强基线设计
  - 剩余问题: 跨模型迁移技术细节 + prompt+constraint-only基线
- ⚠️ 两个idea均达MAX_ROUNDS(3)未到阈值(9/10)。使用最高分版本作为最终提案。
- **自动决策**: 生成最终报告 (Phase 5)

