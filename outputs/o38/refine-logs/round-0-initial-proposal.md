# Research Proposal: Distributionally Robust Final-Layer Calibration

## Problem Anchor
- **根本问题**: 模型部署到新环境后分布变了，预测概率不再可靠，只动最后一层让预测概率重新靠谱
- **必须解决的瓶颈**: 现有 post-hoc 校准方法在域偏移下严重退化且无理论保证；无监督方法是 ad-hoc 的，无校准证书
- **非目标**: 不提升准确率；不修改 backbone；不需目标域标注；不做全模型适配
- **约束**: CPU/单卡 ≤24GB、几小时出结果、理论密集 ICML 风格、无大规模 API 调用
- **成功条件**: 无标注目标数据下 ECE/NLL 优于 UTS 和标准 TS，附带非空洞校准证书

## Skeleton
- State A: 审稿人认为域偏移下的校准要么需标注要么无保证
- State B: DRO 产生凸、无标注、仅最后层的校准目标 + 显式证书
- Skeleton Path: 问题 → DRO 形式化 → Strong duality → 凸性+算法 → 校准证书

## Technical Gap

**当前方法为何失败**:
1. Temperature Scaling (Guo 2017): 在源域验证集上优化单一 T，域偏移下 T 不再最优且无法更新（无目标标注）
2. UTS (2019): 用加权 NLL 无监督优化 T，但损失函数是启发式的——无 worst-case 保证，无法量化"偏移多严重时校准仍可靠"
3. Multi-domain TS (Yu 2022): 需要多源域数据训练，部署时无法适应新域
4. EATA-C: 调 BN 层而非最后层，且校准只是附带效果

**为何朴素方法不够**:
- 在目标域上最小化 entropy：可能把所有概率推向极端（过自信），实际上恶化校准
- 直接用 UTS 的加权 NLL：没有偏移程度 ρ 的控制——不知道保守到什么程度是安全的

**缺失的机制**: 一个在无标注目标数据上可计算、有理论保证、且保守程度可控的最后层校准目标

## Method Thesis
- **一句话论点**: 围绕源域 predictor q_s(y|z) 构建 KL-ball ambiguity set，最小化最坏情形 Brier score 的 strong dual 是一个仅涉及最后层参数的凸无标注目标，其最优解附带显式校准证书。
- **为何是最小充分干预**: 不引入新架构、不需要目标域标注、不修改 backbone——只是重新定义最后层的优化目标
- **为何适时**: DRO 框架成熟（Kuhn 2024 综述）但从未应用于 post-hoc 校准；VBLL 等最后层方法的崛起证明仅最后层也能提供强不确定性估计

## Contribution Focus
- **核心贡献**: DRO 形式化 + strong duality + 凸性证明 + 校准证书（一个完整的理论-方法包）
- **辅助贡献**: ρ-adaptive 算法——根据无标注目标数据的偏移程度自动选择 ambiguity radius
- **明确非贡献**: 不提出新架构；不做大规模实验对比（focused theory paper with clean validation）

## Proposed Method

### Complexity Budget
- **冻结/复用**: Backbone 完全冻结；使用缓存的 frozen features z = f(x)
- **新可训练组件**: 仅最后层 head 参数 θ = (W, b)——与源域 head θ_s 的偏差 Δθ = θ - θ_s
- **刻意不使用的诱人添加**: 不用 BN 适配、不用 LoRA、不用 ensemble、不用额外网络预测 T(x)

### System Overview
```
输入: 源域训练好的模型 f_θs, 无标注目标数据 {z_1, ..., z_n} (frozen features)
                                    ↓
Step 1: 定义 ambiguity set B_ρ(q_s) = {q : KL(q || q_s) ≤ ρ}
                                    ↓
Step 2: 形式化 DRO 问题: min_θ max_{q ∈ B_ρ} E_z[L_proper(q(y|z), θ)]
                                    ↓
Step 3: Strong duality → dual 目标 D(θ, λ) = λρ + E_z[λ log E_y[exp(L(θ,y,z)/λ)]]
                                    ↓
Step 4: 固定 λ 对 θ 是凸的 → 交替优化 (θ, λ)
                                    ↓
Step 5: 最优 θ* 给出校准证书: ∀q ∈ B_ρ(q_s), E[L(θ*)] ≤ D(θ*, λ*)
                                    ↓
输出: 校准后的 head θ*, 证书值 D(θ*, λ*), 推荐 ρ*
```

### Core Mechanism

**输入/输出**:
- 输入: 缓存的 frozen features {z_i}_{i=1}^n（无标注），源域 head 参数 θ_s，ambiguity radius ρ
- 输出: 校准后的 head 参数 θ*，校准证书上界 C(ρ)

**Primal DRO Problem**:
对 proper scoring rule L（选择 Brier score L_BS(p, y) = ||p - e_y||^2 因其有界且平滑）：

  min_θ  sup_{P: KL(P || P_s) ≤ ρ}  E_P[L_BS(softmax(Wz + b), Y)]

其中 P_s 是源域联合分布 P_s(Z, Y) = P_t(Z) · q_s(Y|Z)——即用源域 classifier 在目标域 features 上的预测。

**Strong Duality (Theorem 1)**:
由 Donsker-Varadhan 变分表示，上述 DRO 问题等价于:

  min_θ min_{λ>0}  λρ + E_{z~P_t}[λ · log(Σ_y q_s(y|z) · exp(L_BS(p_θ(z), y) / λ))]

其中 p_θ(z) = softmax(Wz + b)。

**解读**: dual 目标分解为两项:
1. λρ: 保守性项——ρ 越大越保守
2. Log-sum-exp 项: soft worst-case loss——由源域预测 q_s 加权的指数化损失

**凸性 (Theorem 2)**:
- 固定 λ，目标对 θ 是凸的（因为 Brier score 对 p 是凸的，softmax 的对数是凹的，整体 composition 可控）
- 固定 θ，目标对 λ 是凸的（standard DRO dual property）
- 因此交替最小化 (θ, λ) 收敛到全局最优

**校准证书 (Theorem 3)**:
最优解 (θ*, λ*) 满足: 对任何 P 使得 KL(P || P_s) ≤ ρ，

  E_P[L_BS(p_{θ*}(z), Y)] ≤ D(θ*, λ*) = λ*ρ + E_z[λ* · log(Σ_y q_s(y|z) · exp(L_BS(p_{θ*}(z), y) / λ*))]

右边完全可计算（不需要目标标注），是显式上界。

**算法**: 交替梯度下降
```
初始化: θ = θ_s, λ = 1.0
for t = 1, ..., T:
    θ ← θ - η_θ ∇_θ D(θ, λ)    # 仅更新最后层
    λ ← max(0, λ - η_λ ∂D/∂λ)   # 更新 dual variable
返回 θ*, C(ρ) = D(θ*, λ*)
```

复杂度: O(nK) per iteration（n 样本，K 类），与标准 TS 优化相当。

### ρ-Adaptive 选择（辅助贡献）

**核心想法**: ρ 不应是超参数，而应从数据中估计。

**方法**: 用 maximum mean discrepancy (MMD) 或 Fisher divergence 估计源域与目标域在 feature space 的偏移程度 δ，然后设 ρ = g(δ)，其中 g 是单调映射（从理论分析中推导，或用简单的线性/对数关系）。

**定理 4 (ρ 选择指导)**:
若 feature-space 偏移满足 d_TV(P_t(Z), P_s(Z)) ≤ δ，则存在常数 C 使得目标域校准风险被控制当 ρ ≥ Cδ。

### Failure Modes and Diagnostics
- **ρ 过大**: 目标过保守，预测趋向均匀分布 → 检测: 证书值 C(ρ) 随 ρ 增大是否饱和
- **ρ 过小**: 不够鲁棒，和标准 TS 一样退化 → 检测: 证书值是否接近源域 loss
- **source classifier 极差**: DRO 无法修复已破碎的特征 → 前置条件: 源域 accuracy > 50%（优于随机）

### Novelty and Elegance Argument
- **最近工作**: Zhang et al. 2021 做了 DRO for label shift，但是训练时且不针对校准；UTS 是无监督校准但 ad-hoc 无证书；Yu 2022 做多域 TS 有 OOD bound 但需多源域数据
- **精确差异**: 这是第一个 (1) 将 DRO 应用于 post-hoc 最后层校准 (2) 在无标注目标数据下工作 (3) 提供显式可计算校准证书 的框架
- **为何 focused**: 整篇论文只有一个核心对象——DRO dual objective。所有定理都围绕这一个对象展开。没有额外模块。

## Evaluation Sketch
- **验证方式**: (1) 在 CIFAR-10/100-C corruption 基准上对比 TS、UTS、PTS、多域 TS (2) 在 DomainNet/OfficeHome 上做 real shift 评测 (3) 展示证书值 vs 实际 ECE 的相关性
- **关键指标**: ECE、NLL、证书值 C(ρ)、证书 tightness ratio = 实际 risk / C(ρ)
- **成功信号**: ECE/NLL 优于 UTS；证书 tightness ratio < 3（证书非空洞）
- **失败信号**: 证书太松（ratio > 10），或 DRO 目标过保守导致准确率显著下降

## Resource Estimate
- Scale: SMALL (1-1.5 person-weeks)
- Compute: LOW (CPU 或单 GPU，操作缓存 logits)
- Data: Available (CIFAR-C, DomainNet, OfficeHome 均为公开数据集)
