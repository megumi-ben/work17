# Pipeline Log

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量(从二元冲突到剂量-效应：LLM 何时开始相信上下文而放弃参数知识)
**目标会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Phase 1 完成: 文献调研
- 搜索分析了 25 篇论文，识别了 7 个研究空白
- 主要主题：(1) 冲突行为表征与分类，(2) 机制可解释性——注意力头与残差流，(3) 推理时干预方法
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），基于所有已识别的研究空白

## [2026-03-20] Phase 2 完成: Idea 生成
- ⚠️ Codex MCP 不可用（usage limit），使用 Claude 单模型模式完成头脑风暴
- 生成 10 个 ideas，经可行性/新颖性/影响力/He 四维过滤后存活 6 个
- Top ideas:
  1. IDEA-01: The Flipping Curve (He: 17/20)
  2. IDEA-08: Illusory Truth Effect in LLMs (He: 17/20)
  3. IDEA-02: Parametric Anchoring Strength Definition (He: 15/20)
  4. IDEA-05: Mechanistic Anatomy of Flipping (He: 15/20)
  5. IDEA-07: Dosage-Calibrated Steering (He: 15/20)
  6. IDEA-03: Quality × Quantity Factorial (He: 14/20)
- **自动决策**: 对全部 6 个存活 ideas 进行 Phase 3 筛选

## [2026-03-20] Phase 3 完成: Idea 筛选
- ⚠️ Codex MCP 不可用，审稿人模拟由 Claude 执行（自评模式，venue 得分 ×0.8）
- 对 6 个 ideas 完成三模块筛选（新颖性 + ICML 审稿人模拟 + 战略适配）
- 排名结果：
  1. IDEA-08: Illusory Truth Effect (综合 7.72) — PROCEED
  2. IDEA-01: The Flipping Curve (综合 7.49) — PROCEED
  3. IDEA-02: Anchoring Strength Definition (综合 7.05) — PROCEED
  4. IDEA-03: Quality × Quantity Factorial (综合 6.69) — PROCEED
  5. IDEA-05: Mechanistic Anatomy (综合 6.44) — CAUTION
  6. IDEA-07: Dosage-Calibrated Steering (综合 5.75) — CAUTION
- PROCEED: 4 个 | CAUTION: 2 个 | ABANDON: 0 个
- **自动决策**: 对 top 2 ideas (IDEA-08, IDEA-01) 进行 Phase 4 深度精炼

## [2026-03-20] Phase 4 完成: Idea 精炼
- ⚠️ Codex MCP 不可用，审查由 Claude 执行（自评模式，threshold 降至 8）
- 将 IDEA-01 (Flipping Curve) + IDEA-08 (Illusory Truth) + IDEA-02 (Anchoring Strength) + IDEA-03 (Quality×Quantity) 组合为一篇论文
- 精炼 2 轮:
  - Round 1 (7.9/10 → REVISE): logprob 替代采样; "Why Sigmoid?" theory; Exp 4 降级
  - Round 2 (8.7/10 → REVISE): tiered R² fallback; multi-token 处理
  - Final (8.9/10 → READY)
- 论文标题: "The Flipping Curve: Dose-Response Dynamics of Context-Parametric Knowledge Conflicts in LLMs"
- **自动决策**: 进入 Phase 5（最终报告生成）

## idea-refine completed
- **Rounds**: 2 / 3 (MAX_ROUNDS)
- **Final score**: 8.9 / 10
- **Final verdict**: READY
- **Anchor status**: preserved
- **Focus status**: tight (3 核心实验围绕同一框架)
- **Modernity status**: appropriately frontier-aware
- **Skeleton status**: all steps covered
- **Key method upgrades**: logprob-based P(flip), tiered analysis strategy, "Why Sigmoid?" theory intuition
- **Remaining concerns**: 理论非严格证明; 闭源模型无法测试
- **Output files**:
  - Review summary: refine-logs/REVIEW_SUMMARY.md
  - Full report: refine-logs/REFINEMENT_REPORT.md
  - Final proposal: refine-logs/FINAL_PROPOSAL.md

