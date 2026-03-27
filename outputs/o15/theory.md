# IDEA-01 Theory Draft

> 参考优先级：`ChatGPT对话.json` > `work.md` > `refine-logs/FINAL_PROPOSAL.md`
> 本版是按最新论文主线回写后的理论稿。它相对上一版最重要的变化有三点：
> 1. 先在 observed scale 上定义理论对象，而不是一上来就依赖 latent margin；
> 2. `shared monotone link` 被降级为 optional representation，而不是估计和识别的前提；
> 3. 补上了 reviewer 最容易抓的两个口子：omitted-axis misspecification 和 same-question correlated arms 的估计问题。

## 1. 这一版理论到底要讲什么

这篇 paper 的理论核心，不应该再被表述成“我们在 `(V,D,O)` 上拟合了一个回归器去预测 RAG 何时受害”。那种说法会把真正的科学对象缩成一个统计工具。更准确的说法是：

在多跳推理里，retrieval 带来的总效应至少包含两个不同对象：

1. 证据可得性收益：模型原本不知道答案，但拿到 gold evidence 之后，正确率为什么上升。
2. 上下文扰动效应：在 gold evidence 已经可用的前提下，再加入额外检索上下文，为什么有时继续帮助推理，有时反而破坏推理。

真正与 `retrieval-induced reasoning interference` 对应的，是第二个对象，而不是把两者混在一起的 `RAG - NoRAG`。

因此，本版理论主线应当是：

$$
\text{三臂潜在结果设定}
\rightarrow
\text{observed-scale perturbation estimand}
\rightarrow
\text{optional latent representation}
\rightarrow
\text{dual boundaries}
\rightarrow
\text{local geometry and misspecification}
\rightarrow
\text{risk-aware gate}.
$$

这里的经验模型只是结构函数的近似估计器，不是理论本体。

## 2. 三臂设定：先把 availability 和 interference 拆开

设多跳问题空间为 $Q$。对每个问题 $q \in Q$，记其正确答案为 $a^{*}(q)$，推理类型为 $\tau(q) \in \mathcal{T}$，回答模型为 $m \in \mathcal{M}$。记控制变量

$$
c = (V,D,O) \in \mathcal{C},
$$

其中：

- $V$：总上下文量；
- $D$：gold evidence 在 prompt 中的分散程度；
- $O$：distractor 与 gold evidence 的语义重叠度。

我们定义三个潜在结果：

$$
Y_q^{(\mathrm{N},m)} \in \{0,1\},
$$

表示 NoRAG 条件下是否回答正确；

$$
Y_q^{(\mathrm{G},m)} \in \{0,1\},
$$

表示只给 oracle gold evidence、但不加入额外检索上下文时是否回答正确；

$$
Y_q^{(\mathrm{A},c,m)} \in \{0,1\},
$$

表示在同一组 gold evidence 始终可见的前提下，再按控制条件 $c$ 加入额外上下文后的正确性。

在此基础上定义三个条件平均对象：

$$
a(\tau,m) = \mathbb{E}\left[ Y_q^{(\mathrm{G},m)} - Y_q^{(\mathrm{N},m)} \mid \tau(q)=\tau \right],
$$

$$
h(c,\tau,m) = \mathbb{E}\left[ Y_q^{(\mathrm{A},c,m)} - Y_q^{(\mathrm{G},m)} \mid \tau(q)=\tau \right],
$$

$$
g(c,\tau,m) = \mathbb{E}\left[ Y_q^{(\mathrm{A},c,m)} - Y_q^{(\mathrm{N},m)} \mid \tau(q)=\tau \right].
$$

其中：

- $a(\tau,m)$ 是 evidence-availability gain；
- $h(c,\tau,m)$ 是 context-perturbation effect；
- $g(c,\tau,m)$ 是 net deployment gain。

### 命题 1：总净收益可分解

对任意 $c,\tau,m$，有

$$
g(c,\tau,m) = a(\tau,m) + h(c,\tau,m).
$$

这条分解是整篇理论的地基。它说明：

- `RAG - NoRAG` 不是纯 interference effect；
- 科学对象首先应当是 $h(c,\tau,m)$；
- 部署对象才是 $g(c,\tau,m)$。

如果不先把这三个量拆开，后面所有“边界”“规律”“gate”的叙事都会混。

## 3. observed scale 优先：理论对象不依赖 latent margin

上一版最容易被 reviewer 攻击的点，是把 latent margin 写成了理论入口，好像没有 shared link 就什么都说不清。最新版不是这样。

先定义 observed-scale success probabilities：

$$
p_{\mathrm{N}}(\tau,m) = \mathbb{P}\left( Y_q^{(\mathrm{N},m)}=1 \mid \tau(q)=\tau \right),
$$

$$
p_{\mathrm{G}}(\tau,m) = \mathbb{P}\left( Y_q^{(\mathrm{G},m)}=1 \mid \tau(q)=\tau \right),
$$

$$
p_{\mathrm{A}}(c,\tau,m) = \mathbb{P}\left( Y_q^{(\mathrm{A},c,m)}=1 \mid \tau(q)=\tau \right).
$$

于是

$$
a(\tau,m) = p_{\mathrm{G}}(\tau,m) - p_{\mathrm{N}}(\tau,m),
$$

$$
h(c,\tau,m) = p_{\mathrm{A}}(c,\tau,m) - p_{\mathrm{G}}(\tau,m),
$$

$$
g(c,\tau,m) = p_{\mathrm{A}}(c,\tau,m) - p_{\mathrm{N}}(\tau,m).
$$

### 命题 2：observed-scale boundary formulation

interference boundary 和 deployment boundary 在 observed scale 上就已经定义良好：

$$
\mathcal{B}^{\mathrm{obs}}_h(\tau,m) = \{c \in \mathcal{C} : h(c,\tau,m)=0\},
$$

$$
\mathcal{B}^{\mathrm{obs}}_g(\tau,m) = \{c \in \mathcal{C} : g(c,\tau,m)=0\}.
$$

这意味着：

1. 就算 latent representation 最后经不起检验，`h` 和 `g` 这两个经验对象依然成立；
2. estimation、transfer、gating 都可以直接在 observed scale 上完成；
3. latent 层的作用是 sharpen interpretation，而不是充当识别前提。

这是本版理论相对上一版最大的防御性增强。

## 4. latent layer 仍然有用，但它是 optional representation

如果想解释为什么 observed-scale boundary 可能具有共享几何结构，就仍然可以引入一个 latent representation，但要把它明确降级成 optional exact representation。

设存在严格单调的 link function $\psi:\mathbb{R}\rightarrow(0,1)$，使得

$$
\mathbb{P}\left( Y_q^{(u)}=1 \mid \tau(q)=\tau,m,c \right) = \psi(\mu_u),
$$

其中 $u \in \{\mathrm{N},\mathrm{G},\mathrm{A}\}$，且当 $u=\mathrm{A}$ 时，$\mu_{\mathrm{A}}$ 依赖于 $c$。

然后定义结构扰动函数

$$
\mu_{\mathrm{A}}(c,\tau,m) = \mu_{\mathrm{G}}(\tau,m) + \phi(c,\tau,m).
$$

于是

$$
a(\tau,m) = \psi(\mu_{\mathrm{G}}(\tau,m)) - \psi(\mu_{\mathrm{N}}(\tau,m)),
$$

$$
h(c,\tau,m) = \psi(\mu_{\mathrm{G}}(\tau,m)+\phi(c,\tau,m)) - \psi(\mu_{\mathrm{G}}(\tau,m)),
$$

$$
g(c,\tau,m) = \psi(\mu_{\mathrm{G}}(\tau,m)+\phi(c,\tau,m)) - \psi(\mu_{\mathrm{N}}(\tau,m)).
$$

这里要明确两点：

1. 这不是在说三臂共享同一个 mechanistic noise process；
2. 这只是一个 common-index representation，用来解释 observed-scale law 的几何结构。

在论文最新版里，这个假设的经验意义也是可检验的：可以通过 held-out isotonic diagnostics 检查 fitted latent scores 和 observed arm-level accuracies 的排序一致性。如果这一步失败，最多说明 latent interpretation 该减弱，不影响 observed-scale 主结论。

## 5. 双边界：interference boundary 和 deployment boundary 不是同一条线

### 定理 1：Dual Boundary Representation

若上述 link $\psi$ 在定义域上严格单调，则

$$
h(c,\tau,m)=0
\iff
\phi(c,\tau,m)=0,
$$

并且

$$
g(c,\tau,m)=0
\iff
\phi(c,\tau,m)=\mu_{\mathrm{N}}(\tau,m)-\mu_{\mathrm{G}}(\tau,m).
$$

这条定理的意义非常直接：

- 真正的 interference boundary 对应的是 `Augmented vs Gold-only` 的零边界；
- deployment boundary 对应的是 `Augmented vs NoRAG` 的零边界；
- 两者是同一结构函数 $\phi$ 的不同 level sets，不是同一个对象。

因此，即使额外上下文已经在伤害 Gold-only 推理，只要 Gold-only 相对 NoRAG 仍有足够大的 availability gain，Augmented context 仍然可能相对 NoRAG 是净正的。

这正是为什么上一版“直接把 `RAG - NoRAG` 叫 interference”在理论上站不住。

## 6. 为什么是 `(V,D,O)`：它们是扰动函数的自然坐标

我们希望说明 `(V,D,O)` 不是任意拼出来的 feature，而是对干扰机制的低维压缩。

设额外上下文带来的净扰动可以分解为

$$
\phi(c,\tau,m)=\Delta S(c,\tau,m)-\Delta N(c,\tau,m),
$$

其中：

- $\Delta S$：额外上下文带来的新增有效支持；
- $\Delta N$：额外上下文带来的竞争性噪声或混淆路径。

于是三条轴的作用变得自然：

- $V$ 控制 candidate reasoning paths 的竞争负载；
- $D$ 控制 gold evidence 的组合成本；
- $O$ 控制 distractor 与有效证据的可混淆程度。

更重要的是，interaction 在这里不是“调参式修饰项”，而是机制直接推出的后果。比如：

- 高 $V$ 会放大高 $O$ 的伤害；
- 高 $D$ 会削弱 gold chain 的整合，同时让高 $O$ 的 distractor 更容易造成路径替代；
- 因此 `V × O` 和 `D × O` 很自然会成为主导边界形状的 interaction。

这正是 paper 真正该卖的点：不是“三个因素都重要”，而是“它们通过非加性结构共同塑造 help/hurt boundary”。

## 7. 从可解释结构到局部二阶近似

若在工作域 $\mathcal{C}$ 上，扰动函数可写成

$$
\phi(c,\tau,m)=f(z,\tau,m), \qquad z=(V,D,O),
$$

并且 $f(\cdot,\tau,m)$ 关于 $z$ 二次可微，则对任意展开中心 $z_0$，有

$$
f(z,\tau,m) = f(z_0,\tau,m) + \nabla f(z_0,\tau,m)^\top (z-z_0) + \frac{1}{2}(z-z_0)^\top H_{\tau,m}(z_0)(z-z_0) + R_3(z).
$$

### 命题 3：局部边界几何

于是 interference boundary

$$
\mathcal{B}_h(\tau,m) = \{z \in \mathcal{C} : \phi(z,\tau,m)=0\}
$$

和 deployment boundary

$$
\mathcal{B}_g(\tau,m) = \{z \in \mathcal{C} : \phi(z,\tau,m)=\mu_{\mathrm{N}}(\tau,m)-\mu_{\mathrm{G}}(\tau,m)\}
$$

在局部上都可以由二次曲面逼近。

这个命题的作用是：

1. 为二阶可解释模型提供理论支撑；
2. 解释为什么 boundary slices 和 risk maps 不是“画着好看”，而是在近似 level sets 的几何；
3. 避免把 paper 讲成“我们知道全局真实函数”，只主张局部工作域内的结构可估计。

## 8. reviewer 最关心的新补丁：omitted-axis misspecification

上一版还有一个薄弱点：即使 `(V,D,O)` 有道理，也不能假装它们穷尽了所有来源。最新版理论明确承认这一点。

令 $w$ 表示 omitted features，比如：

- absolute middle-position share；
- question-document lexical alignment；
- retrieval order effects；
- reranker-margin asymmetry。

设真实扰动为

$$
\phi^{*}(z,w,\tau,m) = f(z,\tau,m) + r(z,w,\tau,m),
$$

其中 $f$ 是 nominal 三轴结构，$r$ 是 residual deviation。

### 命题 4：Boundary Stability Under Omitted Axes

固定某个 $(\tau,m)$。若在某个边界邻域 $\Omega$ 内满足

$$
\sup_{(z,w)\in\Omega\times\mathcal{W}}
|r(z,w,\tau,m)|
\le \delta,
$$

并且

$$
\inf_{z\in\Omega}
\|\nabla_z f(z,\tau,m)\|_2
\ge \gamma > 0,
$$

则真实 interference boundary 相对 nominal boundary 的位移至多是 $\delta/\gamma$ 阶；deployment boundary 在平移目标 level set 后同样成立。

这个命题的意义在于，它把 reviewer 的质疑从“你是不是漏变量了”转换成更可操作的问题：

- omitted axes 会不会显著改变 boundary ordering？
- 它们造成的是 coefficient instability，还是 boundary drift？

只要 residual deviation 相对于 local gradient 足够小，边界排序仍然稳定，paper 的科学对象就还站得住。

## 9. reasoning type 为什么会系统性移动边界

如果不同推理类型对应不同的结构函数 $f_\tau$，那么 reasoning type 就不只是回归式里的一个 moderator，而是 boundary 生成机制的一部分。

设存在 $\tau_1,\tau_2 \in \mathcal{T}$ 和某个坐标方向 $j$，使得

$$
\frac{\partial f(z,\tau_1,m)}{\partial z_j}
\neq
\frac{\partial f(z,\tau_2,m)}{\partial z_j}
$$

在某个非退化区域内成立。

### 命题 5：Type-Conditioned Boundary Separation

在上述条件下，$\tau_1$ 与 $\tau_2$ 对应的 interference boundaries 不可能在所有开集上完全重合；若 $\mu_{\mathrm{N}}(\tau,m)-\mu_{\mathrm{G}}(\tau,m)$ 也随 type 改变，则 deployment boundaries 同样必然分离。

这条命题把“type matters”从一个统计显著性问题提升成了一个几何结论：

- bridge 和 comparison 若对某一轴的敏感性不同，
- 它们的 help/hurt boundary 就必须不同。

所以 type-conditioned boundary shift 应该是主结果，而不是附属分析。

## 10. 经验估计对象应该怎么写：WLS 降级，question-level fit 升级

这也是 reviewer 抓得很准的一点。因为三臂结果来自同一个问题，不能把三组比例差当成彼此独立。

最新版理论因此把 estimation object 分成两层：

### 10.1 主推断层：question-level mixed-effects fit

对 stacked arm outcomes $Y_{q,u}$，其中 $u \in \{\mathrm{N},\mathrm{G},\mathrm{A}\}$，使用

$$
\operatorname{logit}\,\mathbb{P}(Y_{q,u}=1) = b_q + \alpha_u + \mathbf{1}\{u=\mathrm{G}\}\eta_{\tau(q),m} + \mathbf{1}\{u=\mathrm{A}\}\bigl(\eta_{\tau(q),m} + x(c_q,\tau(q),m)^\top \beta\bigr),
$$

其中 $b_q \sim N(0,\sigma_b^2)$ 是 question-level random intercept。

这个写法的作用是：

1. 共享同一问题下三臂的 baseline difficulty；
2. 显式建模 same-question covariance；
3. 让 clustered sandwich SE 和 paired bootstrap 有自然落点。

### 10.2 可视化层：cell-level descriptive summary

对每个 cell $j=(c_j,\tau_j,m_j)$，定义

$$
\hat p_{\mathrm{N},j},\qquad
\hat p_{\mathrm{G},j},\qquad
\hat p_{\mathrm{A},j},
$$

并令

$$
\hat a_j = \hat p_{\mathrm{G},j} - \hat p_{\mathrm{N},j},
$$

$$
\hat h_j = \hat p_{\mathrm{A},j} - \hat p_{\mathrm{G},j},
$$

$$
\hat g_j = \hat p_{\mathrm{A},j} - \hat p_{\mathrm{N},j}.
$$

然后仅作为 descriptive fit 写成

$$
\hat h_j = x(c_j,\tau_j,m_j)^\top \beta + \varepsilon_j.
$$

这里的 WLS 只用于 visualization 和 boundary plotting，不再被包装成主推断器。

这一步修补了上一版最容易被质疑的统计点：理论对象还是 `h`，但主推断已经不再是假装三臂独立的比例差回归。

## 11. 边界附近为什么天然难：sign prediction 不能被误读

若对新点 $c^{*}$，部署对象的预测误差满足

$$
\hat g(c^{*},\tau,m)-g(c^{*},\tau,m) = \varepsilon_{\mathrm{pred}}(c^{*},\tau,m),
$$

并且

$$
\varepsilon_{\mathrm{pred}}(c^{*},\tau,m) \approx N\left(0,\sigma^2_{\mathrm{pred}}(c^{*},\tau,m)\right),
$$

则

$$
\mathbb{P}\left( \operatorname{sign}\hat g(c^{*},\tau,m) = \operatorname{sign}g(c^{*},\tau,m) \right) \approx \Phi\left( \frac{|g(c^{*},\tau,m)|}{\sigma_{\mathrm{pred}}(c^{*},\tau,m)} \right).
$$

### 命题 6：Boundary Hardness

当 $|g(c^{*},\tau,m)| \to 0$ 时，上式趋近于 $1/2$。因此 deployment boundary 附近的 sign prediction 天然接近不可判。

这条结论的意义不是给一个花哨公式，而是告诉 reviewer：

- boundary-band sign accuracy 低，不一定是模型失败；
- 更可能是任务本身在零边界附近不可分；
- 所以 paper 必须报告 boundary-band 与 far-from-boundary 的分层表现。

## 12. gate 为什么是理论推论，而不是新主线

部署时系统看不到离线定义里的真实 $(V,D,O,\tau)$，只能看到 proxy：

$$
\hat V = \text{preliminary top-12 pool 的 token count},
$$

$$
\hat D = \text{被 reranker 判为 support 的 passages 的归一化 span},
$$

$$
\hat O = \text{candidate distractors 与 predicted support 的最大 embedding overlap},
$$

再加上一个 lightweight question-type classifier 给出的 $\hat\tau$。

令 $\mathcal{I}$ 表示这些 proxy 生成的信息。则自然的部署风险对象是

$$
\rho(c,\tau,m) = \mathbb{P}\left( g(c,\tau,m) < 0 \mid \mathcal{I} \right).
$$

给定风险阈值 $\alpha$，有最直接的 plug-in rule：

$$
\pi_\alpha(c,\tau,m) = \mathbf{1}\{\rho(c,\tau,m)<\alpha\}.
$$

若进一步考虑 retrieval-and-reasoning cost $\kappa \ge 0$，则更一般的 Bayes 风格规则是

$$
\pi^{*}(c,\tau,m) = \mathbf{1}\left\{ \mathbb{E}[g(c,\tau,m)\mid\mathcal{I}]>\kappa \right\}.
$$

这一步必须讲清楚两个边界条件：

1. gate 是从 net deployment gain 导出的，不是从 interference effect 直接导出的；
2. gate 的有效性不是理论自动推出的，而是一个需要独立实验验证的 deployment validation。

因此，gate 的最稳定位是：

- 不是 controller paper 的新主张；
- 而是 learned interference law 的 downstream validation。

## 13. 如果把这一版理论压成一句主 claim

这一版最稳的主句，不是：

> we fit an interpretable model to predict when RAG hurts

而是：

> conditional on evidence availability, retrieval-induced reasoning interference admits a low-dimensional, locally stable, reasoning-type-conditioned structure, and the deployment object should be defined on net gain rather than raw retrieval benefit.

翻成中文就是：

在证据可得性受控时，retrieval-induced reasoning interference 不是杂乱噪声，而是一个低维、局部稳定、受 reasoning type 调节的结构；而真正的部署对象应该是 net gain，而不是混杂的 raw retrieval benefit。

## 14. 本版相对上一版到底修好了什么

如果只看 reviewer 最敏感的点，这一版理论主要修好了四件事：

1. 不再把 latent margin 当作理论起点，而是先把 observed-scale estimands 写清楚。
2. 不再把 `shared monotone link` 写成估计前提，而是明确成 optional representation，并给它留出经验可检验的位置。
3. 不再默认 WLS 对差分比例做主推断，而是把 question-level correlated arms 的问题显式收进 mixed-effects/clustered inference。
4. 不再假装 `(V,D,O)` 穷尽一切，而是用 boundary drift 的语言 formalize omitted-axis sensitivity。

这四处修完之后，整条理论故事线就顺了：

- 三臂设定给出干净 estimand；
- observed scale 提供稳固对象；
- latent layer 提供结构解释；
- dual boundaries 解释 scientific object 和 deployment object 的差异；
- omitted-axis sensitivity 保住低维 law 的防御性；
- question-level inference 保住统计层面的可信度；
- gate 则作为 deployment validation 自然导出。

这才是当前版本最适合往论文正文里搬的理论骨架。
