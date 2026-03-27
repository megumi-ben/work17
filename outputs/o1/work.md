# CalibWatch: 基于 E-Process 的 LLM 评测器在线校准漂移监控

---

## 1 课题主题/方向

**选定 Idea**: IDEA-08 — CalibWatch: Anytime-Valid Calibration Monitoring for LLM Judges Under Drift

**论文一句话论点**: CalibWatch 在 LLM Judge 校准残差上维护 witness-based e-process，以 anytime-valid 方式检测 partition-calibration 失效，通过 alpha-spending 支持无限次重校准，检测延迟达到 minimax optimal 下界 $\Omega(\log(1/\alpha)/\varepsilon^2)$。

**Proceed 状态**: PROCEED

**论文类型**: 理论驱动的方法论文（theory-heavy method paper），三个定理 + 可复现实证验证。

**目标会议**: ICML（精炼分数 8.0/10，venue composite 7.7）

**为何选此而非备选**:

| 维度 | IDEA-08 (CalibWatch) | IDEA-06 (VOI Control) |
|------|---------------------|----------------------|
| 精炼分数 | 8.0 | 7.4 |
| 理论成熟度 | e-process/martingale 工具成熟，证明路径清晰 | adaptive submodularity 证明需更严格处理 |
| 实际痛点 | API 静默更新导致校准过期（已被文档记录） | 评测成本优化（重要但不紧迫） |
| 实验可行性 | prompt perturbation + synthetic drift，单 GPU | 需模拟多行动决策环境 |
| 独立理论贡献 | minimax delay lower bound | 近似因子依赖现有框架 |

其余被淘汰 idea 的简要理由：IDEA-05（effort 过大，8-10 周）、IDEA-02（venue composite 仅 5.2）、IDEA-04（贡献偏窄）、IDEA-09/01/03/07/10（He 分数或 anti-pattern 淘汰）。

---

## 2 课题背景和动机

### 2.1 问题重要性

LLM-as-a-Judge 已成为大规模评测的标准范式。其核心假设是 Judge 的校准（calibration）在部署后保持稳定。然而，API 模型提供商（如 OpenAI、Anthropic）会静默更新模型权重和推理管线，导致 Judge 的输出分布在用户不知情的情况下发生漂移。GPT-4 行为漂移事件已有公开记录。

**后果**: 校准失效意味着基于 Judge 置信度做出的所有下游决策（弃权、升级、排名）的风险保证同时失效，但使用者对此毫无察觉。

### 2.2 现有工作的不足

现有 LLM Judge 校准方法均为一次性离线过程：

1. **静态校准** (Platt scaling, isotonic regression): 在固定校准集上拟合，无漂移监控能力
2. **Conformal prediction** (SCOPE, Sheng et al.): 提供边际覆盖保证，但假设数据交换性（exchangeability），非平稳性下失效
3. **周期性重校准**: 固定时间表要么浪费标注预算（漂移未发生时仍标注），要么留下长时间不受保护窗口（漂移已发生但尚未到重校准时间点）
4. **通用漂移检测** (CUSUM, Page-Hinkley): 未针对 partition-calibration 设计，检测目标与校准失效不匹配

**核心缺口**: 不存在既能在线监控 LLM Judge partition-calibration、又能提供 anytime-valid 虚警控制和最优检测延迟保证的方法。

### 2.3 为何此方向具有时效性

- LLM-as-a-Judge 的采用率在 2025-2026 年快速增长（Chatbot Arena, AlpacaEval, MT-Bench 等主流 benchmark 均依赖自动评测）
- API 模型的静默更新频率增加（模型版本管理尚无行业标准）
- 校准信任链的脆弱性正在被更多从业者意识到，但尚无理论解决方案

### 2.4 最近相关工作的精确差异

| 相关工作 | 重叠 | 本文的真正增量 | 新颖性类型 |
|---------|------|--------------|-----------|
| Meta FAIR probe-based UQ (2025) | LLM Judge 不确定性量化 | 静态 UQ → 在线 anytime-valid 监控 | 方法新颖性 |
| Trust or Escalate (ICLR 2025) | 校准后的二元决策 | 二元信任/升级 → 持续校准状态监控 | 问题定义新颖性 |
| SCOPE (Sheng et al.) | Conformal 校准保证 | 边际覆盖 → 分区校准 + 在线漂移检测 | 方法新颖性 |
| Conformal martingales (Vovk et al.) | E-process 用于漂移检测 | 通用概念漂移 → LLM Judge partition-calibration 专用 | 应用新颖性 |
| CUSUM / 通用在线检测 | 在线变化点检测 | 通用均值偏移 → 校准残差上的 witness e-process | 方法新颖性 |

**核心新颖性**: CalibWatch 不是简单地将 e-process 应用于校准监控。其独立理论贡献在于证明 partition-calibration 检测延迟的 minimax 下界，并证明 witness-based e-process + ONS 达到此下界。这将本文从"已知工具的新应用"提升为"包含新理论结果的方法论文"。

---

## 3 方法实现（工作原理和过程）

### 3.1 方法流水线总览

```
初始校准 → 部署监控 → 漂移检测 → 重校准 → 重启监控
   ↓            ↓            ↓           ↓          ↓
 D_cal上    金丝雀标签    E_t ≥ 阈值   Burst标注   Alpha-spending
 拟合g(·)   Bernoulli(1/M)  触发告警    重拟合g(·)  更新阈值
```

### 3.2 初始校准

在含 $n_{\text{cal}} \approx 200$ 条人工标注的校准集 $D_{\text{cal}}$ 上，拟合 isotonic regression 校准器 $g$，将 Judge 原始分数映射为校准后置信度 $p_t = g(\text{score}_t)$。

### 3.3 分区校准零假设

将 $[0,1]$ 等分为 $K$ 个 bin $B_1, \dots, B_K$。定义 partition-calibration 零假设：

$H_0$: 对所有 $j \in \{1,\dots,K\}$ 和所有 $t$，$\mathbb{E}[q_t - p_t \mid p_t \in B_j] = 0$

其中 $q_t \in \{0,1\}$ 是 Judge 评判与真实标签的一致性。

**与边际校准的区别**: 边际校准 $\mathbb{E}[q_t - p_t] = 0$ 允许不同置信区间内的正负偏差相互抵消，掩盖局部校准失效。分区校准要求每个 bin 内均校准，能捕获更细粒度的失效模式。

### 3.4 金丝雀标签采集

在部署流上，以 i.i.d. Bernoulli($1/M$) 概率独立采样获取真实标签 $q_t$。未被采样的时间点仅观测 $p_t$，不更新 e-process。

### 3.5 Witness-Based E-Process 构造

对每个 bin $j$，维护一个 e-process：

$E_t^{(j)} = \prod_{i \leq t,\, \text{labeled},\, p_i \in B_j} \bigl(1 + \lambda_i^{(j)} \cdot (q_i - p_i)\bigr)$

其中 $\lambda_i^{(j)}$ 是可预测的（predictable）赌注大小，由 ONS（Online Newton Step）算法自适应选择，且被裁剪至 $[-1/(1-p_i),\, 1/p_i]$ 以保证乘积非负。

**合并**: $E_t = \max_j E_t^{(j)}$

### 3.6 告警规则

当 $E_t \geq K/\alpha$ 时拒绝 $H_0$，判定 partition-calibration 已失效。

### 3.7 检测后重校准

触发告警后执行：
1. Burst 采集 $N = 100$ 条新标注
2. 在新数据上重拟合 isotonic regression 校准器 $g$
3. 重置所有 $E^{(j)} = 1$
4. 更新 alpha-spending 计数器 $m \leftarrow m + 1$，新阈值 $K/\alpha_m$

### 3.8 Alpha-Spending 无限重启

第 $m$ 次重启使用阈值 $K/\alpha_m$，其中 $\alpha_m = \alpha \cdot 6/(\pi^2 m^2)$。由于 $\sum_{m=1}^{\infty} 6/(\pi^2 m^2) = 1$，总虚警概率不超过 $\alpha$。

### 3.9 与显然基线的区别

| 方法 | 何时检查 | 检测延迟 | 虚警控制 | 标签效率 |
|------|---------|---------|---------|---------|
| 不监控 | 从不 | ∞ | N/A | 0 |
| 定期重校准（每 T 步） | 固定时间表 | 最长 T | 无保证 | 固定消耗 |
| 滑动窗口 ECE | 每步 | 窗口大小 | 无形式保证 | 窗口内全部 |
| CUSUM | 每步 | 取决于参数 | 渐近的 | 全部 |
| **CalibWatch** | 每个金丝雀标签 | minimax optimal | anytime-valid | 仅金丝雀 |

---

## 4 核心创新和解决的难题

### 4.1 创新分解

| 创新 | 类型 | 解决的瓶颈 |
|------|------|-----------|
| Witness-based e-process 用于 partition-calibration | 方法创新 | 将校准监控从离线一次性检验转为在线 anytime-valid 检验 |
| Alpha-spending 无限重启 | 方法创新 | 允许在部署全生命周期内无限次重校准且不膨胀虚警率 |
| Minimax detection delay lower bound | 理论创新 | 证明 CalibWatch 的检测延迟不可改进（信息论下界） |
| ONS 自适应赌注策略 | 工程创新 | 无需预先设定替代假设下的漂移大小 |

### 4.2 实际解决的难题

1. **静默漂移的不可见性**: 部署者无法观测 API 后端变化。CalibWatch 通过少量金丝雀标签实现数据驱动的漂移感知。
2. **虚警-延迟权衡**: 更敏感的检测器必然带来更多虚警。Theorem 1 提供 anytime-valid 虚警控制，Theorem 3 证明在此约束下延迟已最优。
3. **重校准的累积错误膨胀**: 每次重校准引入新的检验，传统方法需 Bonferroni 修正导致阈值爆炸。Alpha-spending（Theorem 2）用调和级数分配实现无限重启。

### 4.3 审稿人攻击面及应对

| 审稿人攻击 | 严重程度 | 应对策略 |
|-----------|---------|---------|
| "这只是 e-process 的标准应用" | 中 | minimax delay lower bound 是本文独立理论贡献，非标准工具直接给出 |
| "Prompt perturbation 不是真实漂移" | 中 | 补充 GPT-4 多版本实验 + synthetic controlled drift 直接验证理论 |
| "Minimax optimality 依赖模型假设" | 中 | 明确标注假设；synthetic 实验验证假设成立时理论预测的精确性 |
| "MT-Bench 太小/太可控" | 低 | 主实验基于 MT-Bench 但补充 Chatbot Arena 规模数据 |
| "实际校准漂移效应有多大？" | 中 | Exp 2 直接度量 prompt perturbation 前后的 ECE 变化 |

### 4.4 未解决的风险

- **Theorem 3 的完整证明尚需打磨**: 下界的信息论论证需精确匹配上界的模型假设（ONS regret bound 的常数项）。当前状态为 proof sketch。
- **Prompt perturbation 作为漂移代理的生态效度**: 真实 API 更新的漂移模式可能与 prompt perturbation 不同。需 GPT-4 多版本实验提供补充证据。

---

## 5 理论公式支撑

### 5.1 形式化问题设定

**时间索引**: $t = 1, 2, \dots$（部署流上的评测样本序列）

**观测量**:
- $\text{score}_t$: LLM Judge 在第 $t$ 个样本上输出的原始评分
- $p_t = g(\text{score}_t) \in [0,1]$: 校准后置信度（经 isotonic regression 映射）
- $q_t \in \{0,1\}$: 真实二元标签（Judge 评判与 ground truth 是否一致），仅在金丝雀采样命中时可观测

**潜变量**: 校准状态——系统处于"已校准"（$H_0$ 成立）还是"失校准"（$H_0$ 被违反）

**决策**: 在每个时间点决定是否拒绝 $H_0$（触发重校准告警）

**风险**: 虚警概率（Type I）和检测延迟（Type II 的操作化度量）

### 5.2 符号与假设

**符号表**:

| 符号 | 含义 |
|------|------|
| $K$ | 分区 bin 数量 |
| $B_j$ | 第 $j$ 个 bin，$j = 1,\dots,K$ |
| $\alpha$ | 总虚警预算 |
| $\alpha_m$ | 第 $m$ 次重启分配的虚警额度 |
| $M$ | 金丝雀标签采样间隔的期望值（采样概率 $1/M$） |
| $\lambda_i^{(j)}$ | 第 $i$ 个 labeled 样本在 bin $j$ 上的赌注大小 |
| $E_t^{(j)}$ | bin $j$ 的 e-process 在时间 $t$ 的值 |
| $E_t$ | 合并后的 e-process，$E_t = \max_j E_t^{(j)}$ |
| $\varepsilon$ | 漂移后最坏 bin 的 miscalibration 量 |
| $\mathcal{F}_t$ | 时间 $t$ 的自然过滤（filtration） |

**结构性假设**:

- **(A1) Partition-calibration 零假设**: 在 $H_0$ 下，对所有 $j$ 和 $t$，$\mathbb{E}[q_t - p_t \mid p_t \in B_j] = 0$
- **(A2) 独立金丝雀采样**: 标签获取服从 i.i.d. Bernoulli($1/M$)，与数据流独立
- **(A3) 有界残差**: $q_t - p_t \in [-1, 1]$（自动满足，因 $q_t \in \{0,1\}$，$p_t \in [0,1]$）

**技术假设**:

- **(A4) 可预测赌注**: $\lambda_i^{(j)}$ 关于 $\mathcal{F}_{i-1}$ 可测（在观测 $q_i$ 之前确定）
- **(A5) 漂移后 miscalibration**: 在变化点 $\tau$ 之后，存在 bin $j^*$ 使得 $|\mathbb{E}[q_t - p_t \mid p_t \in B_{j^*}]| \geq \varepsilon$ 对 $t \geq \tau$ 成立

假设 A1-A4 直接来源于提案材料且均为标准条件。假设 A5 是检测延迟分析的标准信号强度条件，在实际漂移场景中合理但需通过实验验证具体的 $\varepsilon$ 量级。

### 5.3 定理清单

| 编号 | 名称 | 类型 | 对应声明 | 状态 |
|------|------|------|---------|------|
| Lemma 1 | 单 bin e-process 有效性 | 支撑引理 | 支撑 Theorem 1 | proof sketch |
| Theorem 1 | Anytime 虚警控制 | 主定理 | 理论声明 (1) | proof sketch |
| Theorem 2 | Alpha-spending 无限重启 | 支撑定理 | 理论声明 (2) | proof sketch |
| Theorem 3 | Minimax 检测延迟 | 主定理（独立理论贡献） | 理论声明 (3) | open (下界) / proof sketch (上界) |

### 5.4 证明义务矩阵

| 结果 | 依赖假设 | 证明工具 | 状态 | 实验验证 |
|------|---------|---------|------|---------|
| Lemma 1 | A1, A3, A4 | 超鞅构造，有界增量 | proof sketch | N/A（结构性） |
| Theorem 1 | A1-A4, Lemma 1 | Ville 不等式 + union bound | proof sketch | Exp 6: 无漂移虚警率 ≤ α |
| Theorem 2 | Theorem 1 + spending 序列 | 调和级数求和 | proof sketch | Exp 4: 多次重启累积虚警率 |
| Theorem 3 下界 | A5, 信息论 | KL 散度 + optional stopping | **open** | Exp 1: synthetic delay vs 理论曲线 |
| Theorem 3 上界 | A3-A5, ONS | ONS regret bound | proof sketch | Exp 1: 同上 |

### 5.5 核心推导

#### Lemma 1（单 bin e-process 有效性）

**声明**: 在 $H_0$ 和 A4 下，$\{E_t^{(j)}\}_{t \geq 0}$ 是关于 $\{\mathcal{F}_t\}$ 的非负鞅，且 $E_0^{(j)} = 1$。

**推导**:

设 $R_i = q_i - p_i$ 为校准残差。在 $H_0$ 下，$\mathbb{E}[R_i \mid \mathcal{F}_{i-1}, p_i \in B_j] = 0$。

考虑 e-process 的单步更新因子 $W_i^{(j)} = 1 + \lambda_i^{(j)} \cdot R_i$。

条件期望：$\mathbb{E}[W_i^{(j)} \mid \mathcal{F}_{i-1}, p_i \in B_j] = 1 + \lambda_i^{(j)} \cdot \mathbb{E}[R_i \mid \mathcal{F}_{i-1}, p_i \in B_j] = 1 + 0 = 1$。

因此 $\mathbb{E}[E_t^{(j)} \mid \mathcal{F}_{t-1}] = E_{t-1}^{(j)} \cdot \mathbb{E}[W_t^{(j)} \mid \mathcal{F}_{t-1}] = E_{t-1}^{(j)}$，即鞅性。

非负性：由 $\lambda_i^{(j)}$ 的裁剪范围保证。当 $q_i = 1$ 时，$W_i^{(j)} = 1 + \lambda_i^{(j)}(1 - p_i) \geq 0$（因 $\lambda_i^{(j)} \geq -1/(1-p_i)$）。当 $q_i = 0$ 时，$W_i^{(j)} = 1 - \lambda_i^{(j)} p_i \geq 0$（因 $\lambda_i^{(j)} \leq 1/p_i$）。$\square$

#### Theorem 1（Anytime 虚警控制）

**声明**: $\mathbb{P}(\exists\, t : E_t \geq K/\alpha \mid H_0) \leq \alpha$。

**推导**:

由 Lemma 1，$E_t^{(j)}$ 是非负鞅且 $\mathbb{E}[E_0^{(j)}] = 1$。

由 Ville 不等式：$\mathbb{P}(\exists\, t : E_t^{(j)} \geq K/\alpha \mid H_0) \leq \alpha/K$。

$E_t = \max_j E_t^{(j)} \geq K/\alpha$ 意味着至少存在一个 $j$ 使得 $E_t^{(j)} \geq K/\alpha$。

由 union bound：$\mathbb{P}(\exists\, t : E_t \geq K/\alpha \mid H_0) \leq \sum_{j=1}^{K} \mathbb{P}(\exists\, t : E_t^{(j)} \geq K/\alpha \mid H_0) \leq K \cdot (\alpha/K) = \alpha$。$\square$

**备注**: union bound 可以用更紧的 e-process 合并方法替代（如算术平均而非取最大值），但 union bound 更简洁且 $K$ 通常很小（4-8），故常数损失可接受。

#### Theorem 2（Alpha-Spending 无限重启）

**声明**: 设第 $m$ 次重启使用阈值 $K/\alpha_m$，$\alpha_m = \alpha \cdot 6/(\pi^2 m^2)$。则跨所有重启的总虚警概率不超过 $\alpha$。

**推导**:

由 Theorem 1，第 $m$ 次重启的虚警概率 $\leq \alpha_m$。

各次重启的 e-process 相互独立（重置为 1 后在新数据上运行）。

$\mathbb{P}(\text{任意重启中虚警}) \leq \sum_{m=1}^{\infty} \alpha_m = \alpha \cdot \sum_{m=1}^{\infty} \frac{6}{\pi^2 m^2} = \alpha \cdot 1 = \alpha$。

其中最后一步使用了 Basel 问题的经典结果 $\sum_{m=1}^{\infty} 1/m^2 = \pi^2/6$。$\square$

**备注**: $\alpha_m$ 随 $m$ 以 $1/m^2$ 衰减，第 $m$ 次重启的阈值为 $K\pi^2 m^2 / (6\alpha)$。这意味着后续重启对微弱漂移的敏感度逐渐降低。实践中，若 LLM Judge 更新极为频繁（$m > 10$），应考虑增大初始 $\alpha$ 或重新部署新的监控实例。

#### Theorem 3（Minimax 检测延迟）

**声明**: 设 bin $j^*$ 在变化点后有 $\varepsilon$-miscalibration（假设 A5）。

(a) **下界**: 任何满足 $\mathbb{P}(\text{false alarm}) \leq \alpha$ 的 anytime-valid 检验，其检测延迟（以 bin $j^*$ 中的 labeled 样本数计）满足 $n^* \geq \Omega(\log(1/\alpha) / \varepsilon^2)$。

(b) **上界**: CalibWatch 使用 ONS 赌注策略时，检测延迟 $n_{\text{CW}} = O(\log(K/\alpha) / \varepsilon^2)$。

**下界推导路线**（proof obligation: open，需完整证明）:

考虑 bin $j^*$ 中的检测子问题。简化为检验 $H_0: \mathbb{E}[R_i] = 0$ vs $H_1: \mathbb{E}[R_i] = \varepsilon$，其中 $R_i = q_i - p_i$，$q_i \sim \text{Ber}(p_i)$（$H_0$ 下）或 $q_i \sim \text{Ber}(p_i + \varepsilon)$（$H_1$ 下）。

单个观测的 KL 散度：$D_{\text{KL}}(H_1 \| H_0) = D_{\text{KL}}(\text{Ber}(p + \varepsilon) \| \text{Ber}(p)) \leq \varepsilon^2 / (p(1-p))$。

对 $p \in B_{j^*}$（bin 中心远离 0 和 1），$p(1-p)$ 有常数下界，故 $D_{\text{KL}} = O(\varepsilon^2)$。

由 optional stopping 下的似然比信息论极限（参见 Kaufmann, Cappé & Garivier, 2016），任何 $\delta$-正确的序贯检验需要至少 $\log(1/\delta) / D_{\text{KL}} = \Omega(\log(1/\alpha) / \varepsilon^2)$ 个样本。

**上界推导路线**（proof sketch）:

ONS 算法在 $n$ 轮后的 regret 为 $O(\log n)$（Hazan, Agarwal & Kale, 2007）。

在 $H_1$ 下，bin $j^*$ 中的最优恒定赌注 $\lambda^* = \varepsilon / (p(1-p))$ 使得 $\log E_n^{(j^*)} \geq n \cdot \log(1 + \lambda^* \varepsilon) - O(\log n) \approx n \varepsilon^2 / (p(1-p)) - O(\log n)$。

令 $\log E_n^{(j^*)} \geq \log(K/\alpha)$，解得 $n = O(\log(K/\alpha) / \varepsilon^2)$。

**精确性讨论**: 下界和上界之间有 $\log K$ 的差距（来自 union bound）。若使用更紧的多重检验校正（如 e-process 的算术混合），上界可改进为 $O(\log(K/\alpha) / \varepsilon^2)$ 中的 $\log K$ 被 $\log K$ 替换为 $O(1)$，但代价是实现复杂度增加。实际中 $K \in \{4, 8\}$，$\log K$ 项可忽略。

### 5.6 解释与局限

**Theorem 1 的意义**: 虚警控制在任意停时均有效——部署者无需预先指定监控时长。这对生产环境至关重要，因为漂移发生时间未知。

**Theorem 2 的意义**: 支持全生命周期无限次重校准而不膨胀错误率。传统 Bonferroni 修正 $\alpha/m$ 在 $m$ 大时阈值爆炸；alpha-spending 用 $\alpha/m^2$ 实现了更温和的衰减（代价是可数无穷次检验的总消耗仍收敛到 $\alpha$）。

**Theorem 3 的意义**: 证明 CalibWatch 的检测延迟在信息论意义下不可改进。这是本文的独立理论贡献，将论文从"已知工具的新组合"提升到"包含不可改进性结果"的层次。

**局限**:
- 下界证明将问题简化为单 bin 检测，多 bin 的联合下界需更精细的论证
- 上界依赖 ONS regret bound 中的常数，实际常数可能较大
- 检测延迟以 bin $j^*$ 中的 labeled 样本数计量；总时间延迟还需乘以 $M \cdot K$（金丝雀采样间隔 × bin 数），在标签稀疏时可能显著
- 假设 A5 要求漂移后 miscalibration 持续存在；瞬态漂移（漂移后自行恢复）不在保证范围内

### 5.7 Open Proof Obligations

1. **Theorem 3 下界的完整证明**: 需将 Kaufmann et al. (2016) 的 lower bound 技术严格适配到 partition-calibration 的复合检验设定中（原始结果针对简单 vs 简单假设，此处需处理 composite null）
2. **ONS regret bound 到 e-process growth rate 的精确转换**: 需明确常数项及其对 $p$ 值范围的依赖
3. **多 bin 联合下界**: 当前下界基于单个最坏 bin，是否存在更紧的多 bin 联合下界是一个有趣但非必要的开放问题

---

## 6 实验方案设置

### 6.1 经验声明表

| 编号 | 声明 | 类型 | 强度 | 验证方式 |
|------|------|------|------|---------|
| C1 | LLM Judge 校准在 prompt/模型变化后确实显著漂移 | 建模假设 | 必要 | empirical |
| C2 | CalibWatch 虚警率 ≤ 名义水平 $\alpha$ | 理论后果 | 必要 | empirical |
| C3 | CalibWatch 检测延迟优于定期重校准和 CUSUM | 实际价值 | 必要 | empirical |
| C4 | CalibWatch 标签消耗低于定期重校准 | 实际价值 | 强支撑 | empirical |
| C5 | 检测延迟随 $\varepsilon$ 和 $\alpha$ 的缩放符合 $O(\log(1/\alpha)/\varepsilon^2)$ | 理论后果 | 强支撑 | empirical |
| C6 | Alpha-spending 重启在多次漂移事件后仍控制累积虚警 | 理论后果 | 必要 | empirical |
| C7 | 方法对超参数 $K$, $M$, $\alpha$ 的选择鲁棒 | 鲁棒性 | 可选 | empirical |

### 6.2 数据与协议

**主数据集**: MT-Bench（公开，80 道双轮问题，涵盖 8 类任务）

**Judge**: Llama-3-8B-Instruct（开源，单 GPU 可运行，结果完全可复现）

**漂移模拟**: 通过 system prompt perturbation 制造 5 个漂移事件——在评测流的特定位置切换 Judge 的 system prompt（如改变评分标准措辞、添加/删除约束），导致 Judge 输出分布变化。

**补充数据**: GPT-4 多版本序列（通过 API version pinning 获取不同版本的评分）

**校准数据**: 200 条初始人工标注用于拟合 isotonic regression

### 6.3 基线与指标

**基线**（所有基线使用相同标签预算以保证公平对比）:

| 基线 | 描述 |
|------|------|
| B0: 无监控 | 不检测漂移，基准线 |
| B1: 定期-50 | 每 50 个样本重新检查校准（固定频率） |
| B2: 定期-100 | 每 100 个样本重新检查校准 |
| B3: 定期-200 | 每 200 个样本重新检查校准 |
| B4: 滑动窗口 ECE | 维护最近 50 个 labeled 样本的 ECE，超阈值告警 |
| B5: CUSUM | 在校准残差上运行经典 CUSUM 检测 |

**指标**:

| 指标 | 定义 | 对应声明 |
|------|------|---------|
| 检测延迟（金丝雀） | 从漂移发生到检测的 labeled 样本数 | C3, C5 |
| 检测延迟（流） | 从漂移发生到检测的总样本数 | C3 |
| 总标签数 | 整个实验中消耗的人工标注数 | C4 |
| 虚警率 | 无漂移运行中的错误告警比例 | C2 |
| Post-drift ECE | 检测并重校准后的 ECE | C1 |
| Pre/Post ECE 差异 | 漂移前后 ECE 的变化量 | C1 |

### 6.4 主实验

#### Exp 1: Synthetic Controlled Drift（基础验证）

- **验证声明**: C2（虚警）+ C5（延迟缩放）
- **设计理由**: 在完全可控环境中，注入精确已知的 $\varepsilon$-miscalibration，直接验证理论预测
- **自变量**: $\varepsilon \in \{0.02, 0.05, 0.10, 0.20\}$，$\alpha \in \{0.01, 0.05, 0.10\}$
- **因变量**: 检测延迟（labeled 样本数），虚警率
- **控制变量**: $K = 4$，$M = 20$
- **数据源**: 合成校准分数 + 在指定时间点注入已知偏移
- **基线**: 理论预测曲线 $n^* = c \cdot \log(K/\alpha)/\varepsilon^2$
- **预期结果**: 延迟与理论曲线吻合；虚警率 ≤ $\alpha$
- **若结果偏弱**: ONS 收敛常数大，小 $\varepsilon$ 时实际延迟显著超过渐近预测

#### Exp 2: Prompt Perturbation Drift on Open-Source Judge（核心头条实验）

- **验证声明**: C1（漂移真实存在）+ C3（检测优于基线）+ C4（标签效率）
- **设计理由**: 最接近实际部署场景的可复现实验
- **自变量**: 5 个漂移事件（不同 prompt 变体），CalibWatch vs 6 个基线
- **因变量**: 检测延迟，总标签数，post-drift ECE
- **控制变量**: Llama-3-8B，MT-Bench，$K=4$，$M=20$，$\alpha=0.05$
- **数据源**: MT-Bench 评测流，每个 prompt variant 生成 ~2000 条评测
- **基线集**: B0-B5
- **预期结果**: CalibWatch 在所有 5 个漂移事件上均检测到漂移；延迟 < 定期-100；总标签 < 定期-50
- **若结果偏弱**: prompt perturbation 导致的校准偏移 < 0.05（$\varepsilon$ 太小），检测延迟过长——此时需考虑更剧烈的 prompt 变化或承认小漂移场景下方法的实际价值有限

#### Exp 3: GPT-4 Multi-Version Drift（补充头条实验）

- **验证声明**: C1（真实 API 漂移）+ C3
- **设计理由**: 验证方法在真实 API 漂移（非模拟）场景下的有效性
- **自变量**: GPT-4 版本序列（通过 version pinning）
- **因变量**: 检测延迟，ECE 轨迹
- **数据源**: MT-Bench 子集，每版本 ~1000 条评测
- **基线集**: B0, B2, B5
- **预期结果**: 检测到版本间的校准变化
- **若结果偏弱**: 版本间差异太微妙（$\varepsilon$ < 0.02）——如实报告，说明某些 API 更新对校准影响可忽略

### 6.5 诊断与机制实验

#### Exp 4: Multiple Drift Events with Alpha-Spending Restarts（机制验证）

- **验证声明**: C6
- **设计理由**: 直接测试 alpha-spending 无限重启机制
- **自变量**: 10 个顺序漂移事件（synthetic），$\alpha \in \{0.01, 0.05, 0.10\}$
- **因变量**: 累积虚警率，每次重启的检测延迟
- **预期结果**: 累积虚警 ≤ $\alpha$；后续重启延迟因阈值升高而增加
- **若结果偏弱**: 第 8-10 次重启因阈值过高而无法检测中等 $\varepsilon$ 的漂移——如实报告，讨论实际中应在多少次重启后重部署

### 6.6 消融实验

#### Exp 5: 超参数消融

- **验证声明**: C7
- **自变量**: $K \in \{2, 4, 8\}$，$M \in \{10, 20, 50\}$，$\alpha \in \{0.01, 0.05, 0.10\}$
- **因变量**: 检测延迟，虚警率，总标签数
- **设计**: 在 Exp 2 的主实验设置上变化单一超参数
- **预期结果**: $K$ 增大 → 检测更精细但延迟增加（union bound 更松）；$M$ 增大 → 标签更少但延迟更长；$\alpha$ 增大 → 延迟减少但虚警增多

### 6.7 压力测试

#### Exp 6: No-Drift Stress Test（否证性实验）

- **验证声明**: C2（可否证中心叙事）
- **设计理由**: 如果 CalibWatch 在无漂移时频繁虚警，整个方法失效
- **自变量**: 长稳定流（10000 个样本），$\alpha \in \{0.01, 0.05, 0.10\}$，100 次独立运行
- **因变量**: 虚警次数
- **预期结果**: 虚警比例 ≤ $\alpha$
- **若失败**: e-process 构造有根本问题（应不会发生，因 Theorem 1 保证成立）

### 6.8 MVP 集与依赖顺序

**依赖图**:

```
Exp 1 (synthetic, 理论验证) ──┐
                               ├── Exp 2 (prompt drift, 头条) ── Exp 5 (消融)
Exp 6 (无漂移, 虚警验证) ─────┘         │
                                        Exp 4 (重启机制)
                                        │
                                   Exp 3 (GPT 版本, 补充)
```

**MVP 集**（论文最小自洽实验集）: Exp 1 + Exp 2 + Exp 4 + Exp 6

**延后实验**: Exp 3（需 API 费用，依赖版本可用性）、Exp 5（消融，可在 revision 时补充）

### 6.9 资源预算

| 实验 | Prompts | GPU | 人工标注 | 预估时间 | API 费用 |
|------|---------|-----|---------|---------|---------|
| Exp 1 (synthetic) | 0 | 0 | 0 | 10 min | $0 |
| Exp 2 (prompt drift) | ~50K | 1× A100 | 200 初始 + ~500 金丝雀 | 4-6 h | $0 |
| Exp 3 (GPT 版本) | ~10K | 0 | 200 初始 + ~200 金丝雀 | 2 h | ~$50 |
| Exp 4 (重启) | 0 | 0 | 0 | 10 min | $0 |
| Exp 5 (消融) | ~30K | 1× A100 | 复用 Exp 2 | 3-4 h | $0 |
| Exp 6 (无漂移) | ~10K | 1× A100 | 200 初始 + ~100 金丝雀 | 1-2 h | $0 |
| **MVP 合计** | **~60K** | **1 GPU** | **~900** | **~8 h** | **$0** |
| **全部合计** | **~100K** | **1 GPU** | **~1200** | **~14 h** | **~$50** |

所有资源均在默认限制内（≤100K prompts，≤1 GPU，标注量 ~1200 条可行）。

### 6.10 预期图表

| 编号 | 内容 | 来源实验 | 位置 |
|------|------|---------|------|
| Figure 1 | E-process 轨迹图：$E_t$ 随时间变化，标注 5 个漂移事件和检测时间点 | Exp 2 | 正文 |
| Figure 2 | 检测延迟 vs $\varepsilon$ 散点图，叠加理论曲线 $c \cdot \log(K/\alpha)/\varepsilon^2$ | Exp 1 | 正文 |
| Figure 3 | 累积虚警率随重启次数变化，叠加 $\alpha$ 理论上界 | Exp 4 | 正文 |
| Figure 4 | 超参数消融热力图：$(K, M)$ 组合下的延迟和标签成本 | Exp 5 | 正文/附录 |
| Table 1 | 头条对比表：CalibWatch vs 所有基线的检测延迟和标签效率 | Exp 2 | 正文 |
| Table 2 | 各漂移事件的 Pre/Post ECE 和检测延迟 | Exp 2 | 正文 |
| Table 3 | 无漂移虚警率（100 次运行） | Exp 6 | 附录 |
| Figure 5 | GPT-4 版本漂移检测时间线（若 Exp 3 有效） | Exp 3 | 正文/附录 |
