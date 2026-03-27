# Round 1 Refinement

## Problem Anchor
[同 Round 0 — 不变]

## Top-2 Issues Diagnosed

### Issue 1: 定理不够具体（Method Specificity 4/10）
- **读者体验**: 读者看到 G_disc, G_shrink, Φ(capacity, overlap) 等符号但没有操作性定义，无法判断这是真定理还是包装过的直觉。
- **敌对审稿人攻击**: "Proposition 1 中的'判别方向'和'各向同性收缩'如何在非线性 deep network 中定义？Φ 是个 placeholder 不是定理成分。"
- **结构影响**: Skeleton Step 1-3 全部不 solid。

### Issue 2: 声明范围过大（Feasibility 5/10 + Venue Readiness 5/10）
- **读者体验**: 声称对"任何 K 类、任何架构"成立，但证明路径只有 Gaussian mixture——读者质疑 generality。
- **敌对审稿人攻击**: "定理假设是 Gaussian mixture，但结论号称 fundamental——这只是 toy model 上的 observation。"
- **结构影响**: Skeleton Step 3 (phase transition theorem) 的 claim 和 proof 不匹配。

## Anchor Check
- 原始瓶颈: 缺少形式化结果证明 entropy min 与 calibration 的不兼容性
- 修正后仍解决: 是——缩窄 scope 但使定理 airtight
- 拒绝的审稿人建议: 无需拒绝——审稿人要求缩窄是正确的

## Simplicity Check
- 主贡献: 单一定理（logit-space sharpening 在 ambiguity 下必恶化 Brier Score）
- 删除/合并: 梯度分解从 headline 降为 lemma; safety monitor 降为 corollary; 去掉 BN-specific 语言
- 为何仍是最小充分: 一个 theorem + 一个 lemma + 一个 corollary，不引入任何新模块

## Revised Proposal

# Research Proposal: When Entropy Minimization Must Miscalibrate

## Problem Anchor
[同上 — 不变]

## Skeleton
- **State A**: 审稿人认为 TTA 中的过度自信是工程问题。
- **State B**: 审稿人理解在数据固有模糊区域，任何降低预测熵的更新必然恶化 calibration，这是数学必然。
- **Path**: (1) Logit-space 分解 → (2) Sharpening 的校准效应 → (3) 局部不可能定理 → (4) 实验验证 → (5) 实用推论

## Technical Gap
现有校准感知 TTA (EATA-C, CETA) 启发式地修补熵目标，但不知道"在什么条件下、为什么"vanilla entropy min 必然有害。本工作首次给出 rigorous answer。

## Method Thesis
- **一句话**: 我们证明对 softmax 分类器的任何降低预测熵的参数更新，当样本的 Bayes 后验熵超过一个可计算阈值时，必然增加该样本的 Brier Score。
- **为何最小充分**: 一个定理，不引入新方法论。
- **时代相关性**: Foundation model 的 pretrained logits 更 sharp → 更多样本位于 "safe zone"，但长尾/OOD 样本的 ambiguity 被放大。

## Contribution Focus
- **主贡献**: Logit-space sharpening-calibration incompatibility theorem（局部结果，在 K-class symmetric Gaussian mixture 下 exact，在一般 setting 下 local linearization bound）
- **辅贡献（corollary 级）**: Ambiguity-based skip rule 作为直接推论
- **明确非贡献**: 不提出新 TTA method; 不做广泛 benchmark

## Proposed Method

### Complexity Budget
- **冻结/复用**: 任何 pretrained classifier; 标准 TTA pipeline
- **新可训练组件**: 无
- **有意排除**: 新 loss function, 新 architecture, safety monitor 作为独立方法

### Core Mechanism: Logit-Space Sharpening Theorem

**设定**: 设 z = f_θ(x) ∈ ℝ^K 为 logit 向量，p = softmax(z)。将 z 分解为:
- **径向分量 (radial)** r = ‖z - z̄·1‖₂，其中 z̄ = mean(z_k)。r 控制 softmax 的"锐度"/等效温度。
- **切向分量 (tangential)** ẑ = (z - z̄·1)/r，即 logit 的方向，控制类别间的概率分配。

**Lemma 1 (Entropy gradient 的径向-切向分解)**:
对参数 θ 的熵梯度 ∇_θ H(softmax(z)) 在 logit space 中诱导的更新 δz 可正交分解为:
δz = δz_radial + δz_tangential
其中 δz_radial = (δz · ẑ) · ẑ（沿 ẑ 方向的投影，增加 r → 降低等效温度）
δz_tangential ⊥ ẑ（重新分配类别间概率）

关键观察: 对于 entropy minimization，δz_radial 始终增加 r（即 sharpening），无论 x 属于哪个类。这是因为 H 关于 r 单调递减。

**Theorem 1 (Sharpening-Calibration Phase Boundary)**:
设 p*(x) 为 x 的 Bayes 最优后验，p_θ(x) = softmax(z_θ(x)) 为当前模型预测。设 δz 是任何满足 H(softmax(z + δz)) < H(softmax(z)) 的更新。

定义 Bayes 模糊度 a(x) = H(p*(x))。
定义临界阈值:
τ* = -log(1/K) · [1 - ‖p*(x) - p_θ(x)‖₂² / ‖p*(x) - u‖₂²]
其中 u = (1/K, ..., 1/K) 是均匀分布。

则:
(i) 若 a(x) < τ*（低模糊度）: ∃ 降低 H 的更新 δz 使得 BS(p_θ + δp) ≤ BS(p_θ)（sharpening 可以改善 calibration）
(ii) 若 a(x) > log K - ε 对充分小 ε（高模糊度，接近最大熵）: 任何降低 H 的更新 δz 必然满足 BS(p_θ + δp) > BS(p_θ)（sharpening 必恶化 calibration）

特别地，在 K-class symmetric Gaussian mixture（等先验、等方差 σ²I、类中心距离 d）下:
τ* 有闭式表达 τ*(d/σ, K) = ... [具体公式在证明中给出]
且当 d/σ < c_K（一个只依赖 K 的常数）时，所有样本的 a(x) > τ*，即 entropy min 对整个分布有害。

**证明思路**:
1. 在 logit space 中，sharpening (r 增加) 等价于 温度降低: p → softmax(z/T) 当 T < 1。
2. Brier Score BS(softmax(z/T)) 关于 T 的导数在 p* 附近 sharp 时为负（好），在 p* 接近 uniform 时为正（坏）。
3. 精确的 sign-change point 给出 τ*。
4. Gaussian mixture 下 p*(x) 有闭式 → τ*(d/σ, K) 可精确计算。

### Corollary: Ambiguity-Based Skip Rule
从 Theorem 1 直接推出: 若能估计 batch B 的平均 Bayes 模糊度 â(B) > τ̂*，则跳过该 batch 的 entropy min 更新。实践中用模型自身的 H(p_θ(x)) 分布特征（如 median entropy 和 entropy 方差的比值）作为 a(x) 的代理。

### Failure Modes
- **线性化在 deep network 中不准**: 用 ImageNet-C 中实际 Brier Score 变化验证；即使近似，趋势应一致
- **Bayes 模糊度不可观测**: 用 synthetic 的 ground truth a(x) 验证理论；real data 上仅声称 correlation 而非 exact match
- **K 很大时阈值退化**: 分析 τ* 在 K→∞ 时的渐近行为

### Novelty Argument
- **Entropy Enigma (ICML 2024)**: 分析 accuracy 的 success/failure via embedding dynamics — 完全不涉及 calibration/Brier Score
- **CETA (KDD 2024)**: 启发式修改 top-2 logit — 无理论 foundation
- **EATA-C (TPAMI 2025)**: 实用方法，区分 model/data uncertainty — 无 impossibility result
- **本工作**: 首个 logit-space phase boundary theorem for entropy-calibration incompatibility

## Evaluation Sketch
- **验证方式**: (1) Synthetic K-class Gaussian mixture (K=2,5,10,100): 扫描 d/σ, 精确计算 a(x) 和 τ*, 验证 Brier Score sign change 与定理一致 (2) ImageNet-C: 按 corruption severity 分组，验证 high-severity (高模糊度) slices 上 TENT 单步更新恶化 Brier Score 的趋势
- **关键指标**: Phase boundary precision (synthetic); Brier Score change trend vs severity (real)
- **成功**: Synthetic 上 sign change 与 τ* 精确对齐; Real 上 Spearman ρ > 0.7
- **失败**: 无 sign change 或 architecture-dependent

## Resource Estimate
- **规模**: MEDIUM (4-6 人周)
- **计算**: LOW (单 GPU)
- **数据**: Available
