# Round 2 Refinement

## Problem Anchor
[Verbatim — unchanged]

## Anchor Check
- 原始 bottleneck: 从二元到连续的定量测量框架
- 修改后方法仍然解决该问题: 是
- 拒绝的建议: "同步记录内部激活"降级为 optional supplementary (不增加核心论文复杂度)

## Top-2 Issues

### Issue 1: Fallback plan 不够强
- 如果 R² < 0.85 怎么办？需要明确的 graceful degradation 策略
- Fix: 添加 tiered analysis strategy

### Issue 2: Multi-token 答案处理
- 许多事实的答案是多 token 的（如 "New York City"）
- Fix: 明确 first-diverging-token + full-sequence logprob 两种方法

## Changes Made

### 1. Tiered Analysis Strategy（应对 R² 不足）
如果 Hill 方程 R² < 0.85:
- Tier 1 (R² > 0.70): 报告 Hill 拟合但标注 "moderate fit"，补充分段线性拟合作为替代，仍提取翻转点（分段线性的交叉点）
- Tier 2 (R² ∈ [0.50, 0.70]): 放弃 Hill 方程的全局拟合，改用非参数方法（isotonic regression）报告翻转曲线形状
- Tier 3 (R² < 0.50): 报告翻转概率的 raw dose-response data + non-parametric trend test (Jonckheere-Terpstra)
- **核心论证**: 即使 Hill 方程不完美拟合，"翻转概率随剂量单调递增"本身就是有价值的经验发现；ED50 可以用非参数方法（线性插值到 50% 翻转概率处）替代 Hill 拟合提取。

### 2. Multi-token 答案处理
- **主方法**: First-diverging-token logprob——找到参数答案和反事实答案的第一个不同 token，比较该位置的 logprob
- **验证方法**: Full-sequence logprob——计算完整答案序列的 log-probability sum，比较 P(A_p) vs P(A_c)
- **兜底**: 如果答案共享长前缀导致 first-diverging token 太靠后，使用 mean logprob of all answer tokens
- **数据准备**: 在构造数据时偏好 single-token 或 short-token 答案的事实（如国家首都、元素符号等），确保 >80% 的事实有 ≤3 token 答案
