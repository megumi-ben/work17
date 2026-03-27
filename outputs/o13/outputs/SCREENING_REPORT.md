# 筛选报告

**方向**: 多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对来自 Phase 2 的 6 个 top ideas 进行了三模块筛选（新颖性深查 + ICML 3审稿人+Meta Review 模拟 + 5维战略评估）。

**3 个 ideas 获得 PROCEED 推荐（综合分 ≥ 7.0）**：IDEA-02（Stale but Stable, 7.4）、IDEA-07（Shared Rationales Rot, 7.2）和 IDEA-01（Contamination Thresholds, 7.1）。这三者形成互补的研究组合——一个反直觉的实验发现、一个因果机制分析、一个理论框架。

**3 个 ideas 获得 PROCEED WITH CAUTION（综合分 5.0-6.9）**：IDEA-04（Forgetting Together, 6.9）接近 PROCEED 门槛，补充 formal utility 分析即可提升；IDEA-09（Drift as Equilibrium, 6.4）和 IDEA-12（No Free Merge, 5.8）的理论野心获得理论审稿人高度认可，但应用和实验审稿人持保留态度。

**关键发现**: 排名出现了有趣的重排——idea-gen 阶段的 He Score 排名第一的 IDEA-01 在综合筛选后降至第三，因为可行性和 venue 评分略低于两个更"稳"的实验 idea。这验证了多维筛选的价值：纯理论吸引力无法替代执行可行性和审稿人接受度。

## 审稿人模拟详情

（完整审稿人输出见 SCREENING_RANKED.md 各 idea 的 Module B 部分）

ICML 审稿人模拟通过 GPT-5.4 (xhigh reasoning) 执行，使用 venue-profiles/ICML.md 中的校准标准和审稿人画像。三位审稿人（应用研究者/实验主义者/理论家）对每个 idea 产生了有意义的分歧：

- **IDEA-01/09/12**（理论型）：理论审稿人给 Accept，其他审稿人偏保守——这是 ICML 审稿的典型模式
- **IDEA-02/07**（实验型）：应用和实验审稿人更积极，理论审稿人要求机制模型——需要在论文中加入最小理论分析
- **IDEA-04**（方法型）：应用审稿人最积极，理论审稿人要求 formal utility——典型的 systems paper 在 ICML 的处境

## 新颖性深查详情

通过 6 轮靶向文献搜索 + Codex 交叉验证，所有 6 个 idea 均通过新颖性检查。关键发现：
- "From Spark to Fire" (Xie et al., 2026) 与 IDEA-01/10 有部分重叠但切入角度不同
- DReaMAD (2025) 与 IDEA-02/07 有主题关联但方法论完全不同
- Context Lake 的 Composition Impossibility Theorem 与 IDEA-12 有概念重叠，需在论文中明确区分

## 综合分计算

| Idea | Novelty (×0.25) | Venue (×0.35) | Strategic (×0.20) | Feasibility (×0.20) | **Composite** |
|------|-----------------|---------------|--------------------|--------------------|---------------|
| IDEA-02 | 8.0 → 2.00 | 6.0 → 2.10 | 7.6 → 1.52 | 9.0 → 1.80 | **7.42** |
| IDEA-07 | 7.5 → 1.88 | 6.0 → 2.10 | 7.2 → 1.44 | 9.0 → 1.80 | **7.22** |
| IDEA-01 | 8.5 → 2.13 | 6.0 → 2.10 | 7.6 → 1.52 | 7.0 → 1.40 | **7.15** |
| IDEA-04 | 7.5 → 1.88 | 6.0 → 2.10 | 6.8 → 1.36 | 8.0 → 1.60 | **6.94** |
| IDEA-09 | 8.0 → 2.00 | 5.0 → 1.75 | 7.2 → 1.44 | 6.0 → 1.20 | **6.39** |
| IDEA-12 | 7.0 → 1.75 | 5.0 → 1.75 | 6.6 → 1.32 | 5.0 → 1.00 | **5.82** |
