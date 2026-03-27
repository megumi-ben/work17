# Research Proposal: Anytime-Calibrated LLM Judges Under Prompt and Model Drift

## Problem Anchor
- **核心问题**: LLM Judge 的校准在 prompt 或底层模型更新后会突然失效，而现有方法只提供静态校准，无法检测也无法自适应地修复。
- **必须解决的瓶颈**: 缺乏在线校准监控机制——当 API 提供商静默更新模型时，校准过期的 Judge 会产生系统性偏差，但使用者完全不知道。
- **Non-goals**: (1) 不提出新的校准方法本身；(2) 不改进 Judge 准确率；(3) 不做通用的分布偏移检测。
- **Constraints**: ICML；需理论保证（anytime validity）；公开数据 + 真实模型更新日志；单 GPU；4-6 person-weeks。
- **成功条件**: 在真实模型更新事件上，方法以低 false alarm 检测校准失效，触发重校准后恢复 validity，且金丝雀标签消耗远低于定期重标注方案。

## Skeleton
- **State A**: 校准是一次性离线过程，模型更新后靠定期重校准。
- **State B**: e-process 在线监控 + 无标签预警 + 稀疏重校准，anytime-valid 且标签高效。
- **Path**: 静态校准脆弱 → e-process 漂移检测 → 无标签预筛 → 稀疏重校准 validity → 真实更新序列实证

## Technical Gap

Meta FAIR (2025) 训练线性探针在 Judge 隐状态上提供校准的不确定性估计，但探针参数是静态的。当 GPT-4o 在 2025 年 2 月静默更新后，报道显示 drift score 飙升至 0.8+，此前校准的探针/阈值全部失效。

**朴素修复（定期重标注）的缺陷**: (1) 漂移是突发的而非均匀的——固定间隔要么太频繁浪费标签，要么太稀疏留下不受保护的窗口；(2) 没有理论保证——何时重校准、重校准后 validity 是否仍然成立，完全没有形式化。

**最小充分干预**: 在校准残差序列上维护一个 e-process（testing-by-betting 框架），它提供 anytime-valid 的非平稳性检测。当 e-value 超过阈值时触发重校准，重校准后重启 e-process。关键理论洞见：通过 Ville's inequality，此方案在任意停止时刻都控制 false alarm 率。

## Method Thesis
我们提出 CalibWatch：一个在线监控框架，在 LLM Judge 的校准残差上维护 e-process，以 anytime-valid 的方式检测校准漂移，并在检测时触发标签高效的稀疏重校准。

## Contribution Focus
- **Dominant**: e-process 校准监控 + 检测触发的稀疏重校准（anytime false alarm 控制定理）
- **Supporting**: 无标签预警信号（cross-judge disagreement spike）降低检测延迟
- **Non-contributions**: 不提出新校准方法；不做通用 OOD 检测

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 任何现有 LLM Judge + 任何现有校准方法（Platt scaling, isotonic regression, conformal）
- **New**: (1) e-process 校准监控器；(2) 无标签预警触发器
- **Excluded**: 在线学习/持续训练 Judge；自适应校准参数的梯度更新

### System Overview

```
[Stage 1: 初始校准]
校准集 D_cal (200 条人工标注) → 校准器 g: Judge_score → P(correct)
  ↓
[Stage 2: 在线部署]
每个新样本 x_t:
  → Judge 输出 score_t, 校准后置信度 p_t = g(score_t)
  → 无标签预警: 用第二个 Judge 检查 disagreement_t
  → 如果 disagreement_t 超阈值 → 请求金丝雀标签 y_t
  → 如果获得标签: 计算校准残差 r_t = y_t - p_t
  → 更新 e-process: E_t = E_{t-1} · (1 + λ · r_t)
  ↓
[Stage 3: 漂移检测 + 重校准]
  → 如果 E_t ≥ 1/α → 漂移检测！
  → 触发重校准: 用最近 N 个金丝雀标签重新拟合 g
  → 重启 e-process: E_t → 1
  ↓
[Loop: 返回 Stage 2]
```

### Core Mechanism: E-Process 校准监控器

**输入**: 校准后置信度 p_t = g(score_t)，金丝雀标签 y_t（仅在预警触发时获取）

**校准残差**: r_t = y_t - p_t。在完美校准下，E[r_t | p_t] = 0。

**E-process 构造**: 采用 testing-by-betting 框架 (Ramdas et al., 2023):
$$E_t = \prod_{i=1}^{t} (1 + \lambda_i \cdot r_i)$$

其中 λ_i ∈ [-1/(1-p_i), 1/p_i] 是可预测的赌注大小，由 ONS (Online Newton Step) 策略自适应选择以最大化 e-process 增长率。

**Anytime validity**: 由 Ville's inequality 保证——对于任意（可能是数据依赖的）停止时刻 τ：
$$P(\exists t: E_t \geq 1/\alpha) \leq \alpha$$

在零假设（校准完好）下，false alarm 概率始终 ≤ α。

**漂移检测**: 当 E_t ≥ 1/α 时宣布漂移。

**重校准后重启**: 重校准后将 E_t 重置为 1，开始新的监控周期。通过 Bonferroni/union bound 或可刷新 e-process (refreshed e-processes, Howard et al. 2021) 在多次重校准后仍控制总 false alarm。

### Supporting: 无标签预警

**目标**: 减少金丝雀标签的请求频率。大部分时间校准是好的，不需要标签。

**机制**: 对每个样本用一个廉价的第二 Judge（如 Llama-3-8B）给出评分 score'_t。计算 disagreement_t = |score_t - score'_t|。

**触发规则**: 仅当 disagreement_t > θ（或滑动窗口内 disagreement 均值超阈值）时请求金丝雀标签。

**理论影响**: 预警器不影响 e-process 的 anytime validity——它只控制何时获取观测，不影响观测的统计性质。条件是预警触发器必须只依赖于 t 时刻之前的信息（可预测性），这在我们的设计中自然满足。

### Modern Primitive Usage
- **LLM 角色**: (1) 主 Judge 作为被监控的黑盒 oracle；(2) 辅助 Judge 作为无标签预警信号源
- **为何不用 RL/在线学习**: e-process 是专门为 sequential testing 设计的工具，比 RL 更自然且有严格保证

### Failure Modes
- **False alarm 过多** → 调大 α 或使用更保守的 λ 策略 → 诊断：监控 alarm rate
- **Detection delay 过长** → 增加金丝雀标签采样率或降低预警阈值 θ → tradeoff 可调
- **重校准后校准集不够** → 维护滑动窗口的金丝雀标签池 → 最近 N 个标签用于重校准
- **多次重校准累积 false alarm** → 使用 refreshed e-processes 控制总 false alarm

### Novelty Argument
- **vs Meta FAIR probes (2025)**: 静态校准 vs 在线 anytime-valid 监控
- **vs 通用 concept drift detection**: 专门为校准残差设计的 e-process，而非通用分布偏移检测；结合 LLM-native 无标签预警
- **vs 定期重校准**: 数据驱动的触发 vs 固定间隔；有 false alarm 控制保证

## Evaluation Sketch
- **数据**: 构建"模型更新序列"——收集同一 benchmark（如 MT-Bench）在 GPT-4 不同版本（gpt-4-0613, gpt-4-turbo, gpt-4o, gpt-4o-2024-08-06）上的 Judge 输出，模拟真实的版本迁移
- **对比**: (1) 无监控（静态校准不更新）；(2) 定期重校准（每 K 个样本）；(3) 滑动窗口 ECE 监控；(4) CalibWatch (our)
- **指标**: 检测延迟（samples to detection）；金丝雀标签消耗（total labels used）；post-drift 校准误差（ECE after detection + recalibration）；false alarm 率
- **成功**: 在多个版本切换点上，CalibWatch 比定期方案消耗 50%+ 更少标签且检测延迟 < 50 samples
- **失败**: 如果 GPT-4 版本间差异太小以至于不需要重校准（这本身是有价值的负面结果）

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW (单 GPU，主要是 API 调用)
- **Data**: MT-Bench (公开) + 多版本 GPT-4 API 调用 + ~200 条初始标注 + 少量金丝雀标签
