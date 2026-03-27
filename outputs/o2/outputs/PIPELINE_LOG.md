# Pipeline Log

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**目标会议**: ICML
**启动时间**: 2026-03-19T12:00:00Z

---

## [2026-03-19T12:30:00Z] Phase 1 完成: 文献调研
- 分析了 25 篇论文，识别出 10 个研究空白
- 数据源: Web搜索（arXiv, Semantic Scholar, Google Scholar）, arXiv API
- 顶级主题:
  1. 训练数据影响力估计与归因（6篇, active，2024-2025 爆发增长）
  2. 数据集修剪与核心集选择（10篇, mature，基础成熟，向 LLM 扩展）
  3. 在线/动态样本选择与重加权（7篇, active，**核心主题**，2025-2026 新兴热点）
  4. 噪声标签学习（3篇, mature）
  5. 数据投毒防御（2篇, active）
  6. LLM 预训练数据质量与选择（5篇, emerging）
- 关键发现:
  - P01 (OGA, ICML 2025) 建立梯度异常与 influence function 的桥梁，Hessian-free 有害样本检测
  - P02 (In-Run Data Shapley, ICLR 2025) 首次实现单次训练内在线数据归因，额外开销可忽略
  - P03 实例级 loss-based 在线重加权，首个 LLM 预训练收敛性理论分析
  - P05 揭示 meta-reweighting 三阶段动态：alignment → filtering → post-filtering
  - P11 (PDS, ICLR 2025 Oral) 将数据选择形式化为最优控制问题
  - P20 (SWaST) 发现 critical double-loss 现象：权重修剪与样本修剪的危险交互
- Gap 优先级: G1 (端到端框架缺失) > G2 (动态性建模) > G3 (有害类型学) > G5 (可扩展性) > G4 (理论权衡) > G7 (信号最优性) > G6 (抑制策略) > G8 (早期预警) > G9 (交互效应) > G10 (多模态)
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有 10 个已识别 gaps

## [2026-03-19T13:00:00Z] Phase 2 完成: Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas
- 经 He 四维筛选后全部 10 个存活（阈值 12/20，最低分 15/20）
- 新颖性检查: 9 个 LIKELY NOVEL, 1 个 NEEDS DEEPER CHECK (IDEA-10 Gradient Firebreaks 与梯度投影文献有潜在重叠)
- 反模式标记: IDEA-09 轻度 "overly trendy"（benchmark 论文多），IDEA-02 轻度 "overly niche"
- 筛选后 top 6 推荐 ideas（按 He 评分排序）:
  1. IDEA-08: Cascade Audits: Optimal Compute-Accuracy Tradeoffs (17/20) — MEDIUM risk
  2. IDEA-04: Sentinel Subspaces: Streaming Validation-Aligned Detection (16/20) — MEDIUM risk
  3. IDEA-05: Loss is Not Enough: Impossibility Results (16/20) — LOW risk
  4. IDEA-06: Batch-2 Warning: Predicting Harm Within Two Updates (16/20) — HIGH risk
  5. IDEA-07: Type-Conditioned Online Interventions (16/20) — MEDIUM risk
  6. IDEA-09: HARMBENCH-Train: Taxonomy and Benchmark (16/20) — LOW risk
- 额外存活: IDEA-01 (15/20), IDEA-02 (15/20), IDEA-03 (15/20), IDEA-10 (15/20)
- 淘汰: 无（全部通过）
- **自动决策**: 将 top 6 ideas 送入 Phase 3 进行多维筛选（目标会议 ICML）

## [2026-03-19T13:45:00Z] Phase 3 完成: 多维筛选
- 筛选 6 个 ideas，目标会议 ICML
- 三模块评估: Module A (新颖性交叉验证 via GPT-5.4) + Module B (ICML 审稿人模拟 via GPT-5.4) + Module C (战略适配评估)
- 排名（按综合分，权重: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20）:
  1. IDEA-09: HARMBENCH-Train (7.6) — **PROCEED** ✓
  2. IDEA-04: Sentinel Subspaces (7.4) — **PROCEED** ✓
  3. IDEA-05: Loss is Not Enough (7.1) — **PROCEED** ✓
  4. IDEA-08: Cascade Audits (6.1) — PROCEED WITH CAUTION
  5. IDEA-06: Batch-2 Warning (5.1) — PROCEED WITH CAUTION
  6. IDEA-07: Type-Conditioned Interventions (5.0) — PROCEED WITH CAUTION
- **排名显著变化**: IDEA-09 从 He 评分第 6 跃升至综合第 1（新颖性 8.5/10 最高，venue Accept）；IDEA-08 从第 1 下降至第 4（与 PDS/CADS 边界过近）
- PROCEED: 3 | PROCEED WITH CAUTION: 3 | ABANDON: 0
- GPT-5.4 独立推荐序: 09 > 04 > 05 ≈ 08 > 06 > 07，与综合排名高度一致
- **自动决策**: 精炼 top 2 ideas (IDEA-09, IDEA-04) 进入 Phase 4 (REFINE_TOP_N = 2)

## [2026-03-19T14:30:00Z] Phase 4 完成: Idea 精炼
- 精炼了 2 个 top ideas (REFINE_TOP_N = 2)
- **Idea 1: IDEA-09 (HARMBENCH-Train)**
  - 评分: 7.5/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 从 5 类 harm 精简为 3 类 sample-local harm (2) 因子化维度从全 Cartesian 简化为 valid-cell matrix (24 cells) (3) H4 poison 从 model-dependent → 固定代理模型预计算 (4) 指标从 HDR → method-native AUROC-H (5) 方法按信息预算分 Track A/B
  - Anchor 状态: preserved | Focus 状态: tight | 现代性: appropriately frontier-aware
  - 剩余弱点: Track B 仅 2 方法不足以做排名统计; Validation Focus 6/10
- **Idea 2: IDEA-04 (Sentinel Subspaces)**
  - 评分: 7.9/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 从 full-model gradients → head-only analytical gradients (2) 从 gradient surgery → soft downweight only (3) 从 global g_ref → per-sample clean gradient cloud + incremental SVD (4) 增加 class-conditional anti-alignment 防止少数类误抑制 (5) 开销从 ~10% → < 5%
  - Anchor 状态: preserved | Focus 状态: tight | 现代性: appropriately frontier-aware
  - 剩余弱点: subspace temporal tracking 需 sliding window; 评测需更多 realistic settings
- ⚠️ 两个 ideas 均达到 MAX_ROUNDS 但未达到评分阈值 (9/10)，使用最佳版本作为最终提案
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-19T14:45:00Z] Phase 5 完成: 最终报告
- 最终报告已生成: outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个阶段完成
- **推荐**: IDEA-04 (Sentinel Subspaces, 精炼 7.9/10 REVISE) — head-gradient clean principal subspace 残差作为在线有害样本代理信号，< 5% 开销
- **备选**: IDEA-09 (HARMBENCH-Train, 精炼 7.5/10 REVISE) — 因子化诊断 benchmark 揭示排名不稳定性
- **最佳组合策略**: IDEA-04 (方法) + IDEA-09 (benchmark) 互补 — benchmark 提供评测平台，Sentinel Subspaces 作为首批方法论贡献
- Pipeline 全程自动运行，未请求用户输入

