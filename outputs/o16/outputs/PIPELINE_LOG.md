# Pipeline Log

**方向**: 模型知识编辑的涟漪效应：单点修改对关联知识的级联影响
**会议**: ICML
**启动时间**: 2026-03-19T12:00:00Z

---


## [2026-03-19T12:15:00Z] Phase 1 完成：文献调研
- 搜索并分析了 20 篇论文，识别了 10 个研究 gap
- 主要主题：
  1. 涟漪效应评估基准与方法论（6 篇，active）
  2. 涟漪效应传播与缓解方法（5 篇，active）
  3. 编辑副作用与模型保护（4 篇，active）
  4. 知识编辑的机制理解与理论分析（4 篇，emerging）
  5. 综述与系统工具（2 篇，mature）
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- HIGH 置信度 gap：G1（理论预测模型缺失）、G2（隐式关联知识检测）、G3（推理时代模型）、G4（序列编辑涟漪叠加）
- **自动决策**: 进入 Phase 2（Idea Generation），利用所有已识别的 gap 生成 idea


## [2026-03-19T12:35:00Z] Phase 2 完成：Idea Generation
- 通过 gpt-5.4 (xhigh reasoning) 生成 10 个 idea，经过可行性/新颖性/影响力/何炳生四维（阈值 12/20）/反模式检查后筛选至 6 个
- 存活 idea（按 He 评分降序）：
  1. IDEA-01: EditShadow (Conformal Prediction of Ripple Cones) — He 17/20, LOW risk
  2. IDEA-04: Commutator Theory of Ripple Superposition — He 17/20, LOW risk
  3. IDEA-09: From Ripple to Drift (Causal Mediation Analysis) — He 17/20, MEDIUM risk
  4. IDEA-07: Budgeted Ripple Editing (Constrained Diffusion) — He 16/20, MEDIUM risk
  5. IDEA-02: Latent Ripple Graphs (Infinitesimal Steering) — He 15/20, MEDIUM risk
  6. IDEA-03: Deliberation Amplifies Edits (Reasoning Models) — He 15/20, HIGH risk
- 淘汰：IDEA-05 (跨语言, 12/20, 已有竞争), IDEA-06 (Scaling Law, 13/20), IDEA-08 (多模态, 14/20), IDEA-10 (Path Tracing, 13/20)
- **自动决策**: 对所有 6 个存活 idea 进行 Phase 3 多维筛选


## [2026-03-19T13:10:00Z] Phase 3 完成：多维筛选
- 对 6 个 idea 进行了三模块评估（新颖性 + ICML 审稿人模拟 + 战略评估）
- 排名（按综合分降序）：
  1. EditShadow (Conformal Prediction) — 7.8/10, PROCEED
  2. Latent Ripple Graphs (Infinitesimal Steering) — 6.5/10, PROCEED WITH CAUTION
  3. Commutator Theory (Ripple Superposition) — 6.5/10, PROCEED WITH CAUTION
  4. Causal Mediation (Ripple to Drift) — 5.9/10, PROCEED WITH CAUTION
  5. Budgeted Ripple (Constrained Diffusion) — 4.6/10, ABANDON
  6. Deliberation Amplifies — 3.8/10, ABANDON
- PROCEED: 1 个, CAUTION: 3 个, ABANDON: 2 个
- 交叉验证发现 7 个新竞争对手（PRUNE, O-Edit, SAKE, EditCoT, CaKE, REACT, RuleEdit）
- **自动决策**: 精炼 top 2 idea（EditShadow + Latent Ripple Graphs）进入 Phase 4


## [2026-03-19T14:00:00Z] Phase 4 完成：Idea 精炼
- 精炼了 top 2 ideas（REFINE_TOP_N = 2）
- **Idea 1: EditShadow** — 评分 8.1/10, 裁决: READY, 轮次: 3/3
  - 核心方法升级: answer-aware → answer-agnostic logit sensitivity; vanilla CP → conformal risk control
  - Scope 缩窄: 固定候选池 + 边际 FNR 保证
  - 锚点状态: 保持
- **Idea 2: Latent Ripple Graphs** — 评分 7.1/10, 裁决: REVISE, 轮次: 3/3
  - 核心方法升级: ε-steering → editor-aligned first-order influence; 重定位为诊断/分析论文
  - ⚠️ 达到 MAX_ROUNDS(3) 未达阈值(9/10)。使用最高分版本作为最终提案。
  - 锚点状态: 保持
- **自动决策**: 进入 Phase 5 生成最终报告


## [2026-03-19T14:15:00Z] Phase 5 完成：最终报告
- IDEA_DISCOVERY_REPORT.md 已生成
- 管线完整运行：5 个阶段全部完成
- 最终推荐：EditShadow (8.1/10, READY)
- 备选：Latent Ripple Graphs (7.1/10, REVISE)
- 建议下一步：在 RippleEdits 子集上做 skeleton experiment (~1 周)

