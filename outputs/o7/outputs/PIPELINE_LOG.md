# Pipeline Log

**方向**: 小模型偏好学习中的主动数据选择：主动偏好学习与奖励建模的数据效率（Active Preference Learning for Small-scale Alignment）
**目标会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成：文献调研
- 分析了 25 篇论文，识别出 10 个研究 gap
- 数据来源：arXiv API, Google Scholar, Semantic Scholar, ICML/NeurIPS/ICLR/AAAI 会议
- 主要主题：(1) 主动偏好查询策略 (8篇)，(2) 偏好数据选择与过滤 (5篇)，(3) 在线/迭代偏好学习 (4篇)
- 核心 gap：G1-小模型系统性研究缺失 (HIGH)，G2-主动查询与数据选择统一框架缺失 (HIGH)，G3-容量感知主动采样 (HIGH)
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有已识别 gap

## [2026-03-18] Phase 2 完成：Idea 生成
- 通过 gpt-5.4 (xhigh reasoning) 生成 11 个 idea，经过四阶段筛选后保留 6 个
- 筛选管线：可行性过滤 → 新颖性快检 → 影响力过滤 → Prof. He 四维过滤 (阈值 12/20)
- 存活 idea（按 He 评分降序）：
  1. IDEA-07: Policy-Leverage Active RM (17/20) — MEDIUM 风险
  2. IDEA-01: Capacity-Calibrated Active Sampling (16/20) — MEDIUM 风险
  3. IDEA-05: Active RLHF Distribution-Shift Diagnostic (15/20) — LOW 风险
  4. IDEA-08: Capacity-Saturation Stopping (15/20) — LOW 风险
  5. IDEA-09: Token-Leverage Active Queries (15/20) — HIGH 风险
  6. IDEA-06: Capacity Misspecification Lower Bounds (14/20) — HIGH 风险
- 淘汰：IDEA-04 (He 11/20, 已有 Curry-DPO)；IDEA-02, 03, 10, 11 (未进入 Top 6)
- **自动决策**: 对全部 6 个存活 idea 进入 Phase 3（多维筛选），目标会议 ICML

## [2026-03-18] Phase 3 完成：多维筛选
- 对 6 个 idea 进行三维筛选（新颖性 + ICML 审稿人模拟 + 战略契合度）
- 排名（综合分）：
  1. IDEA-07: Policy-Leverage Active RM — **7.2** — PROCEED
  2. IDEA-05: Distribution-Shift Diagnostic — **7.2** — PROCEED
  3. IDEA-06: Capacity Misspecification Bounds — **6.7** — PROCEED WITH CAUTION
  4. IDEA-09: Token-Leverage Queries — **6.6** — PROCEED WITH CAUTION
  5. IDEA-01: Capacity-Calibrated Sampling — **6.5** — PROCEED WITH CAUTION
  6. IDEA-08: Saturation Stopping — **6.1** — PROCEED WITH CAUTION
- PROCEED: 2 个, CAUTION: 4 个, ABANDON: 0 个
- **自动决策**: 精炼 Top 2 idea (IDEA-07, IDEA-05) 在 Phase 4

## [2026-03-18] Phase 4 完成：Idea 精炼
- 精炼了 2 个 idea (REFINE_TOP_N=2)
- IDEA-07: Policy-Leverage Active Preference Sampling — 评分 7.6/10, 裁决: REVISE, 轮次: 3/3
  - 核心升级：从梯度范数启发式升级为方向性策略增益评分（probe-set gradient alignment）
  - 关键简化：消除独立 RM，使用 DPO implicit reward 单循环
  - 剩余问题：pseudo-orientation 自确认风险
- IDEA-05: Active Sampling Hurts Small Models — 评分 7.9/10, 裁决: READY, 轮次: 2/3
  - 核心升级：从不良定义的精确 IPW 改为后分层重加权
  - 关键简化：从多贡献论文削减为诊断+最小校正
  - 审稿人评价：聚焦、可实施、适度谦虚
- **自动决策**: 进入 Phase 5 生成最终报告

