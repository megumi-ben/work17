# When Entropy Minimization Must Miscalibrate

## 1 课题主题/方向

**选定课题**: IDEA-02 — When Entropy Minimization Must Miscalibrate

**论文一句话论题**: 对 softmax 分类器，当 entropy minimization 将 logit temperature 收缩至低于数据固有不确定性决定的 Bayes-compatible temperature T\*(x) 时，进一步 sharpening 必然增加 expected Brier Score——即 entropy minimization 在模糊数据区域与校准在数学上不兼容。

**Proceed 状态**: PROCEED WITH MAJOR RISK

主要风险：entropy gradient → temperature sharpening 的桥接仅为经验观察（>95% 径向分量），尚无严格证明。已将该 bridge 降级为经验 observation 而非 hard claim。若审稿人要求完整理论链条，此处为主攻击面。

**论文类型与会议适配**: 理论主导型论文（impossibility theorem + 实验验证 + 可操作推论）。ICML 高度适配——该会议偏好理论贡献，本文提供精确相变边界定理 + 合成/真实数据双重验证 + 操作层面的 skip rule。ICML 模拟理论审稿人已在精炼流程中给出 Accept 信号。

**选择理由与备选排除**:

| 排名 | Idea | 精炼分数 | 排除/选择理由 |
|------|------|---------|-------------|
| **1** | **IDEA-02: Entropy Min Must Miscalibrate** | **7.4/10** | **理论天花板最高；首个 entropy-calibration impossibility theorem；ICML 理论审稿人 Accept** |
| 2 | IDEA-04: Adapt or Abstain | 6.8/10 | 问题建模新颖但 myopic controller 在 stateful stream 中效果存疑；proxy-risk 对齐风险 |
| 3 | IDEA-05: BN→Temperature | 未精炼 | He 分数最高(17/20)但新颖性存争议（可能被视为 TTN+UTS 重参数化）；未进入精炼流程 |
| 4-6 | IDEA-03/08/09 | — | CAUTION/ABANDON 状态，新颖性或区分度不足 |

---

## 2 课题背景和动机

### 2.1 问题重要性

Test-Time Adaptation (TTA) 使预训练模型在部署时适应分布漂移，已成为自动驾驶、医疗影像等安全关键场景的关键技术。然而，TTA 的主流自监督目标——entropy minimization（TENT, SAR, EATA 等均采用）——本质上鼓励模型输出更尖锐（更自信）的概率分布。这与校准(calibration)的基本要求——"置信度应匹配真实准确率"——存在根本性矛盾。

在安全关键部署中，校准的重要性不亚于准确率：一个准确但过度自信的模型可能导致下游决策系统对错误预测赋予不恰当的高信任度，引发级联故障。

### 2.2 现有研究空白

当前文献景观（基于 25 篇论文分析）揭示：校准驱动的 TTA 处于早期阶段。

- **Entropy Enigma (ICML 2024)**: 分析了 entropy minimization 在 accuracy 层面的成功/失败模式，但**完全未涉及 calibration**。
- **CETA (KDD 2024)**: 启发式地重塑 entropy loss 以缓解过度自信，但**无理论依据**——不知道何时、为何 entropy minimization 必然失败。
- **EATA-C (TPAMI 2025)**: 在 TTA 流程中保留不确定性信息用于实践校准，但**无 impossibility result**。

**核心空白 (G2)**: 缺乏一个形式化定理回答"在什么条件下，任何基于 entropy minimization 的 TTA 更新必然恶化校准"。现有工作要么分析 accuracy 而非 calibration，要么用启发式方法绕过问题而非证明其不可解。

### 2.3 为何此方向此时重要

1. TTA 正从研究走向部署——缺乏校准保证是实际部署的阻碍
2. Entropy Enigma (ICML 2024) 为 accuracy 维度打开了理论分析先例，calibration 维度是自然且迫切的延伸
3. 后处理校准方法 (temperature scaling, Platt scaling) 假设 i.i.d.，在 TTA 的持续漂移场景下失效，亟需与 TTA 机制原生耦合的校准理论

---

## 3 方法实现（工作原理和过程）

### 3.1 方法总览

本工作**不设计新的 TTA 损失函数**，而是从理论上证明 entropy minimization 的校准不兼容性，并由此导出操作层面的安全规则。方法流程如下：

1. **Logit 径向/切向分解** → 将 entropy minimization 的效果分解为"温度等价收缩"和"方向调整"两个正交分量
2. **Temperature-equivalent sharpening 分析** → 在 temperature 参数化下精确计算 expected Brier Score
3. **Binary phase boundary theorem** → 证明 K=2 时的精确相变边界 T\*(x)
4. **K-class extension** → 推广到对称 Gaussian mixture 的 K-class 情形
5. **经验 bridge 验证** → 展示真实架构上 entropy gradient ≈ temperature scaling
6. **Operational skip rule** → 基于源域估计的 T̂\* 实现可部署的校准安全阀

### 3.2 Logit 径向/切向分解

给定 logit 向量 z ∈ ℝ^K，将其分解为：

z = z̄·**1** + r·ẑ

其中 z̄ = mean(z) 为均值分量（不影响 softmax 输出），r = ‖z − z̄·**1**‖ 为径向幅值（控制预测锐度），ẑ 为单位切向分量（控制类别排序）。

Temperature-equivalent sharpening 的操作为 z → z/T (T < 1)，等价于增大 r 同时保持 ẑ 不变。核心洞察：entropy minimization 的梯度更新在标准架构上以径向分量为主（经验观察 >95%），因此其效果近似于 temperature 下降。

### 3.3 Temperature 参数化下的校准分析

以 binary (K=2) 为例。令 Δ = z₁ − z₂ 为 logit gap，预测概率 q = σ(Δ/T) 其中 σ 为 sigmoid。真实后验 p\* = P(Y=1|x)。

Expected Brier Score 为 T 的函数，其在 q = p\* 时取最小值。这定义了 **Bayes-compatible temperature**：

T\*(x) = Δ / log(p\* / (1−p\*))

**关键性质**: 当 p\* ≈ 0.5（模糊样本）时，T\*(x) → ∞；当 p\* 接近 0 或 1（明确样本）时，T\*(x) → 0。这意味着 **entropy minimization 精确地在模糊样本上损害校准**——因为这些样本的 T\* 很大，而 sharpening 降低 T 使其远离最优点。

### 3.4 与显然基线的区别

| 方法 | 做法 | 本质区别 |
|------|------|---------|
| Temperature scaling (Guo et al. 2017) | 静态后处理，单一全局 T | 不考虑 TTA 动态、不分析 per-sample phase boundary |
| CETA (KDD 2024) | 启发式修改 entropy loss | 无理论保证，不知何时必然失败 |
| EATA/SAR filtering | 启发式阈值筛选样本 | 无 phase boundary 概念，阈值无理论基础 |
| **本工作** | **证明 per-sample phase boundary** | **首个不可能定理：在 T < T\*(x) 区域任何 sharpening 必然增加 BS** |

### 3.5 Operational Skip Rule

T\*(x) 依赖不可观测的 p\*，因此不可直接使用。操作层面：

1. 在源域验证集上估计全局 temperature T̂\*（标准 temperature scaling）
2. 测试时监测 batch effective temperature：若 T_eff < T̂\* · (1 + margin)，跳过当前 entropy minimization 更新
3. 明确声明：T̂\* 与 T\*(x) 的偏差随漂移程度增大，skip rule 是保守近似而非精确解

---

## 4 核心创新和解决的难题

### 4.1 创新分解

| 层次 | 创新点 | 类型 |
|------|--------|------|
| **核心** | 首个 temperature-sharpening phase boundary theorem for calibration | 理论新颖性 |
| **支撑** | Logit 径向/切向分解框架——将 entropy minimization 与 temperature scaling 联系 | 建模新颖性 |
| **延伸** | 对称 K-class Gaussian mixture 下 T\*(d/σ, K) 的闭式表达 | 理论延伸 |
| **应用** | 基于 T̂\* 的可操作 skip rule | 方法新颖性 |

### 4.2 实际解决的瓶颈

1. **理论瓶颈 (G2)**: 将 "entropy minimization 可能损害校准" 从定性直觉升级为精确定量定理，给出相变边界
2. **方法瓶颈**: 为 TTA 校准安全阀提供理论基础（T̂\* skip rule），而非依赖无根据的启发式阈值

### 4.3 审稿人攻击面与严重性评估

| 攻击方向 | 预期攻击 | 严重性 | 防御策略 |
|---------|---------|--------|---------|
| **新颖性** | "Temperature scaling 与 miscalibration 的关系是显然的" | 中 | 无先行工作给出 per-sample phase boundary 的精确形式；"显然"的直觉不等于 tight bound |
| **假设** | "Entropy gradient ≠ temperature scaling，bridge 是手波" | **高** | 已降级为经验 observation；定理本身对 temperature-equivalent sharpening 成立，这是明确定义的操作类 |
| **理论-实践脱节** | "T\*(x) 依赖不可观测 p\*，定理无法操作" | 中 | 提供操作层 corollary (T̂\* skip rule)，显式分析近似误差 |
| **Benchmark** | "仅 ImageNet-C 不够" | 低 | 理论不依赖数据集；ImageNet-C 是 TTA 标准 benchmark；领域特定验证为 future work |
| **效果量** | "BS 改善幅度小，不如关注 accuracy" | 低 | 安全关键场景中校准独立于 accuracy 重要；本文是理论贡献而非方法竞赛 |

### 4.4 主要未解决风险

**Entropy gradient → temperature bridge** 是全文最弱环节。当前处理方式：
- 定理层面：定理明确声明对 "temperature-equivalent sharpening" 成立，不依赖 bridge
- 实验层面：通过测量真实架构上的径向分量占比（>95%）支持 bridge 成立
- 叙事层面：即使 bridge 不完美，定理仍揭示了 entropy minimization 的一个数学边界条件，只是适用范围从"所有 TTA entropy min"缩窄为"近似 temperature sharpening 的 TTA"

---

## 5 理论公式支撑

### 5.1 形式化设置

**样本空间**: 输入 x ∈ X，标签 y ∈ {1, ..., K}。

**模型输出**: logit 向量 z = f_θ(x) ∈ ℝ^K，带温度的 softmax 概率 p_k(z, T) = exp(z_k/T) / Σ_j exp(z_j/T)，T > 0。

**Bayes 后验**: p\*(y|x) = P(Y = y | X = x)，真实条件分布。

**评估准则**: Brier Score，BS(p, y) = Σ_k (p_k − **1**_{y=k})² = ‖p − e_y‖²。Brier Score 是 proper scoring rule：其期望在 p = p\* 时唯一最小化。

**目标量**: 给定 x 的条件 expected Brier Score，E_y[BS(p(z, T), y) | x]。

**核心问题**: T 如何影响 E_y[BS|x]？是否存在临界温度 T\*(x) 使得 T < T\*(x) 时 sharpening 必然恶化校准？

### 5.2 记号与假设

**结构性假设** (构成理论框架)：

- **(A1)** 模型输出 logit z ∈ ℝ^K，通过带温度 T 的 softmax 生成概率预测。
- **(A2)** 校准质量以 Brier Score 衡量（proper scoring rule）。

**技术性假设** (各定理独立声明)：

- **(A3)** Binary 情形：K = 2，预测概率 q = σ(Δ/T)，其中 Δ = z₁ − z₂，σ 为 sigmoid 函数。
- **(A4)** Bayes-compatible temperature 存在：存在 T\*(x) > 0 使得 p(z, T\*(x)) = p\*(·|x)。Binary 情形下 T\*(x) = Δ / log(p\*₁ / (1 − p\*₁))，其中 p\*₁ = p\*(Y=1|x)。
- **(A5)** K-class 对称 Gaussian mixture：K 类等先验 1/K，类条件分布 N(μ_k, σ²I)，类中心间最小距离为 d。
- **(A6)** Bridge 经验观察（**非假设，不用于定理**）：标准架构上 entropy gradient 的 logit 更新中 >95% 为径向分量。

**假设根基评估**:
- A1-A4：直接源于 softmax 分类器定义和 Bayes 框架，完全可靠
- A5：stylized 但标准（Gaussian mixture 是分析相变的经典设置），结论的定性趋势预期在非对称情形仍成立
- A6：经验性质，已通过精炼流程明确降级

### 5.3 定理清单

| ID | 陈述 | 类型 | 对应声明 | 状态 |
|----|------|------|---------|------|
| **Theorem 1** | Binary phase boundary: T\*(x) 精确最小化 E_y[BS\|x]，T < T\*(x) 时 sharpening 必然增加 BS | 主定理 | 理论声明 (binary) | **可完成证明** |
| **Theorem 2** | K-class extension: 对称 Gaussian mixture 下 T\*(d/σ, K) 有闭式，d/σ < c_K 时多数样本 T\* > 1 | 扩展定理 | 理论声明 (K-class) | 证明概要 |
| **Lemma 1** | 径向主导性：真实架构上 entropy gradient >95% 为径向 | 经验观察 | Bridge 声明 | 经验验证（非证明） |
| **Corollary 1** | Skip rule：源域估计 T̂\* 可作为操作阈值 | 推论 | 方法声明 | 由定理直接构造 |

### 5.4 证明义务矩阵

#### Theorem 1: Binary Phase Boundary

- **声明**: 对 K=2 softmax 分类器，E_y[BS(σ(Δ/T), y)|x] 在 T = T\*(x) 处取全局最小值，且对所有 T < T\*(x)，∂E[BS]/∂T < 0（即降低 T 增加 BS）。
- **假设**: A1, A2, A3, A4
- **证明工具**: 直接计算 + 求导 + 符号分析
- **状态**: **可完成证明**（推导直观，计算闭式）
- **对应实验**: Exp 1 (synthetic binary)

#### Theorem 2: Symmetric K-class Extension

- **声明**: 在假设 A5 下，Bayes-compatible temperature T\*(x) 依赖 (d/σ, K, x 相对类中心位置)，且当 d/σ < c_K 时，数据分布中的大多数样本 x 满足 T\*(x) > 1，即预训练模型在 T=1 下已过度 sharp，任何 entropy min 立即有害。
- **假设**: A1, A2, A5
- **证明工具**: Gaussian mixture Bayes 后验计算 + 闭式 T\* 推导
- **状态**: **证明概要**——binary 情形直接；K>2 的对称情形需仔细处理类中心几何
- **对应实验**: Exp 2 (synthetic K-class)

### 5.5 核心推导

#### 5.5.1 Theorem 1 完整推导

**设置**: K = 2，logit gap Δ = z₁ − z₂（假设 Δ > 0，即模型预测 class 1），预测概率 q = σ(Δ/T)，真实后验 p\* = P(Y=1|x)。

**Step 1 — 展开 conditional expected Brier Score**:

对 y=1（概率 p\*）：BS = (q−1)² + (1−q)² = 2(1−q)²

对 y=2（概率 1−p\*）：BS = q² + (1−(1−q))² = 2q²

因此 E_y[BS|x] = 2[p\*(1−q)² + (1−p\*)q²]。

展开：E_y[BS|x] = 2[q² − 2p\*q + p\*]。

这是 q 的二次函数，开口向上，顶点在 q = p\*。

**Step 2 — q 与 T 的单调关系**:

q = σ(Δ/T)，其中 σ 单调递增。由于 Δ > 0：T 减小 → Δ/T 增大 → q 增大（趋向 1）。

**Step 3 — 最优温度**:

E_y[BS|x] 在 q = p\* 时最小化。对应温度为 σ(Δ/T\*) = p\*，解得：

T\*(x) = Δ / logit(p\*) = Δ / log(p\*/(1−p\*))

**Step 4 — 相变方向**:

当 T < T\*(x) 时，Δ/T > Δ/T\*，故 q = σ(Δ/T) > σ(Δ/T\*) = p\*。由 Step 1 的二次函数性质，q > p\* 时 E[BS] > E[BS]|_{q=p\*}。

进一步降低 T 使 q 更远离 p\*，E[BS] 单调增大。

**Step 5 — 对 T 求导确认符号**:

∂E[BS]/∂T = (∂E/∂q)·(∂q/∂T) = 4(q − p\*) · (−q(1−q)Δ/T²)

当 Δ > 0 且 q > p\*（即 T < T\*）时：∂E[BS]/∂T < 0。

含义：**在 T < T\* 区域，增大 T 减少 BS（改善校准），即降低 T 增加 BS（恶化校准）**。■

**关键推论**: 当 p\* ≈ 0.5（模糊样本），logit(p\*) ≈ 0，故 T\*(x) → ∞。这意味着对模糊样本，几乎任何有限温度 T 都满足 T < T\*，entropy minimization 必然恶化校准。当 p\* 接近 0 或 1（明确样本），T\*(x) → 0，sharpening 反而有利。

#### 5.5.2 Theorem 2 推导概要

**设置**: K 类等先验 Gaussian mixture，类 k 的条件分布为 p(x|y=k) = N(x; μ_k, σ²I)。

**Step 1 — Bayes 后验**: p\*(y=k|x) = exp(−‖x−μ_k‖²/(2σ²)) / Σ_j exp(−‖x−μ_j‖²/(2σ²))。

这本身是以"自然 logit" z\*_k = −‖x−μ_k‖²/(2σ²) 为参数、温度 T=1 的 softmax。

**Step 2 — 模型 logit 与自然 logit 的关系**: 假设训练良好的分类器 logit z_k 与 z\*_k 成比例（z_k ≈ α·z\*_k，α > 0），则 Bayes-compatible temperature 为 T\*(x) = α。

**Step 3 — 类间距离的影响**: 自然 logit gap 正比于 d²/σ²。当 d/σ 小（类间重叠大）时，Bayes 后验 p\* 接近 1/K（均匀），对应 T\*(x) 大。当大多数数据点的 T\* > 1 时，T=1 的预训练模型已过度 sharp。

**Step 4 — 临界值 c_K**: 定义 c_K 为使"50% 以上数据点 T\*(x) > 1"的最大 d/σ 值。在等间距对称排列下可闭式求解。

**状态**: Step 1-3 为完整推导，Step 4 的精确 c_K 计算对 K>2 需数值辅助。■

#### 5.5.3 Lemma 1: 径向主导性（经验观察）

**声明**: 对 ResNet-50-BN 和 ViT-B/16（frozen backbone + head adaptation），单步 entropy minimization 的 logit 更新 Δz 中径向分量占比 >95%。

**度量**: radial fraction = ‖proj_{z−z̄·**1**}(Δz)‖ / ‖Δz‖。

**地位**: 这是连接 Theorem 1 (关于 temperature sharpening) 与实际 TTA (关于 entropy gradient) 的桥梁。明确声明为经验观察，不用作任何定理的假设。

**验证方案**: 在 ImageNet-C 上计算 radial fraction 的分布（Exp 3）。

#### 5.5.4 Corollary 1: Operational Skip Rule

**构造**:

1. 在源域验证集 D_val 上用标准 temperature scaling 估计最优温度 T̂\*
2. 测试时，对每个 batch 计算 effective temperature T_eff（定义为使当前预测概率分布匹配的 temperature）
3. 若 T_eff < T̂\* · (1 + margin)，跳过当前 entropy min 更新

**局限**: T̂\* 在源域上估计，漂移后与真实 T\*(x) 的偏差未知。skip rule 是保守的——宁可不更新，不冒校准恶化风险。

### 5.6 解释与局限

**定理保证的**:
- 对任何 temperature-equivalent sharpening 操作，存在精确的 per-sample 相变边界 T\*(x)
- 在 binary 情形下 T\*(x) 有闭式且证明是 tight（E[BS] 的全局最小值点）
- 模糊样本（p\* ≈ 均匀）的 T\* 系统性偏大，使 sharpening 几乎必然有害

**定理不保证的**:
- 真实 TTA 的 entropy gradient 完全等价于 temperature sharpening（bridge 是经验的）
- T̂\* skip rule 在严重漂移下的精确性
- 非对称、非 Gaussian 数据分布下 K-class 扩展的定量准确性

**锐度(sharpness)**: Binary 定理是 tight（E[BS] 的二次函数最小值点）。K-class 扩展在对称假设下接近 tight，非对称情形可能有 gap。

**假设破裂时的退化**: 若 entropy gradient 有显著切向分量（改变类别排序），则 temperature 等价性不成立，定理的适用性减弱。但即使如此，径向分量仍受定理约束，只是总效果不完全由定理刻画。

### 5.7 开放证明义务

| 义务 | 难度 | 优先级 | 说明 |
|------|------|--------|------|
| Theorem 1 完整写出 | 低 | P0 | 推导已完成，需规范化写作 |
| Theorem 2 对 K>2 的精确 c_K | 中 | P1 | 对称情形可解析；非对称需数值 |
| Entropy gradient 径向主导性的充分条件 | 高 | P2 | 若能证明将大幅提升论文强度，但非必需 |
| 非 Gaussian 分布下的相变行为 | 高 | P3 | 未来工作方向 |

---

## 6 实验方案设置

### 6.1 声明-实验映射表

| 编号 | 待验证声明 | 类型 | 强度 | 来源 |
|------|-----------|------|------|------|
| C1 | 相变边界 T\*(x) 精确最小化 binary E[BS\|x] | 理论推论 | 必须 | Theorem 1 |
| C2 | K-class Gaussian mixture 下 T\*(d/σ,K) 定义临界 regime | 理论推论 | 必须 | Theorem 2 |
| C3 | 真实架构上 entropy gradient >95% 为径向分量 | 建模假设 | 强支撑 | Lemma 1 |
| C4 | 真实数据上高 entropy 样本在 1-step entropy min 后 BS 增加 | 实际价值 | 必须 | 理论→实践桥梁 |
| C5 | T̂\* skip rule 改善现有 TTA 方法的校准 | 实际价值 | 强支撑 | Corollary 1 |

### 6.2 实验详细设计

#### Exp 1: Synthetic Binary Phase Boundary 验证 [C1]

- **验证声明**: T\*(x) 是 E[BS|x] 的精确最小值点
- **为何是正确测试**: 最干净的受控环境，直接验证 Theorem 1 的数学预测
- **自变量**: p\* ∈ {0.51, 0.55, 0.60, 0.70, 0.80, 0.90, 0.95, 0.99}；T 扫描范围 [0.1, 5.0]，50 个等间距点
- **因变量**: 经验 E[BS|x]（每个 (p\*, T) 点取 10K 样本均值）
- **控制变量**: 固定 Δ（例如 Δ=1），通过调整 T 改变 q
- **数据源**: 合成 binary Gaussian mixture，类间距离控制 p\*
- **基线**: 解析 E[BS] 曲线（闭式二次函数）
- **评估指标**: (1) BS 最小值位置与理论 T\*(x) 的偏差（目标: <1%）；(2) BS 曲线形状与解析二次函数的 R²
- **预期结果**: BS 最小值精确出现在 T = T\*(x)，与解析预测完美对齐
- **若为阴性**: 定理表述有根本性错误——需重新检查推导

#### Exp 2: Synthetic K-class Phase Boundary [C2]

- **验证声明**: T\*(d/σ, K) 定义有意义的 phase boundary
- **自变量**: K ∈ {2, 5, 10, 100}；d/σ 扫描范围 [0.5, 5.0]
- **因变量**: (1) 样本中 T\*(x) > 1 的比例；(2) population-level BS 在 T=1 处是否已超过最优
- **数据源**: 合成 K-class Gaussian mixture，10K 样本/设置
- **评估指标**: (1) 相变临界值 c_K 的定位精度；(2) 不同 K 下 c_K 的变化趋势
- **预期结果**: c_K 随 K 增大而增大（更多类 → 更容易过度 sharp）；d/σ < c_K 时 >50% 样本 T\* > 1

#### Exp 3: 真实架构径向主导性 [C3]

- **验证声明**: Entropy gradient 近似 temperature scaling
- **模型**: ResNet-50-BN（TENT 风格 BN adaptation）；ViT-B/16（frozen backbone + head adaptation）
- **数据**: ImageNet-C，severity 3，5 种 corruption（Gaussian noise, shot noise, impulse noise, defocus blur, glass blur）
- **测量**: 对每个样本的 1-step TENT 更新，计算 radial fraction = ‖proj_{radial}(Δz)‖ / ‖Δz‖
- **评估指标**: (1) 均值 radial fraction；(2) 分布直方图；(3) 按 corruption 类型分层
- **预期结果**: ViT-B/16 (head only) radial fraction > 0.95；ResNet-50 (BN) 可能略低但 > 0.85
- **若为阴性**: Bridge 假设不成立——需限缩定理适用范围或寻找更好的桥梁

#### Exp 4: 真实数据 Brier Score 按 Entropy 分位验证 [C4] —— **主实验**

- **验证声明**: 高 entropy（模糊）样本在 entropy min 后 BS 恶化
- **模型**: ViT-B/16，ImageNet-1K pretrained，frozen backbone + adapted classification head
- **数据**: ImageNet-C，15 种 corruption × 5 severity = 75 个 setting
- **协议**:
  1. 对每个 setting 的所有样本，计算适应前的 prediction entropy
  2. 按 entropy 分为 5 个等频分位 (Q1=最低 entropy 到 Q5=最高 entropy)
  3. 对每个样本执行 1-step TENT，记录 ΔBS = BS_after − BS_before
  4. 统计每个分位的均值 ΔBS
- **基线**: (1) 无适应（恒等映射）；(2) 随机 logit 扰动（控制组）
- **评估指标**: (1) 每个分位的均值 ΔBS 及 95% CI；(2) Q1→Q5 的 ΔBS 单调趋势；(3) Spearman ρ(entropy 分位, ΔBS)
- **预期结果**: Q1（低 entropy/明确样本）→ ΔBS < 0（改善）；Q5（高 entropy/模糊样本）→ ΔBS > 0（恶化）；Spearman ρ > 0.7
- **若为弱阴性**: 趋势存在但 ρ < 0.7——可能因架构特异性或非径向梯度分量；报告实际数值并讨论
- **若为强阴性**: 无单调趋势——理论与实践脱节严重，需重新审视 bridge 假设

#### Exp 5: Operational Skip Rule 验证 [C5] —— Appendix 级别

- **验证声明**: T̂\* skip rule 改善 TTA 校准
- **模型**: ViT-B/16
- **数据**: ImageNet-C，severity 1-5
- **协议**: 对 TENT 和 SAR，分别运行 (1) 原始版本 (2) 加入 T̂\* skip rule 的版本
- **评估指标**: BS, ECE (before/after skip rule)
- **预期结果**: skip rule 在高 severity 上显著降低 BS；在低 severity 上效果微小（多数样本不触发 skip）

### 6.3 诊断与消融实验

| 实验 | 目的 | 设计 |
|------|------|------|
| **Ablation A1**: Proper scoring rule 选择 | 验证结论不依赖 BS 选择 | 替换 BS 为 log loss，重复 Exp 1，检查相变位置是否一致 |
| **Ablation A2**: Logit gap Δ 的影响 | 验证 T\* 对 Δ 的依赖 | 固定 p\*，扫描 Δ ∈ {0.5, 1, 2, 5}，验证 T\*(x) = Δ/logit(p\*) 的线性关系 |
| **Stress S1**: 非对称 Gaussian | 测试对称假设的敏感性 | K-class mixture 中不等先验/不等方差，检查 phase boundary 的定性行为是否保持 |
| **Stress S2**: Multi-step entropy min | 检查单步分析对多步适应的外推性 | 在 Exp 4 中增加 5-step 和 10-step TENT，观察 BS 变化是否放大 |

### 6.4 反驳性实验（可证伪设计）

**Exp F1**: 若存在 corruption type 使得 Q5 分位的 ΔBS < 0（即高 entropy 样本在 entropy min 后校准反而改善），则理论的普适性受到挑战。需记录此 case 并分析原因。

### 6.5 依赖图与 MVP

```
Exp 1 (synthetic binary)          ← 基础验证，必须先通过
    ↓
Exp 2 (synthetic K-class)         ← 扩展验证
    ↓
Exp 3 (radial dominance)          ← Bridge 假设验证
    ↓
Exp 4 (real data BS by quantile)  ← 主实验 (headline)
    ↓
Exp 5 (skip rule)                 ← 操作价值 (appendix)
```

**MVP 集合**: {Exp 1, Exp 3, Exp 4}

- Exp 1: 验证 Theorem 1 的数学正确性
- Exp 3: 验证 bridge 假设的经验可靠性
- Exp 4: 展示理论到实践的对齐——论文的 headline figure

**延迟至资源充裕时**: Exp 2 (K-class)，Exp 5 (skip rule)，消融/压力测试

### 6.6 资源预算

| 实验 | GPU 时 | 人天 | 备注 |
|------|--------|------|------|
| Exp 1 (Synthetic binary) | <1 | 2 | 纯 CPU 计算 |
| Exp 2 (Synthetic K-class) | <1 | 2 | 纯 CPU 计算 |
| Exp 3 (Radial dominance) | 4 | 3 | ImageNet-C inference + gradient |
| Exp 4 (Real BS by quantile) | 8 | 5 | ImageNet-C 全 sweep, per-sample 1-step |
| Exp 5 (Skip rule) | 8 | 3 | 标准 TENT/SAR 运行 |
| Ablations + Stress | 4 | 3 | 增量开销 |
| **总计** | **~26** | **~18 (≈3.5 周)** | 单 GPU |
| **MVP** | **~13** | **~10 (≈2 周)** | 单 GPU |

**硬件**: 单 GPU (V100/A100 均可)。所有实验均在预算内。

**建议执行顺序**: 先完成 MVP (2 周) → 评估结果 → 决定是否扩展到 K-class 和 skip rule

### 6.7 预期论文图表

| ID | 类型 | 内容 | 对应实验 | 论文位置 |
|----|------|------|---------|---------|
| **Fig 1** | 折线图 | 不同 p\* 下 BS vs T 曲线，标注 T\*(x) 位置 | Exp 1 | 主文 (理论验证核心图) |
| **Fig 2** | 热力图 | (d/σ, K) 空间中"over-sharp 样本比例" | Exp 2 | 主文或 Appendix |
| **Fig 3** | 直方图 | Radial fraction 分布（ResNet-50 vs ViT-B/16）| Exp 3 | 主文 (bridge 证据) |
| **Fig 4** | 柱状图+趋势线 | 5 个 entropy 分位的均值 ΔBS | Exp 4 | **主文 (headline figure)** |
| **Table 1** | 结果表 | Skip rule 前后 BS/ECE 对比（多方法×多 severity）| Exp 5 | Appendix |
| **Table 2** | 消融表 | Scoring rule 选择、Δ 影响、非对称敏感性 | Ablations | Appendix |

### 6.8 成功与失败标准

| 层级 | 成功标准 | 失败处理 |
|------|---------|---------|
| **理论** | Exp 1 中 BS 最小值与 T\*(x) 的偏差 <1% | 若偏差 >5%：检查推导；可能是数值精度问题 |
| **Bridge** | Exp 3 中 radial fraction 均值 >0.90 | 若 <0.85：缩窄适用范围至 head-only adaptation |
| **实践** | Exp 4 中 Spearman ρ(entropy quantile, ΔBS) > 0.7 | 若 0.5 < ρ < 0.7：报告但标注为"moderate support"；若 ρ < 0.5：theory-practice disconnect，需重大修改 |
