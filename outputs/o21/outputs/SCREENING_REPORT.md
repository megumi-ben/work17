# Screening Report

**Direction**: 面向"过度思考"失效区间的测试时计算分配机制
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

对 6 个 ideas 进行了 ICML 三维筛选（新颖性验证 + 审稿人模拟 + 战略评估）。**1 个 idea 获 PROCEED 推荐，5 个获 PROCEED WITH CAUTION。**

最令人意外的结果是：**IDEA-05 (Verifier Collapse Maps) 以 7.2 分排名第一**——这个低风险诊断型论文获得了 Empiricist 审稿人的直接 Accept，因其实验设计最为清晰、可控性最强、迭代速度最快。相比之下，理论新颖性最高的 IDEA-04 (Phase Diagram, 8.5/10 novelty) 和上限最高的 IDEA-09 (Two-Axis Scaling Law) 因可行性和证据门槛的拖累分别排在第 2 和第 4 位。

GPT-5.4 模拟的 ICML 审稿委员会显示出明显的分歧模式：Theoretician 审稿人倾向于理论贡献强的 IDEA-04 和 IDEA-09（两者均获 Accept），但 Empiricist 和 Applied Researcher 对证据门槛更为严格。**无任何 idea 获得三位审稿人一致接收**——这反映了 ICML 25% 录取率的真实竞争强度。

推荐策略：(1) **IDEA-05 作为 quick win 立即启动**——1 周出核心结果；(2) **IDEA-04 或 IDEA-02 作为主攻方向精炼**——两者理论深度最高但需更多打磨。

详细的 per-idea 评估见下文。Per-idea 的 Module A/B/C 完整报告已包含在 `outputs/SCREENING_RANKED.md` 中。
