# 通过接受-目标重加权实现选择性有效性：权重裁剪何时是最优的 Conformal 拒判策略

以前的基线要么是在 shift 下做全局加权、但不允许逐点拒答；要么允许 selective coverage、但假设没有 shift；要么把 clipping 当启发式再补 inflation。 这个 idea 的创新是把三件事接起来：把 clipping 解释成 abstention，在 covariate shift 下对 accepted set 给出精确选择性覆盖，并证明按 weight 阈值拒答是最优的。

在分布偏移下，不再强求对所有点都做全局修正并继续回答，而是先根据密度比/偏移分数判断这个点是否还在可信范围内；超出阈值就拒答，未超出阈值就对接受区域做截断加权的 conformal，从而对被接受的点给出精确的选择性覆盖保证。

---

## 1. 课题主题/方向

**选定课题**: Selective Validity via Accepted-Target Reweighting — When Clipping Is Optimal Conformal Abstention（IDEA-02，融合 IDEA-09 作为 Discussion 延伸）

**论文命题（一句话）**: 在协变量偏移下，重要性权重裁剪并非有偏的方差缩减启发式，而是定义了一个精确有效的选择性 conformal 预测规则，且在有界密度比约束下实现最大保留率的最优性。

**推进状态**: PROCEED

**论文类型与投稿适配**: 理论主导的方法论文，适合 ICML theory track。核心贡献为三个互相构建的定理（精确有效性 → 最优性 → plug-in 保证），无需新模型训练，计算资源极低。符合 ML 顶会对新颖性集中、形式化声明与简洁验证的要求。

**选择理由**: 在筛选阶段（screening composite 7.6/10）和精炼阶段（refinement 7.8/10）均排名第一。相比备选：
- IDEA-09（Distribution Repair, He Score 19/20）理论野心更大但风险 MEDIUM，需 3-5 人周，已降级为本文 Discussion 延伸
- IDEA-03（Phase Transition）风险 HIGH，ICML venue score 仅 4.3，适合后续跟进论文
- IDEA-04（Score Sufficiency）需完美 iff 定理，风险 HIGH
- IDEA-01（N_eff Gating）与 RLCP (2025) 新颖性重叠

---

## 2. 课题背景和动机

### 2.1 问题根源

Conformal prediction (CP) 通过校准集上的非一致性得分分位数构造预测集，在可交换性假设下提供有限样本覆盖保证。然而，当测试分布 $Q$ 偏离训练/校准分布 $P$ 时（协变量偏移，covariate shift），覆盖保证失效。这在部署场景中普遍存在：医学影像的采集设备差异、自然语言的领域迁移、传感器数据的环境变化。

### 2.2 现有方法及其不足

当前两条研究主线各自成熟但彼此断裂：

**偏移 CP（Shifted CP）**: 以 Tibshirani et al. (2019) 加权 CP 为代表，通过重要性权重 $w(x) = dQ_X/dP_X(x)$ 重新加权校准样本，恢复全局边际覆盖。问题：(1) 当密度比方差大时，有效样本量骤降，预测集膨胀严重；(2) 实践者普遍使用权重裁剪（clipping）来减小方差，但裁剪引入系统性偏差，需额外的 inflation 修正（如 CLISF, 2025）。

**选择性 CP（Selective CP）**: 以 SCRC (2025) 等为代表，允许对部分测试点拒判（abstain），仅对被接受的点提供覆盖保证。问题：现有理论假设可交换性，无法处理分布偏移。

**理论空白**: 偏移 CP 与选择性 CP 的交叉区域（Theme 5）仅有 2 篇应用驱动的工作，缺乏统一的理论框架。具体而言：(G1) 偏移下逐实例最优拒判策略缺失；(G2) 覆盖缺口与拒判率的理论关系未建立。

### 2.3 核心洞察与时机

本文的核心洞察：**权重裁剪不是近似——它是精确的选择性 conformal 规则**。被裁剪的点不是被"错误加权"，而是被"正确拒判"。将裁剪区域 $\{w(x) > \tau\}$ 重新解释为拒判集，在接受集 $\{w(x) \leq \tau\}$ 上运行截断权重的加权 CP，可以获得精确的选择性覆盖保证——无需任何 inflation。

时机成熟的原因：CLISF (2025)、WR-CP (ICLR 2025)、SCRC (2025) 等近期工作表明社区对偏移下的 CP 方法需求旺盛，但尚未有人将裁剪与拒判统一为一个最优性框架。

---

## 3. 方法实现（工作原理和过程）

### 3.1 问题设置

- **校准集**: $\{(X_i, Y_i)\}_{i=1}^n \overset{\text{iid}}{\sim} P$，定义在 $\mathcal{X} \times \mathcal{Y}$ 上
- **无标签目标集**: $\{X'_j\}_{j=1}^m \overset{\text{iid}}{\sim} Q_X$，仅用于密度比估计
- **测试点**: $(X_{n+1}, Y_{n+1}) \sim Q$，独立于校准集
- **协变量偏移假设**: $Q_{Y|X} = P_{Y|X}$，$Q_X \neq P_X$
- **密度比**: $w(x) = dQ_X(x) / dP_X(x)$，假设存在

### 3.2 关键定义

给定可测接受集 $A \subseteq \mathcal{X}$，$Q(X \in A) > 0$：

- **接受目标律（Accepted-target law）**: $Q_A(\cdot) = Q(\cdot \mid X \in A)$
- **截断密度比（Truncated ratio）**: $w_A(x) = w(x) \cdot \mathbf{1}\{x \in A\} / Q(A)$
- **选择性覆盖（Selective coverage）**: $\mathbb{P}_Q(Y_{n+1} \in \hat{C}(X_{n+1}) \mid X_{n+1} \in A)$

对阈值接受集 $A_\tau = \{x : w(x) \leq \tau\}$：截断比有界 $w_{A_\tau}(x) \leq \tau / Q(A_\tau)$，保证加权分位数的数值稳定性。

### 3.3 算法流程

```
输入: 校准集 {(X_i, Y_i)}_{i=1}^n, 无标签目标 {X'_j}_{j=1}^m,
      置信水平 1-α, 稳定性预算 B (或阈值 τ), 非一致性得分函数 s(·,·)

步骤 1 [密度比估计]: 用独立分割的数据训练 logistic 回归:
  将 {X_i} 标记为 0, {X'_j} 标记为 1, 拟合 ŵ(x) ≈ w(x)

步骤 2 [确定接受集]: A_τ = {x : ŵ(x) ≤ τ}
  其中 τ 由 Pareto 前沿在稳定性预算 B 下确定:
  τ̂ = argmax_τ {F̂_w(τ) : τ / F̂_w(τ) ≤ B}

步骤 3 [筛选校准点]: I_acc = {i : X_i ∈ A_τ}

步骤 4 [计算截断权重]:
  p̃_i = ŵ(X_i) / (∑_{j ∈ I_acc} ŵ(X_j) + ŵ(x_{n+1})),  i ∈ I_acc
  p̃_{n+1} = ŵ(x_{n+1}) / (∑_{j ∈ I_acc} ŵ(X_j) + ŵ(x_{n+1}))

步骤 5 [计算非一致性得分]: s_i = s(X_i, Y_i),  i ∈ I_acc

步骤 6 [加权分位数]:
  q̂_A = inf{q : ∑_{i ∈ I_acc} p̃_i · 1{s_i ≤ q} ≥ 1 - α}

步骤 7 [预测或拒判]: 对测试点 x:
  若 ŵ(x) ≤ τ → 输出 Ĉ(x) = {y : s(x,y) ≤ q̂_A}
  若 ŵ(x) > τ → 输出 ABSTAIN
```

### 3.4 与基线方法的关键区别

| 方法 | 处理偏移方式 | 覆盖保证类型 | 是否需要 inflation |
|------|------------|------------|------------------|
| 全局 WCP (Tibshirani 2019) | 全局加权 | 边际覆盖 | 否（但权重方差大时失效） |
| CLISF (2025) | 裁剪权重 + inflation | 近似全局覆盖 | 是 |
| WR-CP (ICLR 2025) | 全局优化表示 | 近似全局覆盖 | 否（但松弛项依赖偏移量） |
| SCRC (2025) | 两阶段风险控制 | 选择性覆盖（可交换下） | 否 |
| **本文** | 裁剪 = 拒判集 | **精确选择性覆盖（偏移下）** | **否** |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1：概念重构（Clipping = Abstention）**。将权重裁剪从"有偏的方差缩减技巧"重新解释为"定义拒判边界的决策规则"。这不是两个已知想法的简单拼接——裁剪区域恰好是使选择性覆盖精确的拒判集，这一对应关系此前未被识别。

**创新 2：最优性定理**。在有界截断比约束（稳定性预算）下，阈值集 $\{w \leq \tau\}$ 是保留率最大的最优解。这为实践者选择裁剪阈值提供了理论基础：不再是临时调参，而是在 Pareto 前沿上做显式的稳定性-保留率权衡。

**创新 3：估计无关的 Plug-in 框架**。Theorem 3 将覆盖松弛归约为接受目标律之间的总变差距离，与密度比估计方法无关。任何使 TV 趋零的估计器都给出渐近精确的选择性覆盖。

### 4.2 解决的核心瓶颈

- **偏移 CP 与选择性 CP 的理论断裂**: Theorem 1 统一了两者——偏移下的加权 CP 在任意接受集上自然给出选择性覆盖
- **裁剪阈值的无原则选择**: Theorem 2 给出了最优阈值的闭式刻画，消除了启发式调参
- **估计误差的不可控传播**: Theorem 3 将问题归约为一个标准的统计估计问题（TV 距离），与 CP 本身的复杂性解耦

### 4.3 审稿人预期攻击与应对

| 攻击方向 | 具体攻击 | 应对策略 |
|---------|---------|---------|
| 新颖性 | "仅是加权 CP 限制在子集上，观察平凡" | 最优性定理（Theorem 2）是非平凡的——证明阈值集在所有可测集中最优需要水平集论证；概念重构消除了 inflation 的需要 |
| 假设 | "协变量偏移假设太强" | 该假设是偏移 CP 领域的标准设定（Tibshirani 2019、CLISF 2025 等均采用）；我们的贡献在此假设框架内 |
| 理论-实践脱节 | "Theorem 3 的 TV 界太松" | TV 界是设计上估计无关的；我们为 logistic 回归给出具体的 $O(\sqrt{d/m})$ 速率；实验验证收敛行为 |
| 实验 | "仅 CIFAR-10 → CIFAR-10.1 太简单" | 论文以理论贡献为主，实验验证理论预测而非追求 SOTA；可补充 tabular 数据集 |
| 实际价值 | "相比全局 WCP 增益多大？" | 增益在覆盖保证的质量（精确选择性 vs. 近似边际），非数值改进；Pareto 前沿给实践者导航偏移场景的可操作工具 |

### 4.4 未解决的主要风险

**Theorem 3 的 measure-theoretic 精确化**: 当前的 TV 界论证完整但需要严格的测度论书写——特别是 plug-in 诱导测度 $\hat{Q}_{\hat{A}}$ 的精确定义和 TV 分解中的归一化项处理。这是一个书写精度问题而非根本性困难，预计 2-3 天可完成。精炼阶段评分 7.8/10 (REVISE) 的主要扣分项即此。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

**样本空间**: $(\mathcal{X} \times \mathcal{Y}, \mathcal{B})$，其中 $\mathcal{X} \subseteq \mathbb{R}^d$，$\mathcal{Y}$ 为标签空间。

**数据生成**:
- 校准集 $(X_1, Y_1), \ldots, (X_n, Y_n) \overset{\text{iid}}{\sim} P$
- 测试点 $(X_{n+1}, Y_{n+1}) \sim Q$，独立于校准集
- 协变量偏移: $Q_{Y|X} = P_{Y|X}$，$Q_X \ll P_X$

**密度比**: $w(x) = dQ_X / dP_X(x)$，$P_X$-a.e. 有定义。

**非一致性得分**: $s : \mathcal{X} \times \mathcal{Y} \to \mathbb{R}$，固定（split conformal 框架，与校准数据独立）。

**决策**: 对每个测试点 $x$，输出预测集 $\hat{C}(x) \subseteq \mathcal{Y}$ 或 ABSTAIN。

**目标**: 设计接受集 $A \subseteq \mathcal{X}$ 和预测规则 $\hat{C}$，使得：
- 选择性覆盖 $\mathbb{P}_Q(Y_{n+1} \in \hat{C}(X_{n+1}) \mid X_{n+1} \in A) \geq 1 - \alpha$
- 保留率 $Q(X_{n+1} \in A)$ 尽可能大
- 预测集 $\hat{C}(x)$ 尽可能小

### 5.2 符号约定与假设

**核心符号**:
- $F_w(\tau) = Q(w(X) \leq \tau)$: 密度比 $w$ 在 $Q$ 下的 CDF
- $A_\tau = \{x \in \mathcal{X} : w(x) \leq \tau\}$: 阈值接受集
- $Q_A(\cdot) = Q(\cdot \mid X \in A)$: 接受目标律
- $w_A(x) = w(x) \cdot \mathbf{1}\{x \in A\} / Q(A)$: 截断密度比
- $S_i = s(X_i, Y_i)$: 校准得分（$i = 1, \ldots, n$）
- $I_{\text{acc}} = \{i : X_i \in A\}$: 接受校准集索引

**结构性假设（核心框架所需）**:
- **(A1) 协变量偏移**: $Q_{Y|X} = P_{Y|X}$
- **(A2) 绝对连续性**: $Q_X \ll P_X$，密度比 $w$ 存在
- **(A3) Split conformal**: 得分函数 $s$ 独立于校准数据 $\{(X_i, Y_i)\}_{i=1}^n$

**技术性假设（特定定理所需）**:
- **(A4) 接受集非退化**: $Q(A) > 0$（Theorems 1, 2, 3）
- **(A5) 有界截断比**: 存在 $B < \infty$ 使得 $\text{ess\,sup}_{Q_A}\, w_A(x) \leq B$（Theorem 2 最优性）
- **(A6) 独立估计**: $\hat{w}$ 从独立于校准集的数据估计（Theorem 3）

**假设状态**:
- A1-A3: 偏移 CP 领域标准假设，由文献充分支持
- A4: 温和技术条件，实践中总是满足
- A5: 阈值集自动满足（$B = \tau / F_w(\tau)$）；这是最优性框架的定义性约束，非额外限制
- A6: 通过 sample splitting 实现，标准做法

### 5.3 定理清单与证明义务矩阵

| 编号 | 名称 | 类型 | 对应声明 | 状态 | 经验对应 |
|------|------|------|---------|------|---------|
| Theorem 1 | 精确选择性有效性 | 主定理 | 理论声明 T1 | **已证**（Tibshirani 2019 的直接应用） | Exp 1: Oracle 覆盖验证 |
| Theorem 2 | 阈值集最优性 | 主定理 | 理论声明 T2 | **已证**（水平集论证完整） | Exp 2: 最优性比较 |
| Theorem 3 | Plug-in 保证 | 主定理 | 理论声明 T3 | **证明草案**（TV 耦合论证完整，测度论精确化待完成） | Exp 3: Plug-in 收敛 |
| Corollary 1 | Pareto 前沿与有效样本量 | 推论 | 方法声明 M1 | **已证**（Theorem 2 直接推论） | Exp 4: 前沿可视化 |
| Corollary 2 | Logistic 回归速率 | 推论 | 理论声明 T3 特例 | **证明草案**（标准参数估计论证） | Exp 3: 收敛速率 |

### 5.4 定理 1：精确选择性有效性

**定理 1**. 设假设 A1-A4 成立，$A \subseteq \mathcal{X}$ 为任意可测集且 $Q(A) > 0$。以截断权重 $\{w_A(X_i)\}$ 构造的加权 split conformal 预测集满足

$$\mathbb{P}_Q(Y_{n+1} \in \hat{C}_A(X_{n+1}) \mid X_{n+1} \in A) \geq 1 - \alpha$$

其中 $\hat{C}_A(x) = \{y : s(x, y) \leq \hat{q}_A\}$，$\hat{q}_A = \inf\{q : \sum_{i=1}^{n+1} \tilde{p}_i \cdot \mathbf{1}\{S_i \leq q\} \geq 1 - \alpha\}$，权重 $\tilde{p}_i = w_A(X_i) / \sum_{j=1}^{n+1} w_A(X_j)$。约定 $S_{n+1} = +\infty$（测试点得分设为正无穷）。

**证明**.

*步骤 1*. 在联合测度 $P^n \otimes Q$ 下条件于事件 $\{X_{n+1} \in A\}$。由于校准数据 $\{(X_i, Y_i)\}_{i=1}^n$ 与 $X_{n+1}$ 独立，条件化不改变校准数据的分布。

*步骤 2*. 条件化后，测试点 $X_{n+1}$ 的分布变为 $Q_A$。$Q_A$ 关于 $P_X$ 的似然比为 $w_A(x) = w(x) \cdot \mathbf{1}\{x \in A\} / Q(A)$。

*步骤 3*. 现在的设置正是标准加权 CP 框架：$n$ 个校准点 iid $\sim P$，测试点 $\sim Q_A$，似然比为 $w_A$。由 Tibshirani et al. (2019, Theorem 1) 的加权可交换性定理，以 $w_A$ 为权重的加权分位数给出精确覆盖。$\square$

**注 1**. 覆盖保证对 $A$ 的选择是均匀的：对任意满足 $Q(A) > 0$ 的固定可测集 $A$ 均成立。若 $A$ 依赖于无标签目标数据（即仅依赖于 $X$-值而非 $Y$-值的独立数据），保证仍然成立（条件于该数据后 $A$ 变为固定集）。

**注 2**. 对阈值集 $A_\tau = \{w \leq \tau\}$，截断比有界：$w_{A_\tau}(x) \leq \tau / Q(A_\tau)$。这保证了加权分位数的稳定性——权重不会被单个极端点支配。

### 5.5 定理 2：阈值集最优性

**定义（稳定性预算）**. 对接受集 $A$，定义稳定性指标 $B(A) = \text{ess\,sup}_{Q_A}\, w_A(x)$。可行类 $\mathcal{C}(B) = \{A \text{ measurable} : B(A) \leq B\}$。

**定理 2**. 在假设 A1-A2 下，对任意 $B > 0$：

$$\sup_{A \in \mathcal{C}(B)} Q(A) = \sup_{\tau > 0} \left\{F_w(\tau) : \frac{\tau}{F_w(\tau)} \leq B\right\}$$

最优值由阈值集 $A^* = \{x : w(x) \leq \tau^*\}$ 达到，其中 $\tau^*$ 满足 $\tau^* / F_w(\tau^*) = B$。若 $Q$ 在 $\tau^*$ 处有原子，需边界随机化。

**证明**.

*步骤 1（可行条件等价）*. $B(A) = \text{ess\,sup}_{Q_A}\, w_A \leq B$ 等价于 $\text{ess\,sup}_{x \in A,\, Q\text{-a.s.}} w(x) / Q(A) \leq B$，即对 $Q$-几乎所有 $x \in A$ 有 $w(x) \leq B \cdot Q(A)$。

*步骤 2（包含关系）*. 设 $A \in \mathcal{C}(B)$，$t = Q(A)$。由步骤 1，$A \subseteq \{x : w(x) \leq Bt\}$（$Q$-a.e.），因此 $t = Q(A) \leq Q(\{w \leq Bt\}) = F_w(Bt)$。

*步骤 3（不动点上界）*. 记 $g(t) = F_w(Bt) - t$。步骤 2 表明任何可行 $A$ 的 $t = Q(A)$ 满足 $g(t) \geq 0$。最大可行 $t$ 不超过 $t^* = \sup\{t \in [0, 1] : t \leq F_w(Bt)\}$。

*步骤 4（阈值集达到上界）*. 取 $\tau^*$ 使 $\tau^* / F_w(\tau^*) = B$（若 $F_w$ 连续则存在性由中间值定理保证）。令 $t^* = F_w(\tau^*)$，则 $t^* = F_w(B \cdot t^*)$，即 $g(t^*) = 0$。阈值集 $A^* = \{w \leq \tau^*\}$ 的保留率为 $Q(A^*) = F_w(\tau^*) = t^*$。

*步骤 5（可行性验证）*. $B(A^*) = \tau^* / F_w(\tau^*) = B$。$\checkmark$

*步骤 6（原子处理）*. 若 $Q$ 在 $w = \tau^*$ 处有正原子，$\{w \leq \tau^*\}$ 可能过大。此时需在 $\{w = \tau^*\}$ 上以适当概率随机接受，使 $B(A) = B$ 精确成立。$\square$

**注**. 证明的核心是一个水平集/重排论证：在密度比约束下，阈值集是最"紧凑"的选择——它将所有 $Q$-质量集中在密度比最小（即最"像"源分布）的区域，因此在固定稳定性预算下保留率最大。

### 5.6 定理 3：Plug-in 保证

**定理 3**. 设假设 A1-A4, A6 成立。令 $\hat{w}$ 为从独立样本估计的密度比，$\hat{A} = \{x : \hat{w}(x) \leq \hat{\tau}\}$ 为 plug-in 接受集。定义 plug-in 诱导测度 $\hat{Q}_{\hat{A}}$，其 $X$-边际密度为

$$\hat{q}_{\hat{A}}(x) \propto \hat{w}(x) \cdot \mathbf{1}\{x \in \hat{A}\} \cdot p_X(x)$$

则 plug-in 加权 conformal 规则对 $\hat{Q}_{\hat{A}}$ 精确有效（即 $\mathbb{P}_{\hat{Q}_{\hat{A}}}(Y \in \hat{C}(X)) \geq 1 - \alpha$），且真实选择性覆盖的松弛为

$$\left|\mathbb{P}_Q(Y_{n+1} \in \hat{C}(X_{n+1}) \mid X_{n+1} \in \hat{A}) - (1 - \alpha)\right| \leq \text{TV}(Q_{\hat{A}},\, \hat{Q}_{\hat{A}})$$

其中 $\text{TV}$ 为 $(\mathcal{X} \times \mathcal{Y})$ 上的总变差距离。

**证明草案**.

*步骤 1（对 plug-in 目标的精确有效性）*. 条件于 $\hat{w}$（固定，因为由独立数据确定），$\hat{A}$ 和 plug-in 权重均为确定性的。$\hat{Q}_{\hat{A}}$ 关于 $P_X$ 的似然比正比于 $\hat{w}(x) \cdot \mathbf{1}\{x \in \hat{A}\}$。由 Theorem 1（以 $\hat{Q}_{\hat{A}}$ 替代 $Q_A$），plug-in 规则对 $\hat{Q}_{\hat{A}}$ 精确有效。

*步骤 2（TV 耦合）*. 真实目标为 $Q_{\hat{A}} = Q(\cdot \mid X \in \hat{A})$。对任意事件 $E$，$|Q_{\hat{A}}(E) - \hat{Q}_{\hat{A}}(E)| \leq \text{TV}(Q_{\hat{A}}, \hat{Q}_{\hat{A}})$。取 $E = \{(x, y) : y \in \hat{C}(x)\}$ 即得结论。

*步骤 3（TV 上界分解）*. 在协变量偏移下，$Q_{Y|X} = P_{Y|X}$，故 $\text{TV}(Q_{\hat{A}}, \hat{Q}_{\hat{A}})$ 等于 $X$-边际的 TV。记 $Z = Q(\hat{A}) = \int_{\hat{A}} w(x) p_X(x) dx$，$\hat{Z} = \int_{\hat{A}} \hat{w}(x) p_X(x) dx$，则

$$\text{TV}(Q_{\hat{A}}, \hat{Q}_{\hat{A}}) = \frac{1}{2} \int_{\hat{A}} \left|\frac{w(x)}{Z} - \frac{\hat{w}(x)}{\hat{Z}}\right| p_X(x)\, dx$$

由三角不等式：

$$\text{TV} \leq \frac{1}{2Z} \int_{\hat{A}} |w(x) - \hat{w}(x)|\, p_X(x)\, dx + \frac{|Z - \hat{Z}|}{2Z}$$

注意 $|Z - \hat{Z}| \leq \int_{\hat{A}} |w(x) - \hat{w}(x)| p_X(x) dx$（另有因 $\hat{A}$ 随 $\hat{w}$ 变化的项，但 $\hat{A} = \{\hat{w} \leq \hat{\tau}\}$ 在条件于 $\hat{w}$ 后为确定集，此项不出现），因此

$$\text{TV}(Q_{\hat{A}}, \hat{Q}_{\hat{A}}) \leq \frac{1}{Q(\hat{A})} \int_{\hat{A}} |w(x) - \hat{w}(x)|\, p_X(x)\, dx \leq \frac{\|w - \hat{w}\|_{L^1(P_X)}}{Q(\hat{A})}$$

**证明义务状态**: 步骤 1-2 完整。步骤 3 的 TV 分解需要测度论精确化，特别是 $\hat{A}$ 依赖于 $\hat{w}$ 时的条件化论证。核心论证完整，但严格书写尚需 2-3 天。

### 5.7 推论：Pareto 前沿与有效样本量

**推论 1（Pareto 前沿）**. 以 $\tau \in (0, \infty)$ 参数化：
- 保留率: $r(\tau) = Q(w \leq \tau) = F_w(\tau)$
- 稳定性预算: $B(\tau) = \tau / F_w(\tau)$
- 选择性覆盖: 精确 $1 - \alpha$（by Theorem 1）
- 平均预测集大小: 关于 $\tau$ 单调递减（更严格的阈值 → 更接近源分布 → 得分分位数更紧）

实践者通过选择 $\tau$ 在保留率与预测精度之间显式权衡。

**推论 2（有效样本量下界）**. 对阈值集 $A_\tau$，接受校准点的有效样本量满足 $N_{\text{eff}} / |I_{\text{acc}}| \geq 1 / B(\tau)^2$。

**推导**: 令 $v_i = w_{A_\tau}(X_i)$ 为截断权重。在 $Q_{A_\tau}$ 下 $\mathbb{E}[v_i] = 1$，$v_i \leq B(\tau)$，因此 $\text{Var}(v_i) \leq B(\tau)^2 - 1$。Kish 有效样本量公式给出 $N_{\text{eff}} = (\sum v_i)^2 / \sum v_i^2 \geq |I_{\text{acc}}| / (1 + \text{Var}(v)) \geq |I_{\text{acc}}| / B(\tau)^2$。

**含义**: 稳定性预算 $B$ 直接控制有效样本量。$B = 2$ 意味着有效样本量至少为实际接受校准点数的 $1/4$；$B = 1$ 意味着所有接受点权重相等（源与目标在接受区域上完全一致）。

### 5.8 推论：参数估计速率

**推论 3（Logistic 回归速率）**. 设 $\hat{w}$ 由 logistic 回归从 $n$ 个源样本和 $m$ 个目标样本估计，特征维度为 $d$。在标准正则条件（有界特征、模型正确指定）下：

$$\text{TV}(Q_{\hat{A}}, \hat{Q}_{\hat{A}}) = O\left(\frac{\sqrt{d \log m / m}}{Q(\hat{A})}\right)$$

**推导概要**: Logistic 回归 MLE 的参数估计误差 $\|\hat{\beta} - \beta\|_2 = O_P(\sqrt{d/m})$。密度比函数的 Lipschitz 性质给出 $\|w - \hat{w}\|_{L^1(P_X)} = O(\sqrt{d \log m / m})$（取决于特征分布的矩条件）。代入 Theorem 3 的 TV 上界即得。

**含义**: 覆盖松弛以 $\sqrt{d/m}$ 速率趋零，但被 $1/Q(\hat{A})$ 放大。若保留率很低（$Q(\hat{A})$ 很小），需要更多无标签目标数据来保持精度。这与 Pareto 前沿一致：更激进的保留需要更多数据。

### 5.9 解释与局限

**Theorem 1 保证什么**: 对任意固定接受集 $A$，加权 split conformal 在偏移下给出精确的选择性覆盖。保证是有限样本的，不依赖于渐近论。

**Theorem 1 不保证什么**: (a) 接受集内的条件覆盖 $\mathbb{P}(Y \in \hat{C}(X) \mid X = x)$ 可能远低于 $1 - \alpha$——这是所有边际/选择性覆盖方法的固有限制；(b) 不保证预测集大小的最优性。

**Theorem 2 保证什么**: 在给定稳定性预算下，阈值集是保留率最大的选择。这是一个群体级（population-level）最优性结果。

**Theorem 2 不保证什么**: 有限样本中，最优阈值 $\tau^*$ 需要已知 $F_w$（或其一致估计），有限样本波动可能导致实际保留率偏离理论值。

**Theorem 3 保证什么**: 覆盖松弛被 TV 距离控制，与 CP 框架解耦。任何好的密度比估计器都可以 plug in。

**Theorem 3 不保证什么**: (a) TV 上界可能不紧——在特定分布族下可能有更紧的界；(b) $1/Q(\hat{A})$ 放大因子在保留率极低时可能问题大；(c) 对非参数密度比估计器，速率取决于平滑性假设，可能慢于 $\sqrt{d/m}$。

**对框架的整体限制**:
- 需要协变量偏移假设（label shift 或 concept drift 不直接适用）
- 需要无标签目标数据进行密度比估计
- 得分函数固定（不自适应于偏移）——Score-regularity 延伸（见 Discussion）可放松此限制

### 5.10 开放证明义务

| 义务 | 描述 | 难度 | 预计工时 |
|------|------|------|---------|
| Theorem 3 精确化 | 测度论严格书写：$\hat{Q}_{\hat{A}}$ 的精确定义、TV 分解中条件化论证 | 中等 | 2-3 天 |
| Corollary 3 完整证明 | Logistic 回归 $L^1$ 速率的严格推导（含有界特征条件与 McDiarmid 不等式） | 中等 | 1-2 天 |
| 原子处理 | Theorem 2 中 $Q$ 在 $\tau^*$ 处有原子时的随机化细节 | 低 | 半天 |
| Score-regularity 延伸 | 当 $s(x,y)$ 关于 $x$ 是 $L$-Lipschitz 时推广到 IPM-based gates（连接 IDEA-09） | 高 | 1-2 周（独立论文级别） |

---

## 6. 实验方案设置

### 6.1 待验证经验性声明表

| 编号 | 声明 | 类型 | 强度 | 验证方式 |
|------|------|------|------|---------|
| C1 | 已知 $w$ 时，选择性覆盖 = $1-\alpha$（精确） | 理论后果 | 必须 | 经验验证 |
| C2 | 阈值集在固定 $B$ 下保留率最大 | 理论后果 | 必须 | 经验验证 |
| C3 | Plug-in 覆盖松弛 $\to 0$ 随 $m \to \infty$ | 理论后果 | 必须 | 经验验证 |
| C4 | 本方法的覆盖-保留率-集大小 Pareto 前沿优于基线 | 实际价值 | 强支持 | 经验比较 |
| C5 | 覆盖随估计质量下降优雅退化 | 鲁棒性 | 强支持 | 经验验证 |
| C6 | 方法在真实数据偏移上有效 | 泛化性 | 强支持 | 经验验证 |
| C7 | 存在方法失效的条件（极端偏移、极小 $n$） | 证伪 | 可选 | 压力测试 |

### 6.2 数据集与实验协议

**合成数据集 S1（主合成，混合权重偏移）**:
- 源 $P$: $X \sim 0.5 \cdot \mathcal{N}((-2,0), I_2) + 0.5 \cdot \mathcal{N}((2,0), I_2)$
- 目标 $Q$: $X \sim 0.8 \cdot \mathcal{N}((-2,0), I_2) + 0.2 \cdot \mathcal{N}((2,0), I_2)$
- 标签: $Y = X_1 + \varepsilon$, $\varepsilon \sim \mathcal{N}(0, 1)$（回归任务）
- 得分: $s(x, y) = |y - x_1|$（使用真实回归函数）
- 密度比 $w(x) = q(x)/p(x)$ 有解析闭式解
- **用途**: Theorem 1, 2 的精确验证

**合成数据集 S2（位置偏移，重尾密度比）**:
- 源 $P$: $X \sim \mathcal{N}(0, I_2)$
- 目标 $Q$: $X \sim \mathcal{N}((3, 0), I_2)$
- $w(x) = \exp(3x_1 - 4.5)$（指数型，重尾）
- **用途**: 压力测试，大密度比场景

**合成数据集 S3（维度变化）**:
- 与 S1 相同结构，$d \in \{2, 5, 10, 20\}$
- **用途**: Corollary 3 维度依赖性验证

**真实数据集 R1（CIFAR-10 → CIFAR-10.1）**:
- 源: CIFAR-10 test set (10,000 张)
- 目标: CIFAR-10.1 (2,000 张, 自然分布偏移)
- 特征: Frozen ResNet-18 最后隐层 (512 维)
- 得分: $s(x, y) = 1 - \hat{f}_y(x)$（1 减去 softmax 预测概率）
- 密度比: Logistic 回归 on frozen features
- **用途**: 真实场景验证

**统计协议**:
- 100 次随机校准/测试分割
- 报告 mean ± std
- $\alpha \in \{0.05, 0.1, 0.2\}$
- 校准集大小 $n \in \{200, 500, 1000\}$（S1/S2）, $n = 5000$（R1）
- 无标签目标大小 $m \in \{100, 200, 500, 1000, 2000\}$（Theorem 3 验证）

### 6.3 基线方法与评价指标

**基线方法**:

| 基线 | 描述 | 是否选择性 |
|------|------|-----------|
| Global WCP | Tibshirani et al. (2019) 全局加权 CP | 否（全局覆盖） |
| CLISF + Inflation | 裁剪权重 + inflation 修正 (2025) | 否（全局覆盖） |
| Entropy Rejection | 以模型预测熵为阈值拒判 + unweighted CP | 是（但忽略偏移） |
| Unweighted CP | 忽略偏移的标准 split CP | 否 |
| Oracle | 本方法使用精确 $w$（仅合成数据） | 是 |
| **Ours (plug-in)** | 本方法使用估计 $\hat{w}$ | 是 |

**评价指标**:

| 指标 | 定义 | 对应声明 |
|------|------|---------|
| Selective Coverage | $\hat{\mathbb{P}}(Y \in \hat{C}(X) \mid X \in A)$ | C1, C3, C6 |
| Retention Rate | $\hat{Q}(X \in A)$（接受比例） | C2, C4 |
| Avg. Set Size | $\mathbb{E}[|\hat{C}(X)| \mid X \in A]$ | C4 |
| Coverage Slack | $|$Selective Coverage $- (1-\alpha)|$ | C3 |
| Pareto Dominance | 在固定覆盖 $\geq 1-\alpha$ 下的 retention-set size 前沿 | C4 |

### 6.4 主实验设计

**Exp 1: Oracle 选择性覆盖验证（Theorem 1）**

| 项目 | 内容 |
|------|------|
| 声明 | C1: 已知 $w$ 时覆盖精确 = $1-\alpha$ |
| 数据 | S1（解析 $w$） |
| 自变量 | $\tau \in \{1, 2, 5, 10, 20, 50\}$, $\alpha \in \{0.05, 0.1, 0.2\}$, $n \in \{200, 500, 1000\}$ |
| 因变量 | 选择性覆盖 |
| 控制变量 | 得分函数固定, $w$ 精确已知 |
| 预期结果 | 选择性覆盖在所有 $(\tau, \alpha, n)$ 组合下落在 $[1-\alpha - 1/\sqrt{n}, 1-\alpha + 1/\sqrt{n}]$ 内（有限样本波动） |
| 弱/负结果解释 | 若覆盖系统偏低 → 实现 bug；若方差大于理论预期 → 需检查权重退化 |

**Exp 2: 阈值集最优性验证（Theorem 2）**

| 项目 | 内容 |
|------|------|
| 声明 | C2: 阈值集保留率最优 |
| 数据 | S1 |
| 自变量 | 接受集类型: (a) 阈值集 $\{w \leq \tau\}$, (b) 随机子集（匹配 $B$）, (c) 分位数集（匹配 $B$，基于 $X_1$ 坐标） |
| 因变量 | 保留率（固定 $B \in \{2, 3, 5\}$） |
| 预期结果 | 阈值集在所有 $B$ 值下保留率最大 |
| 弱/负结果解释 | 若非阈值集偶尔保留率更高 → 有限样本效应或原子问题 |

**Exp 4: Pareto 前沿比较（实际价值）**

| 项目 | 内容 |
|------|------|
| 声明 | C4: Pareto 前沿优于基线 |
| 数据 | S1, R1 |
| 自变量 | 方法（全部 6 个）, $\tau$ 在 $[1, 50]$ 上取 20 个等比点 |
| 因变量 | (retention, avg set size) 曲线（固定覆盖 $\geq 1-\alpha$） |
| 预期结果 | Ours (oracle) Pareto 支配所有基线；Ours (plug-in) 在 $m$ 足够大时接近 oracle |
| 弱/负结果解释 | 若 Global WCP 在某些 $\tau$ 下更优 → 偏移量小时全局方法可能足够（诚实报告） |

### 6.5 诊断与机制验证实验

**Exp 3: Plug-in 收敛验证（Theorem 3）**

| 项目 | 内容 |
|------|------|
| 声明 | C3: 覆盖松弛 $\to 0$ 随 $m \to \infty$ |
| 数据 | S1, S3 |
| 自变量 | $m \in \{100, 200, 500, 1000, 2000, 5000\}$, $d \in \{2, 5, 10, 20\}$（S3） |
| 因变量 | 覆盖松弛 $|$coverage $- (1-\alpha)|$, 经验 TV |
| 控制变量 | $n = 1000$ 固定, $\alpha = 0.1$, $\tau$ 选 Pareto 最优点 |
| 预期结果 | 覆盖松弛以 $O(1/\sqrt{m})$ 衰减（log-log 图上斜率约 $-0.5$）；高维时衰减更慢 |
| 弱/负结果解释 | 若衰减显著慢于 $1/\sqrt{m}$ → logistic 模型可能 misspecified |

**Exp 5: 密度比估计质量敏感性**

| 项目 | 内容 |
|------|------|
| 声明 | C5: 覆盖优雅退化 |
| 数据 | S1 |
| 自变量 | 估计方法: (a) logistic 回归 (正确指定), (b) kernel 密度估计, (c) 故意 misspecified logistic ($X_1$ only) |
| 因变量 | 选择性覆盖, 保留率 |
| 预期结果 | 正确指定时覆盖最好；misspecified 时覆盖退化但不灾难性 |
| 弱/负结果解释 | 若 misspecified 时覆盖严重不足 → Theorem 3 的 TV 界在此场景下不紧 |

### 6.6 消融实验

**Abl 1: $\tau$ 敏感性**
- 在 S1 和 R1 上扫描 $\tau \in [0.5, 100]$（50 个值）
- 绘制 (覆盖, 保留率, 集大小) vs. $\tau$ 的三面板图
- 验证 Pareto 前沿的形状和单调性

**Abl 2: 校准集大小 $n$ 的影响**
- 固定 $\tau$ 和 $m$，变化 $n \in \{50, 100, 200, 500, 1000, 2000\}$
- 期望：覆盖在所有 $n$ 下有效（Theorem 1 是有限样本保证），集大小随 $n$ 增加而缩小

**Abl 3: $\alpha$ 敏感性**
- $\alpha \in \{0.01, 0.05, 0.1, 0.2, 0.3\}$
- 期望：覆盖始终 $\geq 1 - \alpha$

### 6.7 压力测试与证伪实验

**Stress 1: 极端偏移**
- 数据集 S2（指数型密度比，$w$ 有重尾）
- $\tau$ 较小时保留率极低但覆盖精确；$\tau$ 较大时权重退化
- **证伪目标**: 找到 $\tau$ 使得 $N_{\text{eff}} < 5$，验证此时覆盖是否仍然有效（预期：方差大但期望有效性保持）

**Stress 2: 极小校准集**
- $n \in \{10, 20, 50\}$
- 预期：加权分位数退化，预测集可能为全集（$p̃_{n+1} > \alpha$ 时）

**Stress 3: 违反协变量偏移假设**
- 构造 $Q_{Y|X} \neq P_{Y|X}$ 的场景（如 label noise 在目标端增加）
- 预期：覆盖保证失效——验证框架的假设依赖性
- **证伪价值**: 展示方法在假设不满足时确实失败，增强理论的可信度

### 6.8 MVP 集合与依赖排序

**依赖图**:

```
Exp 1 (Oracle, Theorem 1) ─────┐
                                ├─→ Exp 4 (Pareto 比较)
Exp 3 (Plug-in, Theorem 3) ────┤
                                ├─→ Exp 6 (真实数据)
Exp 2 (最优性, Theorem 2) ─────┘
                                     │
Exp 5 (敏感性) ◄────────────────────┘
Abl 1-3 (消融) ◄────────────────────┘
Stress 1-3 (压力测试) ◄─────────────┘
```

**执行顺序**:
1. **基础验证**: Exp 1, Exp 2（并行）— 验证理论核心
2. **核心展示**: Exp 3, Exp 4（依赖 Exp 1 确认实现正确）
3. **真实数据**: Exp 6 = R1 上全流程（依赖 Exp 3 确认 plug-in 有效）
4. **机制分析**: Exp 5, Abl 1-3（可并行，依赖 Exp 4 确认整体有效）
5. **鲁棒性**: Stress 1-3（最后执行）

**MVP 集合（论文最低要求）**:

| 优先级 | 实验 | 理由 |
|--------|------|------|
| P0 | Exp 1 (Oracle 覆盖) | 验证核心理论，无此实验论文不成立 |
| P0 | Exp 3 (Plug-in 收敛) | 验证实用性，无此实验方法仅为理论 |
| P0 | Exp 4 (Pareto 比较) | 展示实际价值，审稿人最先看的图 |
| P1 | Exp 6 (CIFAR-10 → 10.1) | 真实数据验证，缺失会被审稿人攻击 |
| P1 | Exp 2 (最优性验证) | 支撑 Theorem 2，理论论文必需 |
| P2 | Abl 1 ($\tau$ 敏感性) | 提供实践指导 |
| P2 | Stress 3 (违反假设) | 展示诚实性 |
| P3 | 其余消融和压力测试 | 补充分析 |

### 6.9 资源预算

**单次实验成本估计**:

| 实验 | 单次时间 | 总重复次数 | 总时间 |
|------|---------|-----------|--------|
| Exp 1 | ~0.5s | 100 splits × 6τ × 3α × 3n = 5400 | ~45 min |
| Exp 2 | ~0.5s | 100 × 3B × 3 types = 900 | ~8 min |
| Exp 3 | ~1s | 100 × 6m × 4d = 2400 | ~40 min |
| Exp 4 | ~1s | 100 × 20τ × 6 methods × 2 datasets = 24000 | ~7 hr |
| Exp 5 | ~1s | 100 × 3 estimators × 5m = 1500 | ~25 min |
| Exp 6 (R1) | ~2s | 100 splits × 20τ × 6 methods = 12000 | ~7 hr |
| Abl 1-3 | ~1s | 100 × (50 + 6 + 5) × 2 datasets = 12200 | ~3.5 hr |
| Stress 1-3 | ~1s | 100 × 3 scenarios × 10 settings = 3000 | ~50 min |

**总预算**:

| 资源 | MVP (P0+P1) | 全部 |
|------|-------------|------|
| 总运行次数 | ~44,700 | ~61,400 |
| 总 wall-clock | ~16 hr | ~20 hr |
| GPU | 不需要 | 不需要 |
| CPU | 单核即可（可 4 核并行加速 4×） | 同上 |
| 数据 | CIFAR-10/10.1 公开 | 同上 |
| 标注 | 不需要额外标注 | 同上 |
| API 调用 | 无 | 无 |

**结论**: 全部实验在单台 CPU 服务器上 4 核并行约 5 小时可完成，远低于硬限制。

### 6.10 预期图表

**预期图（Figures）**:

| 图号 | 内容 | 对应实验 | 用途 |
|------|------|---------|------|
| Fig 1 | 2D 示意图：接受/拒判区域 + 密度比等高线 | 概念图 | 直观展示核心洞察 |
| Fig 2 | 选择性覆盖 vs. $\tau$，不同 $\alpha$ 和 $n$（Oracle） | Exp 1 | Theorem 1 验证 |
| Fig 3 | 保留率比较：阈值集 vs. 非阈值集 | Exp 2 | Theorem 2 验证 |
| Fig 4 | Pareto 前沿（retention vs. set size），所有方法 | Exp 4 | 核心比较（**论文主图**） |
| Fig 5 | 覆盖松弛 vs. $m$（log-log），不同 $d$ | Exp 3 | Theorem 3 验证 |
| Fig 6 | CIFAR-10 → 10.1 结果：Pareto 前沿 + 覆盖曲线 | Exp 6 | 真实数据验证 |
| Fig 7 | $(\tau, \text{coverage}, \text{retention}, \text{set size})$ 三面板 | Abl 1 | 实践者指导 |

**预期表（Tables）**:

| 表号 | 内容 | 对应实验 |
|------|------|---------|
| Table 1 | 固定 $\tau$ 下各方法的覆盖/保留率/集大小对比（合成 + 真实） | Exp 4, 6 |
| Table 2 | Plug-in 收敛速率: 覆盖松弛 vs. $m$ 和 $d$ | Exp 3 |
| Table 3 | 压力测试结果：不同失效模式下的表现 | Stress 1-3 |
| Table 4 | 密度比估计方法比较 | Exp 5 |
