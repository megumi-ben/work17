# Round 2 Review (Claude 自评模式)

## 修改摘要
1. 翻转概率改为 logprob-based 主指标 + 采样验证
2. Bootstrap CI for Hill 参数
3. Exp 4 降级至 appendix
4. 新增 "Why Sigmoid?" 理论 intuition
5. 探针 5-fold CV + L2 + Platt scaling

## 7 维度评分

1. **Problem Fidelity (15%)**: 9/10 — 不变。Anchor preserved。

2. **Method Specificity (25%)**: 9/10 — 显著提升。logprob 方法具体到 constrained decoding + first diverging token；bootstrap 1000 iterations；探针 5-fold CV + Platt scaling。所有组件可直接实现。
   - 剩余小问题：constrained decoding 对 multi-token 答案的处理需更多 edge case 讨论

3. **Contribution Quality (25%)**: 9/10 — Exp 4 降级后，主文聚焦 3 个紧密关联的实验。贡献层次清晰：Exp 1 是核心，Exp 2 是惊人发现，Exp 3 是预测能力。无 contribution sprawl。

4. **Frontier Leverage (15%)**: 8/10 — logprob 分析是 foundation-model-native 的优雅方法。"Why Sigmoid?" section 从 attention 机制给出 intuition 很好。
   - 可进一步利用：constrained decoding / logprob 分析与 TransformerLens 的内部激活追踪可以结合——在 Exp 1 中同步记录 context head / memory head 的激活（为后续论文铺路，但不增加当前论文负担）

5. **Feasibility (10%)**: 9/10 — 所有组件可实现。logprob 方法反而减少了计算成本（单次前向传播 vs 10 次采样）。

6. **Validation Focus (5%)**: 9/10 — 3 个实验 + appendix 扩展，紧凑且充分。AIC 模型比较是好的实践。

7. **Venue Readiness (5%)**: 8/10 — "Why Sigmoid?" intuition 加强了理论深度。ICML 审稿人应该满意。
   - 剩余风险：如果 Hill 方程拟合 R² 不高（比如 R²=0.7），论文的核心 claim 会受质疑——需要在 evaluation sketch 中明确 fallback plan（替代模型 + 仍有价值的 argument）

## OVERALL SCORE: 8.7/10

## Verdict: REVISE (接近 READY，差 0.3)

## Drift Warning: NONE

## Simplification Opportunities
1. NONE — 已经足够精简

## Modernization Opportunities
1. 在 Exp 1 中可选地同步记录内部激活（不作为当前贡献，仅作为 supplementary data release）— MINOR

## Action Items (by priority)
1. **IMPORTANT**: 加强 fallback plan——如果 R² 不够高，明确替代分析策略和为什么仍有价值
2. **MINOR**: Multi-token 答案的 constrained decoding edge case
3. **MINOR**: 可选的内部激活记录（for supplementary）
