# Round 1 Refinement

## Problem Anchor
[与 round-0 完全一致]
- 根本问题: LC LLM与RAG在60%+查询上答案一致，缺乏机制解释
- 必须解决的瓶颈: 不解释"为什么重叠"
- 非目标: 不构建路由系统；不提升QA准确率
- 约束: 受控预训练+开源验证；目标ICML
- 成功条件: (1)受控模型上可因果操控的内部检索几何 (2)开源LLM上一致性证据

## Anchor Check
- 原始瓶颈: 解释LC/RAG重叠的机制
- 修订后方法仍解决: 是——聚焦因果机制发现
- 拒绝的审稿人建议: Phase C (LC/RAG预测器) 导致drift回路由论文，移至附录

## Simplicity Check
- 主贡献: 受控LC模型中因果性的检索式证据子空间发现
- 移除: Phase C预测器(从主文移至附录)、RGI指标(替换为更直接的度量)、多个开源模型(缩减为1个)
- 拒绝的复杂性: 审稿人未要求但未来可能的扩展(多模态、多语言)

## Top-2 Issues Diagnosed

### Issue 1: Method Specificity — 核心操作未可执行
- 读者体验: 读到"事实邻域"和"RGI"时无法想象具体实现
- 敌对审稿人: "RGI的分母'总方差解释量'如何计算？线性探针的训练数据从哪来？'信息论等价'的形式定义是什么？"
- 结构影响: Skeleton Step 3(受控验证)无法令人信服

### Issue 2: Contribution Quality — 三个贡献稀释
- 读者体验: 不清楚论文的"一句话贡献"——是机制发现、泛化证据还是预测工具？
- 敌对审稿人: "这是三篇不同论文拼在一起"
- 结构影响: Skeleton整体焦点模糊

## Skeleton Gap Check
| Step | Covered? | Assessment | Action |
|------|----------|------------|--------|
| 1. 现象锚定 | Technical Gap节 | adequate | 无 |
| 2. 机制假说 | Method Thesis | adequate但overclaim | 弱化措辞 |
| 3. 受控验证 | Core Mechanism | superficial — 操作不够具体 | 重写为精确协议 |
| 4. 泛化桥接 | Transfer Probing | superficial — 太多模型太多方法 | 缩减为1模型+matched实验 |
| 5. 预测应用 | Predictive App | 移至附录 | 删除出主文 |

## Changes Made

### 1. 核心机制重写为精确协议
- 审稿人说: RGI未定义，操作不可执行
- 行动: 定义exact assay — 在subject token最终位置探测residual stream；用clean-corrupt activation patching；主指标为probe accuracy + clustering margin + patch-induced answer log-odds shift
- 推理: 直接可实现且可复现
- 影响: 大幅提升Method Specificity

### 2. 贡献聚焦为单一机制发现
- 审稿人说: 三个贡献稀释论文
- 行动: 主文只保留"因果性的检索式证据子空间"发现+一个保守泛化检查。预测器移至附录。
- 推理: ICML机制论文的黄金标准是一个尖锐发现
- 影响: Contribution Quality显著提升

## Revised Proposal

# Research Proposal: Internal Evidence-Selection Geometry in Long-Context Language Models

## Problem Anchor
- 根本问题: LC LLM与RAG在60%+查询上答案一致，缺乏机制解释
- 瓶颈: Self-Route/LaRA报告重叠但不解释；P09在ATLAS(非LC LLM)上做因果分析
- 非目标: 不构建路由系统
- 约束: 受控预训练+开源验证；ICML；小团队
- 成功条件: (1)受控模型上因果性的内部证据选择几何 (2)开源LLM上一致性证据

## Skeleton
- State A→B: 审稿人从"重叠只因查询简单"移至"LC LLM中间层存在因果性的检索式证据选择子空间"
- Path: 现象锚定→机制假说→受控验证→泛化桥接

## Technical Gap
Self-Route (63%重叠但不解释)。LaRA (复杂交互但不解释)。P09 (ATLAS因果中介但非LC LLM)。无人解释纯LC LLM为何在未被训练做检索的情况下产生与RAG相同的答案。

## Method Thesis
长上下文LLM在中间层维护了一个因果性的"证据选择子空间"：当模型处理包含事实的长上下文时，在特定层的subject token位置，residual stream编码了可解码、可聚类、可因果操控的事实表征——对该子空间的activation patching可系统性翻转模型对冲突外部证据的接受/拒绝。

## Contribution Focus
- **唯一主贡献**: 在受控LC模型中发现并因果验证内部证据选择几何——这是对"为什么LC像检索"的首个机制回答
- **保守辅助**: 在1个开源LLM上展示一致性特征（非因果，仅观察）
- **显式非贡献**: 不做路由、不做预测器、不提新方法

## Proposed Method

### Complexity Budget
- 冻结/复用: Transformer架构、TransformerLens工具链
- 新组件: (1)Fact-ID合成世界 (2)线性探针(标准)
- 有意不做: 不训练大模型、不设计新方法、不做下游预测

### Phase A: Synthetic World Construction

**Fact-ID 语料**:
- 构建包含N=5000个独立事实的虚构世界
- 每个事实: (subject_entity, relation, object_entity), 所有实体为虚构名称
- 每个事实有3-5个自然语言释义(paraphrase), 确保探测不依赖表面形式
- 每个事实有2-3个别名(alias), subject和object各有多个名称
- 嵌入包含50-100个事实的自然段落中, 共~1M tokens预训练语料

**受控预训练**:
- 模型: GPT-2 Medium (350M params), 标准autoregressive LM objective
- 训练: 在Fact-ID语料上从头训练, ~50 GPU-hours (A100)
- 验证: 训练后模型可在zero-shot下回答>90%事实查询

### Phase B: Exact Probing Protocol

**Step B1 — 逐层事实解码性 (Decodability)**:
- 位置: 对每个事实查询"What is the capital of [subject]?"，取subject token最终位置的residual stream h_ℓ ∈ R^d
- 探针: 对每层ℓ, 训练线性分类器 P_ℓ(h_ℓ) → object_id (5000-way)
- 指标: top-1 accuracy, top-5 accuracy
- 控制: (a) 随机标签baseline (b) 不同释义的探针精度(跨paraphrase稳定性) (c) 别名一致性(同一事实不同名称应激活相同邻域)
- 预期: 精度在某些层(e.g., ℓ ∈ [12,20]/24)显著高于随机和早/晚层

**Step B2 — 聚类结构 (Clustering)**:
- 对精度最高的层ℓ*，计算所有事实的h_{ℓ*}表征
- k-NN聚类: 同一relation的事实应形成邻域
- 指标: Silhouette score, Adjusted Rand Index vs ground-truth relation
- 控制: 随机层的聚类质量(应显著更低)

**Step B3 — 因果 Activation Patching (核心实验)**:
- 构建: 对每个事实F_i, 创建冲突场景:
  - Clean run: 上下文包含F_i的正确信息, 模型应输出正确答案
  - Corrupt run: 上下文包含F_j(替代事实), 与F_i冲突
- 干预: 在层ℓ*的subject token位置, 将corrupt run的h_{ℓ*}替换为clean run的h_{ℓ*}
- 测量: answer log-odds shift = log P(correct|patched) - log P(correct|corrupt)
- 控制:
  (a) 随机层patching (非ℓ*层, 应效果弱)
  (b) 随机token位置patching (非subject token, 应效果弱)
  (c) 随机激活patching (用无关事实的激活, 应无效或有害)
  (d) 位置控制: 相同位置但非冲突事实, 排除positional confound
  (e) token频率控制: 匹配token频率的非事实替换
- 预期: ℓ*层subject token的patching产生显著log-odds shift (>1.0 nats), 其他控制条件<0.3 nats

### Phase C: Open-Model Transfer Check

**设置**: 单个开源模型 (Llama-3-8B-Instruct)

**Matched Experiment**: 在Llama-3上运行相同的冲突场景(使用模型已知的真实世界事实而非合成事实):
- 构建: "The capital of France is [Paris/Berlin]" 类冲突
- 探测: 在每层的subject token位置训练事实解码探针
- 因果干预: 不做(无法控制训练数据), 仅做观察
- 测量:
  (a) 事实解码性的层分布是否与受控模型定性一致(中间层>早晚层)
  (b) LC模式(长上下文中回答)与RAG模式(检索后回答)在ℓ*层的激活余弦相似度
  (c) 如果(b)中相似度高, 则支持"LC内部做了检索式操作"的假说

### Failure Modes and Diagnostics
1. 事实不可解码: 所有层probe accuracy≈随机 → 负面结果, 挑战"参数记忆有结构"假设 → 同样可发表
2. 可解码但不可因果操控: patching效果弱 → 结构存在但非证据选择的因果通道 → 仍有价值但贡献弱化
3. 合成→真实不一致: 开源LLM层分布不匹配 → synthetic artifact → 负面结果但需诚实报告
4. 位置/频率混淆: 效果来自positional或token-frequency artifact → 控制实验排除

### Novelty and Elegance Argument
- Self-Route: 路由统计, 不做机制
- P09: ATLAS因果中介, 不在LC LLM
- CLEAR: 冲突定位, 不连接LC/RAG关系
- 本文: 首个在LC LLM内部定位因果性的检索式证据选择子空间, 解释为何LC和RAG行为一致
- 为什么聚焦: 只回答一个问题"为什么LC像检索", 以一个精确的因果实验为核心

## Evaluation Sketch
- 关键指标: 逐层probe accuracy, 聚类质量(Silhouette/ARI), 因果patch log-odds shift
- 成功: ℓ*层probe acc >80%, patch shift >1.0 nats, 控制条件<0.3 nats, 开源LLM层分布定性一致
- 失败: 所有层acc≈随机, patch shift<0.3, 不一致

## Resource Estimate
- 规模: MEDIUM (4-6人周)
- 计算: LOW-MEDIUM — 350M预训练~50 GPU-hours; 探测+patching ~20 GPU-hours; 开源模型inference ~30 GPU-hours
- 数据: Fact-ID语料自建(~1周); 开源模型测试用已知事实
