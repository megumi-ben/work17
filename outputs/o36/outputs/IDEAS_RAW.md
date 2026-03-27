# Generated Research Ideas (Raw)

**Direction**: Shift-Aware Selective Conformal Prediction
**Date**: 2026-03-20
**Model**: gpt-5.4
**Landscape source**: LANDSCAPE.md (full /lit-survey)
**Ideas generated**: 10
**Codex thread ID**: 019d0957-fc84-76b3-af7b-47f964a1be8e

---

## IDEA-01: Per-Instance Effective Sample Size Governs Shift-Aware Selective Conformal Prediction
- **Thesis**: We show that 在偏移下逐实例的有效校准样本量 N_eff(x) 决定了是否应预测，通过证明 coverage gap ≤ c·sqrt(log(1/δ)/N_eff(x)) + nuisance error，只需在 N_eff 超过阈值时预测即可。
- **Gap addressed**: G1 (逐实例最优拒判策略), G4 (权重误差传播)
- **Core mechanism**: 定义局部加权 v_i(x) = K_h(X_i, x)·ŵ(X_i)，N_eff(x) = (Σv_i)²/Σv_i²。证明覆盖缺口的非渐近局部界，以此为基础设计 accept/reject gate。关键洞察：偏移下主要失败模式是局部校准质量不足，不是模型熵。
- **Non-obvious because**: 质疑者会说"直接用预测不确定性做阈值就行"，但偏移下覆盖失败的根本原因是局部缺乏校准样本，不是模型置信度低。
- **Contribution type**: new method + theoretical result
- **Risk**: LOW — 主要需要加权集中不等式加一个简单 gate
- **Effort**: 2-3 person-weeks
- **Closest work**: Tibshirani et al. Weighted CP (NeurIPS 2019) — delta: 逐实例 gate + 非渐近局部最优性，不是仅全局加权

---

## IDEA-02: Weight Clipping Becomes Valid When It Is an Abstain Policy
- **Thesis**: We show that 重要性权重裁剪可以从有偏启发式变成有效的选择性 CP 规则，只需在权重本应被裁剪的点上拒判。
- **Gap addressed**: G1 (逐实例拒判), G4 (权重误差)
- **Core mechanism**: 设 A_τ(x) = 1{ŵ(x) ≤ τ}。仅在 accepted 点上运行加权 CP。在已知 w 时给出精确的选择性覆盖；在估计 w 时松弛仅依赖于比率估计误差。方差-拒判前沿在 τ 中显式可得。
- **Non-obvious because**: 质疑者说"clipping 是老技术"，但没人将裁剪区域本身变成恢复有效性的拒判集。
- **Contribution type**: new method / diagnostic
- **Risk**: LOW — 证明是一个干净的重新解释
- **Effort**: 1-2 person-weeks
- **Closest work**: CLISF weight clipping (OpenReview 2025) — delta: 裁剪不再是近似工具而是决策规则本身

---

## IDEA-03: A Phase Transition Between Shift Magnitude and Necessary Rejection
- **Thesis**: We show that 任何有限样本有效的选择性 conformal 预测器必须拒绝至少密度比尾部使得 conformal 分位数统计不可识别的区域。
- **Gap addressed**: G2 (覆盖缺口→最优拒判率)
- **Core mechanism**: 将 accepted-set 覆盖归约为加权分位数检验。若候选 accepted 区域 A 的 N_eff(A) 低于 c·α⁻²·log(1/δ)，构造两个在 A 上从校准数据无法区分但导致相反覆盖行为的目标分布。这给出了拒判率关于密度比尾部或 overlap defect 的下界。
- **Non-obvious because**: 领域的默认直觉是更聪明的不确定性得分可以拯救覆盖；该定理表明障碍是信息论的，不是算法的。
- **Contribution type**: theoretical result / negative result
- **Risk**: HIGH — 需要尖锐的 minimax 下界
- **Effort**: 4-6 person-weeks
- **Closest work**: Barber et al. AoS 2023 — delta: 必要拒判定律，不仅是覆盖偏差上界

---

## IDEA-04: When Do Conformal Scores Suffice for Shift-Aware Abstention?
- **Thesis**: We show that 仅基于 conformal 得分的拒判当且仅当 target/source 似然比在局部覆盖缺口上满足单调似然比关系时才最优，否则任何得分拒判规则可以任意次优。
- **Gap addressed**: G3 (conformal 得分作为偏移检测器)
- **Core mechanism**: 将最优 gate 写成局部超额 miscoverage Δ(x) 的 Neyman-Pearson 检验。当标量得分 s(x) 是该检验的充分统计量时（即 s(x), w(x), Δ(x) 之间存在单调似然比关系），得分拒判才最优。给出匹配得分边际但有害区域不相交的反例。
- **Non-obvious because**: 常见信念是大 conformal 得分已经检测到有害偏移；但当安全和不安全的偏移点共享相同得分直方图时此信念失败。
- **Contribution type**: theoretical result / diagnostic / negative result
- **Risk**: HIGH — 精确刻画需要严格
- **Effort**: 4-5 person-weeks
- **Closest work**: SCRC (2025) — delta: 偏移下得分拒判的充分性/不可能性定理

---

## IDEA-05: Localized Exchangeability Testing for Per-Instance Selective Conformal
- **Thesis**: We show that 全局偏移检测可以通过仅在通过无标签局部可交换性检验的cell内预测来转化为逐实例拒判/预测映射。
- **Gap addressed**: G5 (TDS 全局→conformal 逐实例)
- **Core mechanism**: 分离无标签 source/target 协变量，构建粗分区，运行逐 cell 的 e-检验或精确两样本检验，仅接受未拒绝的 cell，在 accepted cell 内的独立标签分割上校准 CP。当 accepted cell 可交换时有效性精确，否则有检验相关的松弛项。
- **Non-obvious because**: 质疑"TDS 是全局的所以不能帮助逐实例决策"——错误，因为 CP 只需要在 accepted 子集上满足假设。
- **Contribution type**: new method / new formulation
- **Risk**: MEDIUM — 分区必须平衡功效和样本量
- **Effort**: 2-3 person-weeks
- **Closest work**: TDS (Klivans et al., COLT 2024) — delta: 局部接受而非全分布接受/拒绝

---

## IDEA-06: Orthogonal Selective Conformal Prediction Under Estimated Shift Weights
- **Thesis**: We show that 选择性覆盖可以通过将加权 conformal 校准与 accepted set 的双重鲁棒正交矩耦合，使其对密度比估计误差一阶不敏感。
- **Gap addressed**: G4 (权重估计误差)
- **Core mechanism**: 将 accepted-set miscoverage 表示为 E_P[w(X){1(Y∉Ĉ(X))-α}A(X)]，然后用结果回归 m(x) 增广得到 Neyman-正交得分。关键定理使松弛与比率和回归误差的乘积成比例，而非求和。
- **Non-obvious because**: 质疑"比率误差污染校准和选择，所以没希望"——如果矩正交且 gate 在独立分割上学习则不然。
- **Contribution type**: new method + theoretical result
- **Risk**: MEDIUM — 需要干净的交叉拟合和正交性
- **Effort**: 3-4 person-weeks
- **Closest work**: Yang et al. 2022 Doubly Robust Calibration — delta: accepted-set 覆盖和通过拒判的 nuisance 误差传播

---

## IDEA-07: Anytime Shift-Aware Selective Conformal via Predictable E-Process Gating
- **Thesis**: We show that 从无标签协变量构建的 e-process 可以为在线 conformal 预测设门，使覆盖在每个停止时间有效，同时拒判追踪非平稳偏移。
- **Gap addressed**: G6 (在线选择性 CP 缺乏偏移刻画), G7 (e-values 未与偏移结合)
- **Core mechanism**: 从协变量或得分残差构建可预测 gate A_t，仅在 e-process E_t 低于边界时预测，在 accepted rounds 上运行在线 conformal。结果是任意时间的选择性有效性加上以偏移过程的变差预算表示的拒判界。
- **Non-obvious because**: 质疑"自适应 gating 破坏在线有效性"——如果 gate 仅依赖过去数据和当前无标签协变量则不然。
- **Contribution type**: new method + theoretical result
- **Risk**: MEDIUM — 在线可预测性和有效性微妙交互
- **Effort**: 3-4 person-weeks
- **Closest work**: OnlineSCI (2025) — delta: 显式偏移刻画和 e-value gating 而非对称处理所有轮次

---

## IDEA-08: Risk-Coverage Curves Under Shift Are Quantile-Transport Warps
- **Thesis**: We show that 对任何单调不确定性 gate，目标 risk-coverage 曲线是源曲线与不确定性分位数上的 transport map 的复合，加上一个衡量条件误差漂移的残差项。
- **Gap addressed**: G8 (偏移下 risk-coverage 曲线的理论刻画)
- **Core mechanism**: 若 gate 为 A_t(x) = 1{u(x) ≤ t}，则目标覆盖水平 c 对应 t = F_Q⁻¹(c)。因此目标 RC 曲线为 R_Q(c) = R_P(T(c)) + residual，其中 T = F_P ∘ F_Q⁻¹。无标签目标数据可识别 T，故大部分退化在看到目标标签前是可预测的。
- **Non-obvious because**: 质疑"偏移下 risk-coverage 纯粹是经验的"——错误，大部分只是一维分位数传输。
- **Contribution type**: theoretical result / diagnostic
- **Risk**: MEDIUM — 主要贡献是分解，不是新预测器
- **Effort**: 2-3 person-weeks
- **Closest work**: Ortiz 2026 VQA abstention — delta: 形式化的 transport 定理和可测量的失败项

---

## IDEA-09: Exchangeability by Trimming: Abstention as Distribution Repair
- **Thesis**: We show that 最大有效选择性 conformal 规则可以公式化为最大的保留目标子集，其协变量分布可以被修剪到与校准近似可交换。
- **Gap addressed**: G5 (TDS→conformal 桥梁), G1 (逐实例最优拒判)
- **Core mechanism**: 求解 maximize Q(A) subject to IPM(P_X, Q_X|A) ≤ ε，然后在修复的子集上校准。对偶性将优化器转化为 MMD 或 OT witness 函数上的阈值，给出具体的拒判得分和 O(ε) 的覆盖松弛。
- **Non-obvious because**: 质疑"修复分布与预测推断是分开的"——错误，因为 CP 有效性首先是关于采样方案的声明。
- **Contribution type**: new formulation + theoretical result
- **Risk**: MEDIUM — 修复目标需要仔细松弛
- **Effort**: 3-5 person-weeks
- **Closest work**: Wasserstein-regularized CP (ICLR 2025) — delta: 不是全局膨胀所有集合，而是选择性修剪目标直到可交换性恢复

---

## IDEA-10: Learn a Two-Dimensional Abstention Frontier, Then Test It
- **Thesis**: We show that 最优偏移感知 accept/reject 规则可以作为模型不确定性和偏移严重度平面上的 frontier 来学习，然后通过偏移加权的 conformal 风险控制来认证。
- **Gap addressed**: G1 (逐实例拒判), G7 (自适应覆盖 + 偏移)
- **Core mechanism**: 使用 gate g_{a,b}(x) = 1{u(x) ≤ a, s(x) ≤ b}，其中 u 是 conformal 不确定性，s 是偏移得分。应用 Learn-then-Test/CRC 到加权损失，选择拒判最少的认证 frontier。
- **Non-obvious because**: 质疑"这只是 CRC 贴到拒判上"——真正新颖的是 2D frontier 视角：偏移下选择性覆盖变成可搜索的单侧加权风险证书。
- **Contribution type**: new method / new formulation
- **Risk**: MEDIUM — frontier 类必须足够简单以认证但足够丰富以有效
- **Effort**: 2-3 person-weeks
- **Closest work**: Learn Then Test (Angelopoulos & Bates, 2025) — delta: 认证的对象是偏移加权下的拒判 frontier 本身
