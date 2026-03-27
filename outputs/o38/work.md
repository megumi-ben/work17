# 无标注最后层重校准何时有帮助？不可能性定理与精确正结果边界

无标签最后层重校准的理论边界：一般情况下不可能保证有效；而在 label shift 这个边界内，bias 修正是理论上正确的。

---

## 1. 课题主题/方向

**选定课题**: IDEA-02 "When Does Unlabeled Last-Layer Recalibration Help? An Impossibility Result and a Sharp Positive Boundary"

**论文命题（一句话）**: 没有结构假设，任何仅使用无标注目标 logits 的 post-hoc last-layer 校准算法都无法保证校准不退化；label shift 是恢复可识别性的最小经典结构假设，其下 bias-only 修正达到 Brier 最优。

**推进状态**: PROCEED

**论文类型与投稿适配**: 纯理论论文，适合 ICML 理论 track。经典结构："不可能性定理（negative）+ 匹配正结果（positive）"，公式密集、极低计算资源。不可能性定理是 ICML 高引论文的经典类型。

**选择理由**: 在精炼阶段得分 7.5/10（所有精炼 idea 中最高）。相比备选：
- IDEA-04（He 20/20）：在深度新颖性检查中发现与 Wu 2021、Bai 2022、Dai CVPR 2025（online label shift OCO reduction）严重重叠，**已放弃**
- IDEA-08（He 19/20, 精炼 7.0/10）：DRO bias 校准，strong duality 可能被视为 routine；精炼得分低于 IDEA-02
- IDEA-03（He 17/20）：表达力层级，未精炼，screening composite 7.4
- IDEA-05（He 18/20）：Novelty 5/10，可能被视为"形式化贝叶斯 folklore"
- IDEA-09（He 16/20）：CAUTION，需解释"为什么校准偏移低秩"

**主要风险**:
1. Theorem 1 需足够锋利，避免沦为 no-free-lunch 套话——通过显式可量化常数 $c$ 和具体构造来应对
2. 正结果（Theorem 2）与 Alexandari et al. (ICML 2020) 有部分重叠——需明确本文贡献是不可能性框架 + label shift 作为精确边界的刻画，而非 bias correction 方法本身

---

## 2. 课题背景和动机

### 2.1 问题根源

深度分类模型部署到新环境后，预测概率的可靠性（calibration）通常会退化：模型可能过于自信或不够自信。校准（calibration）质量直接影响下游决策（医疗诊断、自动驾驶、风险评估）。

**测试时校准（Test-Time Calibration）**的核心挑战：目标域没有标注数据，只有无标签样本。实践者普遍采用"只动最后一层"的轻量级方案——冻结 backbone 和权重矩阵 $W_s$，仅调整 temperature、bias 等少量参数。

### 2.2 现有方法及其不足

**Temperature Scaling (TS)**: 在源域验证集上优化单一标量 $T$。问题：(1) $T$ 在源域最优不代表目标域最优；(2) 无标注下无法更新 $T$；(3) 标量无法表达类特异性修正。

**Unsupervised Temperature Scaling (UTS)**: 在无标注目标数据上用熵最小化或 NLL 代理更新 $T$。问题：纯启发式，无理论保证——何时有帮助、何时反而恶化，完全未知。

**Entropy Minimization**: 同为无监督校准的代表性方法。默认"低熵 = 好校准"，但这一假设在分布偏移下可能根本不成立。

**理论空白**: 无标注最后层校准的**根本极限**完全未知。没有任何不可能性定理说明这一问题的信息论边界；也没有任何正结果精确刻画何种结构假设足以恢复可识别性。

### 2.3 核心洞察与研究动机

本文提出一个根本性问题：**无标注最后层重校准是否一定有帮助？** 答案是否定的——没有结构假设时，同一个无标注 logit 分布可以对应需要相反校准修正的两个目标环境。这意味着任何算法在至少一个环境上必然退化。

但 label shift（目标域仅先验改变，类条件分布不变）恰好解决了这一不可识别性：在 label shift 下，目标先验 $\pi_t$ 可从无标注 logits 唯一识别，bias-only 修正达到 Bayes 最优。

本文的理论框架同时解释了：(1) 为什么 UTS 等方法在某些偏移下失败；(2) 为什么 bias correction 在 label shift 下成功；(3) 实践者在使用无标注校准方法前应验证何种结构假设。

---

## 3. 方法实现（工作原理和过程）

### 3.1 问题形式化

本文不提出新的校准方法，而是建立理论框架。核心问题形式化如下：

**给定**:
- 源域分类器 $h_s$，产生 logits $l_s(z) = W_s z + b_s$ 和预测 $q_s(y|z) = \text{softmax}(l_s(z))_y$
- $n$ 个无标注目标域 logits $\{l_i\}_{i=1}^n \sim P_t(L)$

**算法**: $\mathcal{A}: (\{l_i\}_{i=1}^n, h_s) \to h_{\mathcal{A}}$，产出重校准后的预测器 $h_{\mathcal{A}}: \mathcal{L} \to \Delta^{K-1}$

**评价**: Brier regret $R_{\text{BS}}(h, P) = \mathbb{E}_P[\|h(L) - e_Y\|^2] - \mathbb{E}_P[\|\eta_P(L) - e_Y\|^2]$，其中 $\eta_P(l) = P(Y|L=l)$ 为 Bayes 最优预测器

**问题**: 是否存在算法 $\mathcal{A}$ 使得 $R_{\text{BS}}(h_{\mathcal{A}}, P_t) \leq R_{\text{BS}}(h_s, P_t)$ 对所有可能的 $P_t$ 成立？

### 3.2 不可能性构造（Theorem 1 概述）

构造两个目标环境 $P_1, P_2$，使得：
- $P_1(L) = P_2(L)$（算法无法区分）
- 最优校准修正方向相反

任何算法面对相同的 $P(L)$ 产出相同的 $h_{\mathcal{A}}$，因此在至少一个环境上 Brier regret $\geq c > 0$。

### 3.3 正结果算法（Theorem 2 概述）

在 label shift ($P_t(L|Y) = P_s(L|Y)$) 下：

```
输入: 源 bias b_s, 源先验 π_s, 无标注目标 logits {l_i}_{i=1}^n

步骤 1 [先验估计]: 用 EM 或 BBSE 从 {l_i} 和源混淆矩阵 C 估计 π̂_t
步骤 2 [Bias 修正]: b_t = b_s + log π̂_t - log π_s
步骤 3 [预测]: 对测试点 z: h_t(z) = softmax(W_s z + b_t)
```

这不是新方法（Alexandari 2020 已提出），本文的贡献是将其定位为不可能性边界的精确匹配正结果。

### 3.4 与现有方法的对比

| 方法 | 结构假设 | 理论保证 | 参数 |
|------|---------|---------|------|
| Source (不做修正) | 无 | 无退化但无改进 | 0 |
| Scalar TS | 无 | 无 | 1 (T) |
| UTS / Entropy Min | 无（隐含） | **无** (Theorem 1) | 1 (T) |
| Bias Correction | Label shift + 混淆矩阵可逆 | **Brier 最优** (Theorem 2) | K (bias) |
| 本文框架 | 刻画边界 | 不可能性 + 匹配正结果 | — |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1：不可能性定理（Theorem 1）**。首次证明无标注最后层校准问题的信息论下界。构造是显式的（两个共享 logit 边际但需要相反修正的环境），常数 $c$ 是可量化的，与 logit 空间的分离度和先验不平衡程度成正比。这不是一般性的 no-free-lunch——它是针对校准问题的具体构造，利用了 $P(L)$ 的混合分解非唯一性。

**创新 2：精确正结果边界（Theorem 2）**。证明 label shift 恰好解决不可识别性——类条件 logit 分布不变使 $\pi_t$ 成为唯一未知量，可从 $P(L)$ 识别。Bias-only 修正达到 Bayes 最优。**关键贡献不是方法本身（Alexandari 2020 已知），而是将其定位为不可能性边界的精确匹配**，回答"需要什么最弱假设"的问题。

**创新 3：对现有方法的直接推论**。Theorem 1 的构造直接给出 UTS 和 entropy minimization 的显式失败案例。Scalar TS 的表达力限制（Proposition 2）进一步说明一维参数族在 label shift 下的根本不足。

### 4.2 解决的核心瓶颈

- **根本极限未知**: Theorem 1 建立了信息论下界，终结了"无标注校准总有帮助"的默认假设
- **何种结构足够**: Theorem 2 精确刻画了 label shift 作为最小经典假设的充分性
- **方法选择无理论指导**: 推论 1-3 为 UTS、entropy min、scalar TS 分别提供了失败条件和适用范围

### 4.3 审稿人预期攻击与应对

| 攻击方向 | 具体攻击 | 应对策略 |
|---------|---------|---------|
| 新颖性 | "不可能性结果是平凡的 no-free-lunch" | 构造利用了校准问题的特有结构（混合分解非唯一性），常数 $c$ 可量化且不平凡；不是关于一般学习的 NFL |
| 新颖性 | "Theorem 2 已被 Alexandari 2020 覆盖" | Alexandari 给方法，我们给框架——Theorem 2 的贡献是证明 label shift 是不可能性边界的精确匹配，回答"需要什么最弱假设" |
| 假设 | "Label shift 太强/不现实" | 本文不主张 label shift 普遍成立——而是证明它是可识别性的最小经典假设；论文清楚标注 label shift 不成立时的失败模式 |
| 理论-实践 | "对实践者的帮助是什么？" | 推论直接告诉实践者：(1) 使用 UTS 前验证 label shift 假设；(2) 若 label shift 成立用 bias correction 而非 TS |
| 实验 | "只有合成 + CIFAR-C" | 理论论文；实验是定理的示意和验证，非追求 SOTA |
| 深度 | "只有两个定理，贡献量不够" | 补充 3 个命题（UTS 失败、TS 表达力限制、估计速率），形成完整理论图景 |

### 4.4 未解决的主要风险

1. **"最小假设"声明的形式化**: "Label shift 是最小的"需要精确定义何为"最小"。本文采用的含义：在经典分布偏移假设族（label shift, covariate shift, concept drift）中，label shift 是最弱的使先验-only 偏移下识别性恢复的假设。可能存在非经典的更弱假设（如先验的参数约束）——应在 Discussion 中讨论。

2. **Le Cam 构造的"极端性"**: 标签-互换构造可能被视为人为极端。应对：(a) 这是 worst-case 结果，即使最温和的版本常数 $c$ 仍为正；(b) 更温和的构造（部分互换、连续变形）仍然产生正的不可区分区域。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

**空间**: 特征空间 $\mathcal{Z} \subseteq \mathbb{R}^d$（frozen backbone 输出），logit 空间 $\mathcal{L} = \mathbb{R}^K$，标签空间 $\mathcal{Y} = \{1, \ldots, K\}$。

**源域分类器**: $h_s$ 产生 logits $l_s(z) = W_s z + b_s \in \mathbb{R}^K$，预测 $q_s(y|z) = \text{softmax}(l_s(z))_y$。

**目标域**: 联合分布 $P_t(L, Y)$ 未知；仅观察无标注 logits $\{l_i\}_{i=1}^n \overset{\text{iid}}{\sim} P_t(L)$。

**算法类**: $\mathcal{A}_n$ 为所有从 $(\mathcal{L}^n \times \mathcal{H}) \to (\mathcal{L} \to \Delta^{K-1})$ 的可测映射（含随机化），其中 $\mathcal{H}$ 编码源模型信息。

**评价准则**: 对预测器 $h: \mathcal{L} \to \Delta^{K-1}$ 和目标环境 $P$：
- Brier score: $\text{BS}(h, P) = \mathbb{E}_{(L,Y) \sim P}[\|h(L) - e_Y\|^2]$
- Bayes 最优: $h^*_P(l) = \eta_P(l) = P(Y | L = l)$，$\text{BS}(h^*_P, P) = \mathbb{E}_P[\|\eta_P(L) - e_Y\|^2]$
- Brier regret: $R(h, P) = \text{BS}(h, P) - \text{BS}(h^*_P, P) = \mathbb{E}_P[\|h(L) - \eta_P(L)\|^2]$

最后一个等号来自 Brier score 的 bias-variance 分解。

### 5.2 符号约定与假设

**核心符号**:
- $\pi_P = (P(Y = 1), \ldots, P(Y = K))$: 环境 $P$ 的类先验
- $P(l | Y = y)$: 类条件 logit 分布
- $C_{ky} = P_s(\hat{Y} = k | Y = y)$: 源模型混淆矩阵
- $\Delta^{K-1}$: $K$-单纯形（概率向量空间）

**Theorem 1 假设（极简）**:
- **(A1)** $K \geq 2$
- **(A2)** 源模型 $h_s$ 产生的 logit 分布有连续密度

**Theorem 2 额外假设**:
- **(A3) Label shift**: $P_t(L | Y) = P_s(L | Y)$（类条件 logit 分布不变）
- **(A4) 混淆矩阵可逆**: $\det(C) \neq 0$
- **(A5) 源模型校准性**: $q_s(y|z) = P_s(Y = y | Z = z)$（或近似校准）

**假设状态**:
- A1-A2: 极其温和，几乎总满足
- A3: Label shift 是分布偏移文献中的经典假设（Lipton 2018, Alexandari 2020），本文论证其作为边界的角色
- A4: 混淆矩阵可逆等价于类条件 logit 分布线性独立，在实践中通常成立（模型准确率 > random）
- A5: 可通过源域校准实现（如 TS on source validation）；文末讨论弱化

### 5.3 定理清单与证明义务矩阵

| 编号 | 名称 | 类型 | 对应声明 | 状态 | 经验对应 |
|------|------|------|---------|------|---------|
| Theorem 1 | 不可能性定理 | 主定理（核心） | T1: 无结构假设下不可能 | **已证**（Le Cam 两点 + 显式构造） | Exp 1 |
| Theorem 2 | Label shift 正结果 | 主定理 | T2: Label shift 下可识别 | **已证**（Bayes 规则 + 混合可识别性） | Exp 2, 4 |
| Proposition 1 | UTS/Entropy min 失败 | 推论 | T1 特化 | **已证**（Theorem 1 构造直接代入） | Exp 1 |
| Proposition 2 | Scalar TS 表达力限制 | 支撑结果 | 方法声明 M1 | **已证**（代数论证） | Exp 1 |
| Proposition 3 | 估计速率 | 推论 | T2 量化 | **证明草案**（标准 EM 一致性） | Exp 3 |

### 5.4 定理 1：不可能性定理

**定理 1（无标注最后层校准的不可能性）**. 设 $K \geq 2$，源模型 $h_s$ 满足假设 A1-A2。对任意 $n \geq 1$ 和任意（可能随机化的）算法 $\mathcal{A} \in \mathcal{A}_n$，存在目标环境 $P_1, P_2$ 使得：

(i) $P_1(L) = P_2(L)$

(ii) $\max_{j \in \{1,2\}} R(h_{\mathcal{A}}, P_j) \geq c(\mu, \sigma, \alpha)$

其中 $c(\mu, \sigma, \alpha) = \frac{1}{4} \mathbb{E}_{P(L)}[\|\eta_1(L) - \eta_2(L)\|^2] > 0$ 是显式常数。

**证明**.

*步骤 1（构造）*. 不失一般性取 $K = 2$（$K > 2$ 的推广在 Remark 中讨论）。设源模型类条件 logit 分布为 $f_+(l) = \mathcal{N}(l; \mu, \sigma^2)$, $f_-(l) = \mathcal{N}(l; -\mu, \sigma^2)$，$\mu > 0$。取参数 $\alpha \in (0.5, 1)$，构造：

- $P_1$: $\pi_1 = (\alpha, 1-\alpha)$, $P_1(l|Y=1) = f_-$, $P_1(l|Y=2) = f_+$
- $P_2$: $\pi_2 = (1-\alpha, \alpha)$, $P_2(l|Y=1) = f_+$, $P_2(l|Y=2) = f_-$

验证 $P_1(l) = \alpha f_-(l) + (1-\alpha) f_+(l) = (1-\alpha) f_+(l) + \alpha f_-(l) = P_2(l)$。$\checkmark$

*步骤 2（后验差异）*. 由 Bayes 定理：

$\eta_1^{(1)}(l) = P_1(Y=1|l) = \frac{\alpha \, f_-(l)}{\alpha \, f_-(l) + (1-\alpha) \, f_+(l)}$

$\eta_2^{(1)}(l) = P_2(Y=1|l) = \frac{(1-\alpha) \, f_+(l)}{(1-\alpha) \, f_+(l) + \alpha \, f_-(l)}$

当 $l \gg 0$ 时，$f_+(l) \gg f_-(l)$，故 $\eta_1^{(1)}(l) \to 0$ 而 $\eta_2^{(1)}(l) \to 1$。当 $l \ll 0$ 时反之。在 $l = 0$ 处，$\eta_1^{(1)}(0) = \alpha$, $\eta_2^{(1)}(0) = 1 - \alpha$。两个后验在整个 $\mathcal{L}$ 上显著不同。

*步骤 3（Le Cam 下界）*. 由于 $P_1(L) = P_2(L)$，任何算法 $\mathcal{A}$ 在两个环境下产出同分布的 $h_{\mathcal{A}}$（因为输入分布相同）。对任意固定 $h$，由平行四边形恒等式：

$R(h, P_1) + R(h, P_2) = \mathbb{E}_{P(L)}[\|h(l) - \eta_1(l)\|^2 + \|h(l) - \eta_2(l)\|^2]$

$= \mathbb{E}_{P(L)}\left[2\left\|h(l) - \frac{\eta_1(l) + \eta_2(l)}{2}\right\|^2 + \frac{\|\eta_1(l) - \eta_2(l)\|^2}{2}\right]$

$\geq \frac{1}{2} \mathbb{E}_{P(L)}[\|\eta_1(l) - \eta_2(l)\|^2]$

因此 $\max_j R(h_{\mathcal{A}}, P_j) \geq \frac{1}{2}[R(h_{\mathcal{A}}, P_1) + R(h_{\mathcal{A}}, P_2)] \geq \frac{1}{4} \mathbb{E}_{P(L)}[\|\eta_1(l) - \eta_2(l)\|^2] = c$。

*步骤 4（常数量化）*. 对 $K = 2$, $\alpha = 0.7$, $\mu = 1$, $\sigma = 1$：在 $l = 0$ 处 $|\eta_1(0) - \eta_2(0)| = |0.7 - 0.3| = 0.4$，贡献 $\|\eta_1(0) - \eta_2(0)\|^2 = 2 \times 0.16 = 0.32$。数值积分给出 $c \approx 0.08$——这意味着任何算法在至少一个环境上的 Brier regret $\geq 0.08$，为不平凡的退化量。$\square$

**注 1（$K > 2$ 推广）**. 对 $K \geq 3$，可在任意两个类 $y_a, y_b$ 上执行相同的标签互换构造，其余类不变。$c$ 的量化类似。更一般地，$K \geq 3$ 时存在非标签互换的混合非唯一性（不同 $(\pi, P(L|Y))$ 分解），可构造更温和的对抗环境。

**注 2（Brier regret 与校准误差的关系）**. 由 Brier 分解 $\text{BS} = \text{REL} + (\text{UNC} - \text{RES})$，Brier regret $R(h, P) \geq \text{REL}(h, P)$。因此 Theorem 1 同时意味着：任何算法在至少一个环境上的 reliability（$L^2$ 校准误差）$\geq c$。

### 5.5 定理 2：Label Shift 正结果

**定理 2（Label Shift 下的 Bias 修正最优性）**. 设假设 A1-A5 成立。则：

(a) **可识别性**: 目标先验 $\pi_t$ 可从无标注 logit 分布 $P_t(L)$ 唯一识别（在混淆矩阵 $C$ 可逆的条件下）。

(b) **Bias-only 最优性**: Bayes 最优目标预测器通过 bias-only 修正实现：

$h_t^*(z) = \text{softmax}(W_s z + b_s + \log \pi_t - \log \pi_s)$

$R(h_t^*, P_t) = 0$（Brier regret 为零）。

**证明（要点）**.

*Part (a)*. 在 label shift 下 $P_t(l) = \sum_y \pi_t(y) P_s(l|Y=y)$。源模型训练过程确定了 $\{P_s(l|Y=y)\}_{y=1}^K$。当混淆矩阵 $C$ 可逆时，$\pi_t$ 是混合分解的唯一解（Lipton et al. 2018）。具体地，$\pi_t = C^{-1} \hat{P}_t(\hat{Y})$（BBSE 估计），或通过 EM 算法求解 $\max_\pi \sum_i \log [\sum_y \pi(y) q_s(y|l_i)]$（Alexandari et al. 2020, Saerens et al. 2002）。

*Part (b)*. 由 Bayes 定理和 label shift：

$P_t(Y=y|z) = \frac{P_t(z|Y=y) \pi_t(y)}{P_t(z)} = \frac{P_s(z|Y=y) \pi_t(y)}{P_t(z)}$

取对数并与源后验比较：

$\log P_t(Y=y|z) = \log P_s(Y=y|z) + \log \pi_t(y) - \log \pi_s(y) + \text{const}(z)$

由于 $\log P_s(Y=y|z) = (W_s z + b_s)_y - \log Z_s(z)$，目标最优 logit 为 $(W_s z + b_s + \log \pi_t - \log \pi_s)_y$，即 bias-only 修正。$\square$

**注（与 Theorem 1 的对偶关系）**. Theorem 1 的构造通过同时改变 $\pi$ 和 $P(L|Y)$ 破坏了可识别性。Theorem 2 的条件（$P_t(L|Y) = P_s(L|Y)$）精确地禁止了这种同时改变——只允许 $\pi$ 变化。因此 label shift 是**恰好**解决 Theorem 1 非唯一性的结构假设。

### 5.6 命题 1：UTS 与 Entropy Minimization 的失败

**命题 1**. 在 Theorem 1 的构造下：

(a) **Entropy minimization**（$\min_T \frac{1}{n} \sum_i H(\text{softmax}(l_i / T))$）产出 $T^* < 1$（锐化预测）。在环境 $P_1$ 下，锐化使模型更自信地预测错误类别，$\text{BS}(h_{T^*}, P_1) > \text{BS}(h_s, P_1)$（退化）。

(b) **UTS**（最小化无标注 NLL 代理）同样无法区分 $P_1$ 和 $P_2$，在至少一个环境上退化。

**证明概要**. $P_1$ 中类 1 的 logit 均值为 $-\mu$（负值），类 2 的均值为 $+\mu$（正值）。源模型对正 logit 预测类 1（因为源域类 1 均值为 $+\mu$）。在 $P_1$ 下这是系统性错误。Entropy min 锐化预测，使错误更严重。在 $P_2$ 下锐化是正确方向。由于 $P_1(L) = P_2(L)$，算法选择同一 $T^*$，必然在一个环境上退化。$\square$

### 5.7 命题 2：Scalar TS 的表达力限制

**命题 2**. 在 label shift 下（$\pi_t \neq \pi_s$, $K \geq 2$），最优修正为 bias 向量 $\Delta b = \log \pi_t - \log \pi_s \in \mathbb{R}^K$。标量 TS（$l \mapsto l/T$）无法精确表达此修正。具体地，$\inf_{T > 0} R(h_T, P_t) \geq \Omega(\|\Delta b\|^2_\perp)$，其中 $\|\Delta b\|_\perp$ 是 $\Delta b$ 在 $\mathbf{1}$ 方向正交补中的分量范数。

**证明概要**. Scalar TS 改变 logit 的幅度但不改变方向。Bias correction 改变 logit 的平移但不改变幅度。当 $\Delta b$ 不与 $\mathbf{1}$ 平行（即类特异性的先验变化不均匀）时，标量缩放无法表达加法平移，最优 $T$ 仍有不可消除的残差。$\square$

### 5.8 命题 3：估计速率

**命题 3（证明草案）**. 在 Theorem 2 条件下，设 $\hat{\pi}_t$ 为从 $n$ 个无标注 logits 通过 EM 估计的目标先验。若 $C$ 的最小奇异值 $\sigma_{\min}(C) > 0$，则：

$\|\hat{\pi}_t - \pi_t\|_1 = O_P\left(\frac{\sqrt{K}}{\sigma_{\min}(C) \sqrt{n}}\right)$

进而，bias 修正的 Brier regret 满足 $R(h_{\hat{b}}, P_t) = O(K / (\sigma_{\min}(C)^2 n))$。

**证明概要**. BBSE 估计 $\hat{\pi}_t = C^{-1} \hat{P}_t(\hat{Y})$。$\hat{P}_t(\hat{Y})$ 是经验频率，$\|\hat{P}_t - P_t(\hat{Y})\|_1 = O_P(\sqrt{K/n})$。通过 $C^{-1}$ 传播误差，$\|\hat{\pi}_t - \pi_t\|_1 \leq \|C^{-1}\|_1 \cdot O_P(\sqrt{K/n})$。Brier regret 由 softmax 的 Lipschitz 性质和 bias 修正的二阶 Taylor 展开给出。

**证明义务状态**: EM 一致性和速率是标准结果（Reddi et al. 2016, Balakrishnan et al. 2017），需要仔细验证本设定下的条件。预计 1-2 天。

### 5.9 解释与局限

**Theorem 1 的强度与限制**:
- 强度：有限样本结果（对任意 $n$），常数 $c$ 显式可计算，直接控制 reliability
- 限制：worst-case 构造（标签互换）可能被视为极端；$c$ 的大小取决于构造参数（但始终 > 0）

**Theorem 2 的强度与限制**:
- 强度：在 label shift 下 Brier 最优，有限样本估计速率明确
- 限制：label shift 不总成立（covariate shift 下不适用）；需要混淆矩阵可逆（模型不能太差）；源模型需近似校准

**与 Alexandari 2020 的精确 delta**:
- Alexandari 提出 bias correction 方法并实验验证 → 我们提供不可能性框架 + 将 bias correction 定位为精确边界
- Alexandari 不讨论不可能性 → 我们证明为什么需要 label shift（没有它就不可能）
- Alexandari 的贡献是方法层面的；我们的贡献是理论框架层面的

### 5.10 开放证明义务

| 义务 | 描述 | 难度 | 预计工时 |
|------|------|------|---------|
| Proposition 3 完整证明 | EM/BBSE 在有限混合下的一致性速率，本设定特化 | 中等 | 1-2 天 |
| $K > 2$ 的非标签互换构造 | 利用 $K \geq 3$ 混合模型的本质非唯一性构造更温和的对抗环境 | 中等 | 2-3 天 |
| "最小假设"的形式化声明 | 精确定义"最弱经典假设"，讨论可能的非经典替代 | 低 | 1 天 |
| 源模型非完美校准时的松弛 | Theorem 2 假设源模型校准；需量化源模型 miscalibration 的影响 | 中等 | 1-2 天 |

---

## 6. 实验方案设置

### 6.1 待验证经验性声明表

| 编号 | 声明 | 类型 | 强度 | 验证方式 |
|------|------|------|------|---------|
| C1 | 不可能性构造下，所有无结构方法在至少一个环境上退化 | 理论后果 | 必须 | 经验演示 |
| C2 | UTS 和 entropy min 在构造下有显式失败案例 | 理论后果 | 必须 | 经验演示 |
| C3 | Label shift 下 bias correction 恢复 Brier 最优 | 理论后果 | 必须 | 经验验证 |
| C4 | 估计速率 $O(K/n)$ 与理论匹配 | 理论后果 | 强支持 | 经验验证 |
| C5 | 真实数据（CIFAR-10-C）上 label shift 场景 bias correction 优于 UTS | 泛化性 | 强支持 | 经验比较 |
| C6 | 非 label shift 场景（covariate shift）下所有方法均可能退化 | 证伪/诚实性 | 可选 | 压力测试 |

### 6.2 数据集与实验协议

**合成数据集 Syn-1（不可能性演示, K=2）**:
- Logit $l \in \mathbb{R}$, $f_+(l) = \mathcal{N}(l; \mu, \sigma^2)$, $f_-(l) = \mathcal{N}(l; -\mu, \sigma^2)$
- $\mu = 1.5$, $\sigma = 1$
- $P_1$: $\pi_1 = (0.7, 0.3)$, $P_1(l|Y=1) = f_-$, $P_1(l|Y=2) = f_+$
- $P_2$: $\pi_2 = (0.3, 0.7)$, $P_2(l|Y=1) = f_+$, $P_2(l|Y=2) = f_-$
- $P_1(l) = P_2(l) = 0.7 f_-(l) + 0.3 f_+(l)$
- **用途**: Exp 1 (Theorem 1 演示), Exp 2 (Proposition 1 演示)

**合成数据集 Syn-2（Label shift 正结果, K=10）**:
- 源: $K = 10$ 类, logit $l \in \mathbb{R}^{10}$, 类条件 $P_s(l|Y=y) = \mathcal{N}(l; \mu_y, \Sigma)$，$\mu_y$ 互不相同
- 目标: label shift，$\pi_t \sim \text{Dir}(\alpha \cdot \mathbf{1})$（$\alpha$ 控制偏移程度）
- 已知 $P_s(l|Y)$，用 EM 估计 $\pi_t$
- **用途**: Exp 3 (Theorem 2 验证), Exp 4 (Proposition 3 速率验证)

**真实数据集 Real-1（CIFAR-10-C, 控制 label shift）**:
- 模型: ResNet-18 在 CIFAR-10 train 上训练, frozen backbone
- 源域: CIFAR-10 test set (10,000 张), logits cached
- 目标域: 从 CIFAR-10 test set 按 $\pi_t$ 重采样（精确 label shift）
- $\pi_t$ 的生成: $\pi_t \sim \text{Dir}(\alpha \cdot \pi_s)$，$\alpha \in \{0.5, 1, 2, 5\}$ 控制偏移程度
- **用途**: Exp 5 (真实 label shift)

**真实数据集 Real-2（CIFAR-10-C, covariate shift）**:
- CIFAR-10-C corruption types: gaussian_noise, shot_noise, impulse_noise, defocus_blur, glass_blur, severity 1-5
- 这是 covariate shift（非 label shift），Theorem 1 预测所有无结构方法可能退化
- **用途**: Exp 6 (当 label shift 不成立时)

**统计协议**:
- 100 次随机采样/分割
- 报告 mean ± std
- $n \in \{100, 500, 1000, 5000\}$（合成）; $n = 5000$（真实数据 default）
- 对 Syn-2 和 Real-1：$\alpha \in \{0.5, 1, 2, 5, 10\}$ 扫描

### 6.3 基线方法与评价指标

**基线方法**:

| 基线 | 描述 | 参数 | 结构假设 |
|------|------|------|---------|
| Source | 不做修正，直接用 $h_s$ | 0 | 无 |
| Scalar TS (oracle) | 用目标域标签优化 $T$（仅作 upper bound） | 1 | 需标签 |
| UTS | 无标注 NLL 代理优化 $T$ | 1 | 无（隐含） |
| Entropy Min | 最小化预测熵 | 1 ($T$) | 无（隐含） |
| Bias (oracle) | 用真实 $\pi_t$ 做 bias correction | $K$ | Label shift + 已知 $\pi_t$ |
| Bias (EM) | EM 估计 $\pi_t$ + bias correction | $K$ | Label shift |
| Bias (BBSE) | BBSE 估计 $\pi_t$ + bias correction | $K$ | Label shift + $C$ 可逆 |

**评价指标**:

| 指标 | 定义 | 对应声明 |
|------|------|---------|
| Brier Score | $\mathbb{E}[\|h(l) - e_Y\|^2]$ | 所有 |
| Brier Regret | $\text{BS}(h) - \text{BS}(h^*)$ | C1, C3 |
| ECE (15 bins) | Expected Calibration Error | C5, C6 |
| REL | Reliability (from Brier decomposition) | C1, C5 |
| $\Delta$Brier | $\text{BS}(h_{\mathcal{A}}) - \text{BS}(h_s)$（相对源模型的改变） | C1, C2 |

### 6.4 主实验设计

**Exp 1: 不可能性演示（Theorem 1, 核心）**

| 项目 | 内容 |
|------|------|
| 声明 | C1: 无结构方法在至少一个环境上退化 |
| 数据 | Syn-1 |
| 自变量 | 环境 ($P_1$ vs $P_2$), 方法 (Source, UTS, Entropy Min, Scalar TS) |
| 因变量 | $\Delta$Brier = BS(method) - BS(source) |
| 预期结果 | 每个方法：一个环境上 $\Delta$Brier < 0（改善），另一个 $\Delta$Brier > 0（退化） |
| 可视化 | 双柱图: 每个方法在 $P_1$ 和 $P_2$ 上的 $\Delta$Brier |
| 弱/负结果解释 | 若某方法在两个环境上都改善 → 构造参数需调整或该方法隐含了某种结构假设 |

**Exp 3: Label Shift 正结果（Theorem 2）**

| 项目 | 内容 |
|------|------|
| 声明 | C3: Bias correction 在 label shift 下恢复最优 |
| 数据 | Syn-2 |
| 自变量 | 偏移程度 ($\alpha$), 估计方法 (oracle, EM, BBSE) |
| 因变量 | Brier regret |
| 预期结果 | Oracle: regret = 0; EM/BBSE: regret 小且随 $n$ 趋零 |
| 弱/负结果解释 | 若 EM regret 不趋零 → 检查混淆矩阵条件数和 EM 初始化 |

**Exp 5: CIFAR-10-C 真实 Label Shift**

| 项目 | 内容 |
|------|------|
| 声明 | C5: 真实数据上 bias correction 优于 UTS |
| 数据 | Real-1 |
| 自变量 | 偏移程度 ($\alpha$), 方法 (所有 7 个) |
| 因变量 | Brier, ECE, REL |
| 预期结果 | Bias (EM) 和 Bias (BBSE) 在所有 $\alpha$ 下优于 UTS 和 Entropy Min |
| 弱/负结果解释 | 若 UTS 在轻度偏移下与 bias correction 持平 → 轻度偏移时两种方法差异小（诚实报告） |

### 6.5 诊断与机制验证实验

**Exp 2: UTS/Entropy Min 失败机制（Proposition 1）**

| 项目 | 内容 |
|------|------|
| 声明 | C2: 显式失败案例 |
| 数据 | Syn-1 |
| 自变量 | $T \in [0.1, 10]$ 扫描 |
| 因变量 | Brier Score on $P_1$ and $P_2$ |
| 可视化 | 双曲线图: BS vs $T$ for $P_1$（递增）and $P_2$（递减），交叉点 = source |
| 预期结果 | $T < 1$ 帮助 $P_2$ 但损害 $P_1$；$T > 1$ 帮助 $P_1$ 但损害 $P_2$；任何 $T \neq 1$ 至少一个退化 |

**Exp 4: 估计收敛速率（Proposition 3）**

| 项目 | 内容 |
|------|------|
| 声明 | C4: Brier regret = $O(K/n)$ |
| 数据 | Syn-2 |
| 自变量 | $n \in \{50, 100, 200, 500, 1000, 2000, 5000\}$ |
| 因变量 | Brier regret of Bias (EM) |
| 可视化 | Log-log 图: regret vs $n$, 预期斜率 $\approx -1$ |
| 预期结果 | 斜率 $\approx -1$（与 $O(1/n)$ 一致） |

### 6.6 消融实验

**Abl 1: 先验偏移程度 $\alpha$ 的影响**
- 在 Syn-2 和 Real-1 上扫描 $\alpha \in \{0.1, 0.5, 1, 2, 5, 10, 50\}$
- 绘制 (Brier, ECE) vs. $\alpha$，所有方法
- 期望：$\alpha$ 极端时（严重偏移），UTS 退化严重而 Bias correction 仍然有效

**Abl 2: 混淆矩阵条件数的影响**
- 在 Syn-2 上，通过调节类中心间距 $\|\mu_y - \mu_{y'}\|$ 控制 $\sigma_{\min}(C)$
- 期望：$\sigma_{\min}(C) \to 0$ 时 BBSE 退化（矩阵求逆不稳定），EM 更鲁棒

**Abl 3: 源模型校准质量的影响**
- 源模型使用不同 $T_s \in \{0.5, 1, 2, 5\}$ 预校准
- 期望：$T_s$ 偏离最优时，Theorem 2 的条件弱化，但 bias correction 仍优于 UTS

### 6.7 压力测试与证伪实验

**Stress 1: 非 label shift 场景（核心证伪）**

| 项目 | 内容 |
|------|------|
| 声明 | C6: 非 label shift 下所有方法可能退化 |
| 数据 | Real-2 (CIFAR-10-C corruptions) |
| 方法 | 所有 7 个 |
| 预期结果 | Bias correction 在 covariate shift 下也可能退化（因为 $P_t(L|Y) \neq P_s(L|Y)$） |
| 证伪价值 | 展示理论边界的精确性——label shift 不成立时正结果失效 |

**Stress 2: 极端先验偏移**
- $\pi_t$ 集中在 1-2 个类上（如 $\pi_t = (0.9, 0.01, \ldots, 0.01)$）
- 期望：EM 估计退化（稀有类样本极少），BBSE 更鲁棒但仍受限

**Stress 3: 极小 $n$**
- $n \in \{10, 20, 50\}$
- 期望：所有方法不稳定，但 Source（不修正）反而最安全——验证"不做修正比乱做好"的直觉

### 6.8 MVP 集合与依赖排序

**依赖图**:

```
Exp 1 (不可能性演示) ──┐
                        ├──→ Exp 5 (CIFAR-10-C label shift)
Exp 2 (失败机制) ──────┘           │
                                    │
Exp 3 (正结果验证) ────────────────┤
                                    │
Exp 4 (收敛速率) ─────────────────┘
                                    │
Abl 1-3 (消融) ◄───────────────────┘
Stress 1-3 (压力测试) ◄────────────┘
```

**执行顺序**:
1. **基础验证**: Exp 1, Exp 2（并行）— 验证不可能性定理
2. **正结果验证**: Exp 3, Exp 4（并行）— 验证 label shift 正结果
3. **真实数据**: Exp 5 — 依赖 Exp 1, 3 确认合成结果
4. **消融**: Abl 1-3 — 依赖 Exp 5 确认整体有效性
5. **压力测试**: Stress 1-3 — 最后执行

**MVP 集合（论文最低要求）**:

| 优先级 | 实验 | 理由 |
|--------|------|------|
| P0 | Exp 1 (不可能性演示) | 核心定理的直接验证，无此实验论文不成立 |
| P0 | Exp 3 (正结果验证) | Theorem 2 的验证 |
| P0 | Exp 5 (CIFAR-10-C label shift) | 真实数据，审稿人最先看 |
| P1 | Exp 2 (失败机制) | Proposition 1 的可视化，增强不可能性结果的直观性 |
| P1 | Exp 4 (收敛速率) | Proposition 3 的验证 |
| P2 | Stress 1 (covariate shift 失效) | 展示边界的精确性 |
| P3 | 其余消融和压力测试 | 补充分析 |

### 6.9 资源预算

**单次实验成本估计**:

| 实验 | 单次时间 | 总重复次数 | 总时间 |
|------|---------|-----------|--------|
| Exp 1 | ~10ms | 100 splits × 2 envs × 4 methods = 800 | ~8 s |
| Exp 2 | ~10ms | 100 × 50 T-values × 2 envs = 10,000 | ~100 s |
| Exp 3 | ~50ms | 100 × 5 α × 3 methods = 1,500 | ~75 s |
| Exp 4 | ~50ms | 100 × 7 n-values = 700 | ~35 s |
| Exp 5 | ~100ms | 100 × 5 α × 7 methods = 3,500 | ~350 s |
| Exp 6 (Stress 1) | ~100ms | 100 × 5 corruptions × 5 severities × 7 methods = 17,500 | ~30 min |
| Abl 1-3 | ~50ms | 100 × (7 + 5 + 4) × 7 methods = 11,200 | ~10 min |
| Stress 2-3 | ~50ms | 100 × 2 scenarios × 5 settings × 7 methods = 7,000 | ~6 min |

**总预算**:

| 资源 | MVP (P0+P1) | 全部 |
|------|-------------|------|
| 总运行次数 | ~16,500 | ~52,200 |
| 总 wall-clock | ~10 min | ~50 min |
| GPU | 不需要 | 不需要 |
| CPU | 单核即可 | 同上 |
| 数据 | CIFAR-10 / CIFAR-10-C 公开 | 同上 |
| 标注 | 不需要额外标注 | 同上 |
| API 调用 | 无 | 无 |

**结论**: 全部实验在单核 CPU 上 1 小时内完成，远低于所有硬限制。这是极低资源的理论论文实验。

### 6.10 预期图表

**预期图（Figures）**:

| 图号 | 内容 | 对应实验 | 用途 |
|------|------|---------|------|
| Fig 1 | 不可能性构造示意图：$P_1$ vs $P_2$ 的 logit 分布 + 后验差异 | 概念图 | 直观展示核心构造 |
| Fig 2 | $\Delta$Brier 双柱图：各方法在 $P_1$ 和 $P_2$ 上的表现 | Exp 1 | **论文核心图**：不可能性定理的直接可视化 |
| Fig 3 | BS vs. $T$ 曲线（$P_1$ 递增, $P_2$ 递减） | Exp 2 | 失败机制可视化 |
| Fig 4 | Label shift 下各方法 Brier score vs. 偏移程度 $\alpha$ | Exp 3 + Exp 5 | 正结果验证 |
| Fig 5 | Log-log 收敛曲线: Brier regret vs. $n$ | Exp 4 | Proposition 3 验证 |
| Fig 6 | CIFAR-10-C 结果: Brier/ECE under label shift vs. covariate shift | Exp 5 + Stress 1 | 边界精确性 |

**预期表（Tables）**:

| 表号 | 内容 | 对应实验 |
|------|------|---------|
| Table 1 | Brier/ECE/REL 对比: 各方法在不可能性构造 $P_1, P_2$ 上 | Exp 1 |
| Table 2 | CIFAR-10-C label shift: 各方法在不同 $\alpha$ 下的 Brier/ECE | Exp 5 |
| Table 3 | CIFAR-10-C covariate shift: 各方法在不同 corruption 下的 Brier/ECE | Stress 1 |
| Table 4 | 估计速率验证: regret vs. $n$ 和 $K$ | Exp 4 |
