# Research Proposal: Selective Conformal Prediction as Distribution Repair under Covariate Shift

## Problem Anchor
- **Bottom-line problem**: 偏移下 conformal 覆盖失效，现有方法要么全局加权（保守），要么假设可交换性做选择性预测（偏移下失效）。需要逐实例"预测 vs 拒判"决策 + 有限样本保证。
- **Must-solve bottleneck**: 偏移 CP 与选择性 CP 的理论断裂。
- **Non-goals**: 在线设置、概念偏移、模型训练、大规模计算。
- **Constraints**: ICML theory track；极低计算；1.5天实验；合成 + 小型真实数据。
- **Success condition**: (1) Clipping=valid selective CP 定理 (2) 分布修复公式化 + 对偶算法 (3) 实验验证。

## Skeleton
- State A: 偏移 CP 和选择性 CP 是独立问题
- State B: 选择性预测 = 分布修复；裁剪是其自然特例
- Path: 覆盖退化刻画 → 裁剪=选择性有效性 → 分布修复公式化 → 对偶→算法 → 实验

## Technical Gap

**当前方法的失败点**: 加权 CP (Tibshirani et al., 2019) 在权重方差大时覆盖退化严重，CLISF (2025) 通过裁剪减小方差但引入偏差需要 inflation 修正。选择性 CP (SCRC, SCOP) 在可交换性下工作良好但偏移下集合大小膨胀失去信息量。

**为什么简单修复不够**: 
- 更大的校准集？偏移下无帮助，N_eff 才是瓶颈。
- 更好的权重估计？即使完美权重，尾部仍有 ESS 不足区域。
- 全局膨胀预测集？保守但信息量极低。

**最小充分机制**: 将选择性拒判重新理解为"修复采样方案"——通过选择性排除使局部不可交换性消失的测试点，在保留子集上恢复精确有效性。

## Method Thesis
- **One-sentence thesis**: 偏移下的选择性 conformal 预测等价于在IPM约束下修剪目标分布到与校准近似可交换，其中权重裁剪是一个产生精确选择性覆盖的自然特例。
- **Why smallest adequate intervention**: 不训练新模型，不学新表示——只改变"哪些测试点被接受"的决策规则。
- **Why timely**: 偏移 CP 和选择性 CP 两条线在 2025 各自成熟，交叉点空白。

## Contribution Focus
- **Dominant contribution**: 选择性 CP 作为分布修复的理论框架（Theorem: max Q(A) s.t. IPM ≤ ε → witness-based gate → O(ε) coverage slack）
- **Supporting contribution**: 裁剪即有效选择性 CP 的精确定理（作为框架的自然特例和 warm-up）
- **Explicit non-contributions**: 不做在线版本、不做概念偏移、不做端到端训练。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 任何预训练模型 + 任何 conformal score function（完全 model-agnostic）
- **New components**: (1) 裁剪-选择性覆盖定理 (2) IPM-constrained trimming 公式化 + 对偶解 (3) Witness-based rejection score
- **Intentionally excluded**: 可学习的 score function、端到端训练、在线自适应

### System Overview
```
Input: 校准集 {(X_i, Y_i)}_{i=1}^n ~ P, 测试点 x_{n+1} ~ Q, 密度比估计 ŵ(x) = dQ_X/dP_X

Step 1 (Warm-up): Clipping Gate
  τ ← threshold parameter
  A_τ(x) = 1{ŵ(x) ≤ τ}
  → 在 A_τ 接受的测试点上运行加权 CP → 精确选择性覆盖

Step 2 (General Framework): Distribution Repair Gate
  求解: max_{A ⊆ X} Q(A) s.t. IPM_F(P_X, Q_X|_A) ≤ ε
  对偶: A*(x) = 1{f*(x) ≤ λ}，其中 f* 是 witness function
  → 在 A* 接受的测试点上校准 → O(ε) 覆盖松弛

Step 3: Conformal Calibration on Accepted Set
  在 accepted 校准子集上计算 conformal 分位数
  输出预测集 Ĉ(x_{n+1})，附带有限样本覆盖保证
```

### Core Mechanism

#### Part A: Clipping = Selective Validity (Warm-up Theorem)

**定理 1 (Clipping Selective Coverage)**:
设 {(X_i, Y_i)} ~ P^n 为校准集，(X_{n+1}, Y_{n+1}) ~ Q 为测试点。设 w(x) = dQ_X(x)/dP_X(x) 已知。对任意 τ > 0，定义 A_τ = {x : w(x) ≤ τ}。

在 A_τ 接受的测试点上，以加权 conformal 分位数构造的预测集满足：

P(Y_{n+1} ∈ Ĉ(X_{n+1}) | X_{n+1} ∈ A_τ) ≥ 1 - α

**证明思路**: 在 A_τ 上，加权 conformal p-value 的权重被 τ 有界，因此加权经验分布的分位数估计有有限样本保证。关键洞察：裁剪不引入偏差，因为被裁剪的点被拒判而非被错误加权。

**推论**: 方差-拒判前沿在 τ 中显式——Q(A_τ) = Q(w ≤ τ) 给出保留率，ESS 在 A_τ 上随 τ 减小而增加。

#### Part B: Distribution Repair Formulation (Main Theorem)

**定理 2 (Selective CP as Distribution Repair)**:
选择性 conformal 预测等价于求解：

max_{A measurable} Q(A)   s.t.   d_F(P_X, Q_{X|A}) ≤ ε

其中 d_F 是以函数族 F 为 witness 的 IPM（如 MMD: F = RKHS unit ball; Wasserstein: F = 1-Lipschitz）。

在最优解 A* 上，conformal 预测满足：

P(Y_{n+1} ∈ Ĉ(X_{n+1}) | X_{n+1} ∈ A*) ≥ 1 - α - O(ε)

**对偶形式**: 通过 Lagrangian 对偶，最优 A* 可表示为 A*(x) = 1{f*(x) ≤ λ}，其中 f* 是 IPM 的 witness function，λ 是对偶变量。

**Clipping 作为特例**: 当 F 为恒等函数族、ε → 0 时，witness function 退化为密度比 w(x)，recover Part A 的 clipping gate。

**证明思路**: 
1. 将选择性覆盖写成 E_Q[1{Y ∉ Ĉ(X)} · A(X)] / Q(A)
2. 用 Barber et al. (2023) 的框架，在 d_F(P_X, Q_{X|A}) ≤ ε 条件下，conformal 分位数的偏差可用 ε 控制
3. 对偶分析给出 witness threshold 的最优性

#### Part C: Finite-Sample Algorithm

1. **Estimate density ratio** ŵ(x) via logistic regression on source/target covariates（无标签即可）
2. **For Clipping Gate**: 设 τ，计算 A_τ(x) = 1{ŵ(x) ≤ τ}
3. **For Repair Gate**: 
   - 用 kernel MMD 作为 IPM，witness f*(x) = Σ_j β_j k(x_j, x) 
   - 或用 k-NN 密度比作为近似 witness
   - 阈值 λ 通过二分搜索满足 Q̂(A) 最大化 s.t. MMD ≤ ε
4. **Calibrate**: 在 accepted 校准点上计算加权 conformal 分位数
5. **Output**: 预测集 Ĉ(x) 和 accept/reject 决策

### Modern Primitive Usage
- 不使用 LLM/VLM/Diffusion/RL — 本工作是纯统计理论 + 经典 kernel 方法
- 这是有意为之：ICML theory track 不需要深度学习组件，且约束要求极低计算

### Failure Modes and Diagnostics
- **ε 选择过大**: 覆盖松弛过多 → 通过理论界指导 ε 选择
- **Density ratio 估计不准**: 影响 clipping gate → 定理 1 的估计误差版本量化松弛
- **MMD witness 估计不稳**: 影响 repair gate → 用 bootstrap 置信带

### Novelty and Elegance Argument
- **vs WR-CP (ICLR 2025)**: WR-CP 全局优化表示+权重以缩小覆盖缺口；我们选择性修剪目标分布以在子集上恢复精确覆盖。方向完全不同。
- **vs SCRC (2025)**: SCRC 在可交换性下做两阶段风险控制；我们直接处理偏移且给出最优拒判集的刻画。
- **vs CLISF (2025)**: CLISF 裁剪+inflation 恢复全局覆盖；我们裁剪→拒判恢复选择性覆盖，不需要 inflation。

## Evaluation Sketch
- **验证方式**: (1) 合成实验：2D Gaussian mixtures with exact ratios，验证定理 1 和 2 的覆盖保证 (2) 半合成：CIFAR-10/10.1 with frozen ResNet18 features，验证真实偏移下的方法性能 (3) 前沿比较：coverage vs retention rate曲线，与 WR-CP/CLISF/entropy rejection 比较
- **Key metric**: Selective coverage (accepted 样本上的覆盖率) vs retention rate (accepted 比例)
- **Success**: 在给定 retention rate 下，selective coverage 显著优于全局加权 CP 和 entropy rejection
- **Failure**: 如果 witness 估计误差导致 repair gate 实际覆盖远低于理论保证

## Resource Estimate
- Scale: SMALL (2-3 person-weeks)
- Compute: LOW (单 CPU 足够，kernel MMD 用小数据)
- Data: Available (CIFAR-10/10.1 公开，合成数据自生成)
