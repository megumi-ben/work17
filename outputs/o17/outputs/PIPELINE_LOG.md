# Pipeline Log — 推理深度与事实准确度的拮抗关系

**方向**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**目标会议**: ICML
**启动时间**: 2026-03-19T08:00:00Z

---

## [2026-03-19T08:25:00Z] Phase 1 完成: 文献调研
- 分析了 25 篇论文，识别出 10 个研究空白
- 数据源: Web搜索（arXiv, Semantic Scholar, Google Scholar, ACL Anthology）
- 顶级主题:
  1. 推理增强与幻觉放大的因果关系（6篇, active，**核心主题**）
  2. Snowball Effect 与推理链错误级联（4篇, active）
  3. 推理深度与准确度的非单调关系（7篇, active，2025 年爆发增长）
  4. 推理过程中的幻觉检测（5篇, active，新兴方向）
  5. 幻觉的理论基础（3篇, mature）
  6. 步骤级忠实性与奖励设计（5篇, emerging，2026 新热点）
- 关键发现:
  - P02 证明推理链中信息损失可超线性积累
  - P18 量化中间推理步骤事实准确率仅约 82%（5 步链至少一步出错概率约 63%）
  - P05 建立推理增强与幻觉放大的因果关系（reliability-capability tradeoff）
  - P04 证明 test-time scaling 在知识密集任务上失效甚至有害
  - P09 发现 CoT 检测悖论：降低幻觉频率但掩盖检测信号
- Gap 优先级: G1 (定量模型缺失) > G7 (benchmark 缺失) > G2 (tradeoff 条件) > G3 (知识边界感知) > G4 (检测悖论) > G5 > G6 > G8 > G9 > G10
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有 10 个已识别 gaps

## [2026-03-19T08:50:00Z] Phase 2 完成: Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成 12 个 ideas
- 经 He 四维筛选后全部 12 个存活（阈值 12/20，最低分 12/20）
- 新颖性检查: 9 个 LIKELY NOVEL, 3 个 NEEDS DEEPER CHECK (IDEA-02 知识边界, IDEA-04 residual dynamics, IDEA-12 anti-overthinking)
- 反模式标记: IDEA-12 双重标记（overly trendy + 与 "Don't Overthink It" 2505.17813 高度相似），IDEA-04 单标记（overly trendy）
- 筛选后 top 6 推荐 ideas（按 He 评分排序）:
  1. IDEA-06: Optimal Stopping for Reasoning under Factual Risk (17/20) — MEDIUM risk
  2. IDEA-11: Reasoning Depth as Distribution Shift (17/20) — HIGH risk
  3. IDEA-01: Hallucination Percolation in CoT Graphs (16/20) — MEDIUM risk
  4. IDEA-05: Counterfactual Step Editing (16/20) — LOW risk
  5. IDEA-09: Sparse Verification Is Enough (16/20) — MEDIUM risk
  6. IDEA-02: Factuality Margin / Knowledge Boundary (16/20) — LOW risk
- 额外 surviving: IDEA-03 (15/20), IDEA-10 (15/20)
- 淘汰: IDEA-04 (anti-pattern), IDEA-07 (边际+相关工作), IDEA-08 (低唯一性), IDEA-12 (双反模式)
- **自动决策**: 将 top 8 ideas 送入 Phase 3 进行多维筛选（目标会议 ICML）

## [2026-03-19T09:20:00Z] Phase 3 完成: 多维筛选
- 筛选 6 个 ideas，目标会议 ICML
- 三模块评估: Module A (新颖性交叉验证 via GPT-5.4) + Module B (ICML 审稿人模拟 via GPT-5.4) + Module C (战略适配评估)
- 排名（按综合分，权重: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20）:
  1. IDEA-11: Reasoning Depth as Distribution Shift (7.4) — **PROCEED** ✓
  2. IDEA-01: Hallucination Percolation in CoT Graphs (6.7) — PROCEED WITH CAUTION
  3. IDEA-06: Optimal Stopping for Reasoning under Factual Risk (6.4) — PROCEED WITH CAUTION
  4. IDEA-09: Sparse Verification Is Enough (6.3) — PROCEED WITH CAUTION
  5. IDEA-05: Counterfactual Step Editing (5.7) — PROCEED WITH CAUTION
  6. IDEA-02: Factuality Margin / Knowledge Boundary (5.1) — PROCEED WITH CAUTION
- **排名显著变化**: IDEA-11 从 He 评分第 2（与 IDEA-06 并列 17/20）跃升至综合第 1（新颖性 8.5/10 最高，venue Accept）；IDEA-05/02 因 venue Reject 大幅下降
- PROCEED: 1 | PROCEED WITH CAUTION: 5 | ABANDON: 0
- GPT-5.4 独立推荐序: 11 > 01 > 06 ≈ 09 > 05 > 02，与综合排名高度一致
- **自动决策**: 精炼 top 2 ideas (IDEA-11, IDEA-01) 进入 Phase 4

## [2026-03-19T10:10:00Z] Phase 4 完成: Idea 精炼
- 精炼了 2 个 top ideas (REFINE_TOP_N = 2)
- **Idea 1: IDEA-11 (Trajectory Support Decay)**
  - 评分: 8.0/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 从 3 proxy+3 intervention 精简为 1 proxy (TSD) + 1 intervention (logit interpolation) (2) 增加 temporal precedence analysis (k* < h*) 将 TSD 从预测量升级为机制信号 (3) 增加 3 个 mechanism-validating matched baselines (4) 明确 base model likelihood 是 operational proxy (5) 训练时证据降为 secondary observation
  - Anchor 状态: preserved | Focus 状态: tight | 现代性: appropriately frontier-aware
  - 剩余弱点: k* 对 τ 的 robustness 需实际验证; h* 标注协议 inter-annotator agreement; pseudo-novelty risk (写作需强调 temporal precedence 而非 likelihood scoring)
- **Idea 2: IDEA-01 (Critical Error Propagation Model)**
  - 评分: 7.45/10 (best at round 2), 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 从 percolation/graph 重命名为 latent error-state Markov model (2) R = λ/μ 作为 error-persistence ratio 而非 reproduction number (3) 聚焦单一 claim: minimal model 预测 collapse point (4) 增加 held-out prediction + R-based stopping policy (5) 范围缩减至 2 models, 1 task, 300 traces
  - Anchor 状态: preserved | Focus 状态: tight | 剩余弱点: R>1 "supercritical" 声称在 2-state Markov 下不严格成立，需软化为 "thresholded risk regime"
- ⚠️ 两个 ideas 均达到 MAX_ROUNDS 但未达到评分阈值 (9/10)，使用最佳版本作为最终提案
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-19T10:25:00Z] Phase 5 完成: 最终报告
- 最终报告已生成: outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个阶段完成
- **推荐**: IDEA-11 (Trajectory Support Decay, 精炼 8.0/10 REVISE) — 推理链中 base model prior 的系统性衰减 (TSD) 预测幻觉级联，temporal precedence + mechanism-validating intervention 支持机制假说
- **备选**: IDEA-01 (Critical Error Propagation Model, 精炼 7.45/10 REVISE) — latent Markov model 预测推理链 factual collapse point
- Pipeline 全程自动运行，未请求用户输入

