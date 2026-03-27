# Research Proposal: Black-Box Verification of Machine Unlearning Has Fundamental Limits

## Problem Anchor
- **Bottom-line problem**: 现有机器遗忘质量评估指标（UA, MIA 等）仅依赖有限次黑盒查询，无法提供遗忘是否真正发生的可靠保证。
- **Must-solve bottleneck**: 黑盒验证方法在理论上是否存在根本性脆弱性？突破此限制需要什么最小额外信息？
- **Non-goals**: 不提出新 proxy 指标；不改进遗忘算法；不构建评测框架。
- **Constraints**: 理论贴近实际（LoRA/PEFT 模型）；白盒证书可算；ICML venue。
- **Success condition**: (1) 非平凡黑盒查询复杂度下界 (2) 具体白盒证书 (3) 实证验证。

## Skeleton
- **State A**: 审稿人认为遗忘验证的脆弱性是工程可修复的——更好的 MIA 变体或更多查询终将解决问题
- **State B**: 审稿人理解这是信息论壁垒（不是工程问题），并知道突破它的最小白盒接口
- **Path**: 形式化验证博弈 → LoRA 不可区分构造 → Q-query 下界 → Adapter Fisher subspace witness → 实证验证

## Contribution Focus
- **Dominant contribution**: LoRA 模型遗忘验证的信息论下界——Q-query adaptive 黑盒验证者对 shallow-masking 的检测误差 ≥ 1/2 - O(√(mQ/p))
- **Supporting contribution**: 针对 shallow-masking 的 adapter-space Fisher subspace discrepancy witness
- **Not claimed**: universal certificate; general deep-net theorem; new unlearning algorithm

## Formal Setup

**Model class**: Frozen backbone φ(·; θ_frozen) + LoRA adapter Δθ = BA, B ∈ R^{d×r}, A ∈ R^{r×d}. Total adapter parameter dimension p = 2drL (across L adapted layers).

**Unlearning target**: ε-approximate retraining equivalence: TV(p_M(·|x), p_{M_{-f}}(·|x)) ≤ ε.

**Query model**:
- 每次查询 x_i 返回 m-维响应 y_i（分类 logits: m=C; 语言 NLL: m=1）
- Transcript T_Q = {(x_i, y_i)}_{i=1}^Q, adaptive

**Verification game G(V, P, Q)**: 验证者 V 观察 T_Q，输出 ACCEPT/REJECT。提供者 P 控制 adapter 参数。

## Theorem 1: Black-Box Lower Bound

对于 LoRA 模型（adapter 参数维度 p），任意 Q-query adaptive 黑盒验证者 V：

$$\sup_{P \in \text{ShallowMask}} \Pr[V \text{ accepts non-}\varepsilon\text{-unlearned } M] \geq \frac{1}{2} - c\sqrt{\frac{mQ}{p}}$$

其中 m 为每次查询的输出维度，c 为常数。

**证明核心**: P_shallow 将 adapter 更新投影到 transcript Jacobian 的零空间（rank ≤ mQ），在 p - mQ 维正交补空间中保留 forget-set 信息。Le Cam 两点方法给出上述下界。

**实际含义**: Llama-3-8B LoRA rank-16, 32层: p ≈ 4M。Q=1000, m=1(NLL): 检测优势 ≈ √(1000/4M) ≈ 0.016。验证者近乎随机猜测。

## Theorem 2: Adapter Fisher Subspace Witness

针对 shallow-masking family（修改 adapter 但保持 backbone 不变）：

1. 计算 adapter-space 梯度: g(x) = ∇_{vec(BA)} ℓ(M, x)
2. 对 forget set S_f 和 control set S_c，通过 Hutchinson JVP 随机化 SVD 计算 rank-r' 梯度协方差子空间
3. Subspace discrepancy: δ = 1 - (1/r')·‖Û_f^T Û_c‖_F²
4. 若 δ > γ → 判定遗忘不完整

**为什么对 shallow masking 有效**: backbone 表征仍编码 D_f 信息时，∇_{LoRA} ℓ 在 D_f 上激活不同的 adapter 方向。shallow masking 无法在不同时移除信息的情况下消除此方向性签名。

**成本**: O(|S_f|·k) 次 adapter-space JVPs (k≈10-20)。|S_f|=100 时约 1000-2000 次 JVP。8B 模型单 GPU 数分钟可完成。

## Evaluation Plan
1. **Vision**: ResNet-18/CIFAR-10, gradient ascent + SCRUB, shallow-masking attack
2. **Language**: Llama-3-8B + LoRA rank-16, NPO on TOFU
3. **Baselines**: UA, MIA, query-optimized adaptive MIA
4. **Core plot**: 验证者准确率 vs Q (10→10000)，叠加理论下界曲线；Fisher witness 准确率显示为 Q-independent 水平线
5. **LoRA rank scaling**: r ∈ {4, 8, 16, 32, 64}，验证 √(mQ/p) 依赖关系
6. **Ablation**: subspace vs trace-only; sketch dimension k 灵敏度

## Resource Estimate
- Scale: MEDIUM (8-10 person-weeks)
- Compute: MEDIUM (1-2 A100)
- Data: Available (CIFAR-10, TOFU)

---

# Research Proposal: The Metric Jury — Oracle-Free Reliability Ranking for Unlearning Proxies

## Problem Anchor
- **Bottom-line problem**: 机器遗忘领域有 16+ 种评测指标，但没有人知道哪些可靠。现有元评估依赖重训练 oracle——本身就是要替代的东西。
- **Must-solve bottleneck**: 在没有重训练 oracle 的情况下，如何判断哪些指标是可靠的？
- **Non-goals**: 不提出新指标；不改进遗忘算法；不做遗忘方法比较。
- **Constraints**: 无需 oracle/shadow model；结论跨设定稳定；ICML venue。
- **Success condition**: (1) 形式化 oracle-free 可靠性判据 (2) 一致指标排名 (3) 排名具预测迁移能力。

## Skeleton
- **State A**: 审稿人认为评估指标可靠性必须依赖重训练 oracle
- **State B**: 通过偏序公理约束（单调一致性 + nuisance 不变性 + 负控制验证）无需 oracle 即可排名指标可靠性
- **Path**: 定义可靠性公理 → 设计受控干预偏序 → 公理一致性检验 → 族内排名聚合 → 预测迁移验证

## Contribution Focus
- **Dominant**: Oracle-free 指标可靠性排名方法论（偏序公理测试 + 负控制 + 预测迁移验证）
- **Supporting**: 大规模实证——揭示主流指标哪些通过/未通过公理测试
- **Formal backing**: Latent-state 一致性命题

## Core Method

### Axiom 1: Partial-Order Consistency
定义无争议的干预对 (I_weak, I_strong)：
- (1% forget, 50% forget) 同配置 → 更大遗忘集应显示更多遗忘
- (1 GA epoch, 50 GA epochs) 适中学习率 → 更多 epoch 应产生更多遗忘

**Order-Violation Rate (OVR)**: 指标在无争议有序对上的逆序比例。越低越好。

### Axiom 2: Nuisance Stability
无关干预: {随机种子变化, FP32→FP16 量化, prompt paraphrase (LLM), decoding temperature sweep (LLM)}

**Stability**: 1 - normalized IQR of metric values across nuisance perturbations.

### Negative Controls
必须被排在末尾的假指标: random score, intervention-index metric, random logit projections。若 jury 未能拒绝 → jury 方法论有缺陷。

### Metric Families
按指标性质分族: (a) privacy-oriented (MIA, LiRA, MIAU), (b) behavior-oriented (UA, ES, EM, Truth Ratio), (c) parameter-oriented (KLoM, gradient norm)。族内偏序排名 → 跨族 Pareto 分析。

### Ranking Aggregation
族内: pairwise dominance (低 OVR + 高 stability)。跨族: Bradley-Terry 聚合。Bootstrap 置信区间。

### Formal Proposition
Latent-state model: 若指标 m 对真实遗忘质量 q* 单调且噪声独立，则 E[OVR(m)] ≤ (1/2)·Pr[noise flips order]。故低 OVR 意味着高 fidelity。

## Main Evaluation: Predictive Transfer
1. Setting A (ResNet-18/CIFAR-10, GA+SCRUB) 计算 jury 排名
2. Setting B (Llama-3-8B LoRA, NPO on TOFU) 施加已知失败模式（paired queries, swap attacks）
3. 各族 top-ranked 指标的 failure-detection AUC 应优于 bottom-ranked
4. Leave-one-attack-out 和 leave-one-intervention-out 鲁棒性分析

## Resource Estimate
- Scale: MEDIUM (6-8 person-weeks)
- Compute: MEDIUM (multi-GPU for Llama)
- Data: Available (CIFAR-10, TOFU)
