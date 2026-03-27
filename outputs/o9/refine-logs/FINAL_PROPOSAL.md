# Research Proposal: Internal Evidence-Selection Geometry in Long-Context Language Models

## Problem Anchor
- **根本问题**: 长上下文 LLM 与 RAG 在 60%+ 查询上答案一致，但缺乏机制解释——纯长上下文 LLM 为何在未被训练做检索的情况下产生与 RAG 相同答案？
- **必须解决的瓶颈**: Self-Route/LaRA 仅报告重叠现象不解释机制；P09 的因果分析只在 ATLAS（非 LC LLM）上。
- **非目标**: 不构建路由系统；不提升 QA 准确率；不做 RAG 系统工程。
- **约束**: 受控预训练 + 开源验证；目标 ICML；小团队；~100 GPU-hours 总预算。
- **成功条件**: (1) 受控模型上因果性的证据选择几何 (2) 该几何与显式检索行为 quantitatively matched (3) 开源 LLM 上观察一致性。

## Skeleton
- **State A**: 审稿人认为 LC/RAG 重叠只因查询简单，两者是不同机制碰巧一致。
- **State B**: 审稿人相信 LC LLM 中间层存在因果性的检索式证据选择子空间，其行为与显式 retrieve-then-inject 系统 functionally matched。
- **Path**: 现象锚定 → 机制假说 → 受控验证（解码 + 因果）→ 检索锚定 → 泛化桥接

## Technical Gap

Self-Route (2024) 报告 LC 和 RAG 在 63% 查询上完全一致，但将此作为路由信号而非研究对象。LaRA (ICML 2025) 发现 LC/RAG 选择取决于复杂交互，同样不解释机制。P09 (EMNLP 2024) 在 ATLAS 上用因果中介分析揭示"相关性判断"和"复制支持"两种内部机制，但 ATLAS 是专为 RAG 训练的小模型，不适用于纯长上下文 LLM。

核心缺口：无人在长上下文 LLM 内部因果性地定位"证据选择"操作，也无人将该操作与显式检索系统的行为进行 quantitative comparison。

## Method Thesis

长上下文 LLM 在中间层（~layer 10-18/24）的 subject token 位置维护因果性的证据选择子空间：residual stream 编码可解码、可聚类、可因果操控的事实表征——对该子空间的 activation patching 可系统性翻转模型对冲突外部证据的接受/拒绝，且翻转模式与显式 retrieve-then-inject 系统的行为 functionally matched。

## Contribution Focus
- **唯一主贡献**: 因果验证 LC 模型内部的检索式证据选择几何，并通过与显式检索系统的 quantitative match 证明 "retrieval-like" 不是 metaphor
- **保守辅助**: 1 个开源 LLM (Llama-3-8B-Base) 上的观察一致性
- **显式非贡献**: 不做路由、不做预测器、不提新方法

## Proposed Method

### Complexity Budget
- **冻结/复用**: Transformer 架构、TransformerLens 工具链、BM25 检索器
- **新组件**: (1) Fact-ID 合成世界 (2) 线性探针（标准）
- **有意不做**: 不训练大模型、不设计新方法、不做下游预测

### Phase A: Synthetic World + Controlled Model

**Fact-ID 语料**:
- 5000 个虚构事实 (subject_entity, relation, object_entity)，所有实体为虚构名称
- 每个事实 3-5 个自然语言释义 (paraphrase) + 2-3 个别名 (alias)
- 嵌入含 50-100 个事实的自然段落中，共 ~1M tokens

**训练配方（锁定）**:
- Base model: **Pythia-410M** (EleutherAI, RoPE-native, 已有长上下文变体)
- Adaptation: continued pretraining on Fact-ID corpus, RoPE extended to 8192 context window
- Training: standard autoregressive LM loss, ~30 GPU-hours on A100
- Validation gate: zero-shot 回答 >90% Fact-ID 查询；能处理 8K context 下的 multi-fact 段落

**冲突构建（锁定）**:
- 固定候选集: {correct_object, conflict_object, 3 个 distractor objects}
- Clean prompt: 8K 上下文包含支持 correct_object 的多个段落
- Corrupt prompt: 将支持段落替换为支持 conflict_object 的段落
- 模型输出: 5-way forced choice over candidate set
- 这确保 patching 测量的是 evidence selection 而非 answer generation

### Phase B: Core Experiments

**B1 — 逐层事实解码性 (Decodability)**:
- Site: subject token 最终位置, residual stream h_ℓ
- Probe: 线性分类器 h_ℓ → object_id (5000-way)
- Metrics: top-1 accuracy, top-5 accuracy
- Controls:
  (a) 随机标签 baseline
  (b) 跨 paraphrase 稳定性（同事实不同措辞 acc 应一致）
  (c) held-out alias 泛化（训练 probe 用 alias A，测试用 alias B）
- 预期: 中间层 (ℓ ∈ [10,18]/24) acc >80%, 早晚层 <40%

**B3 — 因果 Activation Patching（核心实验）**:
- 在 acc 最高的 ℓ* 层, subject token 位置
- 将 corrupt run 的 h_{ℓ*} 替换为 clean run 的 h_{ℓ*}
- 测量: answer log-odds shift = log P(correct|patched) - log P(correct|corrupt)
- 附加报告: log P(correct) - log P(conflict) 用于直接冲突量化
- 5 个控制条件:
  (a) random layer (ℓ≠ℓ*, 应效果弱)
  (b) random token position (非 subject, 应效果弱)
  (c) random activation (无关事实的激活, 应无效)
  (d) positional control (同位置非冲突事实, 排除 positional confound)
  (e) token-frequency matched replacement
- 预期: ℓ* shift >1.0 nats, all controls <0.3 nats

**B_anchor — 检索锚定实验（关键创新）**:
- 在同一合成事实集上构建显式 RAG 系统: BM25 检索 + inject retrieved facts into short prompt
- 运行相同冲突场景: RAG 模式下模型的 answer log-odds
- 比较: LC 模式下经 ℓ* patching 后的 log-odds 变化 vs RAG 模式下 inject 正确证据后的 log-odds 变化
- 关键指标: Pearson r 相关系数
- 如果 r > 0.7, 证据选择几何与显式检索在 functional level matched
- 这将 "retrieval-like" 从 metaphor 变为 quantitative claim

### Phase C: Open-Model Transfer (Llama-3-8B-Base)

**设计**:
- 闭合真实事实集: 从 T-REx 提取 500 个 (subject, relation, object) 三元组，relation-balanced
- 同一 prompt 模板，同一冲突构建结构（5-way forced choice）
- 使用 base model（非 instruct）以获得更干净的激活分析

**探测（仅观察，无因果干预）**:
- 逐层事实解码探针 (500-way): 层分布是否与受控模型定性一致
- LC vs RAG 激活相似度: 在 ℓ* 对应的相对层位置，计算 LC 模式和 RAG 模式的 residual stream 余弦相似度

**一致性判据**: (1) 解码性峰值在相对位置相近的层 (2) LC/RAG 余弦相似度 > 0.8

### Failure Modes and Diagnostics
1. **事实不可解码**: 所有层 probe acc ≈ 随机 → 负面结果，挑战"结构化参数记忆"假设 → 同样可发表
2. **可解码不可因果操控**: patching 效果弱 → 结构存在但非证据选择的因果通道 → 贡献弱化但仍有价值
3. **检索锚定不 matched**: r < 0.3 → LC 几何存在但非"检索式" → 需修正术语为"evidence-selection geometry"（无 "retrieval-like"）
4. **合成→真实不一致**: 开源 LLM 层分布不匹配 → synthetic artifact → 负面结果，诚实报告
5. **位置/频率混淆**: 效果来自 artifact → 5 个控制实验排除

### Novelty and Elegance Argument
- **Self-Route**: 路由统计，不做机制分析
- **P09 (Farahani & Johansson)**: ATLAS 上因果中介，不在长上下文 LLM 上
- **CLEAR**: 冲突定位，不连接 LC/RAG 关系
- **本文差异**: 首个在 LC LLM 内部 (1) 因果定位证据选择子空间 (2) 通过与显式检索的 quantitative match 证明 functional equivalence
- **为什么聚焦**: 只回答一个问题——"为什么 LC 像检索"——以一组精确的因果实验为核心

## Evaluation Sketch
- **核心指标**: probe acc @ ℓ*, patch log-odds shift, retrieval anchor Pearson r
- **成功**: acc > 80%, shift > 1.0 nats, r > 0.7, controls < 0.3, 开源一致
- **失败**: acc ≈ random, shift < 0.3, r < 0.3

## Resource Estimate
- **规模**: MEDIUM (4-6 人周)
- **计算**: ~100 GPU-hours total (30 training + 20 probing/patching + 20 retrieval anchor + 30 open-model)
- **数据**: Fact-ID 自建 (~1 周); T-REx 已公开
