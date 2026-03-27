# Research Proposal: Selective Validity via Accepted-Target Reweighting — When Clipping Is Optimal Conformal Abstention

## Problem Anchor

## 核心定理

### Setup
校准集 {(X_i, Y_i)}_{i=1}^n iid ~ P。测试点 (X_{n+1}, Y_{n+1}) ~ Q。密度比 w(x) = dQ_X(x)/dP_X(x)。Nonconformity score s(x,y)。对可测集 A ⊆ X with Q(A) > 0：
- Accepted target law: Q_A(·) = Q(·|X ∈ A)
- Truncated ratio: w_A(x) = w(x)·1{x ∈ A} / E_P[w(X)·1{X ∈ A}]

### Theorem 1 (精确选择性有效性)

对任意可测 A with Q(A) > 0，以 truncated ratio {w_A(X_i)} 为权重的 weighted split conformal 预测集满足：

  P_Q(Y_{n+1} ∈ Ĉ_A(X_{n+1}) | X_{n+1} ∈ A) ≥ 1 - α

具体地，加权分位数为：

  q̂_A = inf{q : Σ_{i=1}^{n+1} p̃_i · 1{s_i ≤ q} ≥ 1 - α}

其中 p̃_i = w_A(X_i) / Σ_{j=1}^{n+1} w_A(X_j)，i = 1,...,n+1。

**证明**: 在 Q_A 下，(X_1,...,X_n, X_{n+1}) 满足 weighted exchangeability with weights w_A（因为 Q_A 的 Radon-Nikodym 导数相对于 P_X 正比于 w_A）。由 Tibshirani et al. (2019) 的 weighted exchangeability 定理直接推得。

**要点**: 对 A_τ = {x: w(x) ≤ τ}，w_{A_τ}(x) ≤ τ/Q(A_τ)，保证加权分位数的数值稳定性。

### Theorem 2 (阈值集最优性)

定义可行类 C(B) = {A measurable : ess sup_{x~Q_A} w_A(x) ≤ B}。则：

  sup_{A ∈ C(B)} Q(A) = sup_{τ>0} {F_w(τ) : τ/F_w(τ) ≤ B}

其中 F_w(τ) = Q(w(X) ≤ τ) 是 w 在 Q 下的 CDF。最优值由 threshold set A* = {w ≤ τ*} 达到（若 Q 在 τ* 处有原子则需边界随机化）。

**证明 (1 page)**:
对任意 A ∈ C(B)，约束 ess sup w_A ≤ B 意味着 w(x) ≤ B · Q(A) for Q-a.e. x ∈ A。因此 A ⊆ {w ≤ B·Q(A)}（up to Q-null sets），故 Q(A) ≤ Q(w ≤ B·Q(A)) = F_w(B·Q(A))。令 t = Q(A)，则 t ≤ F_w(Bt)。threshold set {w ≤ τ} with τ/F_w(τ) = B 给出 t* = F_w(τ*) = F_w(B·t*)，即在约束上取等。

**Corollary (Pareto 前沿)**: 参数化为 τ ∈ (0,∞)：
- Retention: r(τ) = Q(w ≤ τ) = F_w(τ)
- Stability: B(τ) = τ / F_w(τ)
- Selective coverage: 精确 1-α（by Theorem 1）

实践者根据对 stability budget B 或 retention 目标 r 的偏好选择 τ。

### Theorem 3 (Plug-in 保证)

设 ŵ 从独立样本估计，Â = {ŵ ≤ τ̂} 为 plug-in gate。定义 plug-in 权重诱导的 accepted-target measure：

  Q̂_Â(·) ∝ ŵ(·) · 1{· ∈ Â} · P_X(·)

则 plug-in weighted conformal rule 对 Q̂_Â 精确有效。true selective coverage 的松弛为：

  |P_Q(Y ∈ Ĉ_Â(X) | X ∈ Â) - (1-α)| ≤ TV(Q_Â, Q̂_Â)

其中 TV(Q_Â, Q̂_Â) 是 true accepted-target law 与 plug-in induced law 之间的总变差距离。

**性质**: 这是 estimator-agnostic 的。任何使 TV(Q_Â, Q̂_Â) → 0 的估计方法都给出渐近精确的选择性覆盖。

**Corollary (Logistic regression)**: 在标准参数假设下，with m 个无标签目标样本，TV(Q_Â, Q̂_Â) = O(√(d log m / m))，具体速率依赖于 accepted 区域的质量。详见附录。

## Algorithm

```
Input: calibration {(X_i,Y_i)}_{i=1}^n, unlabeled target {X'_j}_{j=1}^m, confidence 1-α, threshold τ
1. Estimate ŵ: logistic regression on {X_i}(label 0) ∪ {X'_j}(label 1), using independent split
2. Define gate: A_τ(x) = 1{ŵ(x) ≤ τ}
3. Identify accepted calibration: I_acc = {i : X_i ∈ A_τ}
4. Compute truncated weights: w̃_i = ŵ(X_i) / Σ_{j∈I_acc} ŵ(X_j)  for i ∈ I_acc
5. Compute nonconformity scores: s_i = s(X_i, Y_i) for i ∈ I_acc
6. Compute weighted quantile: q̂ = inf{q : Σ_{i∈I_acc} w̃_i·1{s_i ≤ q} ≥ (1-α)(1-w̃_{n+1})}
   where w̃_{n+1} = ŵ(x_{n+1}) / (Σ_{j∈I_acc} ŵ(X_j) + ŵ(x_{n+1}))
7. For test point x: if ŵ(x) ≤ τ → output Ĉ(x)={y:s(x,y)≤q̂}; else → ABSTAIN
```

τ 的选择：实践者根据 Theorem 2 的 Pareto 前沿，在 retention 和 stability 之间 trade off。

## Novelty and Elegance

| 对比方法 | 它们做什么 | 我们做什么 | 关键区别 |
|---------|-----------|-----------|---------|
| CLISF (2025) | 裁剪权重 → 方差reduction → inflation 修正 → 近似全局覆盖 | 裁剪 → 定义拒判集 → 精确选择性覆盖 | 无需 inflation |
| WR-CP (ICLR 2025) | 全局优化表示+权重缩小覆盖缺口 | 选择性保留子集恢复精确覆盖 | 选择性 vs 全局 |
| SCRC (2025) | 可交换性下两阶段风险控制 | 直接处理偏移 via truncated ratio | 偏移原生 |
| Weighted CP (2019) | 全局加权 → marginal 覆盖 | 条件在 accepted set → selective 覆盖 | Q_A conditional vs marginal |

**核心洞察**: 裁剪不是近似——它是精确的选择性 conformal 规则。被裁剪的点不是被错误加权，而是被正确拒判。

## Evaluation Sketch
1. **合成验证 (Theorem 1+2)**: 2D Gaussian mixtures with exact w(x)，验证精确选择性覆盖 + Pareto 前沿
2. **估计验证 (Theorem 3)**: 相同合成设置 + logistic ŵ，验证 coverage slack 随 m 减小
3. **真实数据**: CIFAR-10 → CIFAR-10.1 with frozen ResNet18 features
4. **Baselines**: Global WCP, CLISF+inflation, entropy rejection, oracle (exact w)
5. **Metrics**: Selective coverage, retention rate, prediction set size, Pareto 前沿
6. **100 次随机分割的误差棒**

## Resource Estimate
- Scale: SMALL (2-3 person-weeks theory + 2 days experiments)
- Compute: LOW (CPU only, kernel methods on small data)
- Data: Available (CIFAR-10/10.1 公开)

## Discussion: Score-Regularity Extension
当 nonconformity score s(x,y) 关于 x 是 L-Lipschitz 时，框架可推广到一般 IPM-based selection gates，覆盖松弛为 O(Lε)。这连接了"分布修复"视角与 conformal 覆盖，但需要额外正则性假设。完整发展留作未来工作。

- **Bottom-line problem**: 当测试分布偏移时，conformal prediction 的覆盖保证失效。需要一个框架能逐实例决定"预测 vs 拒判"，同时保持有限样本统计保证。
- **Must-solve bottleneck**: 偏移 CP（加权但全局）与选择性 CP（精确但假设可交换）之间的理论断裂。
- **Non-goals**: 在线设置、概念偏移（label shift）、模型训练/微调、大规模计算。
- **Constraints**: ICML theory track；极低计算资源；1.5天可跑完实验；合成数据 + 小型真实数据集。
- **Success condition**: (1) 精确的有限样本选择性覆盖定理 (2) 裁剪阈值集的最优性证明 (3) 可靠的 plug-in 保证 (4) 实验验证。

## Skeleton
- **State A**: 审稿人认为偏移下的权重裁剪是一种有偏的方差reduction启发式，需要 inflation 修正；选择性 CP 和偏移 CP 是独立问题。
- **State B**: 审稿人理解到裁剪定义了一个精确有效的选择性 conformal 规则，且在 bounded ratio 约束下是最优的（最大 retention），不需要任何 inflation。
- **Skeleton Path**:
  1. 加权 CP 在权重方差大时覆盖退化严重（动机）
  2. 对任意 acceptance set A，通过 truncated ratio w_A 和 accepted target law Q_A，weighted CP 给出精确选择性覆盖（Theorem 1）
  3. 在 bounded ratio 约束下，threshold set {w ≤ τ} 是最大 retention 的最优解（Theorem 2）
  4. Plug-in 估计的覆盖松弛由 induced accepted-target measure 之间的 TV 距离控制（Theorem 3）
  5. 实验验证 + Score-regularity 方向的 discussion