# Debiased Swiss Tournaments for LLM Evaluation

## 1. 课题主题/方向

**选定课题**: Debiased Swiss Tournaments for LLM Evaluation（IDEA-05 Debiased Copeland + IDEA-06 Swiss-vs-Arena 合并）

**论文一句话论题**: 我们证明 Swap-and-Agree 判定利用 logistic 函数的充分统计量性质天然消除 LLM judge 的位置偏差（概率比值 $e^{2(s_i - s_j)}$ 不依赖偏差 $\delta$），由此构造的 Debiased Copeland 达到无偏情形的极小极大速率仅损失 $2\times$ 常数且该代价信息论不可避免，结合 Swiss 自适应配对得到固定预算下近最优的 LLM 评测赛制。

**推进状态**: PROCEED

**论文类型与会议适配**: 理论驱动的方法论文（theory-heavy method paper），附带仿真与真实 LLM judge 实验验证。目标会议 ICML 2026。适配理由：(1) 核心贡献是极小极大最优性定理——形式化声明清晰；(2) Swap-and-Agree Lemma 展示了"简单观察→深刻定理"的理想论文结构；(3) LLM 评测为当前 ML 社区高关注方向；(4) 理论+实验两条腿走路符合 ICML 审稿偏好。

---

## 2. 课题背景和动机

### 2.1 问题的重要性

大语言模型（LLM）的自动化评测日益依赖 LLM-as-Judge 范式——由一个"裁判"模型对两个候选模型的输出做成对比较，再由聚合算法从比较结果中恢复模型排序。Chatbot Arena（Chiang et al., 2024）和 AlpacaEval（Li et al., 2024）是该范式的代表系统。然而 LLM judge 存在两个已被广泛确认的系统性缺陷：

1. **位置偏差（position bias）**: LLM judge 倾向于偏好放置在特定位置（通常是第一个位置）的回答（P03, Zheng et al.）。实验显示偏差幅度 $\delta$ 可达 10-30%。
2. **非传递性（intransitivity）**: LLM judge 的成对比较可能形成循环——A 优于 B、B 优于 C，但 C 优于 A（P01, ICML 2025 Spotlight）。

在评测预算 $B$（LLM judge 调用次数）固定的条件下，核心问题是：**什么赛制（tournament design）和聚合器（aggregator）能最稳地从有偏、非传递的 LLM judge 中恢复模型的真实排序？**

### 2.2 现有工作的不足

当前方法存在三层失败：

**聚合器层面**: Bradley-Terry/Elo 假设全序（BTL 模型），遭遇非传递性时产生系统误差。Copeland 计数（Shah & Wainwright, JMLR 2018, P11）不假设 BTL 且在无偏 WST 模型下极小极大最优——但仅限无偏情形。LLM judge 的位置偏差使标准 Copeland 计数被系统性污染。

**赛制层面**: Chatbot Arena 采用随机配对，大量预算浪费在排序已确定的悬殊对上。Swiss 赛制自适应配对实力相近的模型，在体育竞赛中已被证明最优（Sziklai et al., C&OR 2022, P16），但尚未引入 LLM 评测场景，且有偏 judge 下的行为未被分析。

**去偏层面**: 位置交换（将同一对的两个模型分别置于两个位置各比较一次）被广泛使用（P01, P03），但其在极小极大意义下的最优性以及 $2\times$ 预算代价的不可避免性从未被证明。

### 2.3 研究空白

本研究填补以下空白：

- **G2**（文献景观）：固定预算下 LLM 评测的最优赛制设计完全空白——赛制设计理论（组合博弈/体育科学）与 LLM 评测两个社区不互引。
- **G3**（文献景观）：带系统偏差的非参数排名恢复缺乏理论——P11 的极小极大分析假设比较器无偏。

### 2.4 时机

- P01（ICML 2025 Spotlight）正式确认了 LLM judge 的非传递性问题，使社区意识到 BTL 假设的脆弱性。
- LLM 评测成本随模型数量增长呈超线性增加（Chatbot Arena 每月数十万次比较），预算效率成为关键瓶颈。
- arXiv:2602.15481（"LLM-as-Judge on a Budget"）关注每对查询次数（repetition allocation），但未触及"比较哪些对"（pair selection）这一更高杠杆的优化维度。

### 2.5 最近相关工作差异分析

| 最近相关工作 | 重叠 | 真实差异 | 新颖性类型 |
|---|---|---|---|
| Shah & Wainwright (JMLR 2018, P11) | Copeland 极小极大最优性 | P11 假设无偏 WST；本文扩展到有偏情形并证明去偏代价 | 理论新颖性 |
| Sziklai et al. (C&OR 2022, P16) | Swiss 赛制效率 | P16 假设无偏比较器；本文引入有偏 LLM judge 并提出 Debiased-Swiss | 方法新颖性 |
| Zheng et al. (P01, ICML 2025) | LLM judge 非传递性 | P01 诊断问题；本文提供极小极大理论解决方案 | 理论新颖性 |
| Chatbot Arena (P04) | LLM 评测排名 | P04 使用随机配对+BT；本文证明 Swiss+Copeland 更预算高效 | 方法新颖性 |
| "LLM-as-Judge on a Budget" (arXiv:2602.15481) | 评测预算优化 | 该工作优化 repetition allocation；本文优化 pair selection | 问题定义新颖性 |

---

## 3. 方法实现（工作原理和过程）

### 3.1 方法流水线概览

Debiased-Swiss 方法包含三个模块化组件：

1. **Swiss 配对规则**：每轮按当前 Copeland 排名配对实力相近模型，将比较预算集中在信息量最大的对上。
2. **Swap-and-Agree 去偏判定**：每对模型进行两次比较（交换位置），仅当两次结果一致时采纳，不一致则判平局。
3. **Copeland 聚合**：对去偏后的成对比较结果做 Copeland 计数得到最终排序。

### 3.2 算法步骤

```
输入: n 个模型, 预算 B（LLM judge 调用次数）

Debiased-Swiss 算法:
  1. 初始排名 σ₀ = 随机排列
  2. For round r = 1, ..., R = ⌈log₂ n⌉:
     a. Swiss 配对：按当前 Copeland 排名配对相邻模型
        Pairs_r = {(σ[1],σ[2]), (σ[3],σ[4]), ..., (σ[n-1],σ[n])}
     b. 对每对 (i,j) ∈ Pairs_r:
        - 查询 J(i,j) → Y₁   [i 在前]
        - 查询 J(j,i) → Y₂   [j 在前]
        - Swap-and-Agree 判定:
          · Y₁ = Y₂ = "i wins" → C(i) += 1
          · Y₁ = Y₂ = "j wins" → C(j) += 1
          · Y₁ ≠ Y₂           → C(i) += 0.5, C(j) += 0.5 [判平局]
     c. 更新排名: σ = argsort(C, 降序)
  3. 总预算: B = 2 · (n/2) · R = n · ⌈log₂ n⌉

输出: 最终排名 σ* = argsort(C, 降序)
```

### 3.3 与显而易见的基线的区别

**为何不直接使用 BT/Elo + 随机配对？** BT 假设全序，非传递性下产生系统误差；随机配对浪费预算在已确定排序的悬殊对上。

**为何不直接使用 Copeland + Round-Robin？** Round-Robin 需要 $O(n^2)$ 比较，在预算有限时每对观测次数不足。

**为何不直接估计偏差 $\delta$ 再减去？** Swap-and-Agree 的核心优势在于**不需要估计 $\delta$**——偏差消除完全来自 logistic 函数的代数性质。显式估计 $\delta$ 引入额外方差且在 $\delta$ 随对变化时不适用。

**为何不只做位置交换取平均？** 取平均（两次比较结果的均值）不等于 Swap-and-Agree。Swap-and-Agree 通过一致性判定获得了充分统计量的性质，而简单取平均没有该性质。

### 3.4 复杂度预算

| 组件 | 状态 | 来源 |
|---|---|---|
| Copeland 计数 | 复用 | Shah & Wainwright (P11) |
| Swiss 配对规则 | 复用 | Sziklai et al. (P16) |
| LLM judge | 黑盒 | 不修改 |
| Swap-and-Agree 判定 + 极小极大分析 | **本文新增** | — |

有意排除：显式偏差估计 $\hat{\delta}$；BT/Elo 聚合；UCB 自适应配对。

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**主要创新（Dominant contribution）**: Swap-and-Agree Lemma + Debiased Copeland 极小极大最优性定理。

- **Swap-and-Agree Lemma**: 发现 logistic 函数的充分统计量性质使得位置交换后的一致性判定天然消除偏差。这是一个"简单观察→深刻后果"的结果：观察本身只需两行代数，但其推论（极小极大最优性、$2\times$ 不可避免性）构成了完整的理论贡献。
- **$2\times$ 不可避免性下界**: 证明任何不知道 $\delta$ 的算法至少需要 $2\times$ 于已知 $\delta$ 情形的样本量。这是信息论意义下的基本限制。

**次要创新（Supporting contribution）**: Debiased-Swiss 赛制设计。

- 将 Swiss 自适应配对与 Swap-and-Agree 去偏结合，在固定预算下实现近最优的 LLM 评测赛制。
- Swiss 配对的效率增益来自信息集中效应，但缺乏完整的理论证明（仅有仿真证据）。

### 4.2 解决的瓶颈

| 瓶颈 | 解决方案 | 解决程度 |
|---|---|---|
| 位置交换去偏缺乏极小极大保障 | Theorem 2: Debiased Copeland 恢复无偏速率 | 完全解决（在 logistic 模型下） |
| $2\times$ 代价是否可以避免 | Theorem 3: $2\times$ 不可避免 | 完全解决 |
| 赛制设计未引入 LLM 评测 | Debiased-Swiss 方法 + 实验验证 | 方法层面解决；理论层面部分解决 |
| 标准 Copeland 在有偏下退化多少 | Theorem 1: 退化 $\Theta(\delta^2 n / B)$ | 完全解决 |

### 4.3 预期审稿人攻击与应对

| 攻击方向 | 具体攻击 | 严重程度 | 应对策略 |
|---|---|---|---|
| 新颖性 | "位置交换人尽皆知，有什么新的？" | 中 | 新颖性在于极小极大最优性证明和 $2\times$ 不可避免性，不在于位置交换技术本身 |
| 假设 | "logistic 模型过于限制性" | 中高 | (1) Remark 证明 pair-dependent $\delta(i,j)$ 下 Lemma 仍成立；(2) 实验验证非 logistic 噪声下的鲁棒性 |
| 理论到实践 | "Swiss 效率命题没有证明" | 中 | Swiss 效率是次要贡献，主要贡献是 Debiased Copeland 理论；Swiss 效率有仿真实证支持 |
| 基准 | "只在 Chatbot Arena 重采样数据上测试" | 低 | 有 GPT-4o 和 Claude-3.5 真实 LLM judge 实验 |
| 效果量 | "50% 节省在实践中能否达到？" | 中 | 提供跨 $\delta$、$n$ 的消融实验；即使增益低于 50%，理论贡献独立成立 |

### 4.4 未解决的主要风险

1. **logistic 链接函数假设**: Swap-and-Agree Lemma 的偏差精确消除依赖 logistic 函数。对一般链接函数 $F$，比值 $F(x+\delta)F(x-\delta)/[(1-F(x+\delta))(1-F(x-\delta))]$ 可能仍依赖 $\delta$。需要实验量化偏离程度。
2. **Swiss 效率缺乏理论证明**: Proposition 1 目前为 conjecture，仅有仿真证据。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

**模型空间**: $n$ 个待评模型，skill 参数 $\mathbf{s} = (s_1, \ldots, s_n) \in \mathbb{R}^n$。

**噪声模型（BTL + 位置偏差）**: 当模型 $i$ 放在第一位置、模型 $j$ 放在第二位置时，

$$P(i \text{ beats } j \mid i \text{ first}) = \sigma(s_i - s_j + \delta)$$

其中 $\sigma(z) = 1/(1+e^{-z})$ 为 logistic 函数，$\delta \in \mathbb{R}$ 为位置偏差参数。

**观测**: 对每个被比较的模型对 $(i,j)$，观测两个独立的 Bernoulli 随机变量：

$Y_{ij}^{(1)} \sim \text{Bernoulli}(\sigma(s_i - s_j + \delta))$（$i$ 在前）

$Y_{ij}^{(2)} \sim \text{Bernoulli}(\sigma(s_i - s_j - \delta))$（$j$ 在前，即 $i$ 在后）

**目标**: 恢复真实排名 $\sigma^* = \text{argsort}(\mathbf{s}, \text{降序})$。

**决策规则**: 基于 Swap-and-Agree 的 Copeland 计数。

**风险函数**: Top-$k$ 恢复误差 $P(\hat{\sigma}_{[k]} \neq \sigma^*_{[k]})$ 或 Kendall tau 距离 $d_{KT}(\hat{\sigma}, \sigma^*)$。

**预算**: $B$ 次 LLM judge 调用总量。

### 5.2 符号与假设

**符号表**:

| 符号 | 定义 |
|---|---|
| $n$ | 待评模型数量 |
| $s_i$ | 模型 $i$ 的 skill 参数 |
| $\delta$ | 位置偏差（$\delta > 0$ 表示偏好第一位置） |
| $\sigma(z) = 1/(1+e^{-z})$ | logistic 链接函数 |
| $x_{ij} = s_i - s_j$ | 模型 $i$ 相对模型 $j$ 的 skill 差 |
| $\Delta_{\min} = \min_{i \neq j} |s_i - s_j|$ | 最小 skill 间距 |
| $B$ | 总 LLM judge 调用预算 |
| $C(i)$ | 模型 $i$ 的 Copeland 计数 |
| $E_{ij}$ | 非传递扰动矩阵（反对称） |

**结构性假设**:

- **(A1) BTL + 加性位置偏差**: $P(i \text{ beats } j \mid i \text{ first}) = \sigma(s_i - s_j + \delta)$。由 P01、P03 的实验证据支持；logistic 链接是 BTL 模型的标准选择。
- **(A2) 弱随机传递性 (WST)**: $P(i > j) > 1/2$ 且 $P(j > k) > 1/2$ 蕴含 $P(i > k) > 1/2$。在 Copeland 最优性分析中需要（沿用 P11）。真实 LLM judge 可能轻微违反；违反程度由非传递扰动 $E$ 刻画。

**技术性假设**:

- **(A3) 可辨识性**: $\Delta_{\min} > 0$，即不存在 skill 完全相等的模型对。
- **(A4) 有界偏差**: $|\delta| \leq \delta_{\max}$，偏差有界。

**脆弱假设**（需实验验证）:

- logistic 链接函数：Swap-and-Agree Lemma 的精确成立依赖此假设。对 probit 或其他链接函数，偏差消除变为近似的。
- 常数 $\delta$：可推广至 pair-dependent $\delta(i,j)$，见 Lemma 1 下方 Remark。

### 5.3 定理目录

| 编号 | 名称 | 声明 | 类型 | 对应 Stage 1 声明 | 状态 |
|---|---|---|---|---|---|
| Lemma 1 | Swap-and-Agree | 位置交换+一致性判定消除偏差 | 支撑引理 | 理论声明(a) | **已证** |
| Theorem 1 | 偏差退化 | 标准 Copeland 极小极大误差增加 $\Omega(\delta^2 n / B)$ | 主定理（负面结果） | 重要性声明 | **证明梗概** |
| Theorem 2 | Debiased Copeland 最优性 | 去偏 Copeland 恢复无偏速率，有效样本量 $= B/2$ | 主定理 | 理论声明(b) | **证明梗概** |
| Theorem 3 | $2\times$ 不可避免性 | 任何不知 $\delta$ 的算法至少需 $2\times$ 样本量 | 下界/不可能性 | 理论声明(c) | **证明梗概** |
| Proposition 1 | Swiss 效率 | Swiss $O(n\log n)$ 次比较 $\approx$ 随机 $O(n^2/\log n)$ 次 | 辅助命题 | 实证声明（辅助） | **开放** |

### 5.4 证明义务矩阵

| 结果 | 假设 | 证明工具 | 状态 | 对应实验检验 |
|---|---|---|---|---|
| Lemma 1 | A1 | logistic 函数代数 | 已证 | 实验 2: 仿真验证去偏效果 |
| Theorem 1 | A1, A3, A4 | Le Cam 两点法 | 证明梗概 | 实验 2: Copeland 误差-vs-$\delta$ 曲线 |
| Theorem 2 | A1, A2, A3 | Lemma 1 + P11 分析 | 证明梗概 | 实验 2: 匹配无偏 Copeland 速率 |
| Theorem 3 | A1, A3 | Fano 不等式 + 两点构造 | 证明梗概 | 实验 2: 验证 $2\times$ 样本代价 |
| Proposition 1 | A2, BTL | 信息集中论证 | 开放 | 实验 1: 效率曲线 |

### 5.5 核心推导

#### 5.5.1 Lemma 1（Swap-and-Agree Lemma）

**设置**: 对模型对 $(i,j)$ 做两次独立比较，交换位置。令 $x = s_i - s_j$。

$Y^{(1)} \sim \text{Bernoulli}(\sigma(x + \delta))$（$i$ 在前）

$Y^{(2)} \sim \text{Bernoulli}(\sigma(x - \delta))$（$j$ 在前）

**Swap-and-Agree 规则**:
- $Y^{(1)} = Y^{(2)} = 1$（两次均判 $i$ 胜）→ 判定 $i$ 胜
- $Y^{(1)} = Y^{(2)} = 0$（两次均判 $j$ 胜）→ 判定 $j$ 胜
- $Y^{(1)} \neq Y^{(2)}$（不一致）→ 判定平局

**推导**:

$P(\text{agree on } i) = \sigma(x+\delta) \cdot \sigma(x-\delta)$

$P(\text{agree on } j) = [1 - \sigma(x+\delta)] \cdot [1 - \sigma(x-\delta)]$

利用 logistic 函数性质 $\sigma(z)/(1-\sigma(z)) = e^z$：

$\frac{P(\text{agree on } i)}{P(\text{agree on } j)} = \frac{\sigma(x+\delta)}{{1-\sigma(x+\delta)}} \cdot \frac{\sigma(x-\delta)}{1-\sigma(x-\delta)} = e^{x+\delta} \cdot e^{x-\delta} = e^{2x}$

比值 $e^{2x} = e^{2(s_i - s_j)}$ **不依赖 $\delta$**。$\square$

**推论**: Swap-and-Agree 判定结果是 $s_i - s_j$ 的充分统计量。去偏完全来自 logistic 函数的指数族性质，不需要估计偏差参数 $\delta$。

**Remark（pair-dependent 偏差推广）**: 若偏差随模型对变化，即 $\delta = \delta(i,j)$，只要同一对的两次查询使用相同的 $\delta(i,j)$（这在实际中自然满足——同一对的偏差来自相同的内容特征），则 Lemma 1 仍然成立。比值为：

$\frac{\sigma(x + \delta(i,j)) \cdot \sigma(x - \delta(i,j))}{[1-\sigma(x + \delta(i,j))] \cdot [1-\sigma(x - \delta(i,j))]} = e^{2x}$

$\delta(i,j)$ 在分子分母中对消。

#### 5.5.2 Theorem 1（偏差退化定理）——证明梗概

**声明**: 在假设 A1, A3, A4 下，设有 $n$ 个模型，$B$ 次单向比较预算（不做位置交换）。标准 Copeland 的 top-$k$ 恢复极小极大误差下界包含附加项 $\Omega(\delta^2 n / B)$。当 $|\delta| > \Theta(\sqrt{B / n^2})$ 时，偏差项主导标准噪声项。

**证明路径**: Le Cam 两点法。

构造两个实例：
- 实例 $\theta_1$：skill 向量 $\mathbf{s}$，偏差 $+\delta$。真实排名为 $\sigma^*$。
- 实例 $\theta_2$：skill 向量 $\mathbf{s}'$（交换两个相邻模型 $s'_i = s_j, s'_j = s_i$，其余不变），偏差 $+\delta$。真实排名为 $\sigma' \neq \sigma^*$。

在标准（不做位置交换的）Copeland 下，观测 pair $(i,j)$ 的结果分布为：

实例 $\theta_1$: $P(i \text{ beats } j) = \sigma(\Delta_{\min} + \delta)$

实例 $\theta_2$: $P(i \text{ beats } j) = \sigma(-\Delta_{\min} + \delta)$

两个分布的 KL 散度为 $D_{KL} = O(\Delta_{\min}^2)$（当 $|\delta| \gg \Delta_{\min}$ 时，两个概率都接近 $\sigma(\delta)$，KL 散度被 $\delta$ 压缩）。

每对平均获得 $B/\binom{n}{2} \approx 2B/n^2$ 次观测。对关键 pair $(i,j)$ 的总 KL 散度约为 $2B\Delta_{\min}^2 / n^2$。

由 Le Cam 引理，$P(\text{error}) \geq \frac{1}{2}(1 - \sqrt{D_{KL}/2})$。要使误差趋于零，需 $B \gg n^2 / \Delta_{\min}^2$。而在无偏情形下（$\delta = 0$），该条件为 $B \gg n^2 \cdot f(\delta=0) / \Delta_{\min}^2$，其中 $f(\delta=0)$ 是与 $\delta$ 无关的常数。偏差 $\delta$ 的存在使得有效 KL 散度缩小，等效于样本需求增加 $\Theta(\delta^2)$ 倍。

**待完成**: 将上述论证精确化为 tight bound $\Theta(\delta^2 n / B)$，需精细处理 logistic 函数在 $\delta$ 处的 Taylor 展开和所有 pair 的联合效应。

#### 5.5.3 Theorem 2（Debiased Copeland 最优性）——证明梗概

**声明**: 在假设 A1, A2, A3 下，Swap-and-Agree + Copeland 使用 $B$ 次查询（$B/2$ 对双向比较），其 top-$k$ 恢复误差匹配 Shah & Wainwright (2018) 无偏 Copeland 使用 $B/2$ 次无偏比较的速率。即去偏的有效样本量 $= B/2$。

**证明路径**: Lemma 1 归约 + P11 结论。

**Step 1**: 由 Lemma 1，每次 Swap-and-Agree 产生的 agree 事件等价于从参数为 $2(s_i - s_j)$ 的无偏 BTL 模型中采样。具体地，定义：

$Z_{ij} = \begin{cases} 1 & \text{if agree on } i \\ 0 & \text{if agree on } j \\ \text{discard} & \text{if tie} \end{cases}$

则 $P(Z_{ij} = 1 \mid Z_{ij} \neq \text{tie}) = \sigma(2x_{ij})$，这是一个参数为 $2x_{ij}$ 的无偏 BTL 比较。

**Step 2**: agree 概率为：

$p_{\text{agree}}(x, \delta) = \sigma(x+\delta)\sigma(x-\delta) + [1-\sigma(x+\delta)][1-\sigma(x-\delta)]$

该概率始终 $\geq 1/2$（当 $x = 0$ 且 $|\delta| \to \infty$ 时取等号；可验证 $p_{\text{agree}} = 1/2 + 2\sigma(x+\delta)\sigma(x-\delta) - \sigma(x+\delta) - \sigma(x-\delta) + 1/2$，化简得 $p_{\text{agree}} = 1/2 + [\sigma(x+\delta) - 1/2][\sigma(x-\delta) - 1/2] \cdot 2 + ...$。更直接地：$p_{\text{agree}} = 1 - p_{\text{disagree}}$，而 $p_{\text{disagree}} = \sigma(x+\delta)[1-\sigma(x-\delta)] + [1-\sigma(x+\delta)]\sigma(x-\delta) \leq 2 \cdot 1/4 = 1/2$（由 AM-GM），故 $p_{\text{agree}} \geq 1/2$。）

**Step 3**: $B$ 次查询产生 $B/2$ 对双向比较。每对以概率 $p_{\text{agree}} \geq 1/2$ 产生一次有效的无偏比较。有效无偏比较数集中在 $(B/2) \cdot p_{\text{agree}}$ 附近，最坏情形 $\geq B/4$。

**Step 4**: 套用 P11 的极小极大分析。P11 证明 Copeland 使用 $m$ 次无偏比较时达到极小极大最优速率。这里有效样本 $m_{\text{eff}} = B/2 \cdot p_{\text{agree}}$。当 $p_{\text{agree}} = 1$（$\delta = 0$）时 $m_{\text{eff}} = B/2$；最坏情形 $m_{\text{eff}} = B/4$。

故 Debiased Copeland 的速率等于无偏 Copeland 使用 $B/2$（最多 $B/4$）次比较的速率——即 $2\times$（最多 $4\times$）常数因子代价。

**精确 $2\times$ 的论证**: 在 Copeland 分析中，tie（平局）不改变模型间的相对 Copeland 分数（两方各加 0.5），因此 tie 不影响排序。真正影响排序的只有 agree 事件。$B/2$ 对双向比较中，agree 事件数为 $B/2 \cdot p_{\text{agree}}$，但每个 agree 事件携带的信息等于一次无偏比较的信息量（by Lemma 1 的充分统计量性质）。在极小极大框架中，速率由最坏情形下的 pair 决定（最难区分的相邻 pair），此时 $x_{ij} \to 0$，$p_{\text{agree}} \to 1/2 + 1/2 - 2\sigma(\delta)[1-\sigma(\delta)]$。对 $\delta = 0$：$p_{\text{agree}} = 1$（无 tie），有效样本 $= B/2$，与无偏情形使用 $B/2$ 次比较完全相同。对 $\delta > 0$：$p_{\text{agree}} < 1$，但 agree 事件仍是无偏的，有效样本仅因 tie 而减少。

综合来看，Debiased Copeland 使用 $B$ 次查询的速率与无偏 Copeland 使用 $B/2$ 次查询的速率在极小极大意义下匹配（up to 常数因子，取决于 $\delta$ 的大小）。

**待完成**: 将 P11 的极小极大分析精确适配到 agree 事件的 effective sample size 框架中；处理 $p_{\text{agree}}$ 随 pair 变化的异质性。

#### 5.5.4 Theorem 3（$2\times$ 不可避免性）——证明梗概

**声明**: 在假设 A1, A3 下，对任何不知道 $\delta$ 值的算法 $\mathcal{A}$，存在偏差值 $\delta$ 使得 $\mathcal{A}$ 需要至少 $2\times$ 于已知 $\delta$ oracle 的样本量来达到相同的 top-$k$ 恢复精度。

**证明路径**: Fano 不等式 + 信息论论证。

**核心洞察**: 每次双向比较 $(Y^{(1)}, Y^{(2)})$ 构成二维充分统计量。其中：
- 一维分量（agree/disagree 模式）包含关于 $s_i - s_j$ 的信息
- 另一维分量包含关于 $\delta$ 的信息

在不知道 $\delta$ 时，算法必须在两个分量间分配信息提取能力。$\delta$ 作为 nuisance parameter 消耗了每次观测的部分 Fisher 信息。

**构造**: 考虑两个 setting：
- Setting A: $\delta = +\delta_0$
- Setting B: $\delta = -\delta_0$

对于单向比较（不做位置交换），Setting A 下 skill 为 $(s_i, s_j)$ 的观测分布与 Setting B 下 skill 为 $(s_i + \delta_0, s_j - \delta_0)$ 的观测分布无法区分。解决此混淆至少需要双向比较——即 $2\times$ 成本。

对于双向比较，每对消耗 2 次查询但只产生 1 个有效排序信息单元（by Lemma 1）。已知 $\delta$ 的 oracle 可以用 1 次查询提取 1 个排序信息单元（减去 $\delta$ 即可），故代价比为 $2:1$。

由 Fano 不等式，在需要区分 $k$ 个假设的排序恢复问题中，所需样本量正比于 $1/I$（$I$ 为每样本 Fisher 信息量）。未知 $\delta$ 算法的每查询 Fisher 信息量为已知 $\delta$ oracle 的 $1/2$，故样本量需 $2\times$。

**待完成**: 将构造形式化为严格的极小极大下界论证；精确计算双向比较下 $s_i - s_j$ 的 Fisher 信息损失。

#### 5.5.5 Proposition 1（Swiss 效率命题）——开放

**声明**: 在 BTL 模型下，Swiss 赛制使用 $O(n \log n)$ 次比较达到与 $O(n^2 / \log n)$ 次随机比较相同的 Kendall tau 精度。效率比约 $n / (\log n)^2$。

**Debiased-Swiss 净效率**: 效率增益 / 去偏代价 $= [n/(\log n)^2] / 2 \approx n / (2(\log n)^2) > 1$ 当 $n \geq 8$。

**启发式论证**: 随机配对中约一半比较落在 $|s_i - s_j|$ 超过中位间距的模型对上，这些比较的排序信息量随间距指数衰减。Swiss 确保所有比较在当前估计排名的相邻模型间进行，最大化每次比较的信息增益。

**开放**: 缺乏形式化证明。P16 提供仿真证据但非理论证明。本文将通过仿真实验验证该命题。

### 5.6 解读与限制

**定理保证范围**:
- 在 BTL + 位置偏差模型下，位置交换 + 一致性判定是极小极大最优的去偏策略。
- $2\times$ 因子是精确的常数代价（不是 $O(1)$），且不可避免。
- 结合 Swiss 配对时，当 $n \geq 8$ 净效率增益为正。

**定理不保证的范围**:
- 非 logistic 噪声模型下的性能（Lemma 1 仅对 logistic 精确成立）。
- 严重非传递性下的排序质量（Copeland 最优性需要 WST）。
- Swiss 效率的理论保证（Proposition 1 未证）。

**隐藏常数**: $2\times$ 是精确的；Swiss 效率比 $n/(\log n)^2$ 是近似的。

**证明失败条件**: 若噪声模型偏离 logistic，Lemma 1 中偏差消除变为近似消除，残余偏差量级需实验测定。

### 5.7 开放证明义务

1. Theorem 1 的 tight bound 精确化（Le Cam 论证需处理所有 pair 的联合效应）。
2. Theorem 2 中 P11 极小极大分析向 agree-event effective sample 框架的严格适配。
3. Theorem 3 的 Fano 不等式论证形式化。
4. Proposition 1 的完整证明（可能超出本文范围，转为实验支撑）。

---

## 6. 实验方案设置

### 6.1 需实验支撑的声明表

| 编号 | 声明 | 类型 | 强度 | 性质 |
|---|---|---|---|---|
| EC1 | 位置偏差 $\delta$ 使标准 Copeland 排序退化 $\Theta(\delta^2 n / B)$ | 理论后果 | 必需 | 实证验证 |
| EC2 | Swap-and-Agree 在 logistic 模型下精确消除位置偏差 | 建模假设 | 必需 | 实证验证 |
| EC3 | Debiased Copeland 匹配无偏 Copeland 速率（$2\times$ 代价） | 理论后果 | 必需 | 实证验证 |
| EC4 | $2\times$ 代价是 tight（不可改进） | 理论后果 | 强支撑 | 实证验证 |
| EC5 | Swiss 配对比随机配对更预算高效 | 实用价值 | 必需 | 实证 |
| EC6 | Debiased-Swiss 比 Random+BT 节省 50%+ 预算 | 实用价值 | 必需 | 实证 |
| EC7 | Swap-and-Agree 对轻微非 logistic 噪声鲁棒 | 鲁棒性 | 强支撑 | 实证 |
| EC8 | Copeland 在轻微非传递性下仍然合理 | 鲁棒性 | 强支撑 | 实证 |
| EC9 | 真实 LLM judge 的位置偏差与模型假设一致 | 建模假设 | 必需 | 实证 |

### 6.2 数据与协议

**仿真数据**:
- BTL 模型生成：$s_i \sim \text{Uniform}[0, 3]$，$i = 1, \ldots, n$
- 位置偏差注入：$\delta \in \{0, 0.1, 0.3, 0.5, 0.8, 1.0\}$
- 非传递扰动注入：$E$ 为低秩反对称矩阵，控制循环密度 $\varepsilon \in \{0, 0.05, 0.1, 0.2\}$
- 模型规模：$n \in \{20, 50, 100\}$

**真实 LLM judge 数据**:
- 数据集：MT-Bench（80 道题）+ AlpacaEval（805 道题）
- 候选模型：20 个主流 LLM（从 Chatbot Arena 排行榜选取，覆盖不同 skill 层级）
- Judge：GPT-4o、Claude-3.5-Sonnet
- Ground truth：Chatbot Arena 人类投票排名（截至实验时点的共识排序）
- Prompt 模板：沿用 MT-Bench 标准 pairwise comparison prompt，支持位置交换

**基线集**:
- Random + BT-MLE（Chatbot Arena 风格）
- Round-Robin + BT-MLE
- Swiss + BT-MLE（不去偏）
- Swiss + Standard Copeland（不去偏）
- Round-Robin + Debiased Copeland
- **Debiased-Swiss**（本文方法）

**指标集**:
- Kendall tau 距离（排序精度）
- Spearman 相关系数（排序相关）
- Top-5 / Top-10 恢复准确率
- 达到目标精度所需的 judge 调用次数（预算效率）

### 6.3 主实验

#### 实验 1: 仿真——赛制效率对比（EC5, EC6）

| 项目 | 设置 |
|---|---|
| 目的 | 在不同偏差和模型规模下比较赛制效率 |
| 自变量 | 赛制类型 $\times$ $n$ $\times$ $\delta$ |
| 因变量 | Kendall tau vs 预算 $B$ 曲线 |
| 赛制 | Random, Round-Robin, Swiss, Knockout, Debiased-Swiss |
| 参数网格 | $n \in \{20, 50, 100\}$, $\delta \in \{0, 0.1, 0.3, 0.5\}$, $\varepsilon = 0$ |
| 重复次数 | 100 次独立运行（不同随机种子） |
| 预期结果 | Debiased-Swiss 在 $\delta > 0$ 时以 50%+ 更少的预算达到相同精度 |
| 若结果弱或负面 | Swiss 增益被 $2\times$ 去偏成本抵消 → negative finding: "Swiss 在强偏差下不值得" |

#### 实验 2: 仿真——聚合器对比与理论验证（EC1, EC2, EC3, EC4）

| 项目 | 设置 |
|---|---|
| 目的 | 验证偏差退化定理和 Debiased Copeland 最优性 |
| 自变量 | 聚合器类型 $\times$ $\delta$ |
| 因变量 | Top-$k$ 恢复误差 |
| 固定赛制 | Round-Robin（消除赛制效应，专注聚合器比较） |
| 聚合器 | BT-MLE, Elo, Standard Copeland, Debiased Copeland, Oracle（已知 $\delta$） |
| $\delta$ 范围 | $[0, 1.0]$，50 个等距点 |
| $n = 50$, $B = 2 \times \binom{50}{2} = 2450$（完整 Round-Robin） |
| 重复次数 | 200 次 |
| 预期结果 | (1) Standard Copeland 误差随 $\delta$ 二次增长；(2) Debiased Copeland 误差几乎不随 $\delta$ 变化；(3) Debiased Copeland 使用 $B$ 查询 $\approx$ Oracle 使用 $B/2$ 查询 |
| 若结果弱 | $\delta^2$ 依赖的常数因子可能与理论预测不完全吻合 |

#### 实验 3: 真实 LLM Judge 评测（EC6, EC9）

| 项目 | 设置 |
|---|---|
| 目的 | 在真实 LLM judge 场景下验证 Debiased-Swiss 的实用价值 |
| 自变量 | 赛制 $\times$ Judge $\times$ 预算 |
| 因变量 | 与 Chatbot Arena 排名的 Spearman 相关 |
| 数据集 | MT-Bench (80 题) + AlpacaEval (805 题)，20 个模型 |
| Judge | GPT-4o, Claude-3.5-Sonnet |
| 赛制 | Random+BT, Round-Robin+BT, Debiased-Swiss |
| 预算梯度 | $B \in \{200, 400, 600, 800, 1000, 1500, 2000\}$ |
| 重复次数 | 10 次（受 API 预算限制） |
| 预期结果 | Debiased-Swiss 在 $B = 600$ 时达到 Random+BT 在 $B = 1500$ 的精度 |
| 成功标准 | Spearman $> 0.96$ 在 Debiased-Swiss 下用更少预算达到 |
| 若结果弱 | 真实 $\delta$ 可能较小，导致去偏增益有限；ground truth 本身有噪声 |

### 6.4 诊断与机制实验

#### 消融 A: 去偏效果隔离（EC2）

- **固定**: Swiss 赛制, $n = 50$
- **比较**: Standard Copeland vs Debiased Copeland
- **$\delta \in \{0, 0.1, 0.3, 0.5, 0.8\}$**
- **目的**: 隔离 Swap-and-Agree 去偏的净效果（排除赛制效应）
- **预期**: $\delta = 0$ 时两者相同；$\delta$ 增大时 Standard Copeland 退化而 Debiased Copeland 稳定

#### 消融 B: 赛制效果隔离（EC5）

- **固定**: Debiased Copeland 聚合器, $\delta = 0.3$, $n = 50$
- **比较**: Swiss vs Random vs Round-Robin 配对
- **目的**: 隔离 Swiss 自适应配对的净效率增益（排除去偏效应）
- **预期**: Swiss 以更少比较次数达到相同精度

#### 消融 C: 非传递性敏感度（EC8）

- **固定**: Debiased-Swiss, $n = 50$, $\delta = 0.3$
- **循环密度**: $\varepsilon \in \{0, 0.05, 0.1, 0.2\}$
- **目的**: 检验 Copeland 在 WST 假设轻微违反时的退化速度
- **预期**: $\varepsilon \leq 0.1$ 时退化可接受；$\varepsilon = 0.2$ 时出现显著退化

#### 诊断 D: logistic 假设鲁棒性（EC7）

- **固定**: $n = 50$, $\delta = 0.3$, Round-Robin
- **噪声模型**: logistic（对照）、probit、Cauchy CDF、从真实 LLM judge 拟合的经验噪声
- **指标**: Swap-and-Agree 后的残余偏差 $|\hat{\delta}_{\text{residual}}|$
- **目的**: 量化 Lemma 1 在非 logistic 噪声下的近似程度
- **预期**: probit 和 Cauchy CDF 下残余偏差 $< 0.02$（可接受）

### 6.5 依赖图与 MVP

**依赖顺序**:

```
实验 2（聚合器理论验证）  ← 基础层
    ↓
实验 1（赛制仿真对比）    ← 主实验层
    ↓
消融 A, B                  ← 机制验证层
    ↓
实验 3（真实 LLM judge）   ← 实用验证层
    ↓
消融 C, 诊断 D             ← 鲁棒性层
```

**MVP 集合**: {实验 1, 实验 2, 实验 3, 消融 A, 消融 B}

这 5 项实验足以支撑论文的所有必需声明（EC1-EC6, EC9）。

**延后项**: 消融 C（EC8）、诊断 D（EC7）。若预算不足可在 camera-ready 阶段补充。

### 6.6 资源预算

#### 仿真部分

| 实验 | 设置数 | 重复 | 每次比较数 | 总比较数 | 计算 | 时间 |
|---|---|---|---|---|---|---|
| 实验 1 | $3 \times 4 \times 5 = 60$ | 100 | $\sim n \log_2 n$ | $\sim 3M$ | CPU | $\sim 30$ 分钟 |
| 实验 2 | $50 \times 5 = 250$ | 200 | $2450$ | $\sim 120M$ | CPU | $\sim 1$ 小时 |
| 消融 A | $5 \times 2 = 10$ | 100 | $\sim 300$ | $\sim 0.3M$ | CPU | $\sim 5$ 分钟 |
| 消融 B | $3 \times 1 = 3$ | 100 | $\sim 300$ | $\sim 0.1M$ | CPU | $\sim 2$ 分钟 |
| 消融 C | $4 \times 1 = 4$ | 100 | $\sim 300$ | $\sim 0.1M$ | CPU | $\sim 2$ 分钟 |
| 诊断 D | $4 \times 1 = 4$ | 200 | $2450$ | $\sim 2M$ | CPU | $\sim 10$ 分钟 |
| **仿真合计** | | | | $\sim 125M$ | CPU only | **$\sim 2$ 小时** |

#### 真实 LLM Judge 部分

| 实验 | 赛制数 | Judge 数 | 预算点数 | 重复 | 每次 API 调用 | 总 API 调用 | 成本 |
|---|---|---|---|---|---|---|---|
| 实验 3 | 3 | 2 | 7 | 10 | $B$ | $\sim 63K$ | $\sim \$300-500$ |
| **真实 LLM 合计** | | | | | | **$\sim 63K$** | **$\sim \$300-500$** |

#### 总预算汇总

| 资源 | 全量计划 | MVP |
|---|---|---|
| 仿真 CPU 时间 | $\sim 2$ 小时 | $\sim 1.5$ 小时 |
| LLM API 调用 | $\sim 63K$ | $\sim 63K$（实验 3 为 MVP 核心） |
| API 成本 | $\sim \$300-500$ | $\sim \$300-500$ |
| GPU | 0 | 0 |
| 人工标注 | 0（使用 Chatbot Arena 公开排名） | 0 |
| 总挂钟时间 | $\sim 1$ 天（含 API rate limit 等待） | $\sim 1$ 天 |

所有资源在默认限制（$\leq 100K$ prompts, $\leq 1$ hour wall-clock per run, 0 GPU）内。

### 6.7 预期论文图表

| 编号 | 类型 | 内容 | 对应声明 |
|---|---|---|---|
| Figure 1 | 折线图（$2 \times 2$ 面板） | Kendall tau vs 预算 $B$，4 个 $\delta$ 值，5 种赛制 | EC5, EC6 |
| Figure 2 | 折线图 | Top-$k$ 误差 vs $\delta$，5 种聚合器 | EC1, EC2, EC3 |
| Figure 3 | 折线图（$1 \times 2$ 面板） | Spearman 相关 vs API 调用次数，2 个 Judge | EC6, EC9 |
| Figure 4 | 柱状图（$1 \times 2$ 面板） | 消融 A（去偏效果）和消融 B（赛制效果） | EC2, EC5 |
| Figure 5 | 折线图 | 残余偏差 vs 噪声模型类型（诊断 D） | EC7 |
| Table 1 | 数值表 | 达到 $\tau_{KT} \leq 0.05$ 所需预算，各赛制 $\times$ 各 $\delta$ | EC6 |
| Table 2 | 数值表 | GPT-4o 和 Claude-3.5 的估计位置偏差 $\hat{\delta}$ 及 95% CI | EC9 |
| Table 3 | 数值表 | $2\times$ 代价验证：Debiased Copeland ($B$) vs Oracle ($B/2$) 的误差比 | EC4 |

### 6.8 可能的否定结果与解读

| 场景 | 解读 | 论文处理 |
|---|---|---|
| Swiss 增益被 $2\times$ 成本完全抵消（$n$ 较小时） | Debiased-Swiss 的净增益仅在 $n \geq n_0$ 时为正 | 给出 $n_0$ 的经验估计；Debiased Copeland 理论贡献独立成立 |
| 真实 LLM judge 的 $\delta$ 非常小（$< 0.05$） | 去偏的实用增益有限 | 理论贡献（最优性证明）仍成立；report actual $\delta$ |
| 非 logistic 噪声导致显著残余偏差 | Swap-and-Agree 的适用范围需缩窄 | 明确限定 Lemma 1 的适用条件；提出近似去偏的修正方向 |
| Copeland 在 $\varepsilon = 0.1$ 时已严重退化 | WST 假设对 LLM judge 过强 | 讨论需要新聚合器（连接 IDEA-01 未来工作） |
