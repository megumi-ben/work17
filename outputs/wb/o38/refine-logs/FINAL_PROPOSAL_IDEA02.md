# Research Proposal: When Does Unlabeled Last-Layer Recalibration Help? An Impossibility Result and a Sharp Positive Boundary

## Problem Anchor
- **根本问题**: 无标注目标数据下，仅动最后层的校准是否一定有帮助？——根本极限是什么？
- **瓶颈**: UTS、entropy minimization 等被广泛使用但无人知道其根本极限
- **非目标**: 不提出新校准方法——提供限制定理 + 最小正结果
- **约束**: 理论论文, CPU 验证, ICML
- **成功条件**: 不可能性定理 + 匹配正结果 + 对现有方法的直接推论

## Method Thesis
没有结构假设，任何仅使用无标注目标 logits 的 post-hoc last-layer 校准算法都无法保证校准不退化。Label shift 是恢复可识别性的最小经典结构假设。

## Theorem 1 (不可能性 — 核心定理)
**设定**: 源域训练分类器 h_s 产生 logits l_s(z)。目标域仅有无标注 logits {l_i}_{i=1}^n ~ P_t(L)。任意 post-hoc 重校准算法 A: (无标注 logits, h_s) → h_A。

**声明**: 对任意算法 A，存在目标环境 (P_1, P_2) 使得:
- P_1(L) = P_2(L)（相同无标注 logit 边际）
- Brier_regret(h_A, P_1) + Brier_regret(h_A, P_2) ≥ c > 0

其中 Brier_regret = E[BS(h_A)] - E[BS(h_oracle)]。

**推论**: 无算法能同时在 P_1 和 P_2 上不退化。

**构造**: P_1, P_2 共享相同 logit 边际但具有不同的类条件 logit 分布——同一混合分布的不同 (π, P(L|Y)) 分解要求相反的校准修正。

**证明技术**: Le Cam 两点检验。

## Theorem 2 (正结果 — Label Shift 边界)
**设定**: 同 Theorem 1，但加 label shift: P_t(Z|Y) = P_s(Z|Y)。

**条件**: (i) 源域后验 q_s(y|z) 已校准 (ii) 混淆矩阵可逆

**声明**: π_t 可从无标注目标 logits 通过 ML/EM 识别，bias 修正 b' = b_s + log π_t - log π_s 达到 Brier 最优。

**推论**: Label shift 是恢复可识别性的最小经典结构假设。

## 对现有方法的推论
- **UTS**: 无 distribution-free 校准保证；Theorem 1 构造给出显式反例
- **Entropy minimization**: 在 P_1 vs P_2 歧义下可证明恶化校准
- **标量 Temperature Scaling**: 无法解决类特异性先验偏移（表达力限制）

## Evaluation Sketch
1. **合成实验**: logit 空间构造 P_1, P_2（高斯混合），运行 UTS/entropy-min，展示失败
2. **合成 label shift**: 同设定加 label shift 结构，展示 EM+bias 恢复
3. **CIFAR-10-C**: 控制 prior-resampling 创建精确 label shift；corruption types 做 violated assumption 案例
4. **指标**: Brier regret relative to oracle and source head
5. **Scale**: SMALL, CPU, 1 person-week

## Resource Estimate
- Scale: SMALL (1 person-week)
- Compute: LOW (CPU on cached logits + synthetic)
- Data: Available (合成 + CIFAR-C)
