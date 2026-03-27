# Research Proposal: When Entropy Minimization Must Miscalibrate

## Problem Anchor
- **底层问题**: 熵最小化是 TTA 主流目标，但它鼓励过度自信——与校准根本矛盾。缺乏理论量化此矛盾。
- **必须解决的瓶颈**: 缺少 impossibility theorem / phase boundary 形式化结果。
- **非目标**: 不设计新 TTA loss；不做 benchmark；不分析 accuracy。
- **约束**: 单 GPU；ICML；合理假设下的 rigorous 理论。
- **成功条件**: 给出定理量化阈值 T*，当模型温度低于 T*(x) 时，进一步 sharpening 必然增加 Brier Score。

## Skeleton
- **State A**: 审稿人认为 TTA 过度自信是工程问题（调参）。
- **State B**: 审稿人理解这是数学必然——在固有模糊区域，temperature sharpening 与 calibration 不兼容。
- **Path**: Logit 径向/切向分解 → Temperature-equivalent sharpening 分析 → Binary phase boundary theorem → K-class extension → 实验验证 → 实用推论

## Contribution Stack（严格层次化）
1. **Theorem 1（主贡献，binary）**: 对 binary softmax 分类器，降低 logit temperature T 低于 Bayes-compatible temperature T*(x) 必然增加 E[BS|x]。
2. **Theorem 2（扩展，symmetric K-class）**: 在 K-class 等先验 Gaussian mixture 下，T*(d/σ, K) 有闭式表达。
3. **Lemma（支撑）**: Entropy gradient 在标准架构上是"径向主导"的——经验验证而非证明。
4. **Corollary（实用）**: 源域校准的 skip rule T̂*。

## Core Mechanism

### Logit Decomposition
z ∈ ℝ^K，p = softmax(z)。分解 z = z̄·1 + r·ẑ，其中 r（径向）控制锐度，ẑ（切向）控制类别分配。Temperature-equivalent sharpening: z → z/T (T<1) 增加 r，保持 ẑ。

### Theorem 1 (Binary Phase Boundary)
K=2, logit gap Δ = z₁ - z₂, Bayes posterior p* = P(Y=1|x)。
Bayes-compatible temperature: T*(x) = Δ / log(p*/(1-p*))。

E_y[BS(softmax(z/T), y) | x] 在 T = T*(x) 处取最小值。
- T < T*(x): 进一步 sharpening 增加 Brier Score（恶化 calibration）
- T > T*(x): sharpening 降低 Brier Score（改善 calibration）

**关键洞察**: T*(x) 在 p* ≈ 0.5（模糊）时大（接近 1），在 p* 接近 0 或 1（自信）时小。因此 entropy min 精确地在模糊样本上伤害 calibration。

### Theorem 2 (Symmetric K-class Extension)
K-class 等先验 Gaussian mixture（方差 σ²I，类中心距离 d）下:
T*(x) 有闭式，依赖 (d/σ, K, x 相对类中心位置)。
临界 regime: d/σ < c_K 时，大多数样本 T*(x) > 1 → 预训练模型已 over-sharp → 任何 entropy min 立即有害。

### Entropy Gradient Bridge（经验观察，非 hard claim）
对 ResNet-50/ViT-B/16，entropy gradient 诱导的 logit 更新 95%+ 为径向分量。这将 temperature sharpening theorem 连接到实际 TTA。声明为经验 observation，非定理。

### Corollary (Operational Skip Rule)
p*(x) 不可观测 → 从源域验证集估计 T̂*（标准 temperature scaling）。测试时若 batch effective temperature < T̂* · (1+margin)，跳过更新。明确声明 T̂* 与 T* 的 gap 随漂移增大。

## Evaluation Sketch
1. **Synthetic binary**: 扫描 p* ∈ [0.5, 0.99]，验证 BS 最小值精确出现在 T = T*(x)
2. **Synthetic K-class**: K=2,5,10,100，扫描 d/σ，验证 phase boundary
3. **Real: ViT-B/16 pretrained + frozen features + head adaptation on ImageNet-C**: 按模型 entropy quantile 分组，验证 high-entropy quantile → 1-step entropy min 增加 Brier
4. **Skip rule (appendix)**: 加入 TENT, 报告 Brier 改善

**关键指标**: Synthetic phase boundary 精确度; Real 趋势 Spearman ρ > 0.7
**成功**: Synthetic 精确对齐; Real 单调趋势
**失败**: 无单调趋势或强架构依赖

## Resource
- **规模**: MEDIUM (5-6 人周)
- **计算**: LOW (单 GPU)
- **数据**: Available (ImageNet-C, synthetic)

## Novelty Argument
- **Entropy Enigma (ICML 2024)**: 分析 accuracy 的 success/failure — 不涉及 calibration
- **CETA (KDD 2024)**: 启发式修改 — 无理论
- **EATA-C (TPAMI 2025)**: 实用方法 — 无 impossibility result
- **本工作**: 首个 temperature-sharpening phase boundary theorem for calibration
