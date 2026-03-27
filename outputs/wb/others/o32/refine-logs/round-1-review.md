# Round 1 Review (Claude Self-Review, 降低阈值至 8)

⚠️ Codex MCP 不可用。Review 由 Claude 自审完成。

## Scores

| Dimension | Score | Weight | Comment |
|-----------|-------|--------|---------|
| Problem Fidelity | 9/10 | 15% | Problem anchor 清晰，方法直接攻击预算效率+去偏两个核心问题 |
| Method Specificity | 7/10 | 25% | Debiased Copeland 算法具体，但 Step 4（disagreement 处理）中的后验概率计算不够精确；Theorem 证明策略描述偏 sketchy |
| Contribution Quality | 8/10 | 25% | 一个理论贡献（Debiased Copeland 最优性）+ 一个方法贡献（Debiased-Swiss），聚焦度好。但需确保 Theorem 2 的证明不是 trivial |
| Frontier Leverage | 7/10 | 15% | LLM judge 是天然的 foundation-model 应用场景，但论文没有利用 LLM 的任何特殊能力（如 in-context learning 去偏、self-consistency）。这是 intentional（黑盒使用），但可以更明确 |
| Feasibility | 9/10 | 10% | 理论部分沿用 P11 框架，实验部分使用公开数据和标准 API |
| Validation Focus | 7/10 | 5% | 仿真+真实实验都有，但缺少关键的 ablation: (a) 位置交换 vs 其他去偏方法; (b) Swiss 轮数 vs 效率曲线; (c) 非传递性程度对结果的影响 |
| Venue Readiness | 8/10 | 5% | ICML 2025 Spotlight (P01) 已证明非传递性是热门话题；本文提供理论保障是自然的下一步 |

**Overall Score**: 0.15×9 + 0.25×7 + 0.25×8 + 0.15×7 + 0.10×9 + 0.05×7 + 0.05×8 = 1.35 + 1.75 + 2.0 + 1.05 + 0.90 + 0.35 + 0.40 = **7.8/10**

**Verdict**: REVISE

## Drift Warning
NONE — 方法仍然直接攻击 anchored problem。

## Simplification Opportunities
1. 去掉 Phase 1 pilot round 中的 "δ̂ 估计" 步骤——位置交换本身就是去偏，不需要显式估计 δ。简化为：所有配对都做双向比较，直接用一致/不一致来决定 win/loss。
2. 去掉 "预算紧张时单向比较" 的规则——这引入了不必要的复杂性且破坏理论保障。

## Modernization Opportunities
NONE — 黑盒使用 LLM judge 是 intentional 且合理的。

## Action Items (by priority)

### CRITICAL
1. **Method Specificity**: 精确化 Debiased Copeland 的 disagreement 处理规则。当前 Step 4 使用 "后验概率" 不够具体。改为：disagreement 时判 tie（= 两方各得 0.5 分）。这更简单且有更清晰的理论分析路径。

### IMPORTANT
2. **Contribution Quality**: 加强 Theorem 2 的证明策略描述。需要明确：位置交换后的等价采样分布是什么？从 P_biased(i,j) = σ(s_i - s_j + δ) 和 P_biased(j,i) = σ(s_j - s_i + δ) 中，如何得到无偏估计？
3. **Validation Focus**: 加入 3 个关键 ablation: (a) Debiased Copeland vs Standard Copeland vs BT（聚合器对比）; (b) Swiss vs Random vs Round-Robin（赛制对比，固定聚合器）; (c) 非传递性程度 ε 的敏感性分析

### MINOR
4. **Frontier Leverage**: 明确说明为什么黑盒使用 LLM judge 是正确选择（vs 微调 judge 去偏），增强论文的方法论叙事
