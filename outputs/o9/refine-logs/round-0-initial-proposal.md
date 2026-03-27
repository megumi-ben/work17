# Research Proposal: When Long Context Behaves Like Retrieval — Identifying an Internal Retrieval Geometry in LLMs

## Problem Anchor
- **根本问题**: 长上下文 LLM 与 RAG 在 60%+ 查询上答案一致，但缺乏机制解释——参数化先验是否在隐式模拟检索？
- **必须解决的瓶颈**: Self-Route/LaRA 仅报告重叠现象做路由优化，不解释"为什么重叠"。P09 的因果中介分析只在 ATLAS 上，不在长上下文 LLM 上。
- **非目标**: 不是构建更好的路由系统；不是提升 QA 准确率；不是做 RAG 系统工程。
- **约束**: 受控预训练 + 开源 LLM 验证；目标 ICML；小团队可执行。
- **成功条件**: (1) 受控模型上展示可因果操控的内部检索几何 (2) 开源 LLM 上的非侵入式一致性证据 (3) 几何特征可预测 LC/RAG 优劣边界。

## Skeleton
- **State A**: 审稿人认为 LC/RAG 重叠只因查询简单，两者是不同机制碰巧一致。
- **State B**: 审稿人相信 LC LLM 中间层存在与 RAG 检索功能等价的内部检索几何，其激活决定证据接受/排斥。
- **Path**: 现象锚定 → 机制假说 → 受控验证 → 泛化桥接 → 预测性应用

## Technical Gap

**当前方法的失败点**：Self-Route (2024) 报告 LC 和 RAG 在 63% 查询上完全一致，但将此作为路由信号而非研究对象。LaRA (ICML 2025) 发现 LC/RAG 选择取决于复杂交互，同样不解释机制。P09 (EMNLP 2024) 在 ATLAS 上用因果中介分析揭示了"相关性判断"和"复制支持"两种内部机制，但 ATLAS 是专门为 RAG 训练的小模型，其结论不适用于纯长上下文 LLM（它们从未被训练执行显式检索）。

**为什么朴素方法不够**：更大的上下文窗口不解释重叠机制；更好的检索不解释为什么 LC 不需要检索就能给出相同答案；提示工程和 self-consistency 是表面修复。

**最小充分干预**：需要一种方法来 (a) 在 LLM 内部定位事实的参数化表示 (b) 证明这些表示在功能上模拟检索操作 (c) 因果性地操控它们以翻转证据接受行为。

## Method Thesis
- **一句话论点**: 长上下文 LLM 在中间层（~layer 15-25/32）维护了一个可定位、可操控的"事实邻域图谱"，其激活模式与 RAG 的检索-注入过程在信息论上等价，且对该图谱的因果干预可系统性地翻转模型对外部冲突证据的接受/拒绝。
- **为什么是最小充分干预**: 不添加新模块、不修改架构、不改变训练——纯粹是对现有模型内部结构的诊断和因果分析。
- **为什么在基础模型时代恰逢其时**: 长上下文 LLM（128K-1M context）的普及使得 LC vs RAG 的选择成为产业级决策；机制可解释性工具（logit lens, activation patching, causal tracing）已成熟到可支撑这类分析。

## Contribution Focus
- **主贡献**: 首个关于 LC LLM 内部检索几何的机制发现——长上下文处理不仅是"看更多文本"，而是在中间层激活了与显式检索功能等价的参数化事实检索。
- **辅助贡献**: 基于内部检索几何的 LC/RAG 性能边界预测准则。
- **显式非贡献**: 不提出新的路由/检索/生成方法；不做 LC vs RAG 的基准对比。

## Proposed Method

### Complexity Budget
- **冻结/复用**: Transformer 架构、预训练范式、因果追踪工具链（TransformerLens/pyvene）
- **新组件**: (1) Fact-ID 受控语料构建 (2) 内部检索几何探针（线性探针族）
- **有意不做**: 不训练新的大模型；不设计新的检索/路由方法

### System Overview

```
Phase A: 受控实验（Controlled Probing）
  1. 构建 Fact-ID 语料 → 2. 预训练 350M-1.3B 模型 → 3. 注入冲突上下文
  → 4. 逐层探测事实邻域 → 5. 因果补丁翻转实验

Phase B: 开源泛化（Transfer Probing）
  1. 选择开源 LLM (Llama-3-8B, Mistral-7B, Qwen-2.5-7B)
  2. 非侵入式探测：logit lens + 激活余弦相似性 + 注意力模式
  3. 测试受控实验中发现的几何特征是否存在

Phase C: 预测性应用（Predictive Application）
  1. 从内部检索几何提取可测量特征
  2. 训练轻量级 LC/RAG 性能边界预测器
  3. 在标准 QA 基准上验证预测准确率
```

### Core Mechanism: Fact-ID Controlled Probing

**Fact-ID 语料构建**:
- 构建包含 ~10K 独立事实的合成知识库，每个事实有唯一标识符
- 格式: "Fact-[ID]: [subject] [relation] [object]"（如 "Fact-3742: The capital of Zarkon is Melivor"）
- 使用虚构实体避免与预训练知识冲突
- 将事实嵌入自然文本段落中进行预训练

**逐层事实邻域探测**:
- 对每一层 ℓ，训练线性探针 P_ℓ: h_ℓ → fact_id，测量该层对事实身份的解码能力
- 定义"事实邻域"为在 representation 空间中与目标事实的 top-k 最近邻
- 关键指标: 事实邻域的精确度（最近邻中与目标事实相关的比例）和稳定性（跨不同 prompt 的一致性）

**因果补丁翻转实验**:
- 构建冲突场景: 模型的参数化知识 (Fact-A) vs 上下文提供的冲突证据 (Fact-B)
- 实验: 将层 ℓ 的事实邻域从 Fact-A 的激活替换为 Fact-B 的激活
- 测量: 替换是否系统性地翻转模型从"忽略上下文"到"接受上下文"
- 对照: 随机激活替换、非事实相关层的替换（应无效果）

**关键量化**: 定义 Retrieval Geometry Index (RGI) = 事实邻域对证据接受的因果效应 / 该层总方差解释量。RGI > 阈值的层被认为是"内部检索层"。

### Transfer Probing (泛化桥接)

在开源 LLM 上无法做受控训练，但可以：
- **Logit lens 分析**: 在每层将 hidden state 投影到词表空间，观察事实答案的概率轨迹——如果存在内部检索几何，应看到答案概率在特定层"跳跃"而非平滑增长
- **激活余弦相似性**: 比较"LC 回答正确"和"RAG 回答正确"时的中间层激活——如果共享检索几何，激活模式应高度相似
- **注意力模式分析**: 在 LC 设置中，注意力是否在特定层形成类似"检索-聚焦"的稀疏模式
- **预测一致性**: 如果受控实验中 RGI 最高的层（如 layer 18-22/32）在开源 LLM 上也表现出最强的"跳跃"和相似性，则泛化证据成立

### Predictive Application (预测性应用)

- 从内部检索几何提取 3 个轻量特征: (1) 事实邻域精确度@层ℓ* (2) logit lens 跳跃幅度 (3) LC/RAG 激活相似度
- 训练逻辑回归预测"此查询 LC 优于 RAG"/"RAG 优于 LC"/"两者等价"
- 在 NaturalQuestions、TriviaQA、HotpotQA 上评估
- 基线: Self-Route 的自反思路由、随机路由、总是 LC、总是 RAG

### Modern Primitive Usage
- **使用**: 大规模预训练 Transformer 的标准 mechanistic interpretability 工具链
- **角色**: 诊断工具而非生成组件
- **为什么比传统方法更自然**: 因果追踪和 activation patching 是专为理解 Transformer 内部机制设计的，比外部黑盒探测（如行为测试）更直接

### Failure Modes and Diagnostics
1. **事实邻域不存在**: 如果线性探针在所有层的精确度均接近随机 → 说明模型不以可解码的方式组织事实 → 这本身是强负面结果，挑战了"参数化记忆有结构"的假设
2. **因果补丁无效果**: 替换激活不改变证据接受 → 说明检索几何存在但不是因果性的 → 需区分"结构存在"和"功能因果"
3. **合成→真实不泛化**: 受控模型的发现不在开源 LLM 上重现 → 说明 Fact-ID 语料创造了 artifact → 需设计更自然的受控训练方式
4. **预测器性能弱**: 特征对 LC/RAG 边界的预测力不足 → 说明内部检索几何虽存在但不是性能边界的主要决定因素

### Novelty and Elegance Argument
- **最近工作**: Self-Route 报告重叠但不解释；P09 做机制分析但在 ATLAS 非长上下文 LLM；CLEAR 做冲突定位但不连接 LC/RAG 关系
- **精确差异**: 本工作是第一个 (1) 在 LC LLM 内部定位检索等价结构 (2) 因果性证明该结构决定证据接受 (3) 将机制发现转化为可操作的 LC/RAG 预测工具
- **为什么聚焦**: 不提出新方法，只回答"为什么 LC 像检索"这一个问题——这足以成为 ICML 的一篇机制论文

## Evaluation Sketch
- **如何验证**: (1) 受控模型上事实邻域探针的精确度和因果补丁效应 (2) 开源 LLM 上的泛化一致性 (3) LC/RAG 边界预测准确率
- **关键指标**: RGI (Retrieval Geometry Index)、因果补丁翻转率、预测器 AUC
- **成功标志**: RGI 在特定层显著高于随机；因果补丁翻转率 > 70%；预测器 AUC > 0.75
- **失败标志**: 所有层 RGI ≈ 随机；因果补丁翻转率 < 30%；合成→真实不泛化

## Resource Estimate
- **规模**: MEDIUM-LARGE (6-10 人周)
- **计算**: MEDIUM — 预训练 350M-1.3B 模型需 ~100 GPU-hours；开源 LLM 探测需 ~50 GPU-hours
- **数据**: 需构建 Fact-ID 合成语料（~1周工作量）；评估用标准 QA 数据集已可用
