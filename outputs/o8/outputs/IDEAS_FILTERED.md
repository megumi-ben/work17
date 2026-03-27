# 筛选后的研究 Ideas

**方向**: 长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）
**日期**: 2026-03-18
**Pipeline**: 生成 10 个 ideas → 可行性筛选 → 新颖性快检 → 影响力筛选 → He 四维筛选 → 9 个存活
**Landscape 来源**: outputs/LANDSCAPE.md（完整文献调研，23篇论文）
**Codex thread ID**: 019d0042-8beb-7ca3-bff7-3158a873344d

---

## 存活 Ideas（按 He 综合评分降序排列）

### Rank 1: CiteArena: A Benchmark for Position Bias in Multi-Evidence Synthesis (IDEA-04)
- **论点**: 单needle基准忽略了长上下文的主要失败模式；本工作构建需要聚合多个分散事实并提供可验证引用的评估任务
- **解决的 Gap**: G4（缺乏面向多证据聚合的位置偏置评估基准）
- **核心机制**: 变化支持证据数量（2-8）、冲突率（0%-50%）、冗余度和引用粒度；提供金标答案、最小支持集和采样排列控制组；合成档案+人工编写测试集
- **非显而易见因为**: 现有needle任务看似足够，但仅当检索是瓶颈时成立；它们不测试模型能否组合2-4个事实并引用正确的源段落
- **贡献类型**: benchmark + diagnostic
- **风险**: LOW — 即使只展示当前系统在该基准上崩溃也有价值
- **工作量**: 3-5 人周
- **最近似工作**: Lost in the Middle 式 needle 检索 — delta: 多证据综合+引用忠实度标签
- **He 评分**: 持久性 5 + 热情 3 + 应用性 5 + 独特性 4 = **17/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 未找到同时评估位置偏置+多证据聚合+引用忠实度的基准
- **为何排名第一**: 基准是社区公共品，持久性最高；直接填补G4（HIGH置信度gap），且为后续所有去偏方法提供标准化评估平台。低风险、高回报。

---

### Rank 2: From Position Bias to Citation Distortion: A Counterfactual Mediation Framework (IDEA-01)
- **论点**: 引用错误主要由位置注意力偏斜中介而非检索噪声，通过估计 `position → attention → evidence choice → citation` 的因果链
- **解决的 Gap**: G1（缺乏统一的"引用失真"定量建模框架）
- **核心机制**: 固定证据集，仅置换位置，记录 attention/attribution/citation，估计直接效应与间接效应
- **非显而易见因为**: 怀疑论者会说引用错误来自检索质量差；但内容固定时位置改变引用已证伪此说
- **贡献类型**: new formulation + diagnostic
- **风险**: LOW — 即使中介效应较弱也具信息价值
- **工作量**: 2-3 人周
- **最近似工作**: Found in the Middle — delta: 端到端引用失真因果归因
- **He 评分**: 持久性 5 + 热情 3 + 应用性 4 + 独特性 4 = **16/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 因果中介分析已用于LLM，但未用于位置偏置→引用失真的特定链条
- **为何排名第二**: 建立该领域的因果理论框架，工作量最小（2-3周），是理想的"先发"论文。与CiteArena互补——前者提供评估工具，本文提供分析框架。

---

### Rank 3: Compositional Position Bias in Multi-Hop Long-Context Reasoning (IDEA-08)
- **论点**: 位置偏置在跳数间超线性复合，因为早期有偏选择修剪了可达证据图
- **解决的 Gap**: G8（去偏方法在多跳推理中未验证）
- **核心机制**: 构建任务——第1跳识别桥接实体，后续跳需要下游证据；仅交换桥接证据位置，度量最终支持回召率；添加逐跳重校准
- **非显而易见因为**: 多跳偏置若只是重复单跳偏置则线性增长；超线性崩溃意味着第一跳改变了整个搜索空间
- **贡献类型**: empirical finding + new method
- **风险**: MEDIUM — 任务构建须干净隔离跳结构
- **工作量**: 4-6 人周
- **最近似工作**: PINE — delta: 跳级错误传播分析 + 逐跳校正方法
- **He 评分**: 持久性 4 + 热情 3 + 应用性 5 + 独特性 4 = **16/20**
- **反模式标记**: ⚠️ 轻度"A+B拼接"风险（多跳+去偏），但超线性复合的核心假设是独立的机制性洞察，而非简单组合
- **新颖性快检**: NEEDS DEEPER CHECK — 多跳去偏有相关工作（Causal Walk），但聚焦于位置偏置的复合效应是新的角度
- **为何排名第三**: 实用性极高——多跳推理是RAG的核心场景，且逐跳校正方法具有直接工程价值。

---

### Rank 4: Why Autoregressive Transformers Cannot Be Citation-Unbiased Without External Set Memory (IDEA-09)
- **论点**: 标准自回归transformer无法统一近似带忠实源归因的排列不变证据聚合，通过证明对称性破缺下界
- **解决的 Gap**: G1（引用失真理论建模）, G3（动态传播建模）
- **核心机制**: 将引用忠实聚合形式化为带归因约束的集合函数，证明有界深度自回归attention纠缠顺序和归因
- **非显而易见因为**: 标准反驳是规模可以学会内部排序；下界表明限制是架构性的
- **贡献类型**: theoretical result
- **风险**: HIGH — 定理可能仅对受限模型类成立
- **工作量**: 6-10 人周
- **最近似工作**: Wu et al. ICML 2025 — delta: 从解释偏置到不可能性结果
- **He 评分**: 持久性 5 + 热情 3 + 应用性 3 + 独特性 5 = **16/20**
- **反模式标记**: 无
- **新颖性快检**: NEEDS DEEPER CHECK — 相关不可能性结果存在（逆排列学习的不可能性），但引用忠实聚合的特定角度未见
- **为何排名第四**: 如果成功，这是一篇"改变思路"的论文——证明位置偏置对引用忠实性的限制是架构性而非训练性的，直接指出解决方向（外部集合记忆）。

---

### Rank 5: Set-Then-Say: Latent Evidence Slates for Position-Bias-Aware Citation (IDEA-10)
- **论点**: 强制模型在生成前将长上下文压缩为无序潜在证据板可大幅减少引用失真
- **解决的 Gap**: G1, G2, G5, G8（最宽覆盖）
- **核心机制**: 添加小型潜在模块选择k项支持板+排列一致性正则化；解码器仅从板中引用
- **非显而易见因为**: 这不是重排序——板是联合学习以在多个相互约束的事实间保持引用忠实度
- **贡献类型**: new method
- **风险**: MEDIUM — 需要训练和仔细的消融
- **工作量**: 6-8 人周
- **最近似工作**: ReFaRAG — delta: 学习的排列不变支持集瓶颈 vs 重排检索文档
- **He 评分**: 持久性 4 + 热情 3 + 应用性 5 + 独特性 4 = **16/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 未找到"潜在证据板"概念的先前工作
- **为何排名第五**: 与IDEA-09理论上互补（IDEA-09说"必须有外部集合记忆"，本文就是那个记忆）。覆盖最多gaps，但需要更多工程投入。

---

### Rank 6: Debate Does Not Debias: Shared Positional Priors in Multi-Agent RAG (IDEA-02)
- **论点**: 多agent辩论因同步相关的首尾先验而加剧引用失真，通过位置校准后的证据后验辩论来修复
- **解决的 Gap**: G2（RAG多agent辩论+注意力校准）, G8（多证据综合去偏）
- **核心机制**: 每个agent先将文档转换为校准证据卡+不确定性，然后在无序证据图上辩论
- **非显而易见因为**: 独立agent平均化偏置的直觉在共享上下文下不成立
- **贡献类型**: new method + empirical finding
- **风险**: MEDIUM — 收益取决于agent偏置的相关程度
- **工作量**: 4-6 人周
- **最近似工作**: MADAM-RAG — delta: 排列感知辩论 + 引用忠实度评估
- **He 评分**: 持久性 4 + 热情 3 + 应用性 5 + 独特性 3 = **15/20**
- **反模式标记**: ⚠️ 轻度"A+B拼接"风险（MADAM-RAG + Found-in-the-Middle），但核心洞察——agent偏置相关性——是独立的发现
- **新颖性快检**: NEEDS DEEPER CHECK — DReaMAD (2026) 讨论了辩论中的偏置放大，但未涉及位置偏置
- **为何排名第六**: 直接面向工业RAG系统，落地价值高。如果能定量展示"辩论放大位置偏置"的反直觉发现，论文本身就很有冲击力。

---

### 非推荐但保留的 Ideas（Rank 7-9）

### Rank 7: Plan-Then-Cite: A Causal Test of Input-Output Position-Bias Coupling (IDEA-05)
- **He 评分**: 持久性 4 + 热情 3 + 应用性 4 + 独特性 4 = **15/20**
- **简评**: 优雅的因果测试设计，HIGH风险但负结果同样可发表。与IDEA-01/03互补。
- **反模式标记**: 无

### Rank 8: Bias Echoes: Tracing How Input Position Bias Becomes End-of-Output Hallucination (IDEA-03)
- **He 评分**: 持久性 4 + 热情 3 + 应用性 3 + 独特性 4 = **14/20**
- **简评**: 机制性追踪工作，学术价值高但应用性偏弱。适合偏理论的团队。
- **反模式标记**: 无

### Rank 9: Scaling Laws of Citation Distortion (IDEA-06)
- **He 评分**: 持久性 4 + 热情 3 + 应用性 3 + 独特性 3 = **13/20**
- **简评**: 有用的描述性工作，但独特性偏弱（计算密集，大实验室更有优势）。
- **反模式标记**: ⚠️ 轻度"规模依赖"——结论的力度可能取决于是否覆盖足够大的模型

---

## 被淘汰的 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-07 | Needle Retrieval Is Not Evidence Aggregation: PaTH/HoPE评估 | He 四维筛选 | 评分 11/20 — 持久性 3（评估研究老化快）, 独特性 2（任何有算力的实验室都能做，无法形成独特贡献） |

---

## 存活 Ideas 风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-09（理论不可能性）, IDEA-05（因果测试） |
| MEDIUM | 4 | IDEA-02, IDEA-03, IDEA-08, IDEA-10 |
| LOW | 3 | IDEA-01, IDEA-04, IDEA-06 |

---

## 建议下一步
1. 对 top 2 ideas（IDEA-04 CiteArena + IDEA-01 因果中介框架）运行 `/idea-screen` 进行深度多维筛选
2. 对筛选后的 #1 idea 运行 `/idea-refine` 进行迭代精炼
3. **推荐组合策略**: IDEA-04（基准）+ IDEA-01（框架）可组合为一篇完整论文——先建立因果分析框架，再用新基准验证

---

## 方法说明
- 头脑风暴模型: gpt-5.4, reasoning effort: xhigh
- 筛选 pipeline: 可行性 → 新颖性快检(2-3次搜索/idea) → 影响力 → He 四维(阈值12/20) → 反模式检查
- 新颖性检查为快速版（每idea 2-3次搜索）；运行 `/idea-screen` 获得深度新颖性验证
- He 评分中"热情"维度默认为3（用户未提供偏好信息）
