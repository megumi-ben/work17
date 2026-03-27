# Sequential Prefix Stopping：面向黑盒 API 的自适应推理停止规则

---

## 1. 课题主题/方向

**选定课题**: IDEA-09 — Sequential Prefix Stopping (SPS): Behavioral Prefix Probes for Black-Box Overthinking Control

**论文单句论题**: 通过序贯递增地截断 LLM 生成输出并观察答案振荡模式（Answer Oscillation Score, AOS），可在纯黑盒条件下检测过度思考——AOS 是 provider-agnostic 的过度思考行为不变量，基于 AOS 的 Sequential Prefix Stopping 在净 token 成本上有正收益，无需模型内部信息、无需 proxy model、无需训练。

**论文类型**: 新方法（inference-time algorithm）+ 行为不变量发现（AOS）。极轻量——纯算法，无训练，CPU + API only。

**Proceed 状态**: PROCEED（筛选综合 7.4/10, 排名 #1；管线未完成完整精炼，使用 round-1 最佳版本）

**目标会议**: ICML

**规模**: 2–3 人周，$500–$2000 API 费用，CPU only，0 GPU

---

## 2. 课题背景和动机

### 2.1 问题重要性

推理模型（o1/o3, DeepSeek-R1, Claude thinking mode）是 2025–2026 年的主流 API 产品形态。这些模型在复杂问题上通过长链推理（chain-of-thought）提升质量，但存在**过度思考**（overthinking）现象：额外的推理 token 不仅无益反而降低准确率。

The Illusion of Thinking (2026)、TTSPM (2025)、DEER (2026) 等工作已证明过度思考的普遍性。然而，所有现有检测和缓解方法都依赖模型内部信息：
- **DEER**: 需要 logit 置信度
- **NEAT**: 需要神经元激活模式
- **EAT**: 需要 proxy model 计算 post-`</think>` entropy
- **Path Deviation Monitoring**: 需要隐藏状态轨迹

**核心问题**: 对于通过 HTTP API 访问 GPT-5/Claude 等闭源模型的用户（这是绝大多数实际用户），**所有现有方法完全不可用**。他们面对过度思考问题唯一能做的是"一刀切地设短 max_tokens"——但这会导致 underthinking。

### 2.2 现有空白

| 空白 | 描述 | 置信度 |
|------|------|--------|
| G7 | 黑盒 API 场景下的过度思考检测和计算分配方法完全缺失 | HIGH |

**Naive 修复为什么不够**:
- 固定 max_tokens: 一刀切，无法区分需要长推理的难题和会过度思考的简单题
- "请简洁回答": 模型要么忽略要么牺牲精度
- EAT (唯一的"黑盒"尝试): 仍需部署和维护 proxy model——这本身就是额外成本

### 2.3 核心洞察

过度思考在**外部行为**上留下可观测的特征签名：
1. **Answer Oscillation**: 随着允许 token 增加，最终答案在不同选项间反复切换
2. **Marginal Agreement Decay**: 额外 token 带来的 self-consistency 增益递减直至为负

这些特征无需模型内部信息——只需利用 API 已有的 `max_tokens` 参数作为受控截断工具，在多个截断点观察答案即可检测。

**关键**: `max_tokens` 不仅是生成参数，更是**行为诊断工具**——将其从"限制生成长度"重新定义为"探测模型在不同推理深度下的行为"。

### 2.4 最近似工作差异

| 最近似工作 | 重叠 | 真正差异 | 新颖性类型 |
|-----------|------|---------|-----------|
| EAT (Wang et al. 2025) | 过度思考检测 | 需 proxy model 计算 entropy → SPS 纯行为，无任何模型 | 方法新颖性 |
| DEER (2026) | 早退策略 | 需 logit 置信度 → SPS 纯黑盒 | 问题定义新颖性 |
| NEAT (2026) | 神经元动力学监控 | 需激活访问 → SPS 仅用 API 文本输出 | 问题定义新颖性 |
| Dynamic Early Exit (2025) | 动态停止 | 假设正确答案已存在于链中 → SPS 处理完全失效情况 | 方法新颖性 |
| TTSPM (2025) | 饱和上界 | 总体饱和 → SPS 实例级自适应 | 评估新颖性 |

---

## 3. 方法实现（工作原理和过程）

### 3.1 总体流程

```
输入: query q, 最大预算 T_max
→ 序贯截断 probe: T_1=256, T_2=512, T_3=1024
→ 每个截断点提取答案 a_i
→ 检查答案稳定性: a_i == a_{i-1}?
  → 若稳定: 在 T_i 停止（答案已收敛）
  → 若持续变化: 计算 AOS
    → AOS 高（振荡）: 过度思考信号 → majority vote over prefixes
    → AOS 低（单调变化）: 允许 full generation T_max
```

### 3.2 Sequential Prefix Stopping (SPS) 算法

```
输入: query q, T_max, 截断序列 T = [T_1, T_2, T_3]
      T_1 = T_max/16, T_2 = T_max/8, T_3 = T_max/4
      (或固定 T_1=256, T_2=512, T_3=1024)

算法:
  a_prev = None
  for i = 1, 2, 3:
    a_i = Extract_Answer(API_Call(q, max_tokens=T_i))
    if a_prev is not None and a_i == a_prev:
      # 答案已稳定 — 继续推理不会改变结论
      return a_i, T_i   # 在 T_i 停止

    a_prev = a_i

  # 所有截断点答案都在变化
  AOS = |{i : a_i ≠ a_{i+1}}| / 2   # Answer Oscillation Score
  if AOS ≥ 0.5:   # 答案在振荡
    # 过度思考信号 — 返回出现最多的答案
    return Majority(a_1, a_2, a_3), T_2
  else:
    # 答案在单调变化（正常深化）— 允许 full generation
    return API_Call(q, max_tokens=T_max), T_max
```

### 3.3 答案提取与等价判定

**Answer Extraction**: `Extract_Answer(response) → canonical_answer`
- Multiple-choice: 提取选项字母 (A/B/C/D)
- 数学: 提取 `\boxed{}` 或最后数值
- 开放式: 提取最后一句摘要（或使用 structured output mode）

**Answer Equivalence**: `a_i == a_j`
- 对 canonical answer（数字、选项）: exact match
- 对文本: 首句 exact match 或 embedding similarity > 0.9

### 3.4 Answer Oscillation Score (AOS)

**定义**: AOS(q) = |{i ∈ {1,...,K-1} : a_i ≠ a_{i+1}}| / (K-1)

**取值范围**: [0, 1]。AOS=0 表示所有截断点答案一致（高稳定性），AOS=1 表示相邻截断点答案全部不同（高振荡）。

**行为解释**:
- **Concise confident regime**: 模型快速收敛到正确答案，AOS ≈ 0
- **Verbose overthinking regime**: 模型在选项间振荡，AOS → 1

**Provider-agnostic 论证**: AOS 不依赖于具体 token 表示、延迟模式或输出格式——仅依赖"给定更多 token 时答案是否改变"。只要过度思考的机制是"额外推理导致答案不稳定"，AOS 就应在不同 provider 间保持预测力。

### 3.5 期望成本模型

E[cost(SPS)] = P(stop@T₁)·C(T₁) + P(stop@T₂)·C(T₁+T₂) + P(stop@T₃)·C(T₁+T₂+T₃) + P(fallback)·C(T₁+T₂+T₃+T_max)

E[cost(baseline)] = T_max · price_per_token

Net saving = E[cost(baseline)] − E[cost(SPS)]

**关键观察**: 如果 P(stop@T₁) + P(stop@T₂) > 40%，即使 fallback 率 60%，SPS 仍实现净节省。

**数值示例** (T_max=4096, price=$0.06/1K token):
- Baseline: $0.246/query
- SPS with 50% stop@T₂: $0.200/query → 净节省 19%

### 3.6 失败模式处理

| 失败模式 | 检测方法 | 缓解方案 |
|---------|---------|---------|
| 截断导致答案不完整 | 检查 Extract_Answer 是否返回空 | 使用 structured output mode 强制先输出答案 |
| 所有截断点答案相同但都错 | 无法内部检测 | SPS 在 T₁ 停止，不会更差（本来就错） |
| 连续答案空间 | exact match 失败 | 用 numerical tolerance 或 semantic similarity |
| Probe 成本超过节省 | cost model 监控 | 加入 query length pre-filter: 短 query (<50 token) 跳过 SPS |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1 — max_tokens 从生成参数到诊断工具的重新定义**: 将 `max_tokens` 参数从"限制输出长度"重新定义为"控制推理深度的探针"。通过在不同截断点观察答案行为，将黑盒 API 调用变成诊断实验。

**创新 2 — AOS 作为 provider-agnostic 行为不变量**: Answer Oscillation Score 不依赖任何模型内部信息，仅基于"答案是否稳定"这一最基本的外部行为。这使其天然具有跨 provider 迁移性。

**创新 3 — SPS 的极简设计**: 整个方法是一个无训练的纯算法——3 次截断 probe + 答案比较 + 停止决策。没有分类器、没有 proxy model、没有 embedding 模型。实现复杂度约 50 行代码。

### 4.2 解决的瓶颈

- **黑盒盲区**: API 用户对过度思考"无能为力" → SPS 提供首个纯黑盒自适应方案
- **方法不对等**: 白盒方法不适用于闭源模型 → SPS 不需要任何内部信息
- **成本浪费**: 过度思考浪费 token → SPS 在答案稳定时提前停止

### 4.3 审稿人可能攻击点与应对

| 攻击方向 | 具体攻击 | 应对策略 |
|---------|---------|---------|
| 新颖性 | "只是多调几次 API 看看答案变没变" | max_tokens 作为诊断工具是新视角；AOS 作为 provider-agnostic 不变量有理论贡献 |
| 理论深度 | "没有深层理论，只是工程 hack" | AOS 的行为不变性论证 + 期望成本模型 + 与过度思考两阶段理论的连接 |
| 效果 | "probe 调用本身就浪费 token" | 期望成本模型显示净正收益；数值示例 19% 节省 |
| 泛化 | "只在特定 API/模型上有效" | 跨 3+ provider 验证 + AOS 的 provider-agnostic 论证 |
| 对比 | "为什么不直接用短 max_tokens？" | 固定短截断导致 underthinking；SPS 自适应——简单题早停，难题放行 |

### 4.4 剩余风险

1. **AOS 区分度风险（中等）**: AOS 可能在两种 regime 间无显著分离。缓解：在多 benchmark 上验证。
2. **答案提取精度风险（低）**: 截断可能导致答案不完整。缓解：structured output mode。
3. **API drift 风险（低）**: provider 更新模型后 SPS 表现可能变化。缓解：AOS 作为行为不变量应对此有一定鲁棒性。

---

## 5. 理论公式支撑

### 5.1 形式化问题设定

**推理系统**: 黑盒 API J 对 query q 在 max_tokens = T 下生成 response r(q, T)，从中提取答案 a(q, T) = Extract_Answer(r(q, T))。

**过度思考定义**: 对 query q，定义:

T_optimal(q) = argmin_{T ∈ T_grid} {T : correct(a(q, T)) = 1}

overthinking(q) = 1 iff correct(a(q, T_max)) = 0 and ∃ T < T_max s.t. correct(a(q, T)) = 1

即：full generation 答错，但某个更短截断答对——继续推理反而有害。

**目标**: 设计停止策略 π(q) → T_stop(q) ∈ {T_1, T_2, T_3, T_max}，最大化:

U(π) = E_q[correct(a(q, T_stop(q))) − λ · T_stop(q)]

其中 λ 为 per-token 成本系数。

### 5.2 Answer Oscillation Score 的形式化

**定义**: 对 K 个截断点 T_1 < T_2 < ... < T_K，定义:

AOS(q) = (1/(K-1)) · Σ_{i=1}^{K-1} 1{a(q, T_i) ≠ a(q, T_{i+1})}

**性质**:

- AOS ∈ [0, 1]
- AOS = 0 ⟺ 所有截断点答案一致
- AOS = 1 ⟺ 相邻截断点答案全部不同

### 5.3 核心理论结果

#### 5.3.1 命题 P1（AOS 与过度思考的关联）

**声明**: 设 q 为一个 query。若模型对 q 处于 concise confident regime（答案在某个 T_c 后稳定），则 AOS(q) ≤ max(0, (T_c − T_1) / (T_K − T_1))（早期不稳定但后期稳定）。若模型处于 verbose overthinking regime（答案在 T > T_c 后开始振荡），则 AOS(q) ≥ (T_K − T_osc) / (T_K − T_1)（后期振荡贡献正 AOS）。

**证明素描**: 在 concise confident regime，存在 T_c 使得 a(q, T) 对所有 T > T_c 恒定。截断点 T_i > T_c 的答案不变，AOS 仅由 T_i < T_c 的不稳定部分贡献。在 verbose overthinking regime，存在 T_osc 使得 a(q, T) 在 T > T_osc 后振荡。截断点 T_i > T_osc 的答案不稳定，贡献正 AOS。

**含义**: AOS 高 → 更可能处于 overthinking regime → SPS 应停止或返回 majority vote。

#### 5.3.2 命题 P2（SPS 的期望成本优势）

**声明**: 设 q_stop = P(SPS 在某个 T_i < T_max 停止)。SPS 的期望成本优势为:

Δcost = E[cost(baseline)] − E[cost(SPS)] = T_max · p − Σ_i P(stop@T_i) · C_prefix(i) − P(fallback) · C_total

其中 p = price_per_token，C_prefix(i) = Σ_{j≤i} T_j · p（前 i 个 probe 的总成本），C_total = Σ_j T_j · p + T_max · p。

**净正收益条件**: Δcost > 0 当且仅当:

q_stop > C_overhead / (T_max · p − E[T_stop | stop] · p)

其中 C_overhead = (1 − q_stop) · Σ_j T_j · p 为 fallback 场景中 probe 的浪费成本。

**数值**: 对 T_max=4096, T_probe_total=1792 (256+512+1024), q_stop=0.5:

Δcost = 0.5 · (4096 − 512) · p − 0.5 · 1792 · p = 0.5 · 3584 · p − 0.5 · 1792 · p = 896 · p > 0 ✓

即使 stop 率仅 50%，净收益仍为正（节省约 22%）。

#### 5.3.3 命题 P3（AOS 的 Provider-Agnostic 性）

**声明（非形式化，待经验验证）**: AOS 是 provider-agnostic 的过度思考行为不变量——其预测过度思考的 AUROC 在不同 provider 间保持稳定（cross-provider AUROC > 0.70）。

**论证**: AOS 不依赖于:
- Token 表示或分词器（仅看 canonical answer）
- 延迟或吞吐量模式（不使用时间特征）
- 输出格式（使用 canonical extraction）
- 模型架构或权重（纯黑盒）

AOS 仅依赖于"给定更多 token 时答案是否改变"——这是过度思考的定义性行为特征，不受 provider 实现影响。

**证明状态**: 开放义务，需经验验证。

### 5.4 定理清单与证明状态

| ID | 声明 | 类型 | 证明状态 | 对应经验检验 |
|----|------|------|---------|------------|
| P1 | AOS 与过度思考 regime 的关联 | 命题 | 证明素描 | E1: AOS AUROC |
| P2 | SPS 期望成本优势条件 | 命题 | 完整推导 | E2: 净节省计算 |
| P3 | AOS 的 provider-agnostic 性 | 假说 | 需经验验证 | E3: 跨 provider AUROC |
| O1 | 答案提取在截断下的可靠性 | 开放义务 | 需经验量化 | E4: 提取成功率 |

### 5.5 解释与局限

**P2 的实际含义**: 净正收益的关键参数是 stop 率 q_stop——SPS 在多少比例的 query 上能提前停止。若大部分 query 都需要 full generation（q_stop 很低），probe 成本变成纯浪费。实验需报告 q_stop 的分布。

**AOS 的局限**: AOS 是粗粒度信号（仅 3 个截断点，2 个 flip 事件）。对需要精细判断的场景（如答案在最后一步才收敛），AOS 可能不够灵敏。增加截断点数 K 可提高灵敏度但增加成本。

**SPS 不适用的场景**: 开放式文本生成（无 canonical answer）、创意写作（无"正确答案"概念）。SPS 设计用于有明确答案的推理任务（数学、多选、编程）。

---

## 6. 实验方案设置

### 6.1 待验证声明表

| ID | 声明 | 类型 | 强度 | 性质 |
|----|------|------|------|------|
| C1 | AOS 在单一 provider 上的过度思考检测 AUROC > 0.70 | 方法有效性 | 必须 | 经验 |
| C2 | SPS 净 token 节省 > 15%，\|Δacc\| < 1% | 实际价值 | 必须 | 经验 |
| C3 | AOS 跨 3+ provider 的 AUROC > 0.65 | 泛化 | 必须 | 经验 |
| C4 | SPS 在 overthinking 子集上准确率 ≥ baseline | 安全性 | 强支持 | 经验 |
| C5 | AOS 优于 random 和 query-length heuristic | 方法优势 | 强支持 | 经验 |
| C6 | 答案提取在截断下成功率 > 90% | 前提条件 | 必须 | 经验 |

### 6.2 数据集与实验协议

**Benchmarks**:

| Benchmark | 题数 | 答案类型 | 用途 |
|-----------|------|---------|------|
| MATH-500 | 500 | 数值 (\boxed{}) | 主实验 |
| GPQA | 198 | 4-choice | 补充验证 |
| AIME 2025 | 30 | 数值 | 高难度压力测试 |

**LLM APIs（至少 3 个 provider）**:
- GPT-4o (OpenAI)
- Claude 3.5 Sonnet (Anthropic)
- DeepSeek-R1 (DeepSeek, 推理模型)

**截断配置**: T = [256, 512, 1024]，T_max = 4096（可根据模型调整）

**重复**: 每个 query 运行 1 次（temperature=0，确保确定性）

### 6.3 基线与度量

**基线**:

| 基线 | 描述 | 目的 |
|------|------|------|
| Full-T_max | 始终使用 T_max | 成本和准确率参照 |
| Fixed-Short | 始终使用 T_2 = 512 | 固定短截断参照 |
| Random-Stop | 随机选择停止点 | 随机基线 |
| Query-Length | 按 query 长度启发式设置 T | 简单启发式参照 |

**度量**:

| 度量 | 对应声明 | 成功阈值 |
|------|---------|---------|
| AOS AUROC (per provider) | C1 | > 0.70 |
| Net token saving (%) | C2 | > 15% |
| Δaccuracy (SPS − baseline) | C2 | \|Δ\| < 1% |
| AOS AUROC (cross-provider) | C3 | > 0.65 |
| Stop rate q_stop | C2 (informative) | 报告分布 |
| Answer extraction success rate | C6 | > 90% |

### 6.4 主实验

#### E1: AOS 过度思考检测力（测试 C1, C5）

**目的**: 验证 AOS 能否区分 overthinking 和 non-overthinking queries。

- **方法**: 对每个 query，在 5 个截断点 {256, 512, 1024, 2048, T_max} 运行并记录答案。定义 ground truth: overthinking(q) = 1 iff ∃ T < T_max s.t. correct(a(q,T))=1 and correct(a(q,T_max))=0。计算 AOS，报告 AUROC。
- **分析**: AOS 的 ROC 曲线 + 与 baselines (random, query-length) 的对比
- **预期**: AUROC > 0.70 on each provider
- **弱/负结果**: AUROC < 0.60 → AOS 无法可靠检测过度思考（有价值的负面发现：过度思考可能不在外部行为上留下可观测痕迹）

#### E2: SPS 净收益评估（测试 C2, C4）

**目的**: 验证 SPS 的 token 节省和准确率保持。

- **方法**: 在 MATH-500 上运行 SPS 算法，记录每个 query 的停止点 T_stop 和最终答案
- **报告**: 净 token 节省率、Δaccuracy、stop 率分布、overthinking 子集上的准确率
- **预期**: 净节省 > 15%，|Δacc| < 1%，overthinking 子集准确率 ≥ baseline
- **成本**: 500 queries × (3 probe + 可能的 1 fallback) × 3 providers = ~6000 API 调用

#### E3: 跨 Provider 迁移（测试 C3）

**目的**: 验证 AOS 的 provider-agnostic 性。

- **方法**: 在 3 个 provider 上分别计算 AOS 和 AUROC，报告跨 provider 稳定性
- **分析**: (1) Per-provider AUROC；(2) 用 provider A 的 AOS 阈值在 provider B 上的表现
- **预期**: 跨 provider AUROC > 0.65；阈值迁移后性能下降 < 5%

#### E4: 答案提取可靠性（前提条件，测试 C6）

**目的**: 验证截断输出中答案提取的可靠性。

- **方法**: 在 500 个截断 response 上检查 Extract_Answer 是否成功
- **预期**: 成功率 > 90%（使用 structured output mode 时应更高）
- **门控**: 成功率 < 80% → 需改进提取策略

### 6.5 消融实验

#### E5: 截断点数量 K 的影响

- K ∈ {2, 3, 4, 5}，固定 T_max
- 报告 AOS AUROC 和 SPS 净节省的变化
- 预期: K=3 在 AUROC 和成本之间取最优平衡

#### E6: 截断点位置的影响

- 比较: 等比序列 (256, 512, 1024) vs 等差序列 (333, 667, 1000) vs 自适应 (T_max/8, T_max/4, T_max/2)
- 报告: AUROC 和节省率的敏感性

#### E7: Benchmark 泛化

- 在 GPQA 和 AIME 上运行 SPS（不同答案类型和难度分布）
- 报告: 节省率和 Δacc

### 6.6 MVP 集与依赖图

**MVP**: {E1, E2, E3, E4}

**依赖顺序**:

```
E4 (答案提取可靠性) ← 门控
  └→ E1 (AOS AUROC)
       └→ E2 (SPS 净收益)
  └→ E3 (跨 provider)
E5-E7 (消融/泛化, 独立)
```

**分阶段执行**:
- **第 1 周**: E4 (提取验证) + E1 (AOS AUROC on MATH-500, 3 providers)
- **第 2 周**: E2 (SPS full evaluation) + E3 (cross-provider analysis)
- **第 3 周**: E5-E7 (消融) + 论文写作

### 6.7 资源预算

| 资源 | 估算 | 说明 |
|------|------|------|
| API 调用 (E1) | ~7,500 | 500 queries × 5 truncation points × 3 providers |
| API 调用 (E2) | ~6,000 | 500 × ~4 calls × 3 providers |
| API 调用 (E3) | 含在 E1+E2 | 已包含 |
| API 调用 (消融) | ~5,000 | 各消融实验 |
| 总 API 调用 | ~18,500 | |
| 估计 API 成本 | $800–$1,500 | 取决于 provider 定价 |
| GPU | 0 | 全部 CPU + API |
| 人力 | 2-3 人周 | |

### 6.8 预期论文图表

**主图表**:

| 图/表编号 | 内容 | 对应实验 |
|----------|------|---------|
| Fig. 1 | SPS 流程图 + 两种 regime 示意 | — |
| Fig. 2 | AOS 在 overthinking vs non-overthinking 上的分布 | E1 |
| Fig. 3 | AOS ROC 曲线（3 providers） | E1, E3 |
| Fig. 4 | SPS 停止率分布 + 净节省 vs 准确率权衡 | E2 |
| Table 1 | 主结果: 每 provider 的 AUROC, 净节省, Δacc | E1, E2 |
| Table 2 | 跨 provider 迁移结果 | E3 |
| Table 3 | 期望成本模型 vs 实际成本对比 | E2 |

**补充图表**:

| 图/表编号 | 内容 | 对应实验 |
|----------|------|---------|
| Table S1 | K 值消融 | E5 |
| Table S2 | 截断位置消融 | E6 |
| Table S3 | GPQA/AIME 泛化 | E7 |

---

## 附录 A: 阶段性审计记录

### Stage 1 合同摘要

- **选定 Idea**: IDEA-09 (Sequential Prefix Stopping / Behavioral Prefix Probes)
- **筛选排名**: #1, composite 7.4/10, PROCEED
- **管线状态**: 未完成完整精炼（仅 1 轮），使用 round-1 最佳版本
- **论文论题**: 纯黑盒条件下通过 AOS 检测过度思考 + SPS 自适应停止
- **同管线其他 ideas**（未选原因）:
  - IDEA-01 (Hazard Model, 7.2): 需 dense truncation 数据，计算量更大
  - IDEA-06 (State-Space Theory, 7.0): HIGH risk, 7-10 weeks, 需隐藏状态访问
  - IDEA-07 (Utility Curves, 6.9): HIGH risk, 统一 law 可能不存在
  - IDEA-03 (Recover Don't Stop, 6.2): 需 LLM summarization，非纯黑盒
- **Proceed 状态**: PROCEED
- **关键优势**: 极低资源（CPU + API only, $800-1500, 0 GPU）；极简设计（~50 行代码，无训练）；极高应用价值（每个 API 用户的痛点）

### Stage 2 证明义务总结

| 结果 | 状态 | 说明 |
|------|------|------|
| P1 AOS-overthinking 关联 | 证明素描 | 两种 regime 下 AOS 的定性行为 |
| P2 SPS 期望成本优势 | 完整推导 | 净正收益条件：q_stop > threshold |
| P3 AOS provider-agnostic 性 | 假说 | 需 E3 跨 provider 验证 |
| O1 答案提取可靠性 | 开放 | 需 E4 验证 |

#### 补充

在特定长推理场景下，用多次短探测换取更低总成本，并尽量不掉准确率”
叙事应该放在“高不确定性、长推理、full 很贵”的场景里
AOS是信号，SPS是策略
“某种情况下，只要大约 35% 的样本能在 probe 后提前停住，整体成本就已经可能转正。”