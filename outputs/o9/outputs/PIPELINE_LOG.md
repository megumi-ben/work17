# Pipeline Log

**方向**: 长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制，证据冲突感知的 RAG 推理（Conflict-Aware Retrieval-Augmented Reasoning）
**会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成：文献调研
- 搜索了 29 篇论文，识别了 10 个研究空白
- 顶部主题：知识冲突检测与诊断、冲突感知的 RAG 生成策略、长上下文 LLM vs RAG 范式比较
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 继续进入 Phase 2（Idea 生成），使用所有已识别的 gap

## [2026-03-18] Phase 2 完成：Idea 生成
- 通过 GPT-5.4 (xhigh) 生成了 12 个 ideas，经 He 过滤器（阈值 12/20）筛选至 11 个存活，推荐 Top 6
- Top ideas:
  1. IDEA-04: Reasoning Commitments as Conflict Amplifiers (He 17/20)
  2. IDEA-02: Repulsion Fields (He 16/20)
  3. IDEA-01: Internal Retrieval Geometry (He 16/20)
  4. IDEA-08: Task-Conditioned Arbitration (He 16/20)
  5. IDEA-10: Temporary Prior Surgery (He 16/20)
  6. IDEA-12: Credibility-Gap Law (He 16/20)
- 淘汰 1 个: IDEA-05 (He 11/20, 位置偏差研究已充分、易复现)
- **自动决策**: 对全部 11 个存活 ideas 进入 Phase 3 筛选

## [2026-03-18] Phase 3 完成：Idea 筛选
- 对 Top 6 ideas 进行三模块深度筛选（新颖性 + ICML审稿人模拟 + 战略评估）
- 排名:
  1. IDEA-01: Internal Retrieval Geometry — 综合 7.0 — PROCEED
  2. IDEA-12: Credibility-Gap Law — 综合 6.7 — PROCEED WITH CAUTION
  3. IDEA-04: Reasoning Commitments — 综合 6.6 — PROCEED WITH CAUTION
  4. IDEA-02: Repulsion Fields — 综合 5.8 — PROCEED WITH CAUTION
  5. IDEA-08: Task-Conditioned Arbitration — 综合 5.2 — PROCEED WITH CAUTION
  6. IDEA-10: Temporary Prior Surgery — 综合 4.5 — ABANDON
- PROCEED: 1 个 | CAUTION: 4 个 | ABANDON: 1 个
- **自动决策**: 精炼 Top 2 ideas (IDEA-01, IDEA-12) 进入 Phase 4

## [2026-03-18] Phase 4a 完成：IDEA-01 精炼
- **轮次**: 3 / 3 (MAX_ROUNDS)
- **最终分数**: 8.2 / 10
- **最终裁决**: REVISE (达MAX_ROUNDS, 使用最佳版本)
- **Anchor**: preserved
- **Focus**: tight (单一机制贡献)
- **关键升级**: (1) 移除预测器聚焦单一贡献 (2) 加入检索锚定实验 (3) Pythia-410M替代GPT-2
- **剩余风险**: Feasibility (6/10) — 受控长上下文训练有执行风险
- **输出**: refine-logs/FINAL_PROPOSAL.md

## [2026-03-18] Phase 4b 完成：IDEA-12 精炼
- ⚠️ Codex MCP 不可用。精炼由 Claude 执行（self-review 模式，降低客观性）。
- **轮次**: 1 / 3（因 Codex 不可用，仅进行直接提案构建）
- **自评估分数**: ~7.0 / 10（self-review, 0.8x penalty applied）
- **裁决**: REVISE
- **Anchor**: preserved
- **关键内容**: log-odds 空间阈值法则、3模型×3域验证、可证伪的三预测
- **剩余风险**: 理论可能过于同义反复(Bayes rule重述)；τ可能dataset-specific
- **输出**: refine-logs/FINAL_PROPOSAL_IDEA12.md

## [2026-03-18] Phase 4 完成：Idea 精炼
- 精炼了 2 个 ideas
- IDEA-01: Internal Retrieval Geometry — 8.2/10, REVISE, 3 rounds
- IDEA-12: Credibility-Gap Law — ~7.0/10 (self-review), REVISE, 1 round
- **自动决策**: 生成最终报告进入 Phase 5

