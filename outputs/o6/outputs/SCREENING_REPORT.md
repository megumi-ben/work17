# Screening Report

**Direction**: 机器遗忘中的"低成本遗忘质量评估"（Cheap Diagnostics for Machine Unlearning）
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

对6个候选 idea 进行了三模块深度筛选（新颖性评估 + ICML 审稿人模拟 + 战略匹配度评估），最终**2个 idea 获得 PROCEED 推荐，3个 PROCEED WITH CAUTION，1个 ABANDON**。

**最重要的发现**：IDEA-04（Counterfactual Basin Stability）在初筛中排名第一，但深度新颖性检查揭示其与 benign relearning attack 文献（ICLR 2025, ICML 2025, ICLR 2026）重叠 80-90%，从 top-1 直接跌至 ABANDON。这验证了深度筛选的必要性。

**PROCEED 的两个 idea 代表了互补策略**：
- **IDEA-09 (Minimax Proxy Certificates)** 是高风险高回报的理论突破路线，获得理论审稿人 Strong Accept，有 Best Paper 潜力
- **IDEA-06 (The Metric Jury)** 是低风险稳健贡献路线，实验审稿人给出 Accept，是社区基础设施级贡献

建议优先精炼这两个 idea（分别代表理论和实证路线），可根据团队能力和风险偏好选择主攻方向。

## Per-Idea Composite Scores

| Idea | Novelty (×0.25) | Venue (×0.35) | Strategic (×0.20) | Feasibility (×0.20) | **Composite** | Recommendation |
|------|-----------------|---------------|-------------------|---------------------|---------------|----------------|
| IDEA-09 | 7.0 → 1.75 | 8.0 → 2.80 | 7.0 → 1.40 | 6.0 → 1.20 | **7.2** | PROCEED |
| IDEA-06 | 7.0 → 1.75 | 6.7 → 2.35 | 7.4 → 1.48 | 8.0 → 1.60 | **7.2** | PROCEED |
| IDEA-01 | 6.0 → 1.50 | 4.3 → 1.51 | 6.4 → 1.28 | 7.0 → 1.40 | **5.7** | CAUTION |
| IDEA-07 | 6.0 → 1.50 | 4.0 → 1.40 | 6.6 → 1.32 | 5.0 → 1.00 | **5.2** | CAUTION |
| IDEA-08 | 4.0 → 1.00 | 3.3 → 1.16 | 6.4 → 1.28 | 8.0 → 1.60 | **5.0** | CAUTION |
| IDEA-04 | 2.0 → 0.50 | 2.7 → 0.95 | 6.0 → 1.20 | 8.0 → 1.60 | **4.2** | ABANDON |

详细的 per-idea 分析请参见 `outputs/SCREENING_RANKED.md`。
