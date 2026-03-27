# Pipeline Log — 中间层激活探针检测 CoT 推理忠实性

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**目标会议**: ICML
**启动时间**: 2026-03-18T14:30:00Z

---

## [2026-03-18T14:35:00Z] Phase 1 完成: 文献调研
- 分析了 27 篇论文，识别出 8 个研究空白
- 数据源: Web搜索（arXiv API 超时，回退至 WebSearch）
- 顶级主题:
  1. CoT 忠实性度量方法（6篇, active）
  2. 内部表示与忠实性探针（7篇, active，**核心主题**）
  3. CoT 的机械可解释性（6篇, active，快速发展）
  4. 不忠实推理的安全影响（4篇, active）
  5. CoT 忠实性基准与评估（4篇, emerging）
  6. 不忠实 CoT 的类型学与现象学（3篇, active）
- 关键发现: 探针方法(P05 Knowing Before Saying, P06 Reasoning Theater)已证明可从中间层激活预测CoT成功/答案，但尚未有工作专门用探针检测"不忠实性"（G1, HIGH）；行为方法与探针方法两条线未在同一设置下系统比较（G2, HIGH）；FaithCoT-Bench评估11种方法但不含激活探针类（G7, HIGH）
- Gap 优先级: G1 > G3 > G2 > G7 > G4 > G5 > G6 > G8
- Gap矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有 8 个已识别 gaps

## [2026-03-18T15:10:00Z] Phase 2 完成: Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成 12 个 ideas
- 经 He 四维筛选后全部 12 个存活（阈值 12/20，最低分 13/20）
- 新颖性检查发现 3 篇额外相关论文: Hypocrisy Gap (2602.02496), Faithfulness Decay (2602.11201), FRIT (2509.13334)
- Top ideas（按 He 评分排序）:
  1. IDEA-11: Can Faithfulness Be Edited? (18/20) — HIGH risk
  2. IDEA-06: Probe-Critic Fine-Tuning (17/20) — HIGH risk
  3. IDEA-03: Which Step Was Theater? (16/20) — MEDIUM risk
  4. IDEA-07: Premature Commitment Predicts Reasoning Theater (16/20) — LOW risk
  5. IDEA-02: Two Faithfulnesses, Not One (15/20) — LOW risk
  6. IDEA-01: Belief-Statement Gap Probes (14/20) — MEDIUM risk（新颖性需确认，与 Hypocrisy Gap 有重叠）
- 新颖性状态: 9 个 LIKELY NOVEL, 3 个 NEEDS DEEPER CHECK (IDEA-01, IDEA-02, IDEA-11)
- 反模式标记: IDEA-01 过于热门（Hypocrisy Gap 重叠），IDEA-12 规模依赖（闭源 API 限制）
- **自动决策**: 将全部 12 个 ideas 送入 Phase 3 进行多维筛选（目标会议 ICML）

## [2026-03-18T15:50:00Z] Phase 3 完成: 多维筛选
- 筛选 12 个 ideas，目标会议 ICML
- 三模块评估: Module A (新颖性交叉验证 via GPT-5.4) + Module B (ICML 审稿人模拟 via GPT-5.4) + Module C (战略适配评估)
- 排名（按综合分，权重: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20）:
  1. IDEA-02: Two Faithfulnesses, Not One (7.6) — **PROCEED** ✓
  2. IDEA-04: Faithfulness Is Not a Direction (6.7) — PROCEED WITH CAUTION
  3. IDEA-05: Universal Faithfulness Subspace (6.7) — PROCEED WITH CAUTION
  4. IDEA-09: Where Does Unfaithfulness Enter? (6.6) — PROCEED WITH CAUTION
  5. IDEA-11: Can Faithfulness Be Edited? (6.3) — PROCEED WITH CAUTION
  6. IDEA-08: Uncertainty Collapse (5.4) — PROCEED WITH CAUTION
  7. IDEA-10: FaithCoT-Probe Benchmark (5.2) — PROCEED WITH CAUTION
  8. IDEA-07: Premature Commitment (5.2) — PROCEED WITH CAUTION
  9. IDEA-03: Which Step Was Theater? (5.2) — PROCEED WITH CAUTION
  10. IDEA-01: Belief-Statement Gap Probes (5.1) — PROCEED WITH CAUTION
  11. IDEA-06: Probe-Critic Fine-Tuning (5.0) — PROCEED WITH CAUTION
  12. IDEA-12: Distilling to Closed Models (4.7) — ABANDON
- **排名显著变化**: IDEA-02 从 He 评分第 5 跃升至综合第 1（新颖性 8.0/10 最高，venue Accept）；IDEA-11/06 因 venue 审稿风险下降
- PROCEED: 1 | PROCEED WITH CAUTION: 10 | ABANDON: 1
- GPT-5.4 独立推荐序: 02 > 04 ≈ 09 ≈ 05 > 11，与综合排名高度一致
- **自动决策**: 精炼 top 2 ideas (IDEA-02, IDEA-04) 进入 Phase 4

## [2026-03-18T16:40:00Z] Phase 4 完成: Idea 精炼
- 精炼了 2 个 top ideas (REFINE_TOP_N = 2)
- **Idea 1: IDEA-02 (Two Faithfulnesses, Not One)**
  - 评分: 8.3/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) BFS 从 raw deletion 改为 discourse-preserving null replacement + perturbation-variant reliability (2) AFS 精确化为 candidate-answer cosine shift + abstention policy (3) 主结果改为 reliability-referenced separability test (Δ_sep = min(ρ_B, ρ_A) - ρ_cross) (4) monitor selection 降为附录
  - Anchor 状态: preserved | Focus 状态: tight | 现代性: appropriately frontier-aware
  - 剩余弱点: Δ_sep 决策规则需精确 bootstrap 定义; ELIMINATIVE 步骤映射; mixed-effects 规范
- **Idea 2: IDEA-04 (Faithfulness Is Not a Direction)**
  - 评分: 7.3/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 移除 hard F_A/F_N partition → post-hoc 分析 (2) 贡献从三个缩为一个 (3) 标签改为纯行为方法 (truncation + multi-trace consistency) (4) 预测粒度从步骤级改为 trace 级
  - Anchor 状态: preserved | Focus 状态: tight | 剩余弱点: 标签定义更接近 non-rationalization 而非严格忠实性，需明确术语
- ⚠️ 两个 ideas 均达到 MAX_ROUNDS 但未达到评分阈值 (9/10)，使用最佳版本作为最终提案
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-18T16:55:00Z] Phase 5 完成: 最终报告
- 最终报告已生成: outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个阶段完成
- **推荐**: IDEA-02 (Two Faithfulnesses, Not One, 精炼 8.3/10 REVISE) — 通过 reliability-referenced separability test 证明行为忠实性和激活忠实性是不同构念
- **备选**: IDEA-04 (Faithfulness Is Not a Direction, 精炼 7.3/10 REVISE) — 稀疏二阶 SAE readout 超越线性探针
- Pipeline 全程自动运行，未请求用户输入

