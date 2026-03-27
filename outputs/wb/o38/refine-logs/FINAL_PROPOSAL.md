# Research Proposal: Distributionally Robust Bias Recalibration Under KL-Bounded Shift

## Problem Anchor
- **根本问题**: 模型部署到新环境后分布变了，只动最后一层 bias 让预测概率重新靠谱
- **必须解决的瓶颈**: 现有无监督校准方法（UTS 等）无理论保证，无法量化"偏移多严重时校准仍可靠"
- **非目标**: 不提升准确率；不修改 backbone/W；不需目标域标注
- **约束**: CPU/单卡 ≤24GB、几小时出结果、理论密集 ICML
- **成功条件**: 无标注目标数据下 Brier/ECE 优于 UTS/TS，附带有意义的条件校准证书

## Skeleton
- **State A**: 域偏移下无标注校准无理论保证
- **State B**: Conditional-KL DRO bias recalibration 给出对任何可行解有效的条件校准证书，通过 Brier 分解直接控制 reliability
- **Path**: 问题 → 条件 KL-DRO 形式化 → Strong duality → 条件校准证书 → Brier→reliability 推论 → 优化实践

## Technical Gap
1. **TS**: 在源域验证集优化单一 T，域偏移下退化且无法无标注更新
2. **UTS**: 启发式加权 NLL，无 worst-case 保证，无法量化可靠性范围
3. **Multi-domain TS**: 需多源域数据
4. **缺失机制**: 有理论保证、保守程度可控的无标注最后层校准目标

## Method Thesis
冻结 backbone 和 W_s，围绕源域条件预测器 q_s(y|z) 构建 conditional KL-ball ambiguity set，最小化最坏情形 Brier score。Strong dual 给出无标注可计算目标。核心创新：对任何可行解 (b, λ)，dual 值 D(b, λ) 自动成为有效证书——证书有效性与优化质量完全解耦。通过 Murphy 分解，证书直接控制校准误差 (reliability)。

## Contribution Focus
- **核心贡献**: Conditional-KL DRO bias recalibration 形式化 + strong duality + 条件校准证书 + Brier→reliability 推论。一个完整的理论-方法包。
- **关键理论创新**: 证书-优化解耦——证书不依赖全局最优性
- **明确非贡献**: 不声称凸性/全局最优；不做 ρ 自动选择

## Proposed Method

### Complexity Budget
- **冻结**: Backbone f + 权重矩阵 W_s
- **新参数**: 仅 bias 偏移 Δb ∈ R^K（K=类别数）
- **不使用**: LoRA, ensemble, BN 适配, T(x) 网络

### 设定
- 源域模型 logits: l_s(z) = W_s·z + b_s
- 目标域: 无标注 features {z_i}_{i=1}^n (cached from frozen backbone)
- 参数: b ∈ R^K, p_b(z) = softmax(W_s·z + b)
- 源域条件预测: q_s(y|z) = softmax(l_s(z))_y

### Theorem 1 (Strong Duality)
**Conditional KL Ambiguity Set**:
Q_ρ = { r(y|z) : E_{P_t(z)}[KL(r(·|z) || q_s(·|z))] ≤ ρ }

**Primal**: min_b sup_{r ∈ Q_ρ} E_{z~P_t}[Σ_y r(y|z) · L_BS(p_b(z), y)]

**Dual** (由 Donsker-Varadhan + minimax):
min_b min_{λ>0} D(b, λ) := λρ + (1/n)Σ_{i=1}^n λ · log(Σ_y q_s(y|z_i) · exp(L_BS(p_b(z_i), y) / λ))

**条件**: L_BS ∈ [0, 2] 有界，Q_ρ 非空。

**Transductive 设定**: 使用经验目标分布 (1/n)Σ δ_{z_i}，证书对观测到的目标 batch 有效。

### Theorem 2 (条件校准证书)
对任何 (b, λ>0)——不一定是最优解——若真实目标条件分布 r_true(y|z) 满足 E_{P_t}[KL(r_true || q_s)] ≤ ρ，则:

E_{z~P_t}[Σ_y r_true(y|z) · L_BS(p_b(z), y)] ≤ D(b, λ)

**解读**: 
- 右边 D(b, λ) 完全可从无标注目标数据计算
- 证书对**任何可行 (b, λ)** 都有效——优化只使证书更紧
- ρ 量化"在多大偏移范围内校准有保证"

### Theorem 3 (Brier → Calibration Error)
由 Murphy 分解: BS = REL + (UNC - RES)

其中 REL = E[||E[e_Y | p_b(Z)] - p_b(Z)||^2] 是 population reliability（校准误差的 L2 度量）。

因为 UNC - RES ≥ 0:
**REL(p_b) ≤ E[L_BS(p_b, Y)] ≤ D(b, λ)**

DRO 证书直接控制校准误差。

### Proposition (优化实践)
D(b, λ) 关于 (b, λ) 是光滑函数（Lipschitz 连续梯度），定义在 R^K × R_+ 上。

K 通常很小（10-1000），因此:
1. 多起点梯度下降（M=10）高效探索
2. O(nK) per iteration，总计 ~10K iterations
3. 选择 D(b, λ) 最小的解
4. **无需全局最优保证**——每个候选解的证书独立有效

### 算法
```
输入: b_s, {z_i}_{i=1}^n, ρ
For m = 1, ..., M:
    b^(m) ~ N(b_s, 0.1·I), λ^(m) = 1.0
    For t = 1, ..., T:
        b^(m) ← b^(m) - η_b · ∇_b D(b^(m), λ^(m))
        λ^(m) ← max(ε, λ^(m) - η_λ · ∂D/∂λ)
(b*, λ*) = argmin_m D(b^(m), λ^(m))
返回 b*, C(ρ) = D(b*, λ*)
```

### ρ 的角色
- ρ → 0: 退化为源域预测（无修正）
- ρ → ∞: minimax 过保守
- 实践: 画 ρ vs C(ρ) 曲线，选 elbow

### Failure Modes
- ρ 过大 → 过保守 → 监控 C(ρ) 饱和曲线
- KL 假设不成立 → 证书条件不满足 → 讨论 KL 合理性条件
- Source classifier 极差 → 无法修复 → 前置 accuracy > random

### Novelty Argument
1. **首次将 DRO 应用于 post-hoc bias-only 校准**: Zhang 2021 做 DRO for label shift 但在训练时；本工作是部署时无标注
2. **证书-优化解耦**: 现有 DRO 工作通常需要最优解才有意义；本工作的证书对任何可行解有效
3. **Brier→reliability 推论**: 将 proper-loss DRO 证书连接到实际校准指标
4. **与 UTS/TS 的差异**: UTS 是 ad-hoc 无证书；TS 需源域验证集且无偏移保证

## Evaluation Sketch
- **验证**: CIFAR-10/100-C (corruption) + OfficeHome (real shift)，frozen ResNet/ViT/CLIP features
- **核心指标**: Brier, REL, ECE, NLL
- **核心图表**: (1) ρ vs Brier/REL 曲线 (2) 证书 tightness = actual Brier / C(ρ) (3) 对比 TS/UTS/PTS/bias-correction
- **成功**: Brier/ECE 优于 UTS; tightness ratio < 5
- **失败**: 证书太松 (ratio > 10) 或过保守

## Resource Estimate
- Scale: SMALL (1-1.5 person-weeks)
- Compute: LOW (CPU on cached logits, K-dimensional optimization)
- Data: Available (CIFAR-C, OfficeHome 均公开)
