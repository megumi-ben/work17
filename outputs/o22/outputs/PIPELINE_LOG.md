# Pipeline Log

**研究方向**: 面向"过度思考"失效区间的测试时计算分配机制
**目标会议**: ICML
**启动时间**: 2026-03-19

---

## [2026-03-19] Phase 1 完成: 文献调研
- 分析了 28 篇论文，识别了 8 个研究空白
- 主要主题: (1) 测试时计算扩展基础理论; (2) 过度思考失效现象与诊断; (3) 推理时早退与动态终止; (4) Token预算预测与分配; (5) 训练时长度控制; (6) 自适应路由与策略选择
- Gap矩阵已写入 outputs/LANDSCAPE.md，结构化数据写入 outputs/LANDSCAPE.json
- **自主决策**: 进入 Phase 2（Idea 生成），利用全部 8 个已识别 gap（其中 4 个 HIGH 置信度）

## [2026-03-19] Phase 2 完成: Idea 生成
- 通过 gpt-5.4 (xhigh) 生成了 11 个 idea，经 He 四维过滤后全部存活（≥12/20）
- Top ideas (按 He 得分排序):
  - IDEA-07: Utility Curves, Not Budgets (17/20) — 统一理论框架 [HIGH risk]
  - IDEA-01: Beyond Saturation: Predicting Collapse Boundary (16/20) — 实例级失效预测 [MEDIUM risk]
  - IDEA-06: State-Space Theory of Overthinking (16/20) — 多信号统一机制 [HIGH risk]
  - IDEA-03: Recover, Don't Stop: Compression Resets (16/20) — 失效后恢复 [HIGH risk]
  - IDEA-09: Behavioral Prefix Probes (16/20) — 黑盒检测 [MEDIUM risk]
  - IDEA-11: Negative Bids Token Auction (16/20) — 系统级分配 [MEDIUM risk]
- **自主决策**: 对全部 11 个存活 idea 进行 Phase 3 多维筛选（venue: ICML）

## [2026-03-19] Phase 3 完成: 多维筛选
- 对 Top 6 idea 进行 ICML 三维度筛选（新颖性 + 审稿人模拟 + 战略适配）
- 排名:
  1. IDEA-09: Behavioral Prefix Probes — 综合 7.4 — **PROCEED**
  2. IDEA-01: Beyond Saturation (Hazard Model) — 综合 7.2 — **PROCEED**
  3. IDEA-06: State-Space Theory — 综合 7.0 — **PROCEED**
  4. IDEA-07: Utility Curves — 综合 6.9 — PROCEED WITH CAUTION
  5. IDEA-03: Recover, Don't Stop — 综合 6.2 — PROCEED WITH CAUTION
  6. IDEA-11: Negative Bids — 综合 5.0 — PROCEED WITH CAUTION
- PROCEED: 3 个 | CAUTION: 3 个 | ABANDON: 0 个
- **自主决策**: 精炼 Top 2 idea（IDEA-09 和 IDEA-01）在 Phase 4

