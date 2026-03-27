# Theory Draft：SPS 的形式化叙事与推导

## 1. 目标与定位

这套理论不试图证明“我们能够在新样本上精确恢复最优思考长度”。它真正要证明的是四件事。第一，同一道题在不同预算下，继续生成既可能有益，也可能有害。第二，黑盒场景下虽然看不到 logits 和 hidden states，但仍能观察到与这种收益变化相关的外部行为信号。第三，可以用这些信号去近似判断“从当前点继续到更长预算的条件边际收益是否为正”，从而做停止决策。第四，只要足够多的样本能够被提前停掉，并且误停率受到控制，这套策略在部署意义下具有净正收益。

因此，SPS 的理论定位应当是一个 black-box stopping policy 的解释框架，而不是一个 optimal budget oracle。

## 2. 问题设定

设黑盒 API 为 `J`。对 query `q` 和预算 `T`，模型返回响应

$$
r(q,T) = J(q,T).
$$

从响应中抽取最终答案

$$
a(q,T) = \mathrm{Extract}(r(q,T)).
$$

若任务有标准答案 `y(q)`，则定义正确性指标

$$
c(q,T) = \mathbf{1}[a(q,T)=y(q)].
$$

令候选预算网格为

$$
\mathcal{T} = \{T_1 < T_2 < \cdots < T_K < T_{\max}\}.
$$

理论分析允许一般的 `K`，而实际部署可取一个很小的 `K`，例如 `K=3`，对应 `256/512/1024` 三个 probe 点。

### 2.1 最优长度、过度思考与思考不足

离线评估意义下的最优长度可定义为

$$
T^*(q)=\arg\min_{T\in \mathcal{T}\cup\{T_{\max}\}}
\left\{T : c(q,T)=\max_{T' \in \mathcal{T}\cup\{T_{\max}\}} c(q,T')\right\}.
$$

这个定义只用于离线审计，不可在线直接观测。

定义过度思考为

$$
\mathrm{Over}(q)=\mathbf{1}\big[c(q,T_{\max}) < c(q,T^*(q))\big].
$$

也就是：继续生成到 full 反而比某个更短预算更差。

对当前 probe 点 `T_k`，定义思考不足的在线版本为

$$
\mathrm{Under}(q;T_k)=\mathbf{1}\big[c(q,T_{\max}) > c(q,T_k)\big].
$$

这个定义服务于 stop/continue 决策，因为在线时我们真正关心的是“如果从当前点继续跑到 full，会不会更好”。

### 2.2 部署目标

若策略 `\pi` 最终返回答案 `\hat a_\pi(q)`，总成本为 `C_\pi(q)`，则更准确的部署目标应写成

$$
U_{\mathrm{dep}}(\pi)=
\mathbb{E}_q\big[\mathbf{1}[\hat a_\pi(q)=y(q)]-\lambda C_\pi(q)\big],
$$

其中 `\lambda > 0` 表示单位成本系数。

这里特意不用旧稿中 `\lambda T_{\text{stop}}` 的写法，因为对 sequential probing 来说，真实成本不是“停在哪个长度”，而是累计 probe 成本、可能的 fallback 成本、以及真实 API 账单口径下的输入输出费用之和。

## 3. 黑盒可观测状态

### 3.1 AOS

对预算序列 `T_1,\dots,T_K`，定义 Answer Oscillation Score:

$$
\mathrm{AOS}(q)=
\frac{1}{K-1}
\sum_{i=1}^{K-1}
\mathbf{1}[a(q,T_i)\neq a(q,T_{i+1})].
$$

它衡量相邻预算点之间答案翻转的频率。`AOS=0` 表示完全稳定，`AOS=1` 表示相邻预算点全部翻转。

### 3.2 MAR

定义 marginal agreement pattern 为

$$
\mathrm{MAR}(q)=
\big(m_1(q),\dots,m_{K-1}(q)\big), \qquad
m_i(q)=\mathbf{1}[a(q,T_i)=a(q,T_{i+1})].
$$

`MAR` 保留了时序结构。它回答的是“什么时候稳定，什么时候漂移”，而不只是“总共翻了几次”。

### 3.3 首次稳定点

定义首次稳定点

$$
\tau_{\mathrm{stable}}(q)=
\min \left\{
i : a(q,T_i)=a(q,T_{i+1})=\cdots=a(q,T_K)
\right\},
$$

若不存在这样的 `i`，则记为 `\infty`。

### 3.4 组合状态

将上述黑盒信号组合成状态

$$
S(q)=\big(\mathrm{AOS}(q), \mathrm{MAR}(q), \tau_{\mathrm{stable}}(q)\big).
$$

这里的关键点是：`AOS` 是一阶摘要，但不是充分统计量；`MAR` 与 `\tau_{\mathrm{stable}}` 用于补足“先稳后漂”和“先乱后稳”的区别。

## 4. 为什么 only-AOS 不够

### 引理 1：AOS 不能单独决定 stop/continue

存在两条答案轨迹，它们具有相同的 `AOS`，但最优动作相反。

证明只需给出反例。考虑三点预算下的两条轨迹：

$$
(A,B,B), \qquad (B,B,A).
$$

两者都只有一次翻转，因此 `\mathrm{AOS}=1/2`。但第一条轨迹是“先乱后稳”，更像思考不足后逐渐收敛；第二条轨迹是“先稳后漂”，更像过度思考导致后期偏移。两者对应的 stop/continue 决策应不同，故 `AOS` 不是充分统计量。证毕。

这个引理并不削弱 `AOS` 的价值，反而说明最新版叙事为什么必须引入 `MAR` 与 `\tau_{\mathrm{stable}}`。

## 5. AOS 与两类行为 regime 的关系

### 命题 1：早收敛时 AOS 有上界

若存在某个 `m` 使得

$$
a(q,T_m)=a(q,T_{m+1})=\cdots=a(q,T_K),
$$

则

$$
\mathrm{AOS}(q)\le \frac{m-1}{K-1}.
$$

证明很直接。因为从 `m` 开始所有相邻项都相同，只有前 `m-1` 个相邻对可能翻转，因此总翻转数至多为 `m-1`，除以 `K-1` 即得结论。证毕。

这个命题说明：越早收敛，`AOS` 越低。

### 命题 2：后缀振荡时 AOS 有下界

若存在某个 `m` 与 `\rho \in [0,1]`，满足在后缀 `m,\dots,K` 上相邻翻转比例至少为 `\rho`，即

$$
\sum_{i=m}^{K-1}\mathbf{1}[a(q,T_i)\neq a(q,T_{i+1})]
\ge \rho (K-m),
$$

则

$$
\mathrm{AOS}(q)\ge \rho \frac{K-m}{K-1}.
$$

证明同样直接：后缀本身已经贡献了至少 `\rho(K-m)` 次翻转，归一化后即得下界。证毕。

这个命题说明：若模型在后期持续 oscillate，`AOS` 必然被抬高。

### 解释

命题 1 和命题 2 不足以单独推出最优决策，但它们建立了一个关键事实：`AOS` 与“早收敛”及“后期振荡”在组合层面有稳定关系。因此，`AOS` 可以被视为一个黑盒可观测的风险摘要。

## 6. 决策理论桥：从行为信号到 stop/continue

这是当前材料中最关键、也是聊天记录补得最完整的一块。

### 6.1 隐藏的边际收益

站在第 `k` 个 probe 点 `T_k` 上，定义继续到 `T_{\max}` 的边际准确率收益

$$
\Delta_k(q)=c(q,T_{\max})-c(q,T_k).
$$

若 `\Delta_k(q)>0`，说明继续有益；若 `\Delta_k(q)=0`，说明继续无益；若 `\Delta_k(q)<0`，说明继续有害。

如果从当前点继续到 full 还需要额外成本 `\kappa_k(q)`，则继续相对于现在停止的净增益为

$$
\Delta_k(q)-\lambda \kappa_k(q).
$$

### 6.2 条件边际收益

给定当前可观测状态 `S_k(q)=s`，定义条件边际收益

$$
G_k(s)=\mathbb{E}\big[\Delta_k(q)-\lambda \kappa_k(q)\mid S_k(q)=s\big].
$$

若把 `\kappa_k(q)` 近似为固定账单差额 `\kappa_k`，则可写成

$$
G_k(s)=\mathbb{E}[\Delta_k(q)\mid S_k(q)=s]-\lambda \kappa_k.
$$

### 定理 1：条件边际收益最优停止定理

在目标 `U_{\mathrm{dep}}` 下，给定当前黑盒状态 `S_k(q)=s`，Bayes 最优局部动作满足

$$
\mathrm{Continue} \iff G_k(s)>0,
\qquad
\mathrm{Stop} \iff G_k(s)\le 0.
$$

证明如下。若当前停止，则局部效用为

$$
U_{\mathrm{stop}}(q)=c(q,T_k)-\lambda C_{\mathrm{stop}}(q).
$$

若继续到 full，则局部效用为

$$
U_{\mathrm{cont}}(q)=c(q,T_{\max})-\lambda C_{\mathrm{cont}}(q).
$$

两者差值为

$$
U_{\mathrm{cont}}(q)-U_{\mathrm{stop}}(q)
=
\big(c(q,T_{\max})-c(q,T_k)\big)
-\lambda\big(C_{\mathrm{cont}}(q)-C_{\mathrm{stop}}(q)\big).
$$

也即

$$
U_{\mathrm{cont}}(q)-U_{\mathrm{stop}}(q)=\Delta_k(q)-\lambda\kappa_k(q).
$$

对条件 `S_k(q)=s` 取期望，得到

$$
\mathbb{E}[U_{\mathrm{cont}}-U_{\mathrm{stop}}\mid S_k=s]
=
G_k(s).
$$

因此当且仅当 `G_k(s)>0` 时继续在条件期望效用上更优，否则停止更优。证毕。

### 6.3 这条定理的意义

定理 1 说明，行为信号之所以重要，不是因为它们本身就是目标，而是因为它们帮助我们估计一个隐藏量：继续生成的条件边际收益。也就是说，`AOS`、`MAR`、`\tau_{\mathrm{stable}}` 是证据，不是目标；`G_k(s)` 才是目标相关量。

这也解释了为什么当前理论必须有一座“信号 -> 决策”的桥，否则 `AOS` 只能是一个相关性统计量，而无法支撑在线控制。

## 7. 风险阈值形式

为了得到更可解释的决策规则，可以再引入一个二元潜变量 `Z_k(q)`，表示“继续到 full 是有益还是有害”：

$$
Z_k(q)\in\{\mathrm{Helpful},\mathrm{Harmful}\}.
$$

记

$$
\eta_k(s)=\mathbb{P}(Z_k=\mathrm{Harmful}\mid S_k=s).
$$

再定义

$$
\mu_+ = \mathbb{E}[\Delta_k(q)\mid Z_k=\mathrm{Helpful}] > 0,
\qquad
\mu_- = \mathbb{E}[-\Delta_k(q)\mid Z_k=\mathrm{Harmful}] > 0.
$$

则有

$$
\mathbb{E}[\Delta_k(q)\mid S_k=s]
=(1-\eta_k(s))\mu_+ - \eta_k(s)\mu_-.
$$

于是

$$
G_k(s)>0
\iff
(1-\eta_k(s))\mu_+ - \eta_k(s)\mu_- > \lambda \kappa_k.
$$

在 `\mu_+ > \lambda \kappa_k` 时，可整理为

$$
\eta_k(s)
<
\frac{\mu_+ - \lambda \kappa_k}{\mu_+ + \mu_-}.
$$

这给出一个很直观的解释：只要“继续有害”的后验概率超过某个阈值，就应该停止。

### 假设 A1：行为风险单调性

假设 `\eta_k(s)` 满足以下单调性：

1. 随 `AOS` 增大而不减。
2. 在其他条件相近时，`MAR` 中“先稳后漂”的模式比“先乱后稳”对应更高风险。
3. 在其他条件相近时，更早出现“稳定后再漂移”对应更高风险，而更早达到永久稳定对应更低风险。

在假设 A1 下，可得一个非严格但合理的推论：存在某个阈值函数 `\tau`，使得

$$
\mathrm{Stop}
\iff
\mathrm{AOS}(q)\ge \tau\big(\mathrm{MAR}(q), \tau_{\mathrm{stable}}(q)\big).
$$

这就是最稳的论文表述：`AOS-driven, MAR-corrected stopping`。其中 `AOS` 是主风险信号，`MAR` 与 `\tau_{\mathrm{stable}}` 用来修正 only-AOS 的模糊性。

### 7.1 与真实 SPS 的关系

必须诚实指出：定理 1 和上面的阈值形式，解释的是理想的决策原则；而实际 SPS 仍是一个训练自由的粗粒度启发式规则。它并不显式计算 `G_k(s)`，而是用“是否已稳定”“是否发生高振荡”“是否看起来像单调深化”等离散规则，去近似 `\mathrm{sign}(G_k(s))`。因此理论层面最稳的说法是：SPS 是 Bayes 决策桥的低成本近似实现，而不是精确求解器。

## 8. 三点版 SPS 的一个合理实例

令 `K=3`，预算点为 `T_1<T_2<T_3<T_{\max}`。一个与当前最新叙事兼容的简化规则可以写成：

1. 依次获得 `a_1,a_2,a_3`。
2. 若在较早阶段已出现稳定，且没有后续漂移迹象，则停止并返回稳定答案。
3. 若没有稳定，且轨迹表现出明显振荡，则视为高风险状态，避免继续到 full。
4. 若轨迹更像“尚未收敛但在向某个答案逼近”，则允许继续。

这里的关键不是具体阈值，而是它对应的状态解释：

- “早稳定且不再漂移”对应 `G_k(s)\le 0` 的高概率区域。
- “先稳后漂”对应继续有害的高风险区域。
- “先乱后稳”对应继续可能仍有正收益的区域。

## 9. 成本优势的形式化

设 `p_k` 表示在第 `k` 个 probe 点停止的概率，`p_f` 表示完成所有 probe 后仍需 fallback 到 full 的概率，其中

$$
\sum_{k=1}^K p_k + p_f = 1.
$$

记每次调用的真实账单成本为 `C(T)`。若停止于第 `k` 个 probe，则总成本为

$$
C_{\le k}=\sum_{j=1}^{k} C(T_j).
$$

若 fallback 到 full，则总成本为

$$
C_{\mathrm{fb}}=\sum_{j=1}^{K} C(T_j)+C(T_{\max}).
$$

因此

$$
\mathbb{E}[C_{\mathrm{SPS}}]
=
\sum_{k=1}^{K} p_k C_{\le k}
 + p_f C_{\mathrm{fb}}.
$$

相应的 always-full 基线成本为

$$
C_{\mathrm{full}}=C(T_{\max}).
$$

于是净成本节省为

$$
\Delta C
=
C_{\mathrm{full}}-\mathbb{E}[C_{\mathrm{SPS}}]
=
\sum_{k=1}^{K} p_k\big(C_{\mathrm{full}}-C_{\le k}\big)
- p_f\sum_{j=1}^{K} C(T_j).
$$

只要前项足够大，亦即足够多的样本能在早期停止，整体节省就会转正。

### 命题 3：正成本收益条件

若

$$
\sum_{k=1}^{K} p_k\big(C_{\mathrm{full}}-C_{\le k}\big)
>
p_f\sum_{j=1}^{K} C(T_j),
$$

则 `\Delta C > 0`，SPS 在真实账单意义下实现净成本节省。

这个命题是代数恒等式，不需要更强假设。真正需要实验验证的是这些 `p_k` 在真实任务分布上是否足够大，以及误停带来的准确率损失是否会抵消成本收益。

### 9.1 为什么旧版成本式不够

如果只把成本写成“输出 token 数”，会低估重复调用的真实代价。更稳妥的做法是把 `C(T)` 定义为 provider 实际计费的总成本，包括输入 prompt 重复计费、输出 token、以及必要时的缓存策略。若论文不能按真实账单记账，系统收益部分会明显变弱。

## 10. Provider-agnostic 结论的地位

### 假设 H1：跨 provider 行为排序稳定性

对同一类闭集答案任务和相容的答案抽取器，`S(q)` 对“继续有害风险”的排序在不同 provider 间大体稳定。

这是一个经验假说，不是严格定理。当前材料中最稳的写法，不应把它包装成已经被证明的 behavioral invariant，而应把它表述为需要专门实验检验的 transfer hypothesis。理论上可以为其提供动机：`S(q)` 只依赖外部答案轨迹，而不依赖内部表示；但这远不足以替代经验验证。

## 11. 哪些部分是严格证明，哪些部分依赖额外假设

| 部分 | 性质 | 说明 |
|---|---|---|
| 引理 1（only-AOS 不充分） | 严格 | 反例即可成立。 |
| 命题 1（早收敛时 AOS 上界） | 严格 | 纯组合计数。 |
| 命题 2（后缀振荡时 AOS 下界） | 严格 | 纯组合计数。 |
| 定理 1（条件边际收益最优停止） | 严格 | 在给定 `S_k` 与成本定义下是局部 Bayes 决策恒等式。 |
| 风险阈值形式 | 假设驱动 | 依赖潜变量分解与 A1 的单调性。 |
| `AOS-driven, MAR-corrected` 规则 | 启发式但有理论支撑 | 是对 `\mathrm{sign}(G_k(s))` 的低成本近似，而非精确解。 |
| provider-agnostic 结论 | 经验假说 | 必须靠跨 provider 实验支撑。 |
| “稳定意味着可早停” | 经验命题 | 稳定只与低风险相关，不等于正确；需要专门测 false stop。 |

## 12. 理论草稿的边界与最应补强的地方

第一，这套理论对 closed-answer 任务最自然，因为 `Extract` 和答案等价判定是基本前提。对开放式生成，整个形式化会显著变弱。

第二，最需要补强的不是再写更多命题，而是把“稳定不等于正确”讲清楚。理论上 `AOS`、`MAR`、稳定点只能是风险代理，而不是真值代理。因此实验里必须单列 late-correction 样本，不能默认“早稳定就安全”。

第三，若论文坚持“完全无训练”，就不能把 `G_k(s)` 讲成一个被精确估计的量。更诚实也更稳的说法是：`G_k(s)` 给出理想决策原则，而 SPS 是用最少的黑盒行为规则对该原则进行粗近似。这个层级一旦讲清，理论和算法之间的关系就会顺。

## 13. 一个适合论文正文的压缩版结论

对黑盒 API 而言，真正不可观测的是“继续生成的边际收益”，而不是答案轨迹本身。`AOS`、`MAR` 与 `\tau_{\mathrm{stable}}` 提供了对这一隐藏量的低成本外部观测；在部署目标是“正确性减成本”的前提下，最优局部动作取决于这些信号诱导的条件边际收益是否仍为正。SPS 的贡献不在于恢复精确的最优长度，而在于提出了一个训练自由、纯黑盒、实例级的停止近似规则，并给出其与边际收益决策之间的理论连接。
