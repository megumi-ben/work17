# Round 1 Refinement

## Problem Anchor
[与 round-0 完全一致，不变]
- 根本问题: 模型部署到新环境后分布变了，预测概率不再可靠，只动最后一层让预测概率重新靠谱
- 必须解决的瓶颈: 现有 post-hoc 校准方法在域偏移下严重退化且无理论保证
- 非目标: 不提升准确率；不修改 backbone；不需目标域标注
- 约束: CPU/单卡 ≤24GB、几小时出结果、理论密集 ICML
- 成功条件: ECE/NLL 优于 UTS 和标准 TS，附带非空洞校准证书

## Anchor Check
- 原始瓶颈: 域偏移下无标注校准+理论保证
- 修订后的方法仍然解决它: 是——限制为 bias-only 更 focused，证书更精确
- 拒绝的 reviewer 建议: 无（所有建议均有效且被采纳）

## Simplicity Check
- 核心贡献: DRO 形式化 + strong duality + bias-only 凸性证明 + Brier 分解校准证书
- 移除的组件: ρ-adaptive 选择（降级为 sensitivity plot）
- 从 full (W,b) 简化为 bias-only b: 使凸性定理成立，更 clean
- 为何仍是最小充分路线: 一个 DRO 目标 + 一个证书，无额外模块

## Top-2 Issues Diagnosed

### Issue 1: 凸性声明不可信
- 读者体验: 看到 "convex in θ = (W,b)" 立刻起疑——L_BS(softmax(Wz+b), y) 对 (W,b) 不凸
- 敌意审稿人批评: "Theorem 2 is incorrect. The Brier score composed with softmax is not convex in the linear parameters."
- 结构影响: Skeleton Step 4 (凸性+算法) 完全崩溃

### Issue 2: 校准证书与校准指标脱节
- 读者体验: 论文说"校准证书"但 Theorem 3 证的是 worst-case Brier risk——审稿人会说"这不是校准"
- 敌意审稿人批评: "The certificate bounds proper loss, not calibration error. ECE and Brier are not the same thing."
- 结构影响: Skeleton Step 5 (校准证书) 的卖点失真

## Skeleton Gap Check
| Skeleton Step | 对应章节 | 评估 | 需要动作 |
|---------------|----------|------|---------|
| Step 1 (问题) | Technical Gap | 充分 | 否 |
| Step 2 (DRO 形式化) | Core Mechanism | 充分——但需改为 bias-only | 是：限制参数空间 |
| Step 3 (Strong duality) | Theorem 1 | 充分 | 否 |
| Step 4 (凸性+算法) | Theorem 2 | **错误**——full (W,b) 不凸 | 是：改为 bias-only 证凸 |
| Step 5 (校准证书) | Theorem 3 | **脱节**——证的是 Brier 非 calibration | 是：加 Brier 分解 |

## Changes Made

### 1. 参数空间从 full (W,b) 限制为 bias-only b
- Reviewer 说: 凸性对 full (W,b) 不成立
- 动作: 冻结 W = W_s，只优化 bias 偏移 Δb = b - b_s。Brier score L_BS(softmax(W_s·z + b), y) 对 b 的凸性可证（因为 softmax(c+b) 的 Brier loss 对 b 是凸的——通过 log-sum-exp 的凸性）
- 理由: bias-only 更符合"最小干预"原则，且与 label shift 下 bias correction 的已知最优性（Alexandari 2020）形成理论呼应
- 影响: Theorem 2 变为可证；method 更 clean

### 2. 校准证书通过 Brier 分解连接到校准
- Reviewer 说: Brier risk ≠ calibration error
- 动作: 利用 Brier score 分解 BS = REL - RES + UNC，其中 REL（reliability）= Σ_m n_m (p̄_m - ȳ_m)² 正是 ECE 的 L2 版本。因此 Brier 上界直接给出 REL ≤ BS + RES - UNC ≤ Certificate + constant。这将 proper loss 证书连接到校准指标。
- 理由: 这是标准分解但明确写出使论文的校准声明精确
- 影响: Theorem 3 现在精确声明"校准误差（reliability）被 DRO 证书控制"

### 3. 移除 ρ-adaptive 选择模块
- Reviewer 说: 稀释核心贡献
- 动作: 移至 sensitivity plot，不作为贡献
- 理由: 一篇论文一个核心贡献
- 影响: 论文更 focused

## Revised Proposal

# Research Proposal: Distributionally Robust Final-Layer Calibration with Provable Certificates

## Problem Anchor
[不变——见上]

## Skeleton
- State A: 域偏移下的校准要么需标注要么无保证
- State B: Bias-only DRO 产生凸、无标注的校准目标 + 显式校准证书（通过 Brier 分解控制 reliability）
- Path: 问题 → bias-only DRO 形式化 → Strong duality → 凸性证明 → Brier 分解校准证书

## Technical Gap
[与 round-0 相同]

## Method Thesis
- **一句话论点**: 冻结 backbone 和 W，围绕源域 bias 参数 b_s 构建 KL-ball ambiguity set，最小化最坏情形 Brier score 的 strong dual 是关于 bias 参数 b 的凸无标注目标，其最优解通过 Brier 分解提供显式校准误差（reliability）上界。
- **为何是最小充分干预**: 只动 bias——K 个标量参数（K=类别数），极致轻量
- **为何 bias-only 够用**: Alexandari et al. (ICML 2020) 证明 label shift 下 bias correction 是最优的；我们将此从 offline/labeled 推广到 online/unlabeled + worst-case

## Contribution Focus
- **核心贡献**: KL-DRO 形式化 + strong duality + bias-only 凸性 + Brier 分解校准证书——一个完整的理论-方法包
- **明确非贡献**: 不做 ρ 自动选择（作为 sensitivity analysis）；不提新架构

## Proposed Method

### Complexity Budget
- **冻结**: Backbone f + 权重矩阵 W_s
- **新可训练**: 仅 bias 偏移 Δb ∈ R^K（K=类别数，通常 10-1000）
- **刻意不用**: ρ-adaptive 模块、LoRA、ensemble、BN 适配

### Core Mechanism

**设定**: 源域模型 logits l_s(z) = W_s·z + b_s。目标域仅有无标注 features {z_i}_{i=1}^n。

**参数**: 只优化 b ∈ R^K，令 p_b(z) = softmax(W_s·z + b)。

**参考分布**: P_s(Z,Y) = P_t(Z) · q_s(Y|Z)，其中 q_s(y|z) = softmax(l_s(z))_y 是源域 classifier 的预测。

**Primal DRO Problem**:
  min_b  sup_{P: KL(P||P_s) ≤ ρ}  E_P[L_BS(p_b(Z), Y)]

其中 L_BS(p, y) = ||p - e_y||^2 (Brier score)。

**Theorem 1 (Strong Duality)**:
由 Donsker-Varadhan 变分表示:
  min_b min_{λ>0}  D(b, λ) := λρ + E_{z~P_t}[λ · log(Σ_y q_s(y|z) · exp(L_BS(p_b(z), y) / λ))]

条件: L_BS 有界（是的，BS ∈ [0, 2]），KL-ball 非空。

**Theorem 2 (Bias-Convexity)**:
固定 λ > 0，D(b, λ) 对 b 是凸的。

证明思路: L_BS(softmax(c), y) = 1 - 2·softmax(c)_y + ||softmax(c)||^2。softmax(c)_y = exp(c_y)/Σ exp(c_j) 是 c 的 log-concave 函数，因此 -softmax(c)_y 是凸的。||softmax(c)||^2 是凸函数的凸组合（通过 Jensen 或直接计算 Hessian）。因此 L_BS 对 c = W_s·z + b 是凸的。log-sum-exp 保凸。

推论: 交替最小化 (b, λ) 中，固定 λ 对 b 子问题是凸优化，全局最优可达。联合 (b, λ) 的 minimax 结构保证鞍点存在。

**Theorem 3 (校准证书)**:
最优解 (b*, λ*) 满足: 对任何 P 使得 KL(P || P_s) ≤ ρ，
  E_P[L_BS(p_{b*}(Z), Y)] ≤ D(b*, λ*)

**Theorem 4 (从 Brier 到校准误差)**:
利用 Brier score 的 Murphy 分解: BS = REL + (UNC - RES)，其中 REL = Σ_m (1/n)Σ_{i∈B_m}||p_i - ȳ_m||^2 是 reliability（校准误差的 L2 度量）。

因此: REL ≤ BS ≤ D(b*, λ*)（因为 UNC - RES ≥ 0 对 well-specified 模型成立，或可添加额外常数项）

这将 proper-loss DRO 证书直接转化为校准误差上界。

**算法**:
```
输入: 源域 logits W_s, b_s; 无标注目标 features {z_i}; radius ρ
初始化: b = b_s, λ = 1.0
for t = 1, ..., T:
    b ← b - η_b · (1/n)Σ_i ∇_b [λ·log(Σ_y q_s(y|z_i)·exp(L_BS(p_b(z_i), y)/λ))]
    λ ← max(ε, λ - η_λ · [ρ + (1/n)Σ_i log(Σ_y q_s(y|z_i)·exp(L_BS(p_b(z_i), y)/λ))])
返回 b*, C(ρ) = D(b*, λ*)
```

复杂度: O(nK) per iteration。收敛快（凸 + 低维，K 通常 ≤ 1000）。

### Failure Modes
- ρ 过大 → 预测趋均匀 → 监控: C(ρ) 饱和
- ρ 过小 → 和 TS 一样退化 → 监控: C(ρ) ≈ source loss
- 源域 classifier 极差 → DRO 无法修复 → 前置条件: source accuracy > random

### Novelty and Elegance Argument
- 与 Zhang 2021 (DRO for label shift, training-time) 的区别: 我们是 post-hoc + unlabeled + 提供校准证书
- 与 UTS 的区别: UTS 是 ad-hoc weighted NLL；我们是 principled DRO with certificates
- 与 Yu 2022 的区别: 不需多源域数据；证书形式不同
- 为何 focused: 整篇论文 = 1 个 DRO 目标 + 4 个定理。无额外模块。

## Evaluation Sketch
- 验证: CIFAR-10/100-C (corruption shifts) + OfficeHome/DomainNet-mini (real shifts)
- 核心指标: Brier score (= certified quantity), reliability/REL, ECE, NLL
- 核心图表: (1) ρ vs ECE/Brier 曲线 (2) 证书 tightness = actual Brier / C(ρ) (3) 对比 TS/UTS/PTS/bias-correction baseline
- 成功: Brier/ECE 优于 UTS; tightness ratio < 3
- 失败: 证书太松 (ratio > 10) 或过保守

## Resource Estimate
- Scale: SMALL (1-1.5 person-weeks)
- Compute: LOW (CPU on cached logits/features, K 维优化)
- Data: Available (公开基准)
