# 生成的研究 Ideas（原始）

**方向**: 长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）
**日期**: 2026-03-18
**模型**: gpt-5.4
**Landscape 来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成数量**: 10
**Codex thread ID**: 019d0042-8beb-7ca3-bff7-3158a873344d

---

## IDEA-01: From Position Bias to Citation Distortion: A Counterfactual Mediation Framework
- **论点**: We show that 引用错误主要由位置注意力偏斜中介（mediate），而非检索噪声，通过估计 `position → attention → evidence choice → citation` 的因果链
- **解决的 Gap**: G1（缺乏统一的"引用失真"定量建模框架）
- **核心机制**: 固定证据集，仅置换位置，记录 attention/attribution/citation，估计直接效应与间接效应；骨架实验：5篇文档QA，其中2篇共同支持答案
- **非显而易见因为**: 怀疑论者会说错误引用来自检索质量差；但如果内容固定而仅位置改变就能转移引用，该反驳不成立
- **贡献类型**: new formulation + diagnostic
- **风险**: LOW — 即使中介效应较弱也具信息价值
- **工作量**: 2-3 人周
- **最近似工作**: Found in the Middle (Hsieh et al.) — delta: 从准确率导向的注意力校准转向端到端的引用失真因果归因

---

## IDEA-02: Debate Does Not Debias: Shared Positional Priors in Multi-Agent RAG
- **论点**: We show that 多agent辩论会因同步相关的首尾先验而加剧引用失真，并通过强制agent在位置校准后的证据后验上辩论来修复
- **解决的 Gap**: G2（RAG多agent辩论未结合注意力校准）, G8（去偏方法在多证据综合中未验证）
- **核心机制**: 每个agent先将文档转换为带不确定性的校准证据卡，然后在无序证据图上辩论；骨架实验：在MADAM-RAG上系统性置换证据顺序
- **非显而易见因为**: 默认直觉是独立agent会平均化偏置；但agent并非独立——它们读取同一有序上下文
- **贡献类型**: new method + empirical finding
- **风险**: MEDIUM — 收益取决于agent偏置的相关程度
- **工作量**: 4-6 人周
- **最近似工作**: MADAM-RAG — delta: 辩论变为排列感知的，评估引用忠实度而非仅答案准确率

---

## IDEA-03: Bias Echoes: Tracing How Input Position Bias Becomes End-of-Output Hallucination
- **论点**: We show that 末尾幻觉源自少数位置主导的潜在模式（latent modes），这些模式在层间混合中存活并在解码后期重新出现，通过估计源位置到输出token的影响核（influence kernel）
- **解决的 Gap**: G3（位置偏置动态传播建模不足）, G5（输入端与输出端位置偏置的因果关联）
- **核心机制**: 计算源位置到每个生成token的跨层/跨时间影响图，拟合低秩动态模型，在解码后期仅消融主导模式；骨架实验：带引用标签的长上下文摘要
- **非显而易见因为**: 怀疑论者认为末尾幻觉只是解码漂移；如果仅抑制输入关联模式就能消除末尾错误，该解释不完整
- **贡献类型**: diagnostic + theoretical result
- **风险**: MEDIUM — 追踪机制精细复杂，但干净的零结果也能分离两个混淆的现象
- **工作量**: 5-7 人周
- **最近似工作**: Hallucinate at the Last — delta: 从描述性的输出位置统计转向机制性的源-输出传播与干预

---

## IDEA-04: CiteArena: A Benchmark for Position Bias in Multi-Evidence Synthesis
- **论点**: We show that 单needle基准忽略了长上下文的主要失败模式，通过构建需要聚合多个分散事实并提供可验证引用的任务
- **解决的 Gap**: G4（缺乏面向多证据聚合的位置偏置评估基准）
- **核心机制**: 变化支持证据数量、冲突率、冗余度和引用粒度；提供金标答案、最小支持集和采样排列控制；骨架实验：合成档案 + 小规模人工编写测试集
- **非显而易见因为**: 现有needle任务看似足够，但仅当检索是瓶颈时成立；它们不测试模型能否组合2-4个事实并引用正确的源段落
- **贡献类型**: benchmark + diagnostic
- **风险**: LOW — 即使只展示当前系统在该基准上崩溃也有价值
- **工作量**: 3-5 人周
- **最近似工作**: Lost in the Middle 式 needle 检索 — delta: 从单证据检索转向多证据综合+引用忠实度标签

---

## IDEA-05: Plan-Then-Cite: A Causal Test of Input-Output Position-Bias Coupling
- **论点**: We show that 如果模型先承诺一个无序证据计划，大部分末尾输出幻觉消失；如果不消失，则输入端和输出端偏置基本解耦
- **解决的 Gap**: G5（输出端与输入端位置偏置的因果关联）
- **核心机制**: 比较直接生成 vs 两阶段pipeline（阶段1输出无序支持集和声明图，阶段2将其语言化）；骨架实验：同一基础模型，无需重训练，长上下文QA/摘要+引用
- **非显而易见因为**: 怀疑论者会说规划只是普遍改善生成质量；关键测试是末尾幻觉的特定集中是否在整体质量受控时消失
- **贡献类型**: empirical finding + causal diagnostic
- **风险**: HIGH — 答案可能是"无耦合"；但该负结果同样重要且可发表
- **工作量**: 3-4 人周
- **最近似工作**: Hallucinate at the Last — delta: 引入可证伪的因果干预而非报告位置相关性

---

## IDEA-06: Scaling Laws of Citation Distortion in Long-Context Evidence Aggregation
- **论点**: We show that 引用失真遵循有效证据密度的相变（phase transition），而非随模型规模平滑单调改善，通过联合缩放模型规模、上下文长度和支持证据数量
- **解决的 Gap**: G6（位置偏置的scaling law不清晰）
- **核心机制**: 定义有效证据密度（如 `#support facts / position-entropy-adjusted context budget`），然后拟合答案准确率、支持回召率和引用忠实度的体制变化；骨架实验：6个开源模型 × 4个上下文长度 × 4个支持证据数量
- **非显而易见因为**: 领域倾向假设更大模型只是弱化偏置；一个尖锐的相变边界意味着架构瓶颈而非仅仅欠训练
- **贡献类型**: empirical finding
- **风险**: LOW — 即使未找到干净的scaling law也是澄清性的
- **工作量**: 4-6 人周
- **最近似工作**: Lost in the Middle — delta: 从单任务U曲线替换为多证据引用失真的跨模型scaling分析

---

## IDEA-07: Needle Retrieval Is Not Evidence Aggregation: A Controlled Evaluation of PaTH and HoPE
- **论点**: We show that 更好的位置编码可以改善检索式位置鲁棒性，同时几乎不改变多证据引用失真，通过在匹配训练预算下将长上下文行为分解为retrieve、combine和cite阶段
- **解决的 Gap**: G7（新型PE是否从根本上消除位置偏置对证据聚合的影响）
- **核心机制**: 保持backbone/data/compute固定，仅替换位置编码，在证据排列下度量各阶段特定鲁棒性；骨架实验：在合成聚合任务上微调小型开源模型
- **非显而易见因为**: 显而易见的信念是修复位置几何就修复整个问题；如果真正的瓶颈是解码时的序列集合聚合，则该信念失败
- **贡献类型**: empirical finding + diagnostic
- **风险**: MEDIUM — 控制困难，但正面或负面的解离都有价值
- **工作量**: 5-8 人周
- **最近似工作**: PaTH Attention — delta: 测试编码增益是否具体转移到证据聚合和引用忠实度，而非一般长上下文检索

---

## IDEA-08: Compositional Position Bias in Multi-Hop Long-Context Reasoning
- **论点**: We show that 位置偏置在跳数间超线性复合，因为早期有偏选择修剪了可达证据图，通过评估逐跳的反事实位置交换
- **解决的 Gap**: G8（去偏方法在多跳推理中的有效性未知）
- **核心机制**: 构建任务，其中第1跳识别桥接实体，后续跳需要下游证据；仅交换桥接证据位置，度量最终支持回召率；添加逐跳重校准替代一次性去偏
- **非显而易见因为**: 怀疑论者会说多跳偏置只是重复的单跳偏置；超线性崩溃会表明第一跳改变了搜索空间本身
- **贡献类型**: empirical finding + new method
- **风险**: MEDIUM — 任务构建须干净隔离跳结构
- **工作量**: 4-6 人周
- **最近似工作**: PINE — delta: 从文档交互用于检索转向跳级错误传播的综合分析，并提出逐跳校正

---

## IDEA-09: Why Autoregressive Transformers Cannot Be Citation-Unbiased Without External Set Memory
- **论点**: We show that 标准自回归transformer搭配单调位置核无法统一近似带忠实源归因的排列不变证据聚合，通过证明对称性破缺下界并在toy构造上验证
- **解决的 Gap**: G1（引用失真的理论建模）, G3（动态传播建模）
- **核心机制**: 将引用忠实聚合形式化为带归因约束的集合函数，证明有界深度自回归attention纠缠顺序和归因（除非添加无序记忆或指针层）；骨架实验：简化attention模型 + 合成反例
- **非显而易见因为**: 标准反驳是规模可以学会内部排序；下界表明限制是架构性的而非优化相关的
- **贡献类型**: theoretical result
- **风险**: HIGH — 定理可能仅对受限模型类成立；但即便如此也有影响力
- **工作量**: 6-10 人周
- **最近似工作**: Wu et al. ICML 2025 — delta: 从解释早期位置偏置进一步到无偏集合聚合+忠实引用的不可能性结果

---

## IDEA-10: Set-Then-Say: Latent Evidence Slates for Position-Bias-Aware Citation
- **论点**: We show that 强制模型在生成前将长上下文压缩为无序潜在证据板（evidence slate）可大幅减少引用失真，通过分离集合选择与序列生成
- **解决的 Gap**: G1（引用失真建模）, G2（位置感知证据聚合）, G5（输入输出偏置耦合）, G8（多证据综合去偏）
- **核心机制**: 添加小型潜在模块，选择k项支持板并带排列一致性正则化；解码器仅可从板中引用，不能直接从完整序列引用；骨架实验：7B模型上的LoRA + 证据洗牌评估
- **非显而易见因为**: 这看起来像重排序，但不是：板是联合学习以在多个相互约束的事实间保持下游引用忠实度的，而非仅仅排序文档
- **贡献类型**: new method
- **风险**: MEDIUM — 需要训练和仔细的消融，但大幅提升和强零结果都有意义
- **工作量**: 6-8 人周
- **最近似工作**: ReFaRAG — delta: 在读取和生成之间插入学习的排列不变支持集瓶颈，而非重排检索文档
