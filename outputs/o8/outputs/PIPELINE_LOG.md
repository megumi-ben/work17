# Pipeline Log

**方向**: 长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）
**目标会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成: 文献调研
- 分析了 23 篇论文，识别出 8 个研究空白
- 顶级主题:
  1. 位置偏置的发现与实证表征（6篇, mature）
  2. 位置偏置的理论分析与机制理解（4篇, active）
  3. RAG系统中的证据聚合与位置偏置（6篇, active）
- Gap矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有已识别 gaps

## [2026-03-18] Phase 2 完成: Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，经 He 四维筛选后保留 9 个（淘汰 1 个，阈值 12/20）
- Top ideas（按 He 评分排序）:
  1. IDEA-04: CiteArena 多证据聚合位置偏置基准 (17/20)
  2. IDEA-01: 因果中介框架：位置偏置→引用失真 (16/20)
  3. IDEA-08: 多跳推理中位置偏置的超线性复合 (16/20)
  4. IDEA-09: 自回归transformer无法实现引用无偏的不可能性定理 (16/20)
  5. IDEA-10: Set-Then-Say 潜在证据板方法 (16/20)
  6. IDEA-02: 多agent辩论中的共享位置先验问题 (15/20)
- 淘汰: IDEA-07 (11/20, 持久性和独特性不足)
- **自动决策**: 将全部 9 个存活 ideas 送入 Phase 3 进行多维筛选

## [2026-03-18] Phase 3 完成: 多维筛选
- 筛选 9 个 ideas，目标会议 ICML
- 排名（按综合分）:
  1. IDEA-08: Compositional Position Bias in Multi-Hop (7.1) — PROCEED
  2. IDEA-01: Counterfactual Mediation Framework (6.7) — PROCEED WITH CAUTION
  3. IDEA-05: Plan-Then-Cite (6.4) — PROCEED WITH CAUTION
  4. IDEA-04: CiteArena (6.1) — PROCEED WITH CAUTION
  5. IDEA-02: Debate Does Not Debias (5.9) — PROCEED WITH CAUTION
  6. IDEA-03: Bias Echoes (5.7) — PROCEED WITH CAUTION
  7. IDEA-10: Set-Then-Say (5.4) — PROCEED WITH CAUTION
  8. IDEA-06: Scaling Laws (5.4) — PROCEED WITH CAUTION
  9. IDEA-09: Impossibility Theorem (3.9) — ABANDON
- PROCEED: 1 | PROCEED WITH CAUTION: 7 | ABANDON: 1
- **自动决策**: 精炼 top 2 ideas (IDEA-08, IDEA-01) 进入 Phase 4

## [2026-03-18] Phase 4 完成: Idea 精炼
- 精炼了 2 个 top ideas (REFINE_TOP_N = 2)
- **Idea 1: IDEA-08 (Compositional Position Bias in Multi-Hop)**
  - 评分: 7.9/10, 裁决: READY, 轮次: 2/3
  - 关键升级: (1) 冻结HAR算法合约(pre-softmax logit校准) (2) 添加三组反事实识别实验 (3) 范围收缩到2-hop
  - Anchor状态: preserved | Focus状态: tight | 现代性: appropriately frontier-aware
- **Idea 2: IDEA-01 (Counterfactual Mediation Framework)**
  - 评分: 7.0/10, 裁决: REVISE, 轮次: 2/3
  - 关键升级: (1) 重建因果核心为interventional mediation (2) 两阶段pipeline保留直接路径可观测性 (3) 砍掉风险预测器
  - Anchor状态: preserved | Focus状态: tight | 剩余弱点: 估量命名需更严谨
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-18] Phase 5 完成: 最终报告
- 最终报告已生成: outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个阶段完成
- 推荐: IDEA-08 (Compositional Position Bias in Multi-Hop, 精炼 7.9/10 READY)
- 备选: IDEA-01 (Causal Mediation Framework, 精炼 7.0/10 REVISE)

