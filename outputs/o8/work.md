# work.md — Compositional Position Bias in Multi-Hop Long-Context Reasoning

---

## 1. 课题主题/方向

**选定 Idea**: IDEA-08 — Compositional Position Bias in Multi-Hop Long-Context Reasoning

**论文一句话论点**: 位置偏置在多跳长上下文推理中通过修剪可达证据图而超线性复合——早期跳的有偏桥接实体选择从根本上缩小后续跳的搜索空间——逐跳注意力校准（HAR）通过在每个推理节点独立重新平衡位置先验来打破复合链。

**Proceed Status**: PROCEED

- 精炼评分 7.9/10，裁决 READY（2 轮 / 3 轮 MAX_ROUNDS 后达标）
- 三位 ICML 模拟审稿人中两位给 Accept
- 算法合约（HAR pre-softmax logit 校准）完全可实现
- 失败模式明确且可控（超线性不成立 → 有价值的负结果）

**论文类型**: 实证发现 + 方法论文 (empirical finding + method)

**目标会议**: ICML

**会议适配性**: 论文具备 ICML 所要求的核心要素：(1) 经因果识别实验严格支撑的实证发现（超线性复合）；(2) 从因果结构自然推导出的最小充分干预方法（HAR）；(3) 形式化的可检验预测（超线性统计量 T > 0）。"发现现象 → 因果识别 → 最小干预"的叙事结构紧凑完整。

**选择理由**:

| 维度 | IDEA-08 (选定) | IDEA-01 (备选) | 其他 |
|------|---------------|----------------|------|
| 精炼分 | 7.9/10 (READY) | 7.0/10 (REVISE) | 未精炼 |
| 审稿模拟 | 2/3 Accept | 因果识别严谨性存疑 | — |
| 贡献类型 | 发现 + 方法 | 诊断框架 | — |
| 技术成熟度 | 算法完全指定 | 因果估量命名需修正 | — |
| 工作量 | 4-6 人周 | 2-3 人周 (更轻) | — |
| 风险 | 超线性可能不成立 (但负结果可发) | 中介效应可能弱 | — |

IDEA-04 (CiteArena) 在 He 筛选中得分最高 (17/20)，但作为 benchmark 论文在 ICML 理论深度不足。IDEA-09 因与 Inverse Permutation Learning 高度重叠已 ABANDON。其余 ideas 综合分均 ≤ 6.4。

---

## 2. 课题背景和动机

### 2.1 问题重要性

长上下文 LLM 的位置偏置（position bias）是一个已充分确立的现象：模型在处理长文档时，对上下文首尾的信息给予过高注意力，对中部信息系统性忽视，呈现 U-shaped 性能曲线（Lost in the Middle, Liu et al., 2024）。Found-in-the-Middle（Hsieh et al.）和 PINE（Li et al.）等工作已在**单跳检索**场景中提出注意力校准去偏方案。

然而，实际 RAG 系统和长上下文推理任务越来越多地涉及**多跳推理**——模型需先识别桥接实体（hop 1），再通过桥接实体定位下游支持证据（hop 2+）。在这一场景中，位置偏置的行为尚属未知。

### 2.2 核心空白

现有去偏方法的隐含假设是：**位置偏置是一个单跳现象，多跳偏置不过是单跳偏置的简单重复**。这一假设从未被检验。

本工作提出一个关键洞察：在多跳推理中，位置偏置不仅在每一跳独立发生，还通过**修剪可达证据图**而超线性复合：

1. **Hop 1**: 位置偏置导致模型选择错误的桥接实体（例如选中位于首部而非中部的干扰文档中的实体）
2. **Hop 2**: 错误的桥接实体不仅意味着"第二次位置偏置"，而是根本性地改变了搜索空间——通过错误桥接实体可达的文档集合与正确桥接实体可达的完全不同
3. **结果**: 联合偏差超过单跳偏差之和——这不是两个独立偏差叠加，而是级联失败

### 2.3 为什么现有方法不够

| 朴素修复 | 为什么不够 |
|---------|----------|
| 增加上下文长度 | 更多无关文档加重位置偏置，无法改善结构性级联问题 |
| 一次性全局去偏 (FitM) | 仅能修复 hop 1 的位置偏置，无法预见 hop 2 需要什么桥接信息；hop 2 的有效查询（包含桥接实体）产生不同的位置偏置模式 |
| Self-consistency | 在长上下文中已被证明无效甚至有害（多数路径共享相同位置偏置） |
| 更强模型 | 可能缓解但不消除——如果超线性是架构性的而非规模相关的 |

### 2.4 为什么此时此刻

- 多跳 RAG 正成为工业部署的主流场景（检索增强的复杂问答、多文档摘要）
- 单跳位置偏置已充分确立，领域正在转向去偏方法（PINE, FitM, 注意力缩放）
- 但没有工作验证这些方法在多跳中是否有效——甚至没有工作定义"多跳中的位置偏置"
- 本工作填补这一空白：首次定义、诊断、量化并修复多跳位置偏置的复合效应

**最相关工作与 delta**:

| 最近似工作 | 重叠 | 真实 delta | 新颖性类型 |
|-----------|------|----------|----------|
| Found-in-the-Middle (Hsieh et al.) | 位置偏置 + 注意力校准 | 仅单跳；HAR 逐跳独立校准 | 方法 + 发现 |
| PINE (Li et al.) | 文档交互改善位置鲁棒性 | 仅单跳检索；不处理跳间传播 | 发现 |
| Wu et al. ICML 2025 | 图论框架分析位置偏置 | 静态分析；不建模动态跳间传播 | 发现 |
| Lost in the Middle (Liu et al.) | 确立 U-shaped 曲线 | 单跳描述性；本文转向多跳因果分析 | 发现 |
| Causal Walk (多跳推理) | 多跳推理方法 | 不涉及位置偏置 | 问题定义 |

---

## 3. 方法实现（工作原理和过程）

### 3.1 任务定义

**2-hop 长上下文推理任务**: 给定含 N 篇文档的长上下文 C 和多跳查询 Q：
- **Hop 1**: 从 C 中识别桥接实体 b（位于桥接文档 d_bridge 中）
- **Hop 2**: 利用桥接实体 b 定位支持证据文档 S₂ = {d_s1, d_s2, ...}，回答查询 Q

**关键结构约束**: Hop 2 的支持证据仅通过正确桥接实体可达——错误桥接实体指向完全不同的文档子集。

### 3.2 方法 Pipeline

本方法分为三个模块：**诊断透镜** → **因果识别** → **干预方法**。

#### 模块 1: Reachable Evidence Mass (REM) — 诊断透镜

**定义**: 对 hop h 的金标支持证据集 S_h，在给定前序跳选择结果后：

REM(h) = |{d ∈ S_h : attention(d) > τ}| / |S_h|

其中 attention(d) 为模型在 hop h 对文档 d 的注意力权重，τ 为显著性阈值。

REM 量化了在给定前序跳的选择结果后，当前跳还能"看到"多少正确证据。当 hop 1 选择了错误桥接实体时，REM(2) 预期骤降至接近 0——这正是图修剪的操作性定义。

**超线性检验统计量**:

T = δ_joint − (δ₁ + δ₂|oracle)

其中:
- δ_joint: 联合置换两跳证据位置时的 HCSR（Hop-Conditioned Support Recall）下降
- δ₁: 仅置换 hop 1 证据位置时的 bridge accuracy 下降
- δ₂|oracle: 给定 oracle bridge 时仅置换 hop 2 证据位置的 support recall 下降

**零假设 H₀**: T = 0（多跳偏差是单跳偏差的线性叠加）。使用 bootstrap 置信区间（1000 次重采样），若下限 > 0 则拒绝 H₀。

#### 模块 2: 因果识别实验（核心）

三组反事实实验，使用 oracle hop 边界，构成严格因果链：

**实验 1 — 独立单跳偏差测量**:
- Hop 1 独立: 固定所有 hop 2 证据位置，系统性遍历 hop 1 桥接文档位置 → 测量 bridge accuracy
- Hop 2 独立: 给定 oracle bridge（消除 hop 1 偏差），遍历 hop 2 支持文档位置 → 测量 support recall
- 产出: 独立的 δ₁(position) 和 δ₂(position) 偏差曲线

**实验 2 — 联合多跳偏差测量**:
- 同时置换两跳证据位置，不给 oracle bridge
- 测量最终 support recall（受 hop 1 偏差传播影响）
- 产出: 联合偏差 δ_joint(pos₁, pos₂) 热力图

**实验 3 — 反事实桥接救援（关键因果检验）**:
- 选取实验 2 中 hop 1 失败的案例（选错桥接实体）
- 人工注入正确桥接实体到 hop 2 的推理中
- **若 hop 2 support recall 恢复**: 确认 hop 1 偏差通过图修剪传播到 hop 2
- **若不恢复**: 说明 hop 2 存在独立偏差源

#### 模块 3: Hop-wise Attention Recalibration (HAR) — 干预方法

**算法合约（可直接实现）**:

```
Input: 长上下文 C (N篇文档), 多跳查询 Q, hop 边界 {h₁, h₂}

For each hop h ∈ {h₁, h₂}:
  Step 1. 确定当前 hop 的 query token 集合 T_q(h)
         - hop 1: 原始查询 tokens
         - hop 2: bridge entity tokens + 子查询 tokens

  Step 2. 计算实际 pre-softmax attention logits
         L_real(h) ∈ R^{|T_q| × N}
         对所有层取均值，对所有头取均值

  Step 3. 估计位置模板
         构建 content-masked 版本: 将所有文档内容替换为随机 token,
         保留位置结构和分隔符
         L_pos(h) = attention_logits(content_masked_prompt, T_q(h))

  Step 4. 校准
         L_cal(h) = L_real(h) - α · L_pos(h)
         α ∈ {0.1, 0.2, ..., 1.0}, 在合成验证集 (100实例) 上 grid search

  Step 5. 用 softmax(L_cal(h)) 替代原始注意力权重
         推理当前 hop, 提取桥接实体或支持证据

Output: 校准后的最终答案 + 逐跳引用路径
```

### 3.3 与 Found-in-the-Middle (FitM) 的精确区别

| 维度 | FitM (全局一次性) | HAR (逐跳) |
|------|-----------------|----------|
| 位置模板 | 计算一次全局 L_pos | 每个 hop 独立估计 L_pos(h) |
| Query | 固定为原始查询 | Hop 2 使用 bridge entity + 子查询 |
| 校准时机 | 推理前一次 | 每个 hop 边界处 |
| 适用场景 | 单跳检索 | 多跳推理 |

**核心差异**: Hop 2 的有效查询（包含桥接实体）与 hop 1 的原始查询不同，因此产生不同的位置偏置模式。全局一次性校准只能处理 hop 1 的偏置模式，无法预见 hop 2 的偏置结构。

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

| 层次 | 内容 | 贡献类型 |
|------|------|---------|
| **超线性复合发现** (主导创新) | 首次实证证明位置偏置在多跳推理中超线性复合，机制为可达证据图修剪 | 实证发现 |
| **因果识别设计** (主导创新) | 三组反事实实验（独立/联合/桥接救援）提供严格因果支撑 | 实验方法论 |
| **HAR 算法** (支撑创新) | 从超线性复合的因果结构自然推导出的最小干预 | 方法 |
| **REM + HCSR 度量** (支撑创新) | 多跳位置偏置的操作性定义和可检验统计量 | 评测工具 |

### 4.2 解决的瓶颈

1. **认知瓶颈**: 打破 "位置偏置是单跳现象" 的隐含假设，建立 "多跳偏置通过图修剪超线性复合" 的新认知
2. **方法瓶颈**: 一次性全局去偏（FitM）在多跳场景中结构性不足，HAR 提供正确干预粒度
3. **评测瓶颈**: 缺乏多跳位置偏置的量化框架；REM 和 T 统计量填补此空白

### 4.3 剩余审稿人攻击面

| 攻击方向 | 严重程度 | 预期防御 |
|---------|---------|---------|
| "这只是多跳版 Lost-in-the-Middle" | **中** | 我们证明超线性复合（T > 0），而非仅观察每跳的 U 曲线；反事实桥接救援实验提供因果而非相关性证据 |
| "Oracle hop 边界在实际中不可得" | **中** | 合成数据使用干净边界；HotpotQA bridge 问题有明确的跳结构；HAR 可扩展到自动 hop 边界检测（标记为 future work） |
| "HAR 只是 per-hop FitM，是 trivial extension" | **中** | 核心贡献是发现（超线性），不仅是方法；HAR 是因果结构推导出的最小干预，不是随意的分层应用 |
| "超线性效应量 T 很小或仅在弱模型上存在" | **高** | Bootstrap CI 确保统计显著性；在 8B 和 70B 上均验证；若 70B 上 T ≈ 0 则报告为重要负结果（更强模型内化了 hop 结构） |
| "只测了 2-hop，3-hop 以上呢？" | **低** | 2-hop 是建立复合性的最小充分设计；3-hop 增加复杂度但不增加核心洞察（标记为 extension） |
| "合成到自然数据的迁移可能失败" | **中** | HotpotQA bridge 问题具有真实 2-hop 结构；若迁移失败则分析结构差异（hop 边界模糊性、证据冗余） |

### 4.4 失败模式与应对

| 失败模式 | 结果 | 应对 |
|---------|------|------|
| T ≤ 0 (超线性不成立) | 重要负结果——多跳偏置线性可加 | 发表为负结果，分析为何图修剪在实践中不显著 |
| HAR 无显著增益 | 逐跳校准的额外信息不足以弥补校准误差 | 分析 HAR 各组件消融，定位瓶颈 |
| 合成→自然迁移失败 | 合成任务过于简化 | 分析 HotpotQA 与合成任务的结构差异 |

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

考虑 2-hop 长上下文推理任务。模型接收含 N 篇文档的上下文 C = (d₁, d₂, ..., d_N) 和查询 Q。推理分两跳:

- **Hop 1**: 从 C 中识别桥接实体 b。金标桥接文档 d_bridge 位于位置 p₁ ∈ {1, ..., N}。
- **Hop 2**: 利用 b 定位支持文档 S₂ ⊂ C 以回答 Q。金标支持文档位于位置集合 P₂ ⊂ {1, ..., N}。

**关键结构假设**: 支持文档 S₂ 仅通过正确桥接实体 b* 可达——即存在语义链 Q → b* → S₂，而错误桥接实体 b' ≠ b* 指向不同的文档子集 S'₂，满足 S'₂ ∩ S₂ ≈ ∅。

### 5.2 符号与假设

**核心符号**:

| 符号 | 含义 |
|------|------|
| N | 上下文中的文档数 |
| p₁, P₂ | 桥接文档位置, 支持文档位置集合 |
| b*, b' | 正确/错误桥接实体 |
| BA(p₁) | 桥接准确率 (bridge accuracy) 作为位置的函数 |
| SR(p₂ \| bridge) | 条件 support recall, 给定桥接实体后支持文档在位置 p₂ 的召回率 |
| HCSR | Hop-Conditioned Support Recall (端到端指标) |
| REM(h) | Hop h 的 Reachable Evidence Mass |
| T | 超线性检验统计量 |
| L_real(h), L_pos(h) | Hop h 的实际/位置模板 attention logits |
| α | HAR 校准强度 |

**假设**:

**(A1) 位置偏置存在性**: BA(p₁) 和 SR(p₂ | oracle) 均依赖于位置，近似服从 U-shaped 曲线。已由 Lost-in-the-Middle 等大量文献确立。

**(A2) Hop 结构约束**: Hop 2 支持证据仅通过正确桥接实体可达。形式化为: P(find_support | wrong_bridge) = ε ≈ 0。这是 2-hop bridge-type 推理的结构性特征（如 HotpotQA bridge 类问题）。

**(A3) 位置效应条件独立**: 给定正确桥接实体后，hop 2 的位置偏置独立于 hop 1 的位置配置。即 SR(p₂ | correct_bridge, p₁) = SR(p₂ | correct_bridge)。

**(A4) Content-mask 有效性**: Content-masked prompt 的 attention logits L_pos(h) 仅捕获位置信息，不混入内容效应。

**假设脆弱性评估**:

| 假设 | 状态 | 风险 |
|------|------|------|
| A1 | 文献充分支撑 | 极低 |
| A2 | HotpotQA bridge 类问题天然满足；合成数据强制满足 | 低 |
| A3 | 合理但未经验证——hop 1 的位置可能通过注意力模式影响 hop 2 | 中 |
| A4 | 未经严格验证——content mask 可能不完全 | 中 |

### 5.3 定理清单

| # | 名称 | 类型 | 对应声明 | 状态 |
|---|------|------|---------|------|
| 命题 1 | 级联失败模型下的超线性 | 支撑命题 | Significance + Theory | proof sketch |
| 定义 1 | Reachable Evidence Mass (REM) | 形式定义 | 诊断工具 | by construction |
| 定义 2 | 超线性统计量 T | 形式定义 | 检验设计 | by construction |
| 命题 2 | HAR 校正方向的一致性 | 支撑命题 | Method claim | proof sketch |
| 开放义务 | A3 条件独立的检验 | 假设验证 | 理论严谨性 | open |

### 5.4 核心推导

#### 5.4.1 命题 1: 级联失败模型下的超线性 (Proof Sketch)

**设置**: 令 a(p₁) = BA(p₁) 为位置 p₁ 处的桥接准确率，b(p₂) = SR(p₂ | correct_bridge) 为 oracle bridge 下位置 p₂ 处的 support recall。令 ε = P(find_support | wrong_bridge) ≈ 0。

**端到端性能**:

在自然（无干预）条件下，端到端 HCSR 为:

HCSR(p₁, p₂) = a(p₁) · b(p₂) + (1 − a(p₁)) · ε ≈ a(p₁) · b(p₂)

**线性可加模型的预测**: 若多跳偏差是单跳偏差的简单叠加，则每一跳的偏差独立作用于端到端指标。考虑从最优位置 (p₁*, p₂*) 移动到次优位置 (p₁, p₂) 时的性能变化:

- Hop 1 单独贡献的下降: Δ₁ = a(p₁*) · b(p₂*) − a(p₁) · b(p₂*)（仅改变 hop 1 位置，hop 2 保持最优）
- Hop 2 单独贡献的下降: Δ₂ = a(p₁*) · b(p₂*) − a(p₁*) · b(p₂)（仅改变 hop 2 位置，hop 1 保持最优）

**线性预测**:

HCSR_linear = a(p₁*) · b(p₂*) − Δ₁ − Δ₂ = a(p₁) · b(p₂*) + a(p₁*) · b(p₂) − a(p₁*) · b(p₂*)

**实际性能**:

HCSR_actual = a(p₁) · b(p₂)

**超线性余量**:

T_model = HCSR_linear − HCSR_actual = a(p₁) · b(p₂*) + a(p₁*) · b(p₂) − a(p₁*) · b(p₂*) − a(p₁) · b(p₂)

化简: T_model = (a(p₁*) − a(p₁)) · (b(p₂*) − b(p₂)) = Δ_bridge · Δ_support

其中 Δ_bridge = a(p₁*) − a(p₁) > 0 为桥接准确率的位置退化量，Δ_support = b(p₂*) − b(p₂) > 0 为 support recall 的位置退化量。

**结论**: T_model > 0 当且仅当两跳均存在位置偏置。超线性余量等于两跳偏差退化量的**乘积**——这正是级联失败的数学签名。当两跳偏差均为中等（如各 20% 退化），交互项 T = 0.2 × 0.2 = 4% 端到端 HCSR 的额外损失，超出线性预测。

**直觉**: 线性可加模型假设 hop 2 的性能不受 hop 1 成败的影响。但由于 A2（hop 结构约束），hop 1 失败时 hop 2 面对的不是 "带位置偏置的正确搜索空间"，而是 "完全错误的搜索空间"。ε ≈ 0 使得线性预测系统性地高估实际性能。

**命题 1 的地位**: 这是一个简化模型下的 proof sketch，目的是建立直觉和形式化超线性的含义。论文的主要声明由实验 1-3 的实证结果支撑。

#### 5.4.2 定义 1: Reachable Evidence Mass (REM)

对 hop h，给定模型在前序跳的选择结果 M_{<h}:

REM(h; M_{<h}) = (1/|S_h|) · |{d ∈ S_h : Σ_{l,head} attn_l^{head}(T_q(h), d) > τ}|

其中 T_q(h) 为 hop h 的 query tokens，attn_l^{head} 为第 l 层第 head 头的注意力权重，τ 为显著性阈值（取注意力权重分布的第 75 百分位）。

**操作性含义**: 当 REM(2; wrong_bridge) ≈ 0 而 REM(2; correct_bridge) ≈ 1 时，证实了图修剪机制——错误桥接实体使正确支持证据变得 "不可达"。

#### 5.4.3 定义 2: 超线性统计量 T

**测量协议**:

1. δ₁ = (1/|P|) Σ_{p∈P_bad} [BA(p_opt) − BA(p)] : 平均桥接准确率下降
2. δ₂|oracle = (1/|P|) Σ_{p∈P_bad} [SR(p_opt | oracle) − SR(p | oracle)] : 平均 support recall 下降 (oracle bridge)
3. δ_joint = (1/|P²|) Σ_{(p₁,p₂)∈P_bad²} [HCSR(p_opt₁, p_opt₂) − HCSR(p₁, p₂)] : 平均联合 HCSR 下降

T = δ_joint − (δ₁ + δ₂|oracle)

**统计检验**: 对 T 计算 bootstrap 95% 置信区间（1000 次重采样，每次对 item 重采样）。若 CI 下限 > 0，拒绝线性可加零假设。

#### 5.4.4 命题 2: HAR 校正方向的一致性 (Proof Sketch)

**声明**: 在 A4（content-mask 有效性）下，HAR 的校准 L_cal(h) = L_real(h) − α · L_pos(h) 减少位置偏置的方向是正确的——即校准后的注意力权重在 content-relevant 文档上增加，在 position-favored 但 content-irrelevant 的文档上减少。

**Sketch**: 将 L_real 分解为内容成分和位置成分: L_real(h) ≈ L_content(h) + L_pos(h)（这正是 A4 的含义）。则 L_cal(h) = L_content(h) + (1−α) · L_pos(h)。当 0 < α ≤ 1 时，位置成分的权重被减小，softmax 的概率质量重新分配到 content-relevant 文档上。

**重要限制**: A4 可能不完全成立——content mask 可能不完美地分离位置与内容效应。实验中需通过消融验证。

### 5.5 解释与限制

**理论保证了什么**:
- 在级联失败模型下，T > 0 是两跳均存在位置偏置的自然推论
- HAR 的校准方向在 A4 下是一致的

**理论不保证什么**:
1. **T 的具体大小**: 命题 1 给出 T = Δ_bridge · Δ_support，但实际 T 取决于模型的偏置强度和 ε 的真实值
2. **HAR 的最优性**: HAR 是一种启发式去偏方法，不保证是最优干预；α 的最优值依赖于任务和模型
3. **超越 2-hop 的推广**: 命题 1 可推广到 K-hop（T 变为 K 个退化量的高阶交互项），但实验仅验证 2-hop

### 5.6 开放证明义务

**义务 1: A3 条件独立的检验**

假设 A3 认为给定正确桥接实体后，hop 2 的位置偏置独立于 hop 1 的位置配置。这可能不完全成立——hop 1 的位置可能通过残留注意力模式影响 hop 2 的注意力分布。

**检验方案**: 在实验 1b（oracle bridge, hop 2 only）中，比较不同 p₁ 配置下的 SR(p₂ | oracle)。若差异不显著，A3 成立。

**状态**: open — 需在实验中检验。

**义务 2: Content-mask 有效性 (A4)**

L_pos(h) 是否仅捕获位置效应？随机 token 替换可能改变 layer norm 统计量，导致 L_pos 混入非位置效应。

**候选改进**: 使用多组不同随机 token 计算 L_pos 并取均值以减小噪声。

**状态**: open — 需通过消融实验验证。

---

## 6. 实验方案设置

### 6.1 实证声明表 (Claim Table)

| # | 声明 | 类型 | 强度 | 验证方式 |
|---|------|------|------|---------|
| C1 | 位置偏置在 2-hop 推理中超线性复合 (T > 0) | 核心发现 | mandatory | empirical |
| C2 | 超线性源于证据图修剪 (桥接救援恢复性能) | 机制验证 | mandatory | empirical |
| C3 | HAR 优于一次性全局校准 (FitM) | 方法声明 | mandatory | empirical |
| C4 | HAR 在 hop 1 的增益大于在 hop 2 的增益 | 机制支撑 | strong support | empirical |
| C5 | 超线性效应在 8B → 70B 模型上均可观测 | 泛化性 | strong support | empirical |
| C6 | 合成数据上的发现迁移到自然数据 (HotpotQA) | 泛化性 | mandatory | empirical |
| C7 | α 敏感性中等——HAR 对校准强度具有鲁棒性 | 鲁棒性 | optional | empirical |

### 6.2 数据集与协议

#### 合成数据: 2-Hop 受控档案

- **规模**: 500 个实例
- **结构**: 每个实例含 20 篇文档 — 1 个桥接文档 + 2 个支持文档 + 17 个干扰文档
- **位置控制**: 桥接和支持文档位置系统性遍历。500 个实例分布于 (p_bridge, p_support) 网格上，覆盖 20 × 20 = 400 种位置组合（部分组合有 1-2 个重复实例）
- **干扰文档**: 与桥接主题相关但不包含正确桥接实体的文档，确保位置偏置（而非内容相似度）是桥接选择的主要混淆因素
- **生成方式**: 自动生成。基于模板的事实三元组 → 自然语言扩展

#### 自然数据: HotpotQA Bridge 类问题

- **规模**: ~500 个 bridge 类问题
- **上下文扩展**: 原始 2 个金标段落 + 18 个 BM25 检索的干扰段落，总计 20 个段落
- **Oracle hop 边界**: HotpotQA bridge 问题具有明确的 2-hop 结构——问题类型标注直接提供 hop 分解
- **位置控制**: 将金标段落随机放置到 20 个位置之一，测量位置对性能的影响

#### 模型

- **主实验台**: Llama-3.1-8B-Instruct（完整消融）
- **确认模型**: Llama-3.1-70B-Instruct（验证跨规模泛化性）

### 6.3 Baselines 与 Metrics

**Baselines**:

| Baseline | 说明 | 用途 |
|----------|------|------|
| Vanilla (无去偏) | 原始模型直接推理 | 下界参考 |
| FitM (全局一次性) | Found-in-the-Middle 全局 attention 校准 | 核心对比: 一次性 vs 逐跳 |
| Oracle Bridge | 直接提供正确桥接实体，仅运行 hop 2 | 方法上界（消除 hop 1 偏差的理想效果） |

**Metrics** (仅三个，高度聚焦):

| Metric | 定义 | 对应声明 |
|--------|------|---------|
| Hop-1 Bridge Accuracy | P(模型选择的桥接实体 = 金标桥接实体) | C1, C4 |
| Hop-2 Support Recall (HCSR) | \|模型引用的支持文档 ∩ 金标支持文档\| / \|金标支持文档\| | C1, C2, C3 |
| Final Answer EM | Exact match with gold answer | C3, C6 |

所有指标附 Bootstrap 95% CI (1000 resamples)。

### 6.4 主实验设计

#### 实验 1: 因果识别 — 独立 vs 联合偏差 (验证 C1)

- **目的**: 建立超线性复合的实证证据
- **数据**: 合成 2-hop 档案, 500 实例
- **模型**: Llama-3.1-8B-Instruct
- **协议**:
  1. **Exp 1a (Hop 1 独立)**: 固定 hop 2 支持文档在最优位置，系统性遍历 hop 1 桥接文档位置 (20 个位置) → 测量 BA(p₁) 曲线
  2. **Exp 1b (Hop 2 独立, oracle bridge)**: 提供 oracle 桥接实体，系统性遍历 hop 2 支持文档位置 → 测量 SR(p₂ | oracle) 曲线
  3. **Exp 1c (联合)**: 不提供 oracle，同时变化两跳位置 → 测量 HCSR(p₁, p₂) 热力图
  4. 计算 T = δ_joint − (δ₁ + δ₂|oracle)，bootstrap CI
- **预期结果**: T > 0，CI 下限 > 0；HCSR(p₁, p₂) 热力图显示明显的 hop 1 × hop 2 交互效应
- **若 T ≤ 0**: 报告为负结果——多跳偏差在该模型/任务上线性可加

#### 实验 2: 反事实桥接救援 (验证 C2)

- **目的**: 提供图修剪机制的因果证据
- **数据**: 实验 1c 中 hop 1 失败的案例子集
- **协议**:
  1. 选取 Exp 1c 中 bridge accuracy = 0 的实例（hop 1 选错桥接实体）
  2. 人工注入正确桥接实体，重新运行 hop 2
  3. 比较注入后的 HCSR 与 Exp 1b（oracle bridge）的 HCSR
- **预期结果**: 注入正确桥接后 HCSR 恢复到接近 Exp 1b 水平（≥ 80% 恢复率），确认 hop 2 失败是 hop 1 错误的级联后果
- **同时测量**: REM(2; wrong_bridge) vs REM(2; correct_bridge)，预期前者 ≈ 0
- **若不恢复**: 说明 hop 2 有独立偏差源，图修剪不是主要机制

#### 实验 3: HAR vs FitM (验证 C3, C4)

- **目的**: 证明逐跳校准优于一次性校准
- **数据**: 合成 + HotpotQA
- **模型**: Llama-3.1-8B-Instruct
- **协议**:
  1. 运行 Vanilla, FitM, HAR (hop 1 only), HAR (hop 2 only), HAR (both hops), Oracle Bridge
  2. 比较所有指标
- **预期结果**: HAR(both) > FitM > Vanilla；HAR(hop1 only) > HAR(hop2 only)（因为 hop 1 校准切断级联链的源头）
- **若 HAR ≈ FitM**: 说明逐跳校准的额外信息不足以弥补估计误差；分析 L_pos(h) 的 hop 间差异

#### 实验 4: 跨模型规模验证 (验证 C5)

- **目的**: 验证超线性效应不是小模型特有
- **数据**: 合成 + HotpotQA 的子集
- **模型**: Llama-3.1-70B-Instruct
- **协议**: 重复实验 1 (因果识别) + 实验 3 (HAR vs FitM) 的核心配置
- **预期结果**: T > 0 仍然成立（可能效应量减小）；HAR 仍优于 FitM
- **若 70B 上 T ≈ 0**: 重要发现——更强模型可能内化了 hop 结构，解决了图修剪问题。作为正面结论报告。

### 6.5 诊断与消融实验

#### 消融 1: HAR 组件分解

- **配置**: HAR hop 1 only / HAR hop 2 only / HAR both / FitM
- **目的**: 验证 hop 1 校准是 HAR 增益的主要来源（因为它切断级联链源头）
- **对应声明**: C4

#### 消融 2: α 敏感性分析 (验证 C7)

- **变量**: α ∈ {0.0, 0.1, 0.2, 0.3, ..., 1.0}
- **目的**: 确定最优 α 范围和对 α 选择的敏感程度
- **预期**: 最优 α 在 0.3-0.7 范围内；α = 0 退化为 vanilla，α = 1 可能过度校准

#### 消融 3: Content-mask 有效性 (检验 A4)

- **设计**: 比较不同 content mask 策略:
  (a) 单次随机 token 替换
  (b) 5 次随机 token 替换取均值
  (c) 全零 token 替换
- **目的**: 验证 L_pos 对 mask 策略的鲁棒性

#### 消融 4: A3 条件独立检验

- **设计**: 在 Exp 1b（oracle bridge）中，比较不同 p₁ 配置下的 SR(p₂ | oracle, p₁)
- **目的**: 若 SR 对 p₁ 不敏感 → A3 成立；否则需修正理论模型

### 6.6 压力测试

#### 压力测试 1: 可能否证中心叙事

- **设计**: 将合成数据中的 hop 结构约束去掉——使支持文档即使没有正确桥接实体也可以被直接检索到（通过添加显式的 query→support 语义关联）
- **预期**: T ≈ 0（无级联效应），HAR ≈ FitM。确认超线性依赖于 hop 结构约束。
- **意义**: 若此测试仍然 T > 0，说明超线性有非级联来源，需修正理论。

#### 压力测试 2: 极端位置配置

- **设计**: 将桥接和支持文档均放在最不利位置（上下文正中间）
- **预期**: 最大化偏差和超线性效应
- **意义**: 展示最坏情况性能，有实际部署参考价值

### 6.7 MVP 与依赖顺序

**MVP 集 (最小自洽实验集)**:
1. 实验 1 (因果识别, 合成, 8B) — 无依赖，建立核心发现
2. 实验 2 (桥接救援, 合成, 8B) — 依赖实验 1 的失败案例
3. 实验 3 (HAR vs FitM, 合成+HotpotQA, 8B) — 依赖 HAR 的 α 校准（可与实验 1 并行在合成数据上做 α grid search）

**依赖图**:

```
实验 1 (因果识别) ──→ 实验 2 (桥接救援) ──┐
                                          ├──→ 论文核心
实验 3 (HAR vs FitM)  ────────────────────┘
   ↑
   └── α grid search 在合成验证集 (100 实例) 上
```

**被 defer 的实验** (资源允许时追加):
- 实验 4 (70B 跨规模验证)
- 消融 3, 4 (content-mask, A3 检验)
- 压力测试 1, 2

### 6.8 资源预算

#### MVP 预算

| 实验 | Forward Passes (8B) | Wall-Clock (单GPU) | GPU | 注释 |
|------|--------------------|--------------------|-----|------|
| 合成数据生成 | 0 | 2h | 0 | 模板 + 脚本 |
| 1a (Hop 1 独立) | 500 × 20 = 10K | 2-3h | 1 | 遍历 20 个位置 |
| 1b (Hop 2 独立) | 500 × 20 = 10K | 2-3h | 1 | 遍历 20 个位置 |
| 1c (联合) | 500 (分布于 grid) | 1h | 1 | 每实例一次 |
| 2 (桥接救援) | ~200 | 30min | 1 | Exp 1c 失败子集 |
| 3 (HAR, 合成) | 500 × 4 baselines = 2K | 30min | 1 | 4 种配置 |
| 3 (HAR, HotpotQA) | 500 × 4 = 2K | 30min | 1 | 4 种配置 |
| α grid search | 100 × 10 = 1K | 15min | 1 | 10 个 α 值 |
| **MVP Total** | **~26K** | **~10h** | **1** | **单 GPU 一天内完成** |

#### 完整预算 (含 deferred)

| 实验 | 增量 Forward Passes | 增量 Wall-Clock | GPU |
|------|--------------------|--------------------|-----|
| 4 (70B, 核心配置) | ~5K (70B) | 4-6h | 4 (70B 推理) |
| 消融 3 (content mask) | ~3K (8B) | 1h | 1 |
| 消融 4 (A3 检验) | ~5K (8B) | 1.5h | 1 |
| 压力测试 1-2 | ~2K (8B) | 30min | 1 |
| **Full Total** | **~41K (8B equiv)** | **~18h** | **max 4 GPU** |

**资源限制检查**: ✅ Total prompts (~41K) ≪ 100K; ✅ 每次运行 wall-clock < 1h (可分批); ✅ GPU = 1 (MVP) 或 4 (含 70B); ✅ 无需人工标注; ✅ 数据全部公开可用或自动生成

### 6.9 预期表格与图表

#### 预期表格

**Table 1: 超线性检验结果**
| 配置 | δ₁ (BA drop) | δ₂\|oracle (SR drop) | δ_joint (HCSR drop) | T = δ_joint − (δ₁ + δ₂) | 95% CI |
|------|-------------|---------------------|--------------------|-----------------------|--------|
| 8B, synthetic | ? | ? | ? | ? (预期 > 0) | [?, ?] |
| 8B, HotpotQA | ? | ? | ? | ? (预期 > 0) | [?, ?] |
| 70B, synthetic | ? | ? | ? | ? (可能更小) | [?, ?] |

**Table 2: 桥接救援恢复率**
| | Wrong bridge HCSR | After rescue HCSR | Oracle HCSR | 恢复率 |
|---|---|---|---|---|
| 8B, synthetic | ? (≈ 0) | ? (预期接近 oracle) | ? | ? (预期 ≥ 80%) |

**Table 3: HAR vs Baselines**
| Method | Bridge Acc | HCSR | Answer EM |
|--------|-----------|------|-----------|
| Vanilla | ? | ? | ? |
| FitM | ? (仅 hop 1 改善) | ? (有限改善) | ? |
| HAR (hop 1 only) | ? (改善) | ? (中等改善) | ? |
| HAR (hop 2 only) | ? (不变) | ? (小幅改善) | ? |
| HAR (both) | ? (改善) | ? (最佳) | ? (最佳) |
| Oracle Bridge | 100% | ? (上界) | ? (上界) |

**Table 4: α 敏感性**
| α | Bridge Acc | HCSR | Answer EM |
|---|-----------|------|-----------|
| 0.0 (=vanilla) | baseline | baseline | baseline |
| 0.1-0.3 | ? | ? | ? |
| 0.4-0.7 | ? (预期最优区间) | ? | ? |
| 0.8-1.0 | ? (可能过度校准) | ? | ? |

#### 预期图表

**Figure 1: 单跳位置偏置曲线 (U-shaped)**
- 左图: BA(p₁) vs 桥接文档位置 — 经典 U-shaped 曲线
- 右图: SR(p₂ | oracle) vs 支持文档位置 — 类似 U-shaped
- 意义: 确认基础假设 (A1)

**Figure 2: HCSR 联合热力图 (核心图)**
- X 轴: 桥接文档位置 (1-20)
- Y 轴: 支持文档位置 (1-20)
- 颜色: HCSR
- 左图: 实际 HCSR(p₁, p₂)
- 右图: 线性预测 HCSR_linear(p₁, p₂)
- 差异图: T(p₁, p₂) = HCSR_linear − HCSR_actual
- 意义: 直观展示超线性交互效应

**Figure 3: 桥接救援实验**
- Bar chart: Wrong bridge HCSR / After rescue HCSR / Oracle HCSR
- 意义: 直观展示图修剪机制——救援恢复 = 因果确认

**Figure 4: HAR vs FitM 性能对比**
- Grouped bar chart: 各方法在 Bridge Acc, HCSR, Answer EM 上的表现
- 合成数据 + HotpotQA 双面板
- 意义: 展示逐跳校准的增益

**Figure 5: α 敏感性曲线**
- X 轴: α
- Y 轴: HCSR
- 多条线: HAR hop 1 / HAR hop 2 / HAR both
- 意义: 展示 α 的工作范围和鲁棒性

---

## 附录 A: Stage 1 Idea Audit 完整记录

### A.1 Claims Inventory 总表

| Claim 类型 | 内容 |
|-----------|------|
| Significance | 位置偏置在多跳推理中超线性复合，现有单跳去偏方法结构性不足 |
| Method | HAR 通过逐跳独立校准打破复合链，优于全局一次性校准 |
| Theory | 级联失败模型下超线性余量 T = Δ_bridge · Δ_support > 0 |
| Empirical | 在合成 2-hop 数据和 HotpotQA 上，T > 0 (bootstrap CI)；桥接救援恢复 ≥ 80% |

### A.2 Reviewer Attack List (完整版)

1. **新颖性攻击**: "多跳版 Lost-in-the-Middle" → 因果识别 + 超线性形式化是真实 delta
2. **假设攻击**: "Oracle hop 边界不实际" → 合成数据干净；HotpotQA bridge 天然提供；自动检测为 future work
3. **理论-实践脱节**: "合成太简化" → HotpotQA 自然数据验证
4. **效应量攻击**: "T 很小" → Bootstrap CI 确保显著；极端配置压力测试
5. **方法攻击**: "HAR = per-hop FitM" → HAR 从因果结构推导；hop-specific L_pos 是关键区别
6. **规模攻击**: "只测 8B/70B" → 两个规模是资源上限；明确标注为 limitation

### A.3 Theory Object Registry (完整版)

| 类别 | 内容 |
|------|------|
| Observables | C (上下文), Q (查询), attention logits, bridge accuracy, support recall, answer EM |
| Latent | 真实桥接实体, 真实支持集, 模型内部证据图 |
| Target | T > 0 (超线性); HAR > FitM (方法) |
| Decision rule | Bootstrap CI 下限 > 0 拒绝线性零假设 |
| Risk function | Bridge accuracy, HCSR, Answer EM |
| Supported assumptions | A1 (位置偏置存在, 文献确立), A2 (hop 结构, HotpotQA 天然满足) |
| Fragile assumptions | A3 (条件独立, 需实验检验), A4 (content-mask 有效性, 需消融验证) |
