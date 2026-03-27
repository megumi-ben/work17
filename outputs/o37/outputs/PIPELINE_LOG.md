# Pipeline Log: 多维 IRT 驱动的基础模型自适应评测与排序恢复

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**目标会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Pipeline 启动
- 研究方向: 多维 IRT 驱动的基础模型自适应评测与排序恢复
- 目标会议: ICML
- 计划流程: lit-survey → idea-gen → idea-screen → idea-refine → final report
- 自动决策: 开始 Phase 1 (文献调研)

## [2026-03-20] Phase 1 完成: 文献调研
- 找到 25 篇论文，识别 10 个研究空白
- 主要主题:
  1. IRT 驱动的 LLM 评测质量分析 (8 篇)
  2. 自适应测试 (CAT) 用于 LLM 高效评测 (6 篇)
  3. 非自适应 Benchmark 子集选择与压缩 (5 篇)
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- 核心发现: MIRT 在 LLM 评测中几乎空白 (G1)；自适应 vs 非自适应未做系统对比 (G4)；top-k 识别效率未被研究 (G5)
- **自动决策**: 进入 Phase 2 (Idea 生成)，利用所有已识别的研究空白

## [2026-03-20] Phase 2 完成: Idea 生成
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，经 4 层过滤后全部通过（阈值 12/20）
- 推荐 Top 6 ideas（按 He Score 排序）:
  1. IDEA-01: Margin-Aware MIRT-CAT for Top-k Leaderboard Recovery (17/20)
  2. IDEA-03: Leaderboard Projection Error (17/20)
  3. IDEA-02: Sample Complexity Theory for Adaptive Top-k under M2PL (16/20)
  4. IDEA-07: One Budget, Four Paradigms: Controlled Replay Benchmark (16/20)
  5. IDEA-09: A-Optimal Benchmark Expansion (16/20)
  6. IDEA-04: Residual Dependency Graphs (15/20)
- **自动决策**: 对所有 10 个 ideas 进行 Phase 3 多维筛选 (venue: ICML)

## [2026-03-20] Phase 3 完成: Idea 筛选
- 对 6 个 ideas 进行 ICML 多维筛选（新颖性 + 审稿模拟 + 战略评估）
- 排名结果:
  1. IDEA-02: Sample Complexity Theory (综合 7.5/10) — PROCEED
  2. IDEA-03: Projection Error (综合 7.5/10) — PROCEED
  3. IDEA-01: MIRT-CAT Top-k (综合 6.5/10) — PROCEED WITH CAUTION
  4. IDEA-09: A-Optimal Expansion (综合 6.2/10) — PROCEED WITH CAUTION
  5. IDEA-04: Residual Dependencies (综合 5.8/10) — PROCEED WITH CAUTION
  6. IDEA-07: Controlled Replay (综合 5.7/10) — PROCEED WITH CAUTION
- PROCEED: 2 个, PROCEED WITH CAUTION: 4 个, ABANDON: 0 个
- 意外发现: IDEA-07 在 idea-gen 排名第四但 ICML 审稿模拟判 Reject（"有用不等于有新意"）
- **自动决策**: 对 Top 2 ideas (IDEA-02, IDEA-03) 进入 Phase 4 深度精炼 (REFINE_TOP_N=2)

## [2026-03-20] Phase 4 完成: Idea 精炼
- 精炼 2 个 ideas:
- **IDEA-03 (Projection Error)**: 3 轮精炼，最终得分 7.8/10，判定 REVISE
  - 关键升级: PED → SIRFR 估计量; 三源分解 → 单一贡献(翻转率); 加入噪声基线和 2D Lemma
  - 主要成果: 从模糊的"方差分解"精炼为精确的 Dirichlet 扰动下 pairwise rank-flip probability
- **IDEA-02 (Theory)**: 2 轮精炼，最终得分 7.3/10，判定 REVISE
  - 关键升级: 定义排名函数 r(θ)=E[σ(a^Tθ-b)]; 从 CAT 语言转向 sequential GLM pure exploration; 单定理聚焦
  - 主要成果: 从 RETHINK (5.6) 升级到 REVISE (7.3)，问题定义从模糊变为可证明
- ⚠️ 两个 idea 均达到 MAX_ROUNDS 但未达 score threshold (9/10)，使用最高分版本作为 FINAL_PROPOSAL
- **自动决策**: 进入 Phase 5 (最终报告生成)
