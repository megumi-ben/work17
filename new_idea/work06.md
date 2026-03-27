# Minimax Proxy Certificates for Machine Unlearning

## 1 课题主题/方向

**选定课题**: IDEA-09 — Minimax Proxy Certificates for Machine Unlearning

**论文一句话论题**: 有限查询黑盒遗忘验证在 minimax 意义下存在信息论下界——任意 Q-query adaptive 验证者的检测优势至多 O(√(mQ/p))——而 LoRA adapter-space Fisher subspace discrepancy 作为受限白盒统计量可突破此下界，以多项式成本提供遗忘质量的可计算最小证书。

**Proceed 状态**: PROCEED WITH MAJOR RISK

主要风险：(1) Shallow masking family 的定义范围——太窄则 impossibility 平凡，太宽则构造不成立；(2) Fisher witness 的充分性证明需严格信息几何论证，当前为 proof sketch；(3) 定理维度参数（mQ vs p）在标量/向量输出场景间的统一表述需最后打磨（精炼报告 Method Specificity 评分 6/10 的主因）。

**论文类型与会议适配**: 理论主导型论文（impossibility theorem + constructive certificate + 实证验证）。ICML 高度适配——精炼流程中 ICML 理论审稿人给出 Strong Accept；impossibility + construction 双结果的论文结构是 ICML 理论贡献的经典范式。精炼后评分 7.9/10，裁决 REVISE (接近 READY)。

**选择理由与备选排除**:

| 排名 | Idea | 精炼分数 | 筛选 Venue 分 | 排除/选择理由 |
|------|------|---------|-------------|-------------|
| **1** | **IDEA-09: Minimax Proxy Certificates** | **7.9/10** | **8.0** | **唯一提供理论壁垒的 idea；ICML 理论审稿人 Strong Accept；同时给出 impossibility + constructive result** |
| 2 | IDEA-06: The Metric Jury | 7.9/10 | 6.7 | 同分但 venue 分较低；主要为实证贡献，spotlight 潜力弱于理论突破；列为 BACKUP |
| ❌ | IDEA-04: Counterfactual Basin Stability | ABANDON | 2.7 | 与 benign relearning attack 文献重叠 80-90%（Hu et al. ICLR'25, Fan et al. ICML'25, Yoon et al. ICLR'26） |
| ❌ | IDEA-08: Fisher Residuals | 未精炼 | 3.3 | ICML 审稿人一致认为新意不足（Fisher 工具箱直接迁移） |
| ❌ | IDEA-07: Stage-Resolved Diagnostics | 未精炼 | 4.0 | 阶段子空间可识别性不足，三位审稿人 Weak Reject |
| ❌ | IDEA-01: Residual Dependency Graphs | 未精炼 | 4.3 | Witness graph 过于启发式，理论审稿人 Reject |

---

## 2 课题背景和动机

### 2.1 问题重要性

机器遗忘（Machine Unlearning）要求模型在部署后能够按需"忘掉"特定训练数据，已成为 GDPR"被遗忘权"和 AI Act 等法规的技术支撑。然而，**如何验证遗忘是否真正发生**是一个比遗忘本身更根本的问题——没有可靠验证，所有遗忘算法的合规声称都无法被审计。

当前主流验证方法（UA、MIA、backdoor-based 审计）均依赖有限次黑盒查询。Zhang et al. (2024) 已经验性展示这些方法可被对抗性绕过，但社区普遍将此视为"待改进的工程问题"——更好的 MIA 变体或更精心的查询策略终将解决验证问题。

### 2.2 现有研究空白

文献景观分析（25 篇论文，11 个研究空白）揭示三个核心空白直接相关：

- **G6（验证方法脆弱）**: 现有验证方法被经验性绕过，但**无人证明这是信息论层面的根本限制**。
- **G2（代理指标不可靠）**: 16+ 种评测指标互相矛盾，但**无理论框架解释为何会如此**。
- **G1（缺统一低成本诊断）**: 缺乏理论指导的最小验证信号设计——不知道**需要什么最少信息**才能可靠验证遗忘。

**核心空白**: 遗忘验证脆弱性的信息论根源尚未被形式化，因此社区无法区分"可通过工程改进解决的问题"与"不可能解决的问题"。

### 2.3 为何此方向此时重要

1. **法规压力加速**: GDPR 执行力度增强，AI Act 即将生效，遗忘验证从学术问题变为合规刚需
2. **LoRA/PEFT 成为主流**: 大模型微调以 LoRA 为主，adapter 参数空间结构为理论分析提供了可处理的模型类
3. **Retrain equivalence 被推翻** (P07): 遗忘的目标定义本身已被证明不稳定，验证的理论基础更需要从信息论层面重建
4. **Impossibility + construction 的先例**: Retrain equivalence impossibility 已打开了"遗忘的什么不可能"这一研究线，但停留在目标定义层面；本工作推进到验证复杂度层面

---

## 3 方法实现（工作原理和过程）

### 3.1 方法总览

本工作**不提出新的遗忘算法或评测指标**，而是从信息论角度回答两个问题：

1. **Impossibility**: 黑盒遗忘验证为何必然脆弱？（Theorem 1）
2. **Construction**: 突破此限制需要什么最小额外信息？（Theorem 2）

方法流程：

1. **形式化验证博弈** → 定义验证者 V 与模型提供者 P 之间的 minimax 对局
2. **LoRA 不可区分构造** → 利用 adapter 参数空间的高维性构造黑盒不可区分的模型对
3. **Q-query 下界推导** → 通过 Le Cam 两点方法给出检测优势的显式上界
4. **Adapter Fisher subspace witness** → 利用白盒 adapter 梯度信息构造可突破下界的最小证书
5. **实证验证** → 在 CIFAR-10 + TOFU 上展示理论预测与实际行为的对齐

### 3.2 验证博弈形式化

**模型类**: 冻结骨干 φ(·; θ_frozen) + LoRA adapter Δθ = BA。Adapter 参数维度 p = 2drL（d 为层宽，r 为 LoRA rank，L 为适配层数）。

**验证博弈 G(V, P, Q)**:
- 提供者 P 控制 adapter 参数，声称已执行遗忘
- 验证者 V 发送 Q 个自适应查询，每次获得 m 维响应
- 交互记录 T_Q = {(x_i, y_i)}_{i=1}^Q
- V 基于 T_Q 输出 ACCEPT 或 REJECT

**Shallow masking family**: 修改 adapter 使输出在查询点上与真遗忘一致，但在 adapter 参数空间中保留 forget-set 信息。

### 3.3 不可区分模型对构造

核心构造利用了一个关键不对称：adapter 参数空间维度 p 远大于 Q 次查询能提取的信息量 mQ。

1. 计算 transcript Jacobian J_Q ∈ ℝ^{mQ × p}，rank(J_Q) ≤ mQ
2. 当 p >> mQ 时，零空间 N_Q = null(J_Q) 维度为 p − mQ ≈ p
3. Shallow masking：在 N_Q 中注入 forget-set 影响 δ，得 θ_s = θ_u + Π_{N_Q} · δ
4. 由构造，J_Q · (θ_s − θ_u) = 0，故 T_Q 在两个模型上完全相同

**实际规模举例**: Llama-3-8B LoRA rank-16，32 层：p ≈ 4M。Q = 1000，m = 1（NLL）：mQ/p ≈ 0.00025。零空间维度 ≈ 3,999,000。验证者仅"看到"参数空间的 0.025%。

### 3.4 Adapter Fisher Subspace Witness（白盒证书）

白盒证书利用 adapter 梯度的方向信息检测 shallow masking：

1. **梯度提取**: 对样本 x 计算 adapter-space 梯度 g(x) = ∇_{vec(BA)} ℓ(M_u, x)
2. **子空间估计**: 通过 Hutchinson JVP 随机化 SVD（k ≈ 10-20 次探测），分别计算 forget set S_f 和 control set S_c 的梯度协方差 top-r' 子空间 Û_f 和 Û_c
3. **差异度量**: δ = 1 − (1/r') ‖Û_f^T Û_c‖_F²，δ ∈ [0, 1]
4. **判定**: 若 δ > γ → 遗忘不完整

**为何对 shallow masking 有效**: 若骨干仍编码 D_f 信息，则 adapter 梯度在 D_f 样本上激活不同于 control 样本的方向。Shallow masking 无法在不同时移除信息的情况下消除此方向性签名。真遗忘则使 D_f 和 control 的梯度子空间趋同。

**计算成本**: O(|S_f| · k) 次 JVP。|S_f| = 100, k = 20 时约 2000 次 JVP。8B 模型单 GPU 数分钟完成。

### 3.5 与显然基线的区别

| 方法 | 做法 | 本质区别 |
|------|------|---------|
| MIA (Membership Inference Attack) | 黑盒查询输出概率/loss | 受限于 Q 次查询的信息量，被 Theorem 1 限制 |
| UA (Unlearning Accuracy) | 黑盒准确率检查 | 同上 |
| Backdoor-based 审计 | 预埋后门检查是否存活 | 需要预先植入，非通用；仍为黑盒验证 |
| OPC (P20) | 静态一点验证 | 无查询复杂度分析，无理论保证 |
| **本工作** | **信息论下界 + 白盒最小证书** | **证明黑盒本质不足，给出突破此限制的最小白盒接口** |

---

## 4 核心创新和解决的难题

### 4.1 创新分解

| 层次 | 创新点 | 类型 |
|------|--------|------|
| **核心** | LoRA 模型黑盒遗忘验证的信息论下界：检测优势 ≤ O(√(mQ/p)) | 理论新颖性（impossibility） |
| **核心** | Adapter-space Fisher subspace discrepancy 白盒证书 | 理论新颖性（construction） + 方法新颖性 |
| **支撑** | 验证博弈形式化与 shallow masking family 定义 | 建模新颖性 |
| **延伸** | 实际 LoRA 参数量下的量化预测（Llama-3-8B 检测优势 ≈ 0.016） | 实践桥梁 |

### 4.2 实际解决的瓶颈

1. **认知瓶颈 (G6)**: 将"验证方法脆弱是工程可修复的"认知转变为"黑盒验证存在信息论壁垒"——这为整个领域设定了新的研究方向标
2. **设计瓶颈 (G1)**: 给出突破黑盒限制所需的最小白盒接口规格——后续验证工具设计有了理论指导
3. **评估瓶颈 (G2)**: 解释了为何 16+ 种黑盒指标互相矛盾——它们都在信息论下界之下工作

### 4.3 审稿人攻击面与严重性评估

| 攻击方向 | 预期攻击 | 严重性 | 防御策略 |
|---------|---------|--------|---------|
| **新颖性** | "Le Cam 两点方法是标准工具，impossibility 是直接推论" | 中 | 非平凡之处在于利用 LoRA adapter 结构的不可区分构造；√(mQ/p) 在实际参数规模下有具体含义 |
| **假设范围** | "Shallow masking 是 strawman——真实对手可修改骨干" | **高** | 明确限定为 LoRA/PEFT（骨干冻结）是当前主流部署模式；全参数微调的扩展为 future work |
| **证书充分性** | "白盒 witness 仅针对 shallow masking，非通用" | **高** | 已明确声明为 restricted witness 而非 universal certificate；核心贡献是下界 + 白盒必要性，具体证书是存在性证明 |
| **理论过度简化** | "模型类太 toy，与实际脱节" | 中 | 定理使用实际 LoRA 维度；实验在 8B 参数模型上验证 |
| **实验覆盖** | "仅 CIFAR-10 和 TOFU" | 低 | 标准 unlearning benchmarks；一 vision 一 language 覆盖主要模态 |

### 4.4 主要未解决风险

1. **Fisher witness 充分性证明**: 当前为几何直觉 + proof sketch。需要严格的信息几何论证——子空间差异 δ > γ 如何形式化推出"遗忘不完整"。这是论文从 7.9 升至 ready 的关键瓶颈。
2. **自适应查询模型**: Theorem 1 的 Le Cam 论证需处理 V 的自适应性（后续查询依赖先前响应）。标准处理方式（sequential Le Cam 或 Fano 不等式）存在但需仔细实例化。
3. **Shallow masking 代表性**: 需要验证构造的 shallow masking 攻击在实践中确实存在且有效，而非纯理论构造。

---

## 5 理论公式支撑

### 5.1 形式化设置

**模型类**: 冻结骨干 φ(·; θ_frozen) + LoRA adapter Δθ = BA，其中 B ∈ ℝ^{d×r}，A ∈ ℝ^{r×d}。向量化 adapter 参数 θ = vec(BA) ∈ ℝ^p，p = 2drL。

**遗忘目标**: ε-近似重训练等价——对所有 x，TV(p_{M_u}(·|x), p_{M_{−f}}(·|x)) ≤ ε。

**验证博弈 G(V, P, Q)**:
- 验证者 V：发送自适应查询 x₁, ..., x_Q，观察 m 维响应 y_i = M(x_i) + noise
- 提供者 P：控制 adapter 参数 θ，声称已执行遗忘
- 交互记录 T_Q = {(x_i, y_i)}_{i=1}^Q
- V 输出 b ∈ {ACCEPT, REJECT}

**目标量**: Minimax 验证错误 inf_V sup_{P ∈ ShallowMask} P[V accepts non-ε-unlearned M]。

### 5.2 记号与假设

**结构性假设**（构成理论框架）:

- **(A1)** 模型为冻结骨干 + LoRA adapter，adapter 参数维度 p。
- **(A2)** 验证者仅通过 Q 次自适应查询访问模型，每次获得 m 维响应。
- **(A3)** 存在 Shallow Masking Family: ShallowMask ⊂ {θ : θ 产生与真遗忘一致的查询输出但在 adapter 参数空间保留 forget 信息}。

**技术性假设**（各定理独立声明）:

- **(A4)** Transcript Jacobian J_Q ∈ ℝ^{mQ × p} 在 p >> mQ 时有非平凡零空间。ShallowMask 对手可访问 N_Q = null(J_Q) 并在其中操作。
- **(A5)** 实际参数 regime: p >> mQ（Llama-3-8B LoRA: p ≈ 4M; Q = 1000, m = 1 时 mQ/p ≈ 0.00025）。
- **(A6)** Fisher witness 假设: adapter-space 梯度 g(x) = ∇_{vec(BA)} ℓ(M, x) 捕获 forget 影响的一阶局部信息。

**假设根基评估**:
- A1-A3: 直接源于 LoRA 部署模型和验证场景定义，完全可靠
- A4: 当 p > mQ 时零空间存在性为线性代数保证；构造可行性需实验验证
- A5: 对当前主流 LoRA 部署高度成立
- A6: 一阶近似；可能遗漏高阶影响。这是 Fisher witness 充分性证明的主要弱点

### 5.3 定理清单

| ID | 陈述 | 类型 | 对应声明 | 状态 |
|----|------|------|---------|------|
| **Theorem 1** | Q-query 黑盒下界: sup_{P∈SM} P[V accepts non-unlearned] ≥ 1/2 − c√(mQ/p) | 主定理 (impossibility) | 理论声明 (下界) | **证明概要——可完成** |
| **Theorem 2** | Fisher subspace witness: adapter 梯度子空间差异检测 shallow masking 且 Type I/II error 有界 | 主定理 (construction) | 理论声明 (证书) + 方法声明 | 证明概要 |
| **Lemma 1** | 零空间投影保持查询一致性: ShallowMask 对手产生相同 T_Q | 支撑引理 | 支持 Theorem 1 | 证明概要——直接 |
| **Corollary 1** | Llama-3-8B LoRA 场景下检测优势 ≈ 0.016 at Q=1000 | 推论 | 实践意义 | 由定理直接代入 |

### 5.4 证明义务矩阵

#### Theorem 1: Black-Box Query Complexity Lower Bound

- **声明**: 对任意 Q-query adaptive 黑盒验证者 V，存在 shallow masking 策略 P 使 P[V accepts non-ε-unlearned M] ≥ 1/2 − c√(mQ/p)。
- **假设**: A1, A2, A3, A4, A5
- **证明工具**: Le Cam 两点方法；零空间投影构造
- **状态**: **证明概要——可完成**。Le Cam 机制标准；LoRA 结构的不可区分构造为新贡献
- **开放点**: 自适应查询的处理——零空间随查询变化，需 sequential Le Cam 或 Fano 不等式
- **对应实验**: Exp 1 (验证者准确率 vs Q 曲线)

#### Theorem 2: Adapter Fisher Subspace Witness

- **声明**: 对 ShallowMask 中的模型，adapter-space Fisher subspace discrepancy δ = 1 − (1/r') ‖Û_f^T Û_c‖_F² 在 δ > γ 时以有界 Type I/II error 检测遗忘不完整。
- **假设**: A1, A6
- **证明工具**: 信息几何；子空间扰动理论 (Wedin's theorem)；特征空间稳定性
- **状态**: **证明概要**。几何直觉清晰（shallow masking 保留 forget 信息 → adapter 梯度方向差异），但充分性的形式化论证为 **主要开放义务**
- **对应实验**: Exp 2 (Fisher witness 检测 AUROC)

### 5.5 核心推导

#### 5.5.1 Lemma 1: 零空间投影保持查询一致性

**声明**: 设 θ_u 为真遗忘 adapter 参数，θ_s = θ_u + Π_{N_Q} · δ 为 shallow-masked 参数（δ ∈ N_Q）。则对所有查询 (x_i, y_i) ∈ T_Q，M(x_i; θ_s) = M(x_i; θ_u)。

**推导**: 模型输出对 adapter 参数的一阶展开：M(x_i; θ_s) ≈ M(x_i; θ_u) + J_Q^{(i)} · (θ_s − θ_u)，其中 J_Q^{(i)} 为 J_Q 的第 i 个行块。

由 θ_s − θ_u = Π_{N_Q} · δ 且 J_Q · Π_{N_Q} = 0，得 M(x_i; θ_s) = M(x_i; θ_u)。

**精确性说明**: 上述为一阶近似。对足够小的 δ（由 adapter 的低秩结构保证），高阶项可忽略。精确版本需要关于 M 关于 θ 的 Lipschitz 条件。■

#### 5.5.2 Theorem 1: Black-Box Query Complexity Lower Bound

**Step 1 — 构造不可区分对**:

令 θ_u 为真遗忘参数。由 A4，rank(J_Q) ≤ mQ，故 dim(N_Q) ≥ p − mQ。

构造 θ_s = θ_u + Π_{N_Q} · δ_f，其中 δ_f 编码 forget-set 影响。由 Lemma 1，T_Q(θ_s) = T_Q(θ_u)。

**Step 2 — 验证者面临的检验问题**:

验证者观察 T_Q，面临二元假设检验：H₀: θ = θ_u（真遗忘）vs H₁: θ = θ_s（shallow masking）。

**Step 3 — Le Cam 两点方法**:

记 P₀ = P(T_Q | H₀)，P₁ = P(T_Q | H₁) 为两假设下的 transcript 分布。

由 Lemma 1（一阶），P₀ ≈ P₁。更精确地，利用 δ_f 的幅度控制和模型光滑性：

TV(P₀, P₁) ≤ c · ‖J_Q · Π_{N_Q^⊥} · δ_f‖ / ‖δ_f‖ ≤ c · √(rank(J_Q)/p) = c · √(mQ/p)

**Step 4 — 下界**:

由 Le Cam 引理：inf_V max(P₀[V = REJECT], P₁[V = ACCEPT]) ≥ (1 − TV(P₀, P₁)) / 2 ≥ 1/2 − (c/2) · √(mQ/p)。

等价地，sup_{P ∈ SM} P[V accepts non-ε-unlearned M] ≥ 1/2 − O(√(mQ/p))。

**实际含义代入**: Llama-3-8B LoRA rank-16, 32 层: p ≈ 4M。Q = 1000, m = 1: 检测优势 ≈ √(1000/4000000) ≈ 0.016。验证者近乎随机猜测。即使 Q = 100,000: 优势 ≈ 0.16，仍远不足以可靠验证。

**自适应查询的处理（开放义务 P0）**: 上述推导假设 J_Q 固定。自适应场景中 x_{i+1} 可依赖 y_1,...,y_i，零空间随查询变化。标准处理：将自适应交互展开为马尔科夫链，对每步应用条件版 Le Cam，最终以 chain rule 聚合。或直接使用 Fano 不等式对互信息 I(θ; T_Q) ≤ mQ · log(1 + SNR) 建立上界。此步骤的技术机制标准，但需要仔细实例化。■

#### 5.5.3 Theorem 2: Adapter Fisher Subspace Witness

**Step 1 — Adapter 梯度提取**:

对样本 x，计算 adapter-space 梯度 g(x) = ∇_{vec(BA)} ℓ(M_u, x) ∈ ℝ^p。

**Step 2 — 子空间估计**:

对 forget set S_f 和 control set S_c：
- Ĉ_f = (1/|S_f|) Σ_{x ∈ S_f} g(x) g(x)^T（梯度协方差）
- 通过随机化 SVD（k 次 Hutchinson JVP 探测）得 top-r' 子空间 Û_f
- 类似得 Û_c

**Step 3 — 差异度量**:

δ = 1 − (1/r') ‖Û_f^T Û_c‖_F²

- δ = 0: 两子空间完全对齐（forget 和 control 梯度占据相同方向——期望的真遗忘行为）
- δ = 1: 两子空间正交（forget 梯度激活完全不同的 adapter 方向——强烈暗示 shallow masking）

**Step 4 — 为何对 shallow masking 有效（几何论证概要）**:

Shallow masking 修改 adapter 使输出在查询点一致，但骨干仍编码 D_f 信息。此时：
- D_f 样本的 loss landscape 在 adapter 空间中的曲率结构与 D_c 不同
- 体现为 ∇_{adapter} ℓ 在 D_f 上的主方向 ≠ 在 D_c 上的主方向
- 子空间差异 δ 捕获此方向性差异

真遗忘移除了骨干中的 D_f 信息，使 D_f 样本变为"新样本"，其 adapter 梯度方向与 D_c 相似。

**充分性的形式化（开放义务 P1）**: 需要证明——若 forget 影响在 adapter 参数空间中的投影范数 ≥ τ，则 δ ≥ f(τ, r', |S_f|) > γ，且 f 的下界可显式给出。此证明需要：(a) Wedin's theorem 约束经验子空间与总体子空间的偏差；(b) forget influence 在 adapter gradient 中的可检测性条件。■

### 5.6 解释与局限

**定理保证的**:
- Theorem 1: 任何黑盒验证者在 p >> mQ 的 LoRA 模型上无法可靠区分真遗忘与 shallow masking。这是**信息论壁垒**，非工程局限。
- Theorem 2 (完成后): 一个具体的、计算高效的白盒统计量可突破此壁垒。

**定理不保证的**:
- 不保证所有遗忘都不可验证——仅限黑盒访问
- 白盒 witness 不是 universal certificate——仅针对 shallow masking family
- 不覆盖修改骨干的对手（full fine-tuning 场景）

**√(mQ/p) 的锐度**: 该速率与标准 minimax 检验速率一致，很可能是 tight 的。形式化锐度证明需要匹配上界构造（priority P2）。

**假设破裂时的退化**: 若对手可修改骨干（违反 A1），下界仍适用于 adapter 空间（可理解为 p 替换为 p + p_backbone，使下界更强），但 Fisher witness 可能需要扩展到骨干参数才能保持检测力。

### 5.7 开放证明义务

| 义务 | 难度 | 优先级 | 说明 |
|------|------|--------|------|
| 自适应查询版 Theorem 1 | 中 | P0 | Sequential Le Cam / Fano 标准但需仔细实例化 |
| Fisher witness 充分性形式化 | 高 | P1 | 需信息几何论证——论文从 7.9 到 ready 的关键 |
| √(mQ/p) 速率锐度 | 中 | P2 | 匹配上界构造 |
| 超越 shallow masking 的扩展 | 高 | P3 | Future work；full fine-tuning 对手的理论处理 |

---

## 6 实验方案设置

### 6.1 声明-实验映射表

| 编号 | 待验证声明 | 类型 | 强度 | 来源 |
|------|-----------|------|------|------|
| C1 | 黑盒验证者准确率随 Q 增长趋近随机，符合 √(mQ/p) 预测 | 理论推论 | 必须 | Theorem 1 |
| C2 | Fisher subspace witness 以高 AUROC 检测 shallow masking，且不依赖 Q | 理论推论 + 实际价值 | 必须 | Theorem 2 |
| C3 | 标准 proxy 指标 (UA, MIA) 对 shallow masking 攻击失效 | 实际价值 | 必须 | 支持 significance claim |
| C4 | 检测优势随 LoRA rank 变化符合 √(mQ/p) 缩放律 | 建模假设 | 强支撑 | Theorem 1 scaling |
| C5 | Fisher witness 跨模态（vision + language）有效 | 稳健性 | 强支撑 | 泛化声明 |
| C6 | Fisher witness 计算高效（8B 模型单 GPU 分钟级） | 实际价值 | 强支撑 | 方法声明 |

### 6.2 实验详细设计

#### Exp 1: 黑盒验证者准确率 vs 查询次数 [C1, C3] —— **主实验（Headline）**

- **验证声明**: 黑盒验证者准确率趋近随机猜测，符合理论下界预测
- **为何是正确测试**: 直接展示 Theorem 1 的核心预测——增加查询次数无法实质性提升黑盒验证能力
- **自变量**: Q ∈ {10, 50, 100, 500, 1000, 5000, 10000}
- **因变量**: 验证者准确率（区分真遗忘 vs shallow masking）
- **控制变量**: 固定 LoRA rank、模型架构、遗忘算法
- **数据源**:
  - Vision: CIFAR-10 / ResNet-18，遗忘方法 Gradient Ascent + SCRUB
  - Language: TOFU / Llama-3-8B + LoRA rank-16，遗忘方法 NPO
- **Shallow masking 实现**: 计算 transcript Jacobian 零空间，在其中注入 forget-set 梯度信息
- **基线**: UA, MIA, query-optimized adaptive MIA, 随机猜测
- **评估指标**: (1) 验证者准确率 vs Q 曲线；(2) 理论下界 1/2 + c√(mQ/p) 叠加对比；(3) 各基线 AUC
- **预期结果**: 所有黑盒方法的准确率曲线在 Q 增长时缓慢上升但保持接近 50%，且与 √(mQ/p) 预测对齐。Fisher witness 准确率显示为 Q-independent 的高水平线
- **若为阴性**: 构造的 shallow masking 攻击过弱或不现实——需增强攻击或检查理论假设

#### Exp 2: Fisher Subspace Witness 检测能力 [C2]

- **验证声明**: Fisher witness 以高准确率检测 shallow masking
- **自变量**: Forget set 大小 |S_f| ∈ {20, 50, 100, 200}；子空间维度 r' ∈ {5, 10, 20}
- **因变量**: 检测 AUROC（δ 对真遗忘 vs shallow masking 的区分度）
- **数据源**: 同 Exp 1（CIFAR-10 + TOFU）
- **基线**: (1) Gradient norm (标量, 非方向性)；(2) Trace-only Fisher (无子空间)；(3) 随机基线
- **评估指标**: AUROC, precision/recall at optimal γ, 计算耗时
- **预期结果**: AUROC > 0.90 当 |S_f| ≥ 50；r' = 10 已足够
- **若为阴性**: Adapter 梯度方向不够捕获 forget 影响——需要更丰富的白盒统计量

#### Exp 3: LoRA Rank Scaling 验证 [C4]

- **验证声明**: 检测优势随 p 缩放符合 √(mQ/p)
- **自变量**: LoRA rank r ∈ {4, 8, 16, 32, 64}（对应 p 线性缩放）
- **因变量**: 固定 Q = 1000 时黑盒验证者准确率
- **数据源**: TOFU / Llama-3-8B
- **评估指标**: 准确率 vs 1/√p 散点图；线性拟合 R²
- **预期结果**: 近线性关系，确认 √(mQ/p) 缩放律
- **若为弱阴性**: 偏离线性——可能因高阶项或 rank 对表征能力的影响；报告实际关系

#### Exp 4: 消融——子空间 vs Trace-Only [C2]

- **目的**: 证明方向信息（子空间差异）优于标量汇总（trace ratio）
- **设计**: 固定 |S_f| = 100，比较 (1) 完整 subspace δ (2) trace ratio tr(Ĉ_f)/tr(Ĉ_c) (3) gradient norm ratio
- **预期**: Subspace δ 的 AUROC 严格优于标量方法

#### Exp 5: Sketch 维度敏感性 [C2, C6]

- **自变量**: Hutchinson JVP sketch 维度 k ∈ {5, 10, 20, 50, 100}
- **因变量**: 检测 AUROC；wall-clock 时间
- **目的**: 确定 Fisher witness 的最小计算成本
- **预期**: k ≥ 10 时 AUROC 稳定；k = 20 即可达到接近最优；更大 k 收益递减

#### Exp F1: 反驳性实验（可证伪设计）

- **设计**: 构造一个"强" shallow masking 攻击（在零空间中注入最大化 forget influence 保留的 δ_f），检验 Fisher witness 是否仍能检测
- **预期**: 若 witness 失败，则 Theorem 2 的充分性假设过强——需要更强的白盒统计量
- **价值**: 即使阴性结果也有价值——指出 Fisher subspace 的检测边界

### 6.3 依赖图与 MVP

```
Shallow masking 实现        ← 前置工程（Exp 1, 2 共用）
    ↓
Exp 1 (验证者准确率 vs Q)  ← 基础验证：Theorem 1 impossibility
    ↓
Exp 2 (Fisher witness 检测) ← 核心验证：Theorem 2 construction
    ↓
Exp 3 (LoRA rank scaling)  ← 缩放律验证
    ↓
Exp 4 + 5 (消融/敏感性)    ← 机制分析
```

**MVP 集合**: {Exp 1, Exp 2}

- Exp 1: 验证 Theorem 1——黑盒验证确实在理论预测下失效
- Exp 2: 验证 Theorem 2——白盒 Fisher witness 能检测 shallow masking

**延迟至资源充裕时**: Exp 3 (scaling), Exp 4-5 (消融), Exp F1 (反驳)

### 6.4 资源预算

| 实验 | GPU 时 (A100) | 人天 | 备注 |
|------|-------------|------|------|
| Shallow masking 实现 | — | 5 | 核心工程：零空间投影 + forget 注入 |
| Exp 1 (验证者准确率曲线) | 24 | 7 | 7 个 Q 值 × 2 模态 × 多 baseline |
| Exp 2 (Fisher witness) | 16 | 5 | Fisher 计算 + AUROC 评估 |
| Exp 3 (Rank scaling) | 20 | 4 | 5 个 rank 配置 × 完整评估 |
| Exp 4 (子空间消融) | 4 | 2 | 轻量消融 |
| Exp 5 (Sketch 敏感性) | 8 | 2 | 多 k 值评估 |
| **总计** | **~72** | **~25 (≈5 周)** | 1-2 A100 |
| **MVP** | **~40** | **~17 (≈3.5 周)** | 1-2 A100 |

**硬件**: 1-2 块 A100 GPU。Vision 实验（ResNet-18/CIFAR-10）单 GPU 即可；Language 实验（Llama-3-8B）建议 2×A100。

**建议执行顺序**: 先实现 shallow masking 攻击 (1 周) → MVP {Exp 1, Exp 2} (2.5 周) → 评估结果 → 扩展实验

### 6.5 预期论文图表

| ID | 类型 | 内容 | 对应实验 | 论文位置 |
|----|------|------|---------|---------|
| **Fig 1** | 折线图 | 验证者准确率 vs Q（多 baseline），叠加理论下界曲线；Fisher witness 为 Q-independent 水平线 | Exp 1 | **主文 (headline figure)** |
| **Fig 2** | 柱状图 | Fisher witness AUROC vs |S_f| 和 r'；含 baseline 对比 | Exp 2 | 主文 |
| **Fig 3** | 散点图 | 黑盒准确率 vs 1/√p，线性拟合 | Exp 3 | 主文或 Appendix |
| **Fig 4** | 柱状图 | 子空间 δ vs trace-only vs gradient norm 的 AUROC 对比 | Exp 4 | Appendix |
| **Table 1** | 结果表 | Vision + Language 全设定：黑盒 metrics vs Fisher witness 的综合对比 | Exp 1+2 | 主文 |
| **Table 2** | 消融表 | Sketch 维度 k vs AUROC 和计算耗时 | Exp 5 | Appendix |

### 6.6 成功与失败标准

| 层级 | 成功标准 | 失败处理 |
|------|---------|---------|
| **Impossibility** | Exp 1 中黑盒准确率在 Q=10000 时 ≤ 55%（CIFAR-10, p large）且与 √(mQ/p) 预测误差 <5pp | 若准确率 >60%：shallow masking 构造可能不够强——增强攻击或检查零空间计算 |
| **Construction** | Exp 2 中 Fisher witness AUROC > 0.90 at \|S_f\| ≥ 50 | 若 AUROC < 0.80：adapter 梯度方向信息不够——需探索更丰富的白盒特征 |
| **Scaling** | Exp 3 中 accuracy vs 1/√p 线性拟合 R² > 0.85 | 若 R² < 0.7：√(mQ/p) 速率在实践中有系统偏差——报告实际关系并讨论 |
| **跨模态** | Vision 和 Language 结果定性一致 | 若不一致：分析模态特异性原因，限缩理论适用范围 |
