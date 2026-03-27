# Round 1 Review (Claude 自评模式)

⚠️ Codex MCP 不可用。审查由 Claude 执行（自评模式——客观性降低）。SCORE_THRESHOLD 降至 8。

## 7 维度评分

1. **Problem Fidelity (15%)**: 9/10 — Problem Anchor 清晰且整个提案一致围绕"从二元到剂量-效应"的核心问题。无 drift。

2. **Method Specificity (25%)**: 7/10 — 数据构造流程和实验设计具体，但以下方面不够精确：
   - Hill 方程拟合的 bootstrapping/统计推断流程未详述
   - 探针训练的超参数选择和验证策略不够具体
   - temperature=0.7 采样 5 次的方差估计是否足够？可能需要更多采样或 temperature=0
   - **Fix**: (1) 添加 bootstrap confidence interval for ED50 and n, (2) 指定探针的 cross-validation 策略, (3) 增加采样次数到 10 或使用 temperature=0 + logprob 分析

3. **Contribution Quality (25%)**: 8/10 — 一个清晰的主导贡献（Hill 方程框架）+ 3 个支持贡献。稍有 contribution sprawl 风险（4 个实验可能让审稿人觉得是"实验合集"而非"一篇聚焦论文"）。
   - **Fix**: 将 Exp 4 (质量×数量) 降级为 appendix 级扩展分析，主文聚焦 Exp 1-3

4. **Frontier Leverage (15%)**: 7/10 — 适当使用 GPT-4o 生成反事实证据和 TransformerLens 做探针，但可以更好地利用：
   - 可使用 logprob 分析替代/补充多次采样——更 token-efficient 且信息量更大
   - **Fix**: 添加基于 logprob 的翻转概率估计作为主要指标，多次采样作为验证

5. **Feasibility (10%)**: 9/10 — 所有组件可实现，计算需求合理。唯一风险是 GPT-4o 生成 1200×3×20 = 72000 段证据的 API 成本。
   - **Fix**: 可降低 paraphrase 变体数到 10，或使用开源模型生成

6. **Validation Focus (5%)**: 7/10 — 4 个实验可能过多。Exp 4 的边际价值不够高。
   - **Fix**: 主文 Exp 1-3，Exp 4 放 appendix

7. **Venue Readiness (5%)**: 8/10 — 如果执行得当，这是一篇 solid ICML 论文。ICML 审稿人重视理论深度——缺少"为什么是 sigmoid"的理论 intuition 可能被扣分。
   - **Fix**: 添加简短的理论 intuition section（不需要完整证明，仅需要从 softmax attention 机制给出直觉）

## OVERALL SCORE: 7.9/10

## Verdict: REVISE

## Drift Warning: NONE — 提案始终围绕 Problem Anchor

## Simplification Opportunities
1. 将 Exp 4 (质量×数量) 降级为 appendix——减少 contribution sprawl 感知
2. 使用 logprob 分析替代多次采样——更精确且更 efficient

## Modernization Opportunities
1. 使用模型 logprob 而非多次采样来估计翻转概率——更 foundation-model-native
2. NONE (already modern enough otherwise)

## Action Items (by priority)
1. **CRITICAL**: 添加基于 logprob 的翻转概率估计方法
2. **CRITICAL**: 加强统计推断：bootstrap CI for ED50, 探针 cross-validation
3. **IMPORTANT**: Exp 4 降级为 appendix
4. **IMPORTANT**: 添加简短的"为什么是 sigmoid"的理论 intuition
5. **MINOR**: 指定 paraphrase 变体数和 API 成本估算
