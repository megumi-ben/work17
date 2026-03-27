# Research Proposal: CalibWatch — Anytime-Valid Calibration Monitoring for LLM Judges Under Drift

## Problem Anchor
- **核心问题**: LLM Judge 校准在 prompt/模型更新后突然失效，缺乏在线监控机制。
- **必须解决的瓶颈**: API 静默更新后校准过期但使用者不知。
- **Non-goals**: 不提新校准方法、不改进 Judge 准确率。
- **Constraints**: ICML，需理论保证，可复现 benchmark，4-6 person-weeks。
- **成功条件**: 低 false alarm 检测校准失效，标签消耗远低于定期方案。

## Skeleton
- **State A**: 校准是一次性离线过程，模型更新后靠定期重校准。
- **State B**: Witness-based e-process 提供 anytime-valid 的 partition-calibration 失效检测，alpha-spending 支持无限次重校准，检测延迟 minimax optimal。
- **Path**: 静态校准脆弱 → witness-based e-process → alpha-spending restarts → minimax delay optimality → 可复现实证

## Method Thesis
CalibWatch 在 LLM Judge 校准残差上维护 witness-based e-process，以 anytime-valid 方式检测 partition-calibration 失效。通过 alpha-spending 支持无限次重校准。检测延迟 O(log(1/α)/ε²) 是 minimax optimal 的。

## Contribution Focus
- **Dominant**: Witness-based anytime calibration monitor + alpha-spending infinite restarts + minimax-optimal detection delay
- **Supporting**: Matched-budget empirical comparison on reproducible drift benchmarks
- **Non-contributions**: 不提新校准方法；不提选择性标注方法

## Method

### Setup
- q_t ∈ {0,1}: Judge 评判是否与 ground truth 一致
- g: isotonic regression calibrator, 在 D_cal (200 条) 上拟合
- p_t = g(score_t): 校准后置信度
- 金丝雀标签: i.i.d. Bernoulli 采样，概率 1/M

### Partition-Calibration Null
H_0: 对所有 j ∈ {1,...,K}, E[q_t - p_t | p_t ∈ B_j] = 0

### Witness-Based E-Process
对每个 bin j，仅在 p_t ∈ B_j 且获得标签时更新：
$$E_t^{(j)} = \prod_{i \leq t,\, \text{labeled},\, p_i \in B_j} (1 + \lambda_i^{(j)} \cdot (q_i - p_i))$$

λ 由 ONS 自适应选择（predictable, clipped to [−1/(1−p_i), 1/p_i]）。

Combined: E_t = max_j E_t^{(j)}.

### Theorem 1: Anytime False Alarm Control
P(∃t: E_t ≥ K/α | H_0) ≤ α.
证明: Ville's inequality per bin + union bound over K bins.

### Theorem 2: Alpha-Spending Infinite Restarts
第 m 次重启阈值 K/α_m，α_m = α·6/(π²m²)。总 false alarm ≤ Σα_m ≤ α。

### Theorem 3: Minimax Detection Delay
设 bin j 有 ε-miscalibration。任何 level-α anytime-valid test 的检测延迟 ≥ Ω(log(1/α)/ε²) 个标注样本。CalibWatch 达到此下界。

证明: 下界由 KL divergence + optional stopping 信息论极限推出；上界由 ONS regret bound 保证 e-process 最优增长率。

### Post-Detection Recalibration
触发后: (1) burst 采集 N=100 新标签; (2) 重新拟合 isotonic regression; (3) 重启 E^{(j)} = 1; (4) 更新 spending counter.

### Failure Modes
- False alarm 过多 → 调 α
- Detection delay 过长 → 增加标签率 1/M
- 重校准数据不足 → 维护滑动标签池

### Novelty Argument
- vs Meta FAIR (2025): 静态 vs 在线 anytime-valid
- vs 通用 drift detection: 专为 partition-calibration 设计的 witness e-process
- vs 定期重校准: 数据驱动触发 + false alarm 控制 + minimax optimal delay
- 理论钩子: minimax delay lower bound 将本文从"标准工具组合"提升为有独立理论贡献的工作

## Evaluation Sketch
- **Primary**: 强开源 7B/8B Judge (如 Llama-3-8B)，MT-Bench 上 system prompt perturbation 模拟 5 个 drift events
- **Supplementary**: GPT-4 多版本序列
- **Synthetic**: 注入已知 ε-miscalibration 直接验证 delay theorem
- **Baselines (同标签预算)**: 无监控; 定期重校准 (3 频率); sliding-window ECE; CUSUM
- **Metrics**: 检测延迟 (canary + stream), 总标签量, post-drift ECE, false alarm rate
- **Ablation**: K={2,4,8}, M={10,20,50}, α={0.01,0.05,0.10}

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: LOW (7B/8B 模型, 单 GPU)
- Data: MT-Bench (公开) + 200 初始标注 + 少量金丝雀标签
