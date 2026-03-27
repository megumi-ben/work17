# Research Proposal: Adapt or Abstain — Counterfactual Update Scoring for Selective TTA

## Problem Anchor
- **底层问题**: 现有 TTA selectivity (EATA/SAR) 用启发式熵/梯度阈值过滤样本，但从不估计特定更新是否有帮助。无框架包含弃权。
- **必须解决**: 原则性的逐样本 value-of-update 估计器 + adapt/skip/abstain 决策规则。
- **非目标**: 不改进特定 TTA 方法；不构建新适应算法。
- **约束**: 单 GPU; ICML; 无标签。
- **成功条件**: CUS 引导的选择性 TTA 在固定覆盖率下达到比 always-adapt 和启发式选择更低的 selective risk。

## Contribution Stack
1. **主贡献**: Counterfactual Update Score (CUS) — shadow-probe 适应更新，测量 logit-margin 改善，决定 adapt/skip/abstain
2. **辅贡献**: 在 margin 条件和有界 proxy 误差下的 per-step excess-risk bound
3. **评估**: Risk-coverage, covered-ECE, oracle-gap 分析

## Core Mechanism

### CUS Estimator
对样本 x，模型 θ:
1. Shadow probe: θ' = θ - η∇_θ H(f_θ(x))
2. CUS(x) = margin(f_{θ'}(x)) - margin(f_θ(x))
3. Rollback θ'
4. 决策: CUS > δ → ADAPT; CUS ∈ [-δ,δ] → SKIP; CUS < -δ 且 margin < m_low → ABSTAIN

明确声明: 这是一个 myopic controller。stream-level 效果通过实验展示，不通过理论声明。

### Per-Step Excess Risk Theorem
π_CUS 为 CUS 策略，π* 为 per-step oracle（当前模型状态下知道真标签）。
若 |CUS(x) - CUS*(x)| ≤ ε 且 margin condition 成立:
SR(π_CUS) ≤ SR(π*) + O(ε/δ) 在固定覆盖率下。

## Evaluation
- **Backend**: ResNet-50-BN + TENT (主); ViT-B/16 + prompt/LN (辅)
- **Streams**: ImageNet-C i.i.d., ImageNet-C continual non-i.i.d., open-set 20% OOD
- **Baselines**: Always-adapt (TENT/SAR/EATA), EATA filter, DeYO, Δentropy threshold, Δmargin threshold, oracle
- **Metrics**: SR@coverage, covered ECE, AURC, cumulative stream risk, oracle gap, CUS-oracle correlation
- **规模**: MEDIUM (5 周), LOW compute
