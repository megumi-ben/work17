# Research Proposal: Minimax Proxy Certificates for Machine Unlearning

## Problem Anchor
- **Bottom-line problem**: 现有机器遗忘质量评估指标（UA, MIA 等）仅依赖有限次黑盒查询，无法提供遗忘是否真正发生的可靠保证。
- **Must-solve bottleneck**: 所有黑盒验证方法在理论上是否存在根本性脆弱性？如果是，突破此限制需要什么最小额外信息？
- **Non-goals**: 不是要提出另一个新的 proxy 指标；不是要改进遗忘算法本身；不是要构建完整的遗忘评测框架。
- **Constraints**: 理论结果必须贴近实际（非仅限线性模型）；白盒证书必须在合理计算预算内可算（不依赖完整 Hessian）；目标 venue ICML。
- **Success condition**: (1) 给出非平凡的黑盒查询复杂度下界定理；(2) 构造具体的白盒最小证书并证明其充分性；(3) 实证展示现有 proxy 在定理预测的条件下确实系统性失败。

## Skeleton
- State A: 审稿人认为遗忘验证的脆弱性是工程可修复的
- State B: 审稿人理解这是信息论壁垒，且知道突破它的最小必要条件
- Skeleton Path: Step 1 (形式化验证博弈) → Step 2 (不可区分模型对构造) → Step 3 (查询复杂度下界) → Step 4 (白盒证书充分性) → Step 5 (实证验证)

## Technical Gap

**当前方法失败点**: 所有现有遗忘验证方法（MIA-based, UA, backdoor-based, conformal）本质上都是黑盒方法——它们只观察模型在有限次查询上的输入-输出行为。Zhang et al. (2024) 经验性地展示了这些方法可被对抗性遗忘流程绕过，但未给出理论解释。

**为什么朴素修复不够**: 增加查询次数、使用更复杂的攻击策略、组合多种 proxy——这些只是在黑盒范式内做优化，无法根本解决问题。如果不可区分性是信息论层面的，那么有限查询的黑盒方法永远无法提供可靠保证。

**最小充分干预**: 引入白盒信息——至少一类关于模型内部参数/梯度的统计量。关键洞察是：遗忘在参数空间留下的痕迹比在输出空间留下的痕迹更持久、更难掩盖。

**核心技术 claim**: 在 minimax 意义下，Q 次黑盒查询的遗忘验证存在信息论下界 Ω(d/Q)（d 为相关参数维度）；而 O(1) 次白盒 trace 查询可突破此下界。

## Method Thesis
- **One-sentence thesis**: 我们证明有限查询黑盒遗忘验证在 minimax 意义下必然可被欺骗，并构造基于 layerwise gradient trace 的最小白盒证书族来突破此限制。
- **Why this is the smallest adequate intervention**: 只需证明一个下界 + 一个上界，加上验证性实验。不需要新的训练框架、新的遗忘算法、或新的基准数据集。
- **Why timely**: Retrain equivalence 已被证明不可能 (Yu et al., 2025)；验证已被证明脆弱 (Zhang et al., 2024)；但"为什么脆弱"和"至少需要什么"这两个根本问题仍未回答。

## Contribution Focus
- **Dominant contribution**: 遗忘验证的信息论下界——证明黑盒有限查询验证在 minimax 意义下必然脆弱
- **Supporting contribution**: 白盒最小证书族的构造与充分性证明
- **Explicit non-contributions**: 不提出新的遗忘算法；不构建新的评测基准；不做大规模 benchmark 比较

## Proposed Method

### Complexity Budget
- **Frozen / reused**: 现有遗忘算法（Gradient Ascent, NPO, SCRUB 等）作为被评测对象；现有 proxy 指标（UA, MIA, MIAU, ES, EM）作为黑盒 baseline
- **New components**: (1) 形式化验证博弈模型 (2) 不可区分模型对构造算法 (3) Layerwise Gradient Trace Certificate (LGTC)
- **Intentionally excluded**: 不做 conformal prediction 扩展；不做跨模态统一；不做 meta-evaluation ranking

### System Overview
```
输入: 遗忘模型 M_u, 遗忘集 D_f, 保留集 D_r

理论部分:
  1. 定义验证博弈 G(V, P, Q) — 验证者 V vs 模型提供者 P, 查询预算 Q
  2. 构造不可区分对 (M_u*, M_f*) — 黑盒查询下统计距离 < ε
  3. 推导下界 Theorem: ∀ 黑盒验证者, ∃ 对抗策略使失败率 ≥ 1 - O(Q·d^{-1})

构造部分:
  4. 定义 LGTC(M, D_f) = {tr(∇_l L(M, x)^T ∇_l L(M, x)) | l ∈ layers, x ∈ D_f}
  5. 证明上界 Theorem: LGTC 在 O(|D_f|·L) 次白盒查询内可区分真/伪遗忘

实证部分:
  6. 在 ResNet/ViT + CIFAR/ImageNet 和 LLM + TOFU/MUSE 上验证
```

### Core Mechanism: 不可区分模型对构造

**构造思路**: 给定真正执行遗忘的模型 M_u，构造一个"伪遗忘"模型 M_f，使得：
- M_f 在输出层行为上与 M_u 在 Q 次查询内统计不可区分
- M_f 的内部参数仍保留对 D_f 的信息

**具体方法**:
1. 从原始模型 M_orig 出发，对 M_orig 做投影式遗忘：仅修改输出层附近的参数使得对 D_f 的预测符合"已遗忘"的统计特征
2. 保持深层参数不变（或仅做微小扰动），使 D_f 的信息仍编码在中间表征中
3. 证明此构造在有限查询下与真正的全参数遗忘不可区分

**形式化**: 定义总变差距离 TV(M_u(·|x), M_f(·|x)) 在查询分布上的期望，证明此期望可以被控制在 O(Q^{-1/2}) 量级。

### Core Mechanism: Layerwise Gradient Trace Certificate (LGTC)

**定义**: 对模型 M 和样本集 S，定义第 l 层的 gradient trace 为：
$$\tau_l(M, S) = \frac{1}{|S|} \sum_{x \in S} \text{tr}\left(\nabla_{\theta_l} \ell(M, x) \cdot \nabla_{\theta_l} \ell(M, x)^T\right)$$

**Certificate**: 计算 forget set 和 matched control set 的 trace 差异：
$$\Delta_l = |\tau_l(M_u, D_f) - \tau_l(M_u, D_c)|$$

若 $\max_l \Delta_l > \gamma$（阈值），则判定遗忘不完整。

**充分性证明思路**: 若模型参数仍编码 D_f 信息，则 D_f 上的梯度必然与 D_c 上的梯度在某些层有系统性差异（信息几何论证）。真正遗忘的模型应使 D_f 和 D_c 在所有层的梯度统计量趋同。

**计算成本**: O(|D_f| · L · d_l) 次前向-反向传播，其中 L 是层数，d_l 是每层参数维度。可通过 Hutchinson estimator 近似 trace 降低成本。

### Failure Modes and Diagnostics
- **Failure mode 1**: 理论模型过于简化，定理假设不被实践满足 → **缓解**: 在多种架构上做实证验证，展示定理预测与实验结果的定性一致性
- **Failure mode 2**: LGTC 计算成本对超大模型不可行 → **缓解**: 使用 Hutchinson trace estimator + 层采样策略
- **Failure mode 3**: 某些遗忘方法可能同时修改深层参数使 LGTC 也失效 → **缓解**: 理论上分析 LGTC 的攻击面，给出 LGTC 有效的充分条件

### Novelty and Elegance Argument
- **Closest work**: Zhang et al. 2024 "Verification is Fragile" — 经验性展示验证可被绕过
- **Exact difference**: 本工作从经验观察升级为信息论下界 + 构造性白盒证书，解答"为什么脆弱"和"至少需要什么"两个根本问题
- **Elegance**: 一个定理回答"不可能做到什么"，一个定理回答"可以做到什么"，实证验证两者预测。结构简洁对称。

## Evaluation Sketch
- **验证方式**: (1) 在 controlled setting 下验证不可区分构造确实能骗过现有 proxy (2) 在同一 setting 下验证 LGTC 能正确检测伪遗忘 (3) 跨架构/跨遗忘方法泛化验证
- **Key metric**: 黑盒 proxy 的 FPR/FNR vs LGTC 的 FPR/FNR 在不同 Q 和模型规模下的对比
- **Success**: 黑盒 proxy 的 FNR 随攻击增强趋向 50%（随机猜测），而 LGTC 保持 < 5%
- **Failure**: LGTC 在实践中也被轻易绕过，或计算成本不可接受

## Resource Estimate
- Scale: MEDIUM (6-10 person-weeks)
- Compute: MEDIUM (多 GPU 实验，但非大规模预训练)
- Data: Available (CIFAR-10/100, ImageNet subset, TOFU, MUSE)
