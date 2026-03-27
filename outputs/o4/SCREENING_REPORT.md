# 筛选报告

**方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制
**会议**: ICML
**日期**: 2026-03-18
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对 6 个研究 idea 进行了三模块筛选：新颖性评估（Module A, GPT-5.4 交叉验证）、ICML 审稿模拟（Module B, 3 审稿人 + meta review）、战略匹配评估（Module C, 5 维度）。

**核心发现**：所有 idea 综合分落在 6.3-6.7 区间（PROCEED WITH CAUTION），反映了 ICML 的极高竞争标准。没有任何 idea 在当前描述下可以"稳中" ICML——每个都需要在精炼阶段补强特定弱点。

**最佳策略**：前 3 名 idea（Decision-Conformal Leaderboards、Hidden Heterogeneity、Regret-per-Dollar）在 ICML 审稿模拟中获得 Weak Accept 的 meta review，是最值得精炼的候选。特别地，IDEA-01 和 IDEA-03 有潜力合并为一篇更强的论文（"先证明旧方法不行，再提出新方法"的经典叙事结构）。

**意外发现**：新颖性最高的两个 idea（IDEA-04 和 IDEA-05，均 8/10）在 ICML 审稿模拟中表现最弱，因为 ICML 审稿人对理论深度的要求使得偏应用/诊断的工作处于不利地位。这提示这两个 idea 更适合 EMNLP 或 NeurIPS 投稿。

## 综合评分表

| Idea | 新颖性 (×0.25) | 会议 (×0.35) | 战略 (×0.20) | 可行性 (×0.20) | **综合分** | 建议 |
|------|----------------|--------------|--------------|----------------|------------|------|
| IDEA-01 Decision-Conformal | 7.0 (1.75) | 5.3 (1.86) | 7.6 (1.52) | 8.0 (1.60) | **6.7** | PROCEED WITH CAUTION |
| IDEA-04 Decompose-or-Escalate | 8.0 (2.00) | 4.3 (1.51) | 6.8 (1.36) | 9.0 (1.80) | **6.7** | PROCEED WITH CAUTION |
| IDEA-05 Attribution | 8.0 (2.00) | 4.3 (1.51) | 7.2 (1.44) | 8.0 (1.60) | **6.5** | PROCEED WITH CAUTION |
| IDEA-03 Heterogeneity | 6.0 (1.50) | 6.0 (2.10) | 7.2 (1.44) | 7.0 (1.40) | **6.4** | PROCEED WITH CAUTION |
| IDEA-06 Regret-per-Dollar | 6.5 (1.63) | 6.0 (2.10) | 6.8 (1.36) | 6.0 (1.20) | **6.3** | PROCEED WITH CAUTION |
| IDEA-10 JudgeUQ-Bench | 6.5 (1.63) | 5.7 (1.99) | 6.2 (1.24) | 7.0 (1.40) | **6.3** | PROCEED WITH CAUTION |

---

*完整的各 idea 三模块详细报告见 outputs/SCREENING_RANKED.md*
