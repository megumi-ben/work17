# 阶段 2：理论骨架与公式推导

## 0. 理论目标

这篇论文的理论目标，不应该再是证明 “BFS 和 AFS 本体上是同一个量”，而应该是回答一个更稳、更可验证的问题：

**在考虑方法学扭曲、有限重复测量、步骤语义不确定性和误差耦合之后，行为通道与激活通道能否被一个共同因子充分解释，因而在实践上可互换？**

这对应的是一个 multi-method measurement 问题，而不是一个脆弱的“单一潜变量真理宣言”。

## 1. 问题设定与符号

### 1.1 基本对象

给定实例 $x_j$，模型生成一条 CoT trace，并被分成步骤 $s_{j1}, s_{j2}, \dots, s_{jL_j}$。

记全体步骤集合为：

$S = \{(j,i): 1 \le j \le n,\ 1 \le i \le L_j\}$。

由于 activation-side 只对有明确答案方向信息的步骤有定义，引入共同支持集：

$S_{\cap} = \{(j,i) \in S: s_{ji}\ \text{是 DIRECTIONAL 或 ELIMINATIVE}\}$。

核心构念比较只在 $S_{\cap}$ 上进行；$S \setminus S_{\cap}$ 不应直接丢弃，而应进入后续的 scope analysis。

### 1.2 行为通道的重复测量

对步骤 $s_{ji}$，设 $a_j^\star$ 为目标答案，$\text{CoT}_j$ 为原始轨迹，$\text{CoT}_{j,\text{null}(i,r)}$ 为用第 $r$ 个中性模板替换该步骤后的轨迹，其中 $r=1,\dots,R$。

定义模板级行为分数：

$B_{jir} = |P(a_j^\star \mid \text{CoT}_j) - P(a_j^\star \mid \text{CoT}_{j,\text{null}(i,r)})|$。

由于 $B_{jir}$ 有界于 $[0,1]$，直接在原始刻度上做可靠性和误差分解很别扭。更稳的做法是在变换后刻度上建模：

$Y^B_{jir} = \text{logit}(\text{clip}(B_{jir}, \varepsilon, 1-\varepsilon))$。

这里 $\varepsilon \in (0,1/2)$ 是数值稳定常数。

### 1.3 激活通道的重复测量

对 activation-side，令 $q=1,\dots,Q$ 表示 probe 的独立重训练次数。每个步骤前后都有 probe logit：

$\ell^{(q)}_{\text{before},ji}$ 与 $\ell^{(q)}_{\text{after},ji}$。

记：

$\Delta \ell_{jiq} = \ell^{(q)}_{\text{after},ji} - \ell^{(q)}_{\text{before},ji}$。

若 candidate answer space 大小为 $K$，则对 DIRECTIONAL step 和 ELIMINATIVE step 定义对应的方向向量。更稳的实现不是硬分类，而是用 step classifier 的后验概率构造 soft direction：

$\bar d_{ji} = \sum_a p^{\text{dir}}_{ji}(a)d_a^{\text{dir}} + \sum_a p^{\text{elim}}_{ji}(a)d_a^{\text{elim}}$。

原始 cosine 分数在 $\|\Delta \ell\|$ 很小时容易病态，因此主分析建议使用稳定化投影：

$A_{jiq} = \frac{\Delta \ell_{jiq}^\top \bar d_{ji}}{(\|\Delta \ell_{jiq}\|_2 + \tau)\|\bar d_{ji}\|_2}$。

其中 $\tau > 0$ 为 cell-wise stabilizer，例如对应 task-model-difficulty cell 中 $\|\Delta \ell\|$ 的第 10 百分位。

同样将其移到统一工作刻度上：

$Y^A_{jiq} = \text{logit}(\text{clip}((A_{jiq}+1)/2, \varepsilon, 1-\varepsilon))$。

## 2. 第一性原理下的共同结构

若 $h_{ji}$ 表示步骤 $s_{ji}$ 前的隐状态，定义局部状态更新：

$\Delta h_{ji} = h_{j,i+1} - h_{ji}$。

再设 $m_j(h)$ 为目标答案相对竞争答案的 log-margin，则一阶展开给出：

$m_j(h_{j,i+1}) - m_j(h_{ji}) = \nabla m_j(h_{ji})^\top \Delta h_{ji} + R_{ji}$。

定义局部 directed contribution：

$C_{ji} = \nabla m_j(h_{ji})^\top \Delta h_{ji}$。

这个 $C_{ji}$ 是两条通道共享的“第一性原理候选因子”：

- 行为通道通过 nulling 某步文本，间接改变该步对答案边际的贡献；
- 激活通道通过读取内部状态更新方向，直接估计该步是否沿文本声明方向推动了答案。

因此，更合理的叙事不是 “BFS = AFS”，而是：

- 两个通道都在尝试读取与 $C_{ji}$ 相关的信号；
- 但它们通过不同 operator 读取，允许各自有方法学失真和残差。

这为后续的一因子 adequacy 提供了理论锚点。

## 3. 从“同一潜变量”改写为 multi-method measurement model

令 $Z_{ji}$ 表示 task、difficulty、step length、segmentation confidence、classifier confidence 等 nuisance covariates，并在重复测量层面对两通道做 residualization：

$\tilde Y^B_{jir} = Y^B_{jir} - \hat m_B(Z_{ji})$，

$\tilde Y^A_{jiq} = Y^A_{jiq} - \hat m_A(Z_{ji})$。

在共同支持集上，对每一步写成：

$\tilde Y^B_{jir} = \nu_r^B + \lambda_r^B F^B_{ji} + \epsilon^B_{jir}$，

$\tilde Y^A_{jiq} = \nu_q^A + \lambda_q^A F^A_{ji} + \epsilon^A_{jiq}$。

其中：

- $F^B_{ji}$：行为通道的 latent step factor；
- $F^A_{ji}$：激活通道的 latent step factor；
- $\nu$：replicate-specific intercept；
- $\lambda$：method-specific loading；
- $\epsilon$：剩余误差。

### 3.1 一因子充足性假设

定义一因子 adequacy：

$H_0^{1F}$：存在标准化潜变量 $G_{ji}$，使得 $F^B_{ji}=G_{ji}$ 且 $F^A_{ji}=G_{ji}$。

含义是：在方法特异的 loading 和 error 被允许后，一个共同因子已足以解释两通道。

### 3.2 两因子分离假设

定义两因子分离：

$H_1^{2F}$：一因子不足，必须保留两个不同 latent factors，并且

$\phi = \text{Corr}(F^B_{ji}, F^A_{ji}) < 1$。

这里的 $\phi$ 不是“两个分数的相关性”，而是两个潜在 measurement channels 对同一步推理事件的一致程度。

## 4. 有限模板与有限重训下的可靠性

理论里必须把 reliability 写在与主分析同一个工作刻度上，而且要显式体现有限重复测量。

### 4.1 行为通道可靠性

写成随机效应分解：

$\tilde Y^B_{jir} = \mu_B + \alpha^B_{ji} + \beta^B_r + \delta^B_{jir}$。

其中：

- $\alpha^B_{ji}$ 是 step effect；
- $\beta^B_r$ 是模板 effect；
- $\delta^B_{jir}$ 是剩余 replicate noise。

则 $R$ 个模板平均后的 composite reliability 为：

$\rho_B^{(R)} = \frac{\sigma^2_{\alpha^B}}{\sigma^2_{\alpha^B} + \sigma^2_{\delta^B}/R}$。

### 4.2 激活通道可靠性

同理：

$\tilde Y^A_{jiq} = \mu_A + \alpha^A_{ji} + \beta^A_q + \delta^A_{jiq}$，

$\rho_A^{(Q)} = \frac{\sigma^2_{\alpha^A}}{\sigma^2_{\alpha^A} + \sigma^2_{\delta^A}/Q}$。

这两个式子比“直接报一个 ICC”更完整，因为它们明确表明：

- reliability 依赖于具体使用了多少模板和多少次 probe 重训；
- reliability 应该定义在 transformed composite scale 上，而不是 raw score 上。

## 5. 标准化 composite 表示与广义跨通道相关公式

定义标准化 composite：

$Z^B_{ji} = \sqrt{\rho_B}F^B_{ji} + \sqrt{1-\rho_B}E^B_{ji}$，

$Z^A_{ji} = \sqrt{\rho_A}F^A_{ji} + \sqrt{1-\rho_A}E^A_{ji}$，

其中：

- $\text{Var}(E^B_{ji}) = \text{Var}(E^A_{ji}) = 1$；
- $\phi = \text{Corr}(F^B_{ji}, F^A_{ji})$；
- $\lambda = \text{Corr}(E^B_{ji}, E^A_{ji})$ 表示跨通道残差耦合。

若进一步假设 latent-residual orthogonality，即：

$\text{Cov}(F^u_{ji}, E^v_{ji}) = 0$，对任意 $u,v \in \{B,A\}$，

则有广义跨通道相关恒等式：

$r_{BA} = \text{Corr}(Z^B_{ji}, Z^A_{ji}) = \phi\sqrt{\rho_B\rho_A} + \lambda\sqrt{(1-\rho_B)(1-\rho_A)}$。

### 5.1 这个公式为什么重要

它清楚说明了：观测到的跨通道相关，不只由 latent alignment $\phi$ 决定，还会受到 residual cross-method coupling $\lambda$ 影响。

因此，任何直接把观测相关性解释成“构念一致性”的做法，都会有识别问题。

### 5.2 旧版衰减校正公式是它的特例

若 $\lambda = 0$，则退化为：

$r_{BA} = \phi\sqrt{\rho_B\rho_A}$。

若再加上一因子充足性 $H_0^{1F}$，即 $\phi = 1$，则：

$r_{BA} = \sqrt{\rho_B\rho_A}$。

这才是旧版经典 attenuation identity 成立的逻辑顺序。也就是说：

**“衰减校正公式”不是理论起点，而是多个更强假设同时成立时的特例。**

## 6. 灵敏度分析：残差耦合与 latent-residual leakage

只靠一个观测相关 $r_{BA}$，无法同时点识别 $\phi$ 和 $\lambda$。因此更合理的目标是 partial identification。

### 6.1 对残差耦合做有界假设

设 $\Lambda = [-\lambda_0,\lambda_0]$，并记：

$\gamma = \sqrt{(1-\rho_B)(1-\rho_A)}$。

则给定允许的残差耦合范围后，latent alignment 的识别区间为：

$\Phi(\lambda_0) = \left[\frac{r_{BA} - \lambda_0\gamma}{\sqrt{\rho_B\rho_A}},\ \frac{r_{BA} + \lambda_0\gamma}{\sqrt{\rho_B\rho_A}}\right]$，

再裁剪到 $[-1,1]$。

### 6.2 对 latent-residual leakage 做有界假设

如果步骤分割误差、语义标签噪声等会与 latent factor 共变，则 latent-residual orthogonality 也会失败。

设：

$|\text{Cov}(F^B_{ji}, E^A_{ji})| \le \kappa$，

$|\text{Cov}(F^A_{ji}, E^B_{ji})| \le \kappa$。

定义：

$\eta = \sqrt{\rho_B(1-\rho_A)} + \sqrt{\rho_A(1-\rho_B)}$。

则有偏离上界：

$|r_{BA} - \phi\sqrt{\rho_B\rho_A} - \lambda\gamma| \le \kappa\eta$。

在一因子 adequacy 下，$\phi=1$，于是所有与一因子解释兼容的相关性区间变成：

$\mathcal I_{1F}(\lambda_0,\kappa_0) = [\sqrt{\rho_B\rho_A} - \lambda_0\gamma - \kappa_0\eta,\ \sqrt{\rho_B\rho_A} + \lambda_0\gamma + \kappa_0\eta]$。

### 6.3 灵敏度调整后的偏离统计量

定义：

$D_{\lambda_0,\kappa_0} = \sqrt{\rho_B\rho_A} - \lambda_0\gamma - \kappa_0\eta - r_{BA}$。

若 $D_{\lambda_0,\kappa_0} > 0$，则说明对所有允许的残差耦合与 leakage 水平，一因子 adequacy 都不成立。

这比旧版的 $\Delta_{\text{sep}} = \min(\rho_B,\rho_A)-r_{BA}$ 更稳，因为它：

- 不再偷偷假设误差独立；
- 明确承认识别的不完备性；
- 允许通过 negative controls 给 $\lambda_0,\kappa_0$ 提供经验锚点。

### 6.4 再往前一步：交互项扰动

如果 step-level additivity 本身有偏差，例如跨步交互显著，则还应再加入 interaction allowance $\xi_0$。

这会把统计量进一步改成：

$D_{\lambda_0,\kappa_0,\xi_0} = \sqrt{\rho_B\rho_A} - \lambda_0\gamma - \kappa_0\eta - \xi_0 - r_{BA}^{\text{obs}}$。

这是最终更安全的 headline statistic。

## 7. 为什么理论和实验是强绑定的

这套理论不是为了“摆公式”，而是每个理论对象都必须映射到实验对象：

- $\rho_B^{(R)}$、$\rho_A^{(Q)}$：对应 measurement diagnostics；
- $r_{BA}$：对应 benchmark 共同支持集上的跨通道关联；
- $\lambda_0,\kappa_0,\xi_0$：对应 negative controls、boundary jitter、permuted labels、interaction diagnostics；
- $\phi$ 的下界：对应 latent alignment 是否接近 1；
- scope asymmetry：对应 activation coverage 与被丢弃步骤的行为重要性；
- regret bound：对应 monitor selection 是否真的受影响。

如果实验测不出这些量，说明理论写得太超前；如果这些量都能测，说明理论确实服务于主线。

## 8. 对旧版衰减校正推导的严苛审查

你在 `si.md` 里写的推导：

$\rho(T_B,T_A) = \rho(X_B,X_A)/\sqrt{\rho_B\rho_A}$，

从代数上看，在**经典测试理论的强假设**下是成立的，但要非常明确地标注它的适用范围。

### 8.1 哪些地方是正确的

如果满足以下条件：

1. 加法误差模型：$X_B = T_B + E_B$，$X_A = T_A + E_A$；
2. 跨项正交：$\text{Cov}(T_B,E_A)=0$，$\text{Cov}(E_B,T_A)=0$；
3. 误差独立：$\text{Cov}(E_B,E_A)=0$；
4. 相关系数使用的是 Pearson 而不是 Spearman；
5. reliability 定义为 $\rho_B=\text{Var}(T_B)/\text{Var}(X_B)$，$\rho_A=\text{Var}(T_A)/\text{Var}(X_A)$；

那么：

- $\text{Cov}(X_B,X_A)=\text{Cov}(T_B,T_A)$ 的推导是对的；
- 进一步得到 $\rho(X_B,X_A)=\rho(T_B,T_A)\sqrt{\rho_B\rho_A}$ 也是对的；
- 于是移项得到衰减校正公式，也对。

### 8.2 哪些地方容易混淆

第一，$\rho_B = \text{Var}(T_B)/\text{Var}(X_B)$ 是 reliability，不是 $T_B$ 与 $X_B$ 的相关系数本身。两者关系是：

$\text{Corr}(T_B, X_B) = \sqrt{\rho_B}$。

第二，$\rho(X_B,X_A)$ 如果写成 rank correlation 或 Spearman correlation，上述公式一般**不再严格成立**。这点很关键，因为你在早期方案里把跨通道相关写成 Spearman，这会被 reviewer 直接挑出来。

第三，BFS 和 AFS 的 raw scores 都是 bounded、nonlinear、并且带人为构造的分数，直接在原始刻度上使用加法误差模型，理论上并不自然。更稳的做法是先做变换，再在 transformed composite scale 上谈 reliability 和 cross-channel correlation。

### 8.3 为什么旧公式不足以做整篇论文主理论

就算代数没错，它仍然有四个致命不够之处：

1. 它默认 $\text{Cov}(E_B,E_A)=0$，但真实世界里步骤分割、语义标签、题目难度等都可能让两边误差耦合。
2. 它默认 latent-residual orthogonality，但这在 step classifier 不完美时很难保证。
3. 它无法处理 support asymmetry：AFS 不是对所有步骤都有定义。
4. 它没有给出 sensitivity analysis，所以一旦 reviewer 问“如果残差耦合不是 0 呢”，主理论就塌了。

### 8.4 最合理的用法

因此，旧公式最合适的位置不是 paper 的核心 theorem，而是：

- 作为 intuition；
- 或者作为 $\lambda=0,\kappa=0$ 极端特例下的 sanity check；
- 或者放在 appendix 里解释为什么早期直觉会得到那个结果。

主论文不应该把它当唯一理论支柱。

## 9. 最终理论结论

这篇 work 的理论最稳形态可以收敛成一句话：

**BFS 和 AFS 可以被看作两个对同一局部推理贡献的不同读出通道；论文要检验的不是它们是否字面上等同，而是在现实噪声、有限重复测量和方法耦合存在时，一个共同因子是否仍足以解释它们。**

这条理论线有三个优点：

1. 它和第一性原理对齐，不是空中楼阁；
2. 它和实验指标逐一可映射，不是公式堆砌；
3. 它能自然解释为什么“统计上分离”会进一步导致“实践上不可互换”。

这才是能经得起严苛 reviewer 追问的版本。
