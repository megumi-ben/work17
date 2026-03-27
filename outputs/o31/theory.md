# Stage 2: 理论公式与推导

## 理论定位

这一版理论不再把 `G(E_t) \approx \alpha \log d_eff` 当作单纯的经验拟合规律，也不再把 Hill 曲线当作一个事后发现的漂亮函数。新的主线是：如果知识冲突本质上是“参数记忆”和“新到达支持证据”在有限注意力预算上的竞争，那么对数型增益就会作为一个软最大竞争下的自然近似出现；在这个基础上，`ED50` 不再只是拟合参数，而是由锚定势垒、证据转化率和初始注意力饱和度共同决定的结构量。

因此，这里的理论目标不是证明任意 Transformer 都严格满足某个闭式方程，而是建立一个自洽、可检验、直接服务于论文主线的机制近似：

1. 为什么翻转应被写成连续后验竞争过程，而不是一次性事件。
2. 为什么“有效剂量”比原始文档数更接近真正进入决策的变量。
3. 为什么边际证据收益会随累积支持增长而递减，并近似导出 `log(1 + d_eff / beta)`。
4. 为什么 `ED50` 是一个可以解释、可以估计、也可以转成在线控制阈值的量。

---

## 1. 问题设定

考虑一个 query `q`，模型面临两个竞争答案：

- `H_p`: 参数记忆对应答案 `A_p` 为真。
- `H_c`: 上下文证据支持的答案 `A_c` 为真。

在第 `t` 步，系统已经累积的证据集合为：

```math
E_t = \{x_1, x_2, \dots, x_t\}.
```

我们关心的响应变量是模型在看到前 `t` 个证据后转向 `A_c` 的概率：

```math
\mathbb{P}(\mathrm{flip} \mid E_t).
```

关键点不在于“是否翻转过一次”，而在于“随着证据不断进入，支持上下文答案的相对优势如何演化”。

---

## 2. 后验对数赔率分解

定义上下文答案相对于参数答案的后验对数赔率：

```math
\Lambda_t = \log \frac{\mathbb{P}(H_c \mid q, E_t)}{\mathbb{P}(H_p \mid q, E_t)}.
```

由 Bayes 分解：

```math
\Lambda_t
= \log \frac{\mathbb{P}(H_c \mid q)}{\mathbb{P}(H_p \mid q)}
+ \log \frac{\mathbb{P}(E_t \mid H_c, q)}{\mathbb{P}(E_t \mid H_p, q)}.
```

定义参数记忆形成的锚定势垒：

```math
m_q = \log \frac{\mathbb{P}(H_p \mid q)}{\mathbb{P}(H_c \mid q)} > 0,
```

定义累积证据增益：

```math
G(E_t) = \log \frac{\mathbb{P}(E_t \mid H_c, q)}{\mathbb{P}(E_t \mid H_p, q)}.
```

则有核心分解：

```math
\Lambda_t = G(E_t) - m_q.
```

这一步是全篇理论的骨架。它说明翻转发生的条件不是“看到了反证”，而是“累积证据增益超过了参数锚定势垒”。

---

## 3. 有效剂量而不是原始计数

真实 RAG 中，不同文档的贡献并不相同。原始文档数 `t` 混合了三个本质不同的因素：

- 相关性或可信度不同；
- 与已有证据的冗余程度不同；
- 对上下文答案的方向性支持强弱不同。

因此定义第 `i` 个证据的有效贡献：

```math
w_i = r_i \nu_i s_i,
```

其中：

- `r_i \in [0,1]` 表示 relevance / trust；
- `\nu_i \in [0,1]` 表示 novelty；
- `s_i \in [0,1]` 表示对 `A_c` 相对于 `A_p` 的方向性支持。

于是累积有效剂量定义为：

```math
d_{\mathrm{eff}}(t) = \sum_{i=1}^{t} w_i.
```

这不是装饰性定义，而是因为后续机制推导里真正进入竞争的不是“文档个数”，而是“被模型当作新增、可信、同向支持的信息质量总量”。

---

## 4. 从软最大竞争到对数积累

### 4.1 机制假设

新的理论关键不再是直接假设 `G` 对 `\log d_eff` 线性，而是引入一个更有机制感的近似。

令 `u_i` 表示新到达证据 `x_i` 在当前前缀 `E_{i-1}` 下的 query-conditioned utility。令 `Z_p(q)` 表示在当前 query 下，被参数记忆、无关上下文和已承诺上下文占据的“有效分母质量”。

若检索器大致按 utility 从高到低提供候选，且 novelty 会折损近重复项，则新证据从总注意力分母中“抢到”的有用份额近似为：

```math
a_i \approx \frac{\exp(u_i)}{Z_p(q) + \sum_{j \le i} \exp(u_j)}.
```

进一步假设：

1. `\exp(u_i)` 对 `w_i` 单调；
2. 先前已吸收的支持证据在分母上近似可加；
3. 新增证据对后验增益的贡献局部正比于它抢到的有用注意力份额。

于是可写成：

```math
\exp(u_i) \approx \kappa_q w_i,
\qquad
\sum_{j < i} \exp(u_j) \approx \kappa_q d_{i-1},
```

其中 `d_{i-1} = d_eff(i-1)`。令：

```math
\beta_q = Z_p(q) / \kappa_q,
```

则：

```math
a_i \approx \frac{w_i}{\beta_q + d_{i-1}}.
```

若边际后验增益近似正比于这部分新获得的有效注意力，则：

```math
\Delta G_i
= G(E_i) - G(E_{i-1})
\approx \alpha_q a_i
\approx \alpha_q \frac{w_i}{\beta_q + d_{i-1}},
```

其中 `\alpha_q > 0` 表示“有用证据份额”被转化为后验优势的效率。

对所有证据求和：

```math
G(E_t) \approx \alpha_q \sum_{i=1}^{t} \frac{w_i}{\beta_q + d_{i-1}}.
```

### 4.2 命题：软最大竞争律

```math
\textbf{Proposition 1.}
```

若 `w_i \in [0,\bar{w}]`，`\exp(u_i)` 对 `w_i` 单调，且边际后验增益正比于新证据捕获的软最大注意力份额，则：

```math
G(E_t) = \alpha_q \log\!\left(1 + \frac{d_{\mathrm{eff}}(t)}{\beta_q}\right) + \varepsilon_t,
```

其中误差满足：

```math
0 \le \varepsilon_t \le \alpha_q \sum_{i=1}^{t} \frac{w_i^2}{(\beta_q + d_{i-1})^2}.
```

### 4.3 证明思路

因为：

```math
\sum_{i=1}^{t} \frac{w_i}{\beta_q + d_{i-1}}
```

是关于函数 `(beta_q + u)^{-1}` 的递减 Riemann 和，而：

```math
\int_0^{d_{\mathrm{eff}}(t)} \frac{1}{\beta_q + u} \, du
= \log\!\left(1 + \frac{d_{\mathrm{eff}}(t)}{\beta_q}\right),
```

所以两者之差可由单步离散化误差控制，上界正比于 `w_i^2 / (\beta_q + d_{i-1})^2` 的和。

### 4.4 解释

这一步是新版理论最重要的修正。对数项不再来自“因为数据拟合得像”，而来自“每个新证据都在和越来越大的注意力分母竞争，因此边际收益天然递减”。换句话说：

- `beta_q` 控制初始分母有多大；
- `alpha_q` 控制抢到的注意力有多少会真正转成后验优势；
- `m_q` 控制参数记忆本身有多强。

---

## 5. 翻转曲线、阈值与可识别性

将命题 1 代回：

```math
\mathbb{P}(\mathrm{flip} \mid E_t)
= \sigma\!\left(\alpha_q \log\!\left(1 + \frac{d_{\mathrm{eff}}(t)}{\beta_q}\right) - m_q\right).
```

半翻转阈值由 `\mathbb{P}(\mathrm{flip} \mid E_t) = 0.5` 给出，因此：

```math
\mathrm{ED50}_q = \beta_q \left(\exp\!\left(\frac{m_q}{\alpha_q}\right) - 1\right).
```

这比旧版 `ED50 = exp(m / alpha)` 更完整，因为它显式引入了初始分母项 `beta_q`。于是阈值大可以来自三种来源：

1. `m_q` 大：参数锚定更强；
2. `alpha_q` 小：证据转化效率更低；
3. `beta_q` 大：一开始就处于更饱和、更难抢占的注意力状态。

### 可识别性问题

如果只看一条短曲线，`m_q` 与 `alpha_q` 会互相 trade off，因此不能把每条 query 的曲线都当作完全自由的两参数拟合。新版理论因此把估计写成 empirical-Bayes 结构：

```math
m_q \sim \mathcal{N}(\gamma_0 + \gamma_1 a_q, \sigma_m^2),
\qquad
\alpha_q \sim \mathcal{N}(\bar{\alpha}_{m,\tau(q)}, \sigma_{\alpha}^2),
```

其中：

- `a_q` 是 pre-retrieval anchoring score；
- `m` 是模型族索引；
- `\tau(q)` 是 relation / query family。

而 `beta_q` 在实践里吸收进模型级剂量归一化常数。于是在线和离线估计都不再是“自由曲线拟合”，而是“带层级先验的潜变量估计”。

---

## 6. 从诊断到在线控制

### 6.1 初始化

对于 query `q`，初始化两个先验均值：

```math
\mu_{m,q} = \gamma_0 + \gamma_1 a_q,
\qquad
\mu_{\alpha,q} = \bar{\alpha}_{m,\tau(q)}.
```

即：

- probe 给 `m_q` 的先验；
- model-family / relation-family 给 `alpha_q` 的先验。

### 6.2 在线更新

在第 `j` 个前缀 `E_j` 处，用小型 support head 得到一个代理前缀对数赔率：

```math
\hat{\Lambda}_j
= \log \frac{\hat{p}_{\phi}(A_c \mid q, E_j) + \epsilon}{\hat{p}_{\phi}(A_p \mid q, E_j) + \epsilon}.
```

然后求解正则化状态估计问题：

```math
(\hat{m}_q^{(t)}, \hat{\alpha}_q^{(t)})
= \arg\min_{m,\alpha > 0}
\sum_{j \le t}
\left(
\hat{\Lambda}_j - \alpha \log\!\left(1 + \frac{d_{\mathrm{eff}}(j)}{\beta_q}\right) + m
\right)^2
+
\lambda_m (m - \mu_{m,q})^2
+
\lambda_{\alpha} (\alpha - \mu_{\alpha,q})^2.
```

这一步就是 reviewer 4 质疑的“online estimation of ED50 and alpha is underspecified” 的直接回应：新版口径把它明确成一个带先验收缩的在线状态估计问题，而不是“离线拟合一个 ED50 然后在线复用”。

### 6.3 控制阈值

若目标翻转概率为 `tau \in (0,1)`，则所需有效剂量为：

```math
d_{\tau,q}
= \beta_q \left(
\exp\!\left(
\frac{\hat{m}_q^{(t)} + \log \frac{\tau}{1-\tau}}{\hat{\alpha}_q^{(t)}}
\right)
- 1
\right).
```

策略规则可以写成：

1. 若预测翻转概率连续两个 prefix 都超过 `tau`，则停止检索并回答；
2. 若剩余候选池按当前质量上界也无法补足残余剂量，则停止并拒答或退回；
3. 否则继续检索。

因此，`ED50` 与更一般的 `d_tau` 不再只是 scientific summary，而是一个直接可执行的 stopping boundary。

---

## 7. 理论对应的实验预言

新版理论不只是叙事升级，它给出了一组更明确的实验预言：

### 预言 1：mechanistic log1p 优于 plain Hill

若软最大竞争近似是对的，则：

- raw-dose logistic 应明显差于 effective-dose；
- plain Hill 应已较强；
- softmax-derived `log(1 + d_eff / beta)` 应略优于 plain Hill。

### 预言 2：权重项不可随意删除

若 `d_eff` 真是结构变量，则 end-to-end 删除 `r_i`、`\nu_i` 或 `s_i` 都应同时损伤：

- dose-response 拟合质量；
- retrieval control 性能。

### 预言 3：高锚定主要体现为水平右移

若 `m_q` 主要决定阈值，则按 anchoring 分层后，曲线应主要表现为 threshold shift，而不是完全改变形状。

### 预言 4：support head 虽会退化，但不应崩塌

如果 `s_i` 抓住的是方向性支持而不是纯 benchmark artifact，那么迁移到：

- Wikipedia chunks；
- adversarial confounds；

后 AUROC 和 calibration 应下降，但仍保持可用。

### 预言 5：interactive retrieval 仍应受益

如果控制增益不是 replay artifact，则在 interactive reranking 下，ED50-based stop 仍应优于 uncertainty-only stop 和 fixed-`k`。

---

## 8. 哪些部分更严格，哪些依赖额外假设

### 相对严格的部分

- 后验对数赔率分解 `Lambda_t = G(E_t) - m_q`。
- 在软最大竞争假设下，从离散和到 `log(1 + d_eff / beta)` 的积分近似。
- 给定 `log1p` 响应后，`ED50_q = beta_q (exp(m_q / alpha_q) - 1)` 的阈值表达式。
- 从目标翻转概率 `tau` 推出 `d_tau` 的控制边界。

### 依赖额外结构假设的部分

- `exp(u_i)` 对 `w_i` 单调；
- 先前支持证据在分母上的可加近似；
- support head 输出的 prefix log-odds 足以作为真实后验赔率的代理；
- `beta_q` 可以吸收进模型级剂量归一化。

### 启发式但可实验验证的部分

- `r_i \nu_i s_i` 是一个足够好的有效剂量分解；
- probe score `a_q` 是 `m_q` 的有效先验代理；
- interactive reranking 下同样的状态估计口径仍然稳健。

---

## 9. 当前理论最薄弱的地方

虽然这版已经比旧版自洽很多，但仍有三个 reviewer 最可能继续追问的点：

### 薄弱点 1：softmax competition 仍是 mean-field 近似

它解释了“为什么是对数型递减”，但还不是 token-level、layer-level 的严格 Transformer 定理。它解决了“纯 phenomenology”问题，但还没有走到“first-principles exact theory”。

### 薄弱点 2：`beta_q` 的实证角色仍相对弱

理论里 `beta_q` 很关键，但实证里它主要被 absorbed 到 dose normalization。若后续数据允许，最好显式分析不同 query family 的 `beta` 差异。

### 薄弱点 3：support head 与真实后验之间仍有代理误差

新版已经把这点从“probe recovers latent variable”降成了“small-model proxy supports online state estimation”，这是更稳的说法，但 reviewer 仍可能继续追问 adversarial robustness 和 domain transfer。

---

## 10. 理论结论

这版理论的主结论可以压缩成一句话：

知识冲突中的翻转不是一个离散事件，而是一个由有限注意力竞争驱动的连续后验竞争过程；在这个过程中，新证据的边际收益因分母扩张而递减，于是累积证据增益近似呈 `log(1 + d_eff / beta)` 增长，进而导出由 `m_q`、`alpha_q`、`beta_q` 决定的结构阈值 `ED50_q`，并使该阈值自然转化为在线检索控制边界。

和旧版相比，这个理论最大的升级不是多写了几个公式，而是把论文的中心从“经验曲线拟合”推进到了“机制近似 + 潜变量估计 + 在线控制”。
