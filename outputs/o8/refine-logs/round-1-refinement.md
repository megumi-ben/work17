# Round 1 Refinement

## Problem Anchor
[Unchanged from round 0]
- Bottom-line problem: 无标签 TTA 方法缺乏校准改善的理论保证
- Must-solve bottleneck: 无标签 TTA 下校准改善是否在理论上可能？最弱假设是什么？
- Non-goals: 不提出新 TTA 算法；不追求 SOTA 准确率
- Constraints: ICML 理论贡献；2-3 人月
- Success condition: tight 不可能性定理 + 可行假设下正面结果 + benchmark 验证

## Anchor Check
- 原始瓶颈：无标签 TTA 校准可行性的理论边界
- 修订后方法是否仍解决它：是——更聚焦于可识别性边界
- 拒绝的审稿人建议：不加伪标签/一致性损失等经验模块

## Top-2 Issues Diagnosed

### Issue 1: 正面结果的假设不产生可识别性
- Reader experience: 读者看到 Monotone Score-Error Transport 后会问"但你怎么从无标签数据验证这个假设？"——该假设涉及误差率，而误差率需要标签
- Hostile reviewer critique: "Definition 1 假设了关于误差率的性质，而你的观测模型只有无标签数据。这个 escape hatch 是循环论证。"
- Structural impact: Skeleton Step 4（逃逸假设）完全断裂

### Issue 2: 贡献过多过散
- Reader experience: 读者在不可能性定理后期待一个干净的正面结果，却看到 5 个不同的 claim 和一个算法
- Hostile reviewer critique: "这篇论文是不可能性定理、最弱假设、有限样本界、算法、还是经验解释？选一个。"
- Structural impact: Skeleton Step 5 膨胀

## Changes Made

### 1. 重建逃逸假设为可识别 shift family
- Reviewer said: 用可从可观测量识别的 shift family 替代 Monotone Score-Error Transport
- Action: 引入 **Label-Shift-with-Invariant-Likelihoods (LSIL)** 假设——P_t(X|Y) = P_s(X|Y) 但 P_t(Y) ≠ P_s(Y)。这是可从源域 class-conditional score densities + 目标域无标签 score histogram 识别的
- Reasoning: LSIL 下，目标域类先验可通过 EM / BBSE 估计，进而校准偏差可计算
- Impact: Step 4 重建在坚实的可识别性基础上

### 2. 收窄为两个核心定理 + 一个推论
- Reviewer said: 选一个主贡献
- Action: 定理结构收窄为 Theorem 1 (不可能性) + Theorem 2 (LSIL 下有限样本校准界)。CalSort 降级为推论中的 constructive procedure。Tightness 降为 Remark。DEC/EATA-C 回顾性解释移至实验讨论
- Reasoning: 两定理足以讲完整故事
- Impact: 论文从"5 篇论文"变为"1 个 boundary + 1 个 escape"的干净结构

### 3. 锁定单一度量
- Reviewer said: 不要同时处理 ECE, classwise, Brier
- Action: 主定理基于 proper scoring rule (Brier score 的 calibration 分量 = reliability)。ECE 作为推论
- Reasoning: Brier reliability 有解析性质，适合理论推导

## Revised Proposal

# Research Proposal: No Free Calibration at Test Time

## Problem Anchor
[同上]

## Skeleton (Revised)
- State A: 审稿人认为 TTA 校准是工程问题
- State B: 审稿人认识到无标签 TTA 校准改善存在信息论边界，但在 label shift 假设下可识别且可保证
- Path: 问题形式化 → 不可能性（minimax 不可区分性） → LSIL 逃逸假设（可识别性论证） → 有限样本校准界 → 实验验证

## Technical Gap
[同上，更聚焦] ACI 有保证但需标签。无人给出无标签 TTA 校准的可行性边界。

## Method Thesis
- One-sentence thesis: 无标签 TTA 下校准改善在一般漂移下不可能（Theorem 1），但在 label shift with invariant likelihoods 下可保证（Theorem 2），且界是 tight 的
- Dominant contribution: 校准改善的可识别性边界（impossibility + possibility 双面）
- Supporting contribution: LSIL 下的 constructive calibration procedure（作为 existence proof）

## Proposed Method

### Observation Model
- 源域：预训练模型 f，源域标注数据 D_s = {(x_i, y_i)} ~ P_s
- 目标域：无标签数据 X_t = {x_1,...,x_n} ~ P_t(X)
- 可观测量 O = {f(x) : x ∈ X_t} ∪ {源域统计量（class-conditional score densities, calibration curve）}
- 度量：Brier reliability (calibration component of Brier score)

### Theorem 1 (不可能性 — minimax formulation)
对任意预训练模型 f 和 TTA 算法 A：O → f'，
inf_A sup_{P_t: P_t(X)=Q} [Rel(f', P_t) - Rel(f, P_t)] ≥ 0

即：对任意固定无标签边际 Q，worst-case calibration change 是非负的（不能保证改善）。

证明策略：minimax 不可区分性论证。构造 P_t, P_t' 满足 P_t(X) = P_t'(X) = Q，但 Rel 在 f' 下一升一降。使用 Le Cam 引理给出定量不可区分界。

### Definition 1 (Label Shift with Invariant Likelihoods, LSIL)
P_t(X|Y=k) = P_s(X|Y=k) for all k, 但 P_t(Y) ≠ P_s(Y)。
即：类条件特征分布不变，仅类先验漂移。

可识别性论证：在 LSIL 下，P_t(Y) 可从源域 class-conditional score densities p_s(f(X)|Y=k) 和目标域 score histogram p_t(f(X)) 通过 BBSE/EM 一致估计。进而目标域 P_t(Y|f(X)) 可计算，Brier reliability 可评估和优化。

### Theorem 2 (LSIL 下有限样本校准界)
在 LSIL 假设下，设 π̂_t 为目标先验的 BBSE 估计，f' 为基于 π̂_t 的 Bayes-rule 校准模型：
|Rel(f', P_t) - Rel*(P_t)| ≤ O(K√(log K / n))
其中 K 为类数，n 为目标样本数，Rel* 为 LSIL 下最优校准。

推论 (Constructive Procedure): 用 BBSE 估计 π̂_t → 用 Bayes 规则将 f 的输出重校准为 P(Y|f(X), π̂_t) → 有限样本校准保证。

### Remark (Tightness)
Theorem 1 的 minimax 下界在没有 shift structure 时是 tight 的（即 LSIL 的"label shift only"约束是必要的类型）。

### Failure Modes
- LSIL 在 conditional shift 下失效 → 诊断：源域交叉验证测试 LSIL 是否成立
- BBSE 在类不平衡极端时不稳定 → 对策：正则化先验估计
- 定理过于显然 → 对策：用 Le Cam 量化界，不仅是"存在反例"

### Novelty Argument
- 与 ACI 的区别：ACI 有标签，本工作无标签
- 与 Ben-David 的区别：Ben-David 关注准确率，本工作关注校准
- 与 EATA-C/DEC 的区别：它们是经验方法，本工作给出理论可行性边界
- 与 LaSCal 的区别：LaSCal 在 label shift 下估计 cross-entropy 但不给 TTA 校准保证
- 核心创新：首个无标签 TTA 校准的 impossibility + possibility 双面理论

## Evaluation Sketch
- **验证**: (1) Synthetic: 构造 LSIL 和 non-LSIL 场景，验证 Theorem 1 和 2; (2) CIFAR-10-C 和 ImageNet-C: 测量 LSIL 经验成立率; (3) BBSE 重校准 vs DEC/EATA-C/Tent 的 ECE 对比（在 LSIL 成立的子集上）; (4) 在 non-LSIL 场景下展示 failure（验证 Theorem 1）
- **Key metric**: Brier reliability + ECE
- **Success**: LSIL 在 corruption shifts 中成立率 > 50%；理论界与经验一致
- **Failure**: LSIL 几乎不成立；理论界太松

## Resource Estimate
- Scale: MEDIUM (3-5 person-weeks)
- Compute: LOW (single GPU)
- Data: Available
