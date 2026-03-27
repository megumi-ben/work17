# 生成的研究 Ideas（原始版）

**方向**: 长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制，证据冲突感知的 RAG 推理
**日期**: 2026-03-18
**模型**: gpt-5.4 (xhigh reasoning effort)
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成数量**: 12
**Codex thread ID**: 019d0042-c2e5-7c40-8cfe-09e50fe7887d

---

## IDEA-01: When Long Context Behaves Like Retrieval: Identifying an Internal Retrieval Geometry in LLMs
- **论点**: We show that LC/RAG 答案重叠源于一个共享的潜在检索几何结构，通过解码在外部证据被消费前哪些记忆化事实被激活来证明。
- **Gap**: G1（长上下文 LLM 的隐式检索效应缺乏机制解释）
- **核心机制**: 使用受控预训练语料（每个事实有唯一 ID），探测中间层状态的潜在事实邻域，然后因果补丁这些邻域以测试冲突检索证据被忽略还是被接受。
- **非显而易见性**: 怀疑者会说"一致仅因为查询简单"；但如果内部状态交换能在 prompt 和检索器不变的情况下翻转证据接受，该论点不成立。
- **贡献类型**: diagnostic
- **风险**: HIGH — 潜在事实识别在无受控训练时很难
- **工作量**: 10-14 人周
- **最近工作**: Self-Route — delta: 提供重叠的机制解释而非路由统计

---

## IDEA-02: Repulsion Fields: Continuous Maps of Parametric Rejection in Retrieval-Augmented Reasoning
- **论点**: We show that 冲突由连续排斥场控制而非二元标签，通过测量逐层的 answer logits 对反事实证据 token 的有符号敏感度来证明。
- **Gap**: G2（从二元冲突检测到连续排斥力场建模）
- **核心机制**: 定义 token/fact 级排斥分数（通过支持性 vs 冲突性反事实替换 + 积分梯度），然后测试排斥场形状是否比句子级冲突定位更好地预测下游失败。
- **非显而易见性**: 怀疑者会说这只是注意力可视化；排斥场测量的是证据是否帮助或损害最终信念状态，而非仅仅访问模式。
- **贡献类型**: diagnostic
- **风险**: LOW — 即使"不存在平滑场"也是对当前二元框架的强负面结果
- **工作量**: 4-6 人周
- **最近工作**: CLEAR — delta: 连续有符号接受/拒绝而非句子级定位

---

## IDEA-03: Cascade States: Layerwise Competition Among Contradictory Documents in Multi-Evidence RAG
- **论点**: We show that 一个早期被接受的文档可以将模型推入吸收冲突状态，从而抑制后续更好的证据。
- **Gap**: G3（多证据间冲突的级联传播机制）
- **核心机制**: 通过因果追踪和文档 dropout 定义证据主导轨迹，测试多文档矛盾错误是否由主导锁定而非简单检索排名解释。
- **非显而易见性**: 明显的反对是"这只是首因偏误"；但如果可靠性线索只能在特定层之前逆转早期主导，则揭示了真正的级联转换。
- **贡献类型**: empirical finding
- **风险**: MEDIUM — 多文档归因复杂但原型实验便宜
- **工作量**: 6-8 人周
- **最近工作**: Long-Context LLMs Meet RAG — delta: 逐层多证据冲突传播机制而非聚合硬负样本效应

---

## IDEA-04: Reasoning Commitments as Conflict Amplifiers in Retrieval-Augmented Chain-of-Thought
- **论点**: We show that 许多冲突错误在早期推理承诺后产生，可通过在承诺点进行步骤条件化冲突否决来减少。
- **Gap**: G4（冲突感知在推理链中的传播）
- **核心机制**: 检测潜在答案熵围绕事实假设崩塌的承诺步骤，将部分推理轨迹与检索证据对比，当检测到矛盾时否决或分支解码。
- **非显而易见性**: 怀疑者会说输入级冲突检测已足够；但许多错误信念是在推理链内部生成的，而非仅从 prompt 继承。
- **贡献类型**: new method
- **风险**: MEDIUM — 承诺检测可能有噪声，但失败仍可证伪关于冲突影响位置的强假设
- **工作量**: 7-10 人周
- **最近工作**: FaithfulRAG — delta: 在线推理时干预而非预生成的 fact 对齐

---

## IDEA-05: Not Just Lost in the Middle: Position-Conditioned Preference for Parametric vs Retrieved Facts
- **论点**: We show that 中间位置降级在冲突下是不对称的：与参数记忆不一致的证据比一致证据受到更大惩罚。
- **Gap**: G5（证据位置效应与参数化偏好的交互）
- **核心机制**: 构建因子设计实验扫描证据位置和先验对齐度，拟合位置-偏好曲面以分离纯注意力衰减与先验条件化拒绝。
- **非显而易见性**: 怀疑者会说这只是又一篇 lost-in-the-middle 论文；关键声明是交互项而非位置的主效应。
- **贡献类型**: empirical finding
- **风险**: LOW — 实验简单，零交互也值得发表
- **工作量**: 3-5 人周
- **最近工作**: Long-Context LLMs Meet RAG — delta: 隔离位置 × 先验对齐而非整体长上下文降级

---

## IDEA-06: How Contradictions Enter Memory: Formation Laws for Intra-Parametric Conflict
- **论点**: We show that 矛盾先验不是通过简单多数投票存储，而是通过频率、时近性和来源一致性的相变形成。
- **Gap**: G6（预训练数据中矛盾信息的参数化编码机制）
- **核心机制**: 在含时变矛盾事实的合成语料上训练小模型，探测模型是存储赢家通吃信念、混合状态还是来源条件化记忆。
- **非显而易见性**: 怀疑者会说太合成了；但如果不模拟矛盾先验如何形成，就无法解释推理时的拒绝行为。
- **贡献类型**: theoretical result
- **风险**: HIGH — 需要自定义训练且行为可能对规模敏感
- **工作量**: 12-16 人周
- **最近工作**: CK-PLUG — delta: 训练时矛盾记忆的形成而非推理时的记忆召回控制

---

## IDEA-07: Early Enough to Matter: The Latency-Accuracy Frontier of Conflict-Aware RAG
- **论点**: We show that 多个当前冲突感知方法在计入端到端延迟后处于 Pareto 被支配状态，浅层 early-exit 探针以更低成本恢复大部分增益。
- **Gap**: G7（冲突检测与解决的实时性系统评估）
- **核心机制**: 标准化检索、探测、重排序和额外解码的延迟计算，然后学习一旦置信度饱和就停止的 early-exit 冲突检测器。
- **非显而易见性**: 常见反对是延迟只是系统脚注；对部署的 RAG 而言，它改变了哪种方法实际最优。
- **贡献类型**: empirical finding
- **风险**: LOW — 仅测量协议本身就有价值且易于复现
- **工作量**: 4-6 人周
- **最近工作**: CLEAR — delta: 部署感知的 Pareto 分析而非纯冲突定位精度

---

## IDEA-08: One Conflict Policy Does Not Fit All: Task-Conditioned Arbitration Between Memory and Retrieval
- **论点**: We show that 参数记忆与检索证据间的最优仲裁规则取决于任务损失几何，可学习为一个小型任务条件化策略。
- **Gap**: G9（任务感知的动态冲突解决策略）
- **核心机制**: 学习一个控制器决定信任记忆/信任证据/交叉检查/弃权等动作，以任务类型和冲突签名为条件，而非使用单一固定解决策略。
- **非显而易见性**: 怀疑者会说这只是路由；路由决定是否使用 RAG，而此策略决定两个来源都可用后如何解决冲突。
- **贡献类型**: new method
- **风险**: MEDIUM — 跨任务泛化非平凡，但失败仍可支持统一策略不足的声明
- **工作量**: 6-9 人周
- **最近工作**: Task Matters — delta: 显式学习的仲裁策略而非观察性发现

---

## IDEA-09: ConflictBench: A Factorial Evaluation Framework for Conflict-Aware Retrieval-Augmented Reasoning
- **论点**: We show that 当前方法过拟合于孤立的冲突维度，通过在统一基准上评估它们（跨粒度、多样性、位置、时间漂移、推理深度和延迟）来证明。
- **Gap**: G10（统一的多维冲突评估框架）
- **核心机制**: 构建带标注冲突因子的基准，包含分解指标如检测 AUROC、证据接受曲线、推理鲁棒性、校准和延迟。
- **非显而易见性**: 简单反对是"基准是增量的"；重点是当前论文甚至不在测量可比较的现象，所以声称的进步部分是基准选择的伪影。
- **贡献类型**: new formulation
- **风险**: LOW — 即使没有方法获胜，领域仍获得统一评估表面
- **工作量**: 5-7 人周
- **最近工作**: Knowledge Conflicts for LLMs: A Survey — delta: 将分类学转化为可执行基准

---

## IDEA-10: Temporary Prior Surgery: Ephemeral Internal Editing to Neutralize Parametric Rejection
- **论点**: We show that 当应用查询局部的、瞬态激活编辑来降低先验主导性时，冲突检索证据变得可用，而无需永久编辑模型。
- **Gap**: G2 + G4（排斥场 + 推理链冲突）
- **核心机制**: 从检索证据中学习转向向量或微型适配器，仅在当前回答跨度内激活，评估它们是否改善对冲突证据的使用而无持久副作用。
- **非显而易见性**: 怀疑者会说这只是回答编辑的变体；但如果干预能泛化到未见事实且在当前查询外消失，则本质不同。
- **贡献类型**: new method
- **风险**: HIGH — 瞬态转向可能脆弱且架构特定
- **工作量**: 8-12 人周
- **最近工作**: Swin-VIB — delta: 查询特定的瞬态先验弱化而非全局偏好调制

---

## IDEA-11: Premise Quarantine: Separating Hypothetical World States from Parametric Memory in Counterfactual RAG
- **论点**: We show that 反事实 RAG 失败是因为假设前提与世界知识先验竞争，显式的前提隔离可减少这种干扰。
- **Gap**: G4 + G9（推理链冲突 + 任务感知解决）
- **核心机制**: 维护一个独立的前提状态重写检索并条件化推理，在任务明确要求前延迟与世界记忆的合并。
- **非显而易见性**: 可能的反对是这只是更好的提示工程；但如果分离在检索和解码时强制执行而非仅靠 prompt 措辞，则本质不同。
- **贡献类型**: new method
- **风险**: MEDIUM — 状态分离必须足够强以经受长推理链
- **工作量**: 6-9 人周
- **最近工作**: Can LLMs Reconcile Knowledge Conflicts in Counterfactual Reasoning? — delta: 前提/世界状态分离的显式机制

---

## IDEA-12: The Credibility-Gap Law: When Retrieved Evidence Can Actually Overturn Parametric Belief
- **论点**: We show that 检索证据仅在跨越由先验置信度和来源可靠性决定的模型特定可信度阈值后才改变模型答案。
- **Gap**: G1 + G2（隐式检索效应 + 连续排斥建模）
- **核心机制**: 在 log-odds 空间中形式化阈值法则，从校准的答案熵估计先验置信度，从检索/来源特征估计证据可靠性，测试阈值是否在解码前预测冲突解决结果。
- **非显而易见性**: 怀疑者会说 CK-PLUG 已经测量了熵变化；但那是事后的。此处声称的是一个生成前的预测法则。
- **贡献类型**: theoretical result
- **风险**: MEDIUM — 法则可能仅分段成立，但这仍有信息量
- **工作量**: 5-8 人周
- **最近工作**: CK-PLUG — delta: 生成前的预测性阈值而非召回率控制指标
