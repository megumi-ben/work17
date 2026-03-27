# 筛选报告

**方向**: 偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）
**目标会议**: ICML
**日期**: 2026-03-18
**筛选 ideas 数量**: 10
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

本轮筛选对 10 个 ideas 进行了三模块评估：新颖性验证（Module A, 通过 GPT-5.4 交叉检验）、ICML 审稿人模拟（Module B, 3 位审稿人+Meta Review）、战略适配评估（Module C, 5 维度）。

**结果总结**:
- **PROCEED (≥7.0)**: 2 个 — IDEA-05 (DPO Without Shortcut Gradients, 7.3) 和 IDEA-01 (Nullspace Preference Learning, 7.0)
- **PROCEED WITH CAUTION (5.0-6.9)**: 6 个 — IDEA-07, IDEA-10, IDEA-03, IDEA-08, IDEA-02, IDEA-04
- **ABANDON (<5.0)**: 2 个 — IDEA-09 (4.7) 和 IDEA-06 (4.1)

**关键发现**:
1. **IDEA-05 是最佳选择**：DPO 是当前最广泛使用的对齐方法，将捷径消融从 RM 端转移到策略端是真正的视角创新。ICML R1 和 R3 均给出 Accept，Meta Review Accept。
2. **IDEA-01 紧随其后**：训练时零空间约束 vs 事后消融的对比提供了清晰的科学问题。R3 给出 Accept，理论贡献被认可。
3. **IDEA-07 (Erasure Frontier) 是最高理论价值选项**：R3 给出 Strong Accept（唯一获此评价的 idea），但可行性是瓶颈（MI 估计困难）。
4. **IDEA-06 新颖性被 Factored Causal Representation 严重压缩**，GPT-5.4 给出仅 3/10 新颖性分，Meta Review Reject。
5. 审稿人分歧最大的是 IDEA-07（R3 Strong Accept vs R2 Weak Reject）和 IDEA-08（R1 Accept vs R3 Reject），反映了 ICML 对理论 vs 实证贡献的内在张力。

详细的逐 idea 报告请见 `outputs/SCREENING_RANKED.md`。
