# Refinement Report

**问题**: 训练时有害样本在线抑制的因子化 Benchmark
**初始方案**: 5 种 harm 类型 × 全 Cartesian product × 7 baselines
**日期**: 2026-03-19
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 7.5 / 10
**最终裁决**: REVISE

## Problem Anchor
- Bottom-line problem: 缺少统一可分解 benchmark 系统评测在线有害样本抑制方法
- Must-solve bottleneck: 无法公平对比不同在线抑制方法
- Non-goals: 不提出新方法；不做 LLM 安全评测
- Success: 量化排名何时稳定/不稳定；揭示隐藏失败模式；低门槛复用

## Skeleton
State A: 在线抑制方法用噪声标签实验评测，排名稳定
State B: 排名在不同 harm 类型下不稳定；需因子化 benchmark
Path: 类型异质性 → 评测不足 → 因子化生成器 → 统一协议 → 实证翻转

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 4                  | 6                    | 6                 | 4           | 5                | 5               | 5.2     | REVISE  |
| 2     | 8                | 6                  | 8                    | 7                 | 5           | 6                | 7               | 6.9     | REVISE  |
| 3     | 8                | 7                  | 8                    | 7                 | 8           | 6                | 7               | 7.5     | REVISE  |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues Targeted | What Was Changed | Result |
|-------|-------------------------|-----------------------|------------------|--------|
| 1 | Scope drift (H3/H5); generators 不精确; 贡献不聚焦; Cartesian infeasible | (1) H3/H5 scope drift (2) Generator 精确度 | 砍掉 H3/H5; 精确化 H1/H2/H4 定义; 缩减 Cartesian; 单一 headline claim | 大幅改善 |
| 2 | H4 model-dependent; temporal 未操作化; HDR 不可比; run-count 不一致 | (1) H4 fairness (2) HDR normalization | 固定代理模型; 匹配累积暴露; AUROC-H 替代 HDR; 锁定 run count | 协议基本可行 |
| 3 | Track B 太小; AUROC-H 不够 method-faithful; temporal 需锁定实现; novelty wording | (1) Track B ranking (2) AUROC-H proxy issue | Track B 改为 pairwise; method-native suppression score; temporal 锁定重放机制 | 7.5/10 |

## Method Evolution Highlights
1. **最重要的简化**: 从 5 类 harm × 全 Cartesian → 3 类 sample-local harm × valid-cell matrix (24 cells)
2. **最重要的协议升级**: H4 从 model-dependent PGD → 固定代理模型预计算; temporal 从标签 → 匹配累积暴露的精确调度
3. **最重要的指标改进**: HDR → method-native suppression score AUROC; Track B 从 ranking → pairwise comparison

## Remaining Weaknesses
- Validation Focus 仍为 6/10 — Track B 只有 2 方法，pairwise 比较信息量有限
- 总体 7.5/10 未达 9/10 阈值，但已为可执行的 ICML benchmark paper
- Clothing1M sanity check 的解释力有限
- "首个在线抑制 benchmark" 的 first claim 需要更严格的文献验证

## 输出文件
- 最终提案: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md
- 本报告: refine-logs/REFINEMENT_REPORT.md

## Next Steps
- REVISE 裁决：最佳可用版本已保存。后续 `/idea-refine` 可针对 Track B 扩展和 AUROC-H 定义进一步改进
- 可直接进入实验规划阶段
