# Pipeline Log

**方向**: 检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害
**会议**: ICML
**启动时间**: 2026-03-18T19:00:00Z

---

## [2026-03-18T19:25:00Z] Phase 1 完成：文献调研
- 搜索并分析了 25 篇论文，识别了 8 个研究空白
- 数据来源：web (arXiv, Semantic Scholar, ACL Anthology, OpenReview)；未配置 Zotero/Obsidian MCP，无本地 PDF
- 主要主题：
  1. 检索-推理干扰现象与机制（上下文长度效应、位置偏置、推理瓶颈）
  2. 自适应/选择性检索（Self-RAG, FLARE, R3-RAG）
  3. 迭代检索-推理交错（IRCoT → 树/图结构方法）
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- 核心发现：Zarinkia et al. 2026 证明检索覆盖 77-91% 时 73-84% 错误为推理失败 → 推理瓶颈 > 检索瓶颈
- HIGH 置信度 Gap：G1(干扰分类学)、G2(推理类型边界)、G4(传播动态)、G7(推理保护型检索)
- **自动决策**: 继续进入 Phase 2（Idea 生成），使用所有已识别的 gap

## [2026-03-18T19:50:00Z] Phase 2 完成：Idea 生成
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 idea，经四层过滤后推荐 6 个（He 阈值 12/20，全部通过）
- 推荐 Idea（按 He 分数降序）：
  1. IDEA-05: Retrieved Evidence Can Collapse Reasoning (17/20, LOW risk, 3-4 人周)
  2. IDEA-09: Less Evidence, Better Reasoning — Evidence Bitrate (17/20, HIGH risk, 6-10 人周)
  3. IDEA-01: Phase Diagrams of Retrieval-Reasoning Interference (16/20, LOW risk, 4-6 人周)
  4. IDEA-04: Propagation Coefficients of Retrieval Noise (16/20, MEDIUM risk, 5-7 人周)
  5. IDEA-03: Value-of-Information Controller (15/20, MEDIUM risk, 6-8 人周)
  6. IDEA-06: Quarantine Before Integration (15/20, MEDIUM risk, 6-9 人周)
- 未推荐但存活：IDEA-02 (14/20), IDEA-10 (14/20), IDEA-07 (13/20), IDEA-08 (12/20)
- 淘汰：无（全部通过 12/20 阈值）
- **自动决策**: 对全部 6 个推荐 idea 在 Phase 3 进行多维筛选

## [2026-03-18T20:30:00Z] Phase 3 完成：多维筛选
- 对 6 个 idea 完成三模块筛选（新颖性验证 × ICML 审稿人模拟 × 战略匹配）
- 排名（按综合分）：
  1. IDEA-01: Phase Diagrams — 综合 7.2 — **PROCEED**
  2. IDEA-04: Propagation Coefficients — 综合 7.1 — **PROCEED**
  3. IDEA-05: Shortcut Diagnostic — 综合 5.9 — PROCEED WITH CAUTION
  4. IDEA-09: Evidence Bitrate — 综合 5.6 — PROCEED WITH CAUTION
  5. IDEA-03: VoI Controller — 综合 5.6 — PROCEED WITH CAUTION
  6. IDEA-06: Quarantine — 综合 4.8 — ABANDON
- PROCEED: 2 个; CAUTION: 3 个; ABANDON: 1 个
- 关键发现：ICML 审稿人模拟显示理论锚点是该领域 idea 的共同瓶颈。IDEA-04 获得唯一 Tier 1 评价（Theoretician）
- 意外翻转：idea-gen 排名 #1 的 IDEA-05 在 ICML 场景下降至 #3（诊断/benchmark 类贡献不适合 ICML）
- **自动决策**: 对 top 2 idea（IDEA-01、IDEA-04）在 Phase 4 进行深度精炼（REFINE_TOP_N=2）

## [2026-03-18T21:15:00Z] Phase 4 完成：Idea 精炼
- 精炼了 2 个 idea（REFINE_TOP_N=2）
- IDEA-01: Phase Diagrams — 分数 8.3/10, 裁决: READY, 轮次: 3/3
  - 关键升级: 四轴→三轴(V,D,O)精确操作化; 全网格→Latin Hypercube N=200; sign prediction→连续 gain 预测; 命名模块→统一框架; 加入 bootstrap 校准和迁移验证
  - 最终 claim: 条件干扰可通过 (V,D,O) 低维空间预测，边界因推理类型而异
- IDEA-04: Propagation Coefficients — 分数 8.1/10, 裁决: READY (near), 轮次: 3/3
  - 关键升级: oracle pipeline→端到端级联; α/ρ 比率→状态转移模型; 加入检索质量 R 作为协变量; 加入自然级联验证; Brier score + 部分池化
  - 最终 claim: 检索干扰传播可通过状态转移模型刻画，学习的转移矩阵预测自然级联失败
- **自动决策**: 生成 Phase 5 最终报告

