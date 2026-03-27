# Refinement Report: IDEA-08

**Problem**: Anytime-Calibrated LLM Judges Under Prompt and Model Drift
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 8.0 / 10
**Final Verdict**: REVISE

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6.0              | 6.0                | 6.0                  | 7.0               | 6.0         | 6.0              | 5.0             | 6.1     | REVISE  |
| 2     | 8.0              | 8.0                | 8.0                  | 8.0               | 7.0         | 8.0              | 6.0             | 7.8     | REVISE  |
| 3     | 9.0              | 8.0                | 8.0                  | 8.0               | 6.0         | 8.0              | 8.0             | 8.0     | REVISE  |

## Round-by-Round Record

| Round | Main Concerns | Top-2 Issues | Changes | Result |
|-------|--------------|--------------|---------|--------|
| 1 | Mean residual 只抓 bias 不抓条件校准失效；贡献分散 | 监控目标过窄；贡献 sprawl | Witness-based e-process + 聚焦贡献 | 6.1→7.8 |
| 2 | Claim 范围需收窄；delay 需 minimax 下界 | Claim overclaim；理论太 standard | Partition-calibration claim + minimax delay theorem | 7.8→8.0 |
| 3 | 70B 模型与 single-GPU 约束冲突 | Feasibility mismatch | 改为 7B/8B 主实验 | 最终 8.0 |

## Method Evolution
1. **最重要简化**: 去掉 cross-judge disagreement 选择性标注（从核心贡献降为 appendix ablation）
2. **最重要机制升级**: mean residual → witness-based partition-calibration e-process
3. **最重要理论升级**: 加入 minimax detection delay lower bound，从"标准工具组合"升级为有独立理论贡献

## Remaining Weaknesses
1. Feasibility: 即使用 7B/8B，prompt perturbation 模拟 drift 的真实性仍可能被质疑
2. Theory: minimax lower bound 证明需要精确匹配 upper bound 的模型假设
3. Venue: 分数 8.0 但未达 9.0 门槛——理论新颖性仍是"应用统计"而非"基础统计"

## Next Steps
- 严格证明 Theorem 3 (minimax delay)
- 添加一个 synthetic controlled-drift 实验直接验证 delay theorem
- 写论文时严格使用 "partition-calibration" 术语，避免 overclaim
