# 生成研究 Idea（原始版）

**研究方向**: 检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害
**日期**: 2026-03-18
**模型**: gpt-5.4
**景观来源**: outputs/LANDSCAPE.md（完整文献调研，25 篇论文）
**生成 Idea 数**: 10
**Codex thread ID**: 019d0140-dd86-7592-9703-76740c28a8f7

---

## IDEA-01: Phase Diagrams of Retrieval-Reasoning Interference
- **论点**: We show that RAG 的帮助/伤害行为可通过低维干扰相图预测，该相图由证据量、位置分散度、语义重叠度和跳间耦合度四个轴构成
- **Gap 对应**: G1（缺乏统一干扰分类学）、G2（推理类型条件下效用边界未建模）
- **核心机制**: 对同一问题实例构建保答案扰动，独立扫描四个干扰轴，拟合每种模型×推理类型的边界，预测 RAG 增益的符号和幅度。骨架实验：500 个 MultiHop-RAG 实例 + 重排金标证据 + 控制干扰项
- **非显然性**: 怀疑论者会说干扰过于基准相关，无法用低维分类学捕获——但匹配因果干预设计使这一点可直接检验
- **贡献类型**: new formulation / diagnostic
- **风险**: LOW — 若不存在低维相边界，该负结果本身也重要
- **预估工作量**: 4-6 人周
- **最近似工作**: Du et al. (EMNLP 2025) — Delta: 从孤立的上下文长度退化扩展到跨多个干扰轴和推理类型的联合预测图

---

## IDEA-02: Reasoning Elasticity: When Retrieval Turns Harmful Across Multi-Hop Reasoning Types
- **论点**: We show that 桥接推理、比较推理、因果推理、数值推理和时间推理具有截然不同的检索效用边界，通过在匹配事实集上测量各类型对新增证据的弹性系数
- **Gap 对应**: G2（推理类型条件下 RAG 效用边界未建模）
- **核心机制**: 将同一底层事实图表达为多种推理形式，扫描证据碎片化程度和干扰项对齐度，估计每种类型边际检索从正到负翻转的阈值
- **非显然性**: 差异可能只是基准伪影——固定事实图设计将推理形式隔离为因果变量
- **贡献类型**: empirical finding / diagnostic
- **风险**: LOW — 若曲线在各类型间塌缩，本身就是挑战当前直觉的强负结果
- **预估工作量**: 3-5 人周
- **最近似工作**: GRADE (EMNLP 2025) — Delta: GRADE 按难度分层，这里直接估计每种推理类型的因果帮助/伤害边界

---

## IDEA-03: When to Stop Retrieving: A Value-of-Information Controller for Multi-Hop RAG
- **论点**: We show that 检索-推理切换可通过在期望信息增益低于估计干扰成本时停止来优化，使用下一步推理假设的不确定性而非仅令牌置信度
- **Gap 对应**: G3（检索-推理相位转换的最优策略缺乏理论基础）
- **核心机制**: 估计增益为下一跳假设熵的降低，估计成本来自之前检索后草稿修改率和注意力扩散，当 gain < cost 时停止。快速验证：嵌入 IRCoT 与固定-k 和 FLARE 对比
- **非显然性**: LLM 不确定性校准差导致决策理论控制不可行——但控制器只需增益与成本的正确排序，不需要精确值
- **贡献类型**: theoretical result + new method
- **风险**: MEDIUM — 理论清晰，但干扰成本估计可能有噪声
- **预估工作量**: 6-8 人周
- **最近似工作**: FLARE (EMNLP 2023)、Stop-RAG (Park et al., NeurIPS 2025 Workshop) — Delta: 从不确定性触发检索/RL-MDP 停止规则到显式的边际信息价值 vs 干扰成本的停止条件

---

## IDEA-04: Propagation Coefficients of Retrieval Noise in Multi-Hop Reasoning Chains
- **论点**: We show that 检索干扰在推理链的各跳之间具有稳定的放大和恢复系数，通过在特定链位置注入控制扰动并测量下游偏差
- **Gap 对应**: G4（干扰在推理链中的传播动态未被定量建模）
- **核心机制**: 强制分步标注推理轨迹，仅在第 k 跳注入不相关/矛盾/位移证据，拟合局部错误如何传播、衰减或自我修正。简单起步：3 跳合成 QA + 单跳扰动
- **非显然性**: CoT 过于随机，不适合跳级建模——但干预平均值仍可暴露稳定的传播统计量
- **贡献类型**: diagnostic / new formulation
- **风险**: MEDIUM — 推理步骤对齐是主要技术难点
- **预估工作量**: 5-7 人周
- **最近似工作**: Zarinkia et al. (2026) — Delta: 从粗粒度的「推理失败」归因到定量的逐步传播动态

---

## IDEA-05: Retrieved Evidence Can Collapse Reasoning: Answer-Invariant Tests for Shortcut Use
- **论点**: We show that RAG 诱导隐性推理短路，通过对比答案相同但中间推理必要性不同的配对上下文，测量步骤忠实度而非答案准确率
- **Gap 对应**: G6（推理短路现象未被系统研究）+ 当前基准的答案正确性偏重局限
- **核心机制**: 创建配对实例——一个上下文真正需要多跳组合推理，另一个泄露表面线索——保持最终答案不变，测量理由有效性、线索消融脆弱性和改写鲁棒性
- **非显然性**: 只要准确率高，短路有什么关系？——反驳：短路依赖的系统恰恰在微小分布偏移下崩溃
- **贡献类型**: diagnostic / new benchmark formulation
- **风险**: LOW — 配对设计成本低，零结果也有信息量
- **预估工作量**: 3-4 人周
- **最近似工作**: RGB (AAAI 2024) — Delta: RGB 广泛研究鲁棒性，这里用答案不变配对隔离检索引发的短路

---

## IDEA-06: Quarantine Before Integration: Reasoning-Protective Retrieval for Multi-Hop RAG
- **论点**: We show that 当检索证据先被隔离为子目标索引原子声明、仅在局部推理提交后再展开时，RAG 帮助更大，减少了草稿干扰
- **Gap 对应**: G7（缺乏推理保护型检索策略）
- **核心机制**: 检索完整段落，压缩为带溯源的原子声明，要求模型在打开原始文本前先写跳局部假设，仅展示可能改变该假设的证据
- **非显然性**: 隐藏原始文本会丢失有用细微差别——反假设：多数失败来自整合过载，更窄的证据接口可改善端到端推理
- **贡献类型**: new method
- **风险**: MEDIUM — 声明提取保真度是主要失败模式
- **预估工作量**: 6-9 人周
- **最近似工作**: FAIR-RAG — Delta: FAIR-RAG 评估证据，这里增加了专门为保护进行中推理链设计的提交-再修订接口

---

## IDEA-07: Same Facts, Different Form: Text vs Graph Retrieval Under Interference
- **论点**: We show that 结构化检索和文本检索在不同区域失败，通过固定事实仅变更表示形式，揭示位置噪声与关系组合负担之间的权衡
- **Gap 对应**: G8（结构化 vs 文本检索的差异性干扰效果未被研究）
- **核心机制**: 为同一证据构建表示匹配的散文段落和图三元组/子图，在相同干扰和排序扰动下比较覆盖率、步骤准确率和鲁棒性
- **非显然性**: 图应该简单地占优因为消除了冗余——实际上它们可能用更难的关系组合换取了检索噪声
- **贡献类型**: empirical finding / diagnostic
- **风险**: LOW — 匹配表示设计干净，即使效果量中等也有用
- **预估工作量**: 4-6 人周
- **最近似工作**: Zarinkia et al. (2026) — Delta: 从实际系统比较 Graph-RAG 到事实相同条件下的表示控制测试

---

## IDEA-08: Bigger Is Not Always Safer: Scaling Laws of Retrieval-Reasoning Interference
- **论点**: We show that 干扰不随模型规模单调减少，通过将伤害分解为上下文过载、干扰项易感性和短路依赖三个分量，跨模型尺寸和架构进行分析
- **Gap 对应**: G5（跨规模干扰差异未被系统研究）、G6
- **核心机制**: 在 dense、MoE 和长上下文模型的尺寸阶梯上评估同一扰动套件，分别拟合长度伤害、语义噪声伤害和短路诱导的缩放指数
- **非显然性**: 更大模型理应在各维度上占优——但更强的模式匹配也可能增加对可信但误导性检索线索的过度信任
- **贡献类型**: empirical finding
- **风险**: MEDIUM — 计算和架构覆盖面将限制声明强度
- **预估工作量**: 5-8 人周
- **最近似工作**: Liu et al. (TACL 2024) — Delta: 从规模依赖的位置偏置到多因素检索干扰缩放法则

---

## IDEA-09: Less Evidence, Better Reasoning: Evidence Bitrate as the Control Knob in Multi-Hop RAG
- **论点**: We show that 每种推理类型存在最优证据比特率，全段落检索常被压缩原子证据所超越，通过扫描每跳检索命题的数量和粒度
- **Gap 对应**: G1、G3、G7
- **核心机制**: 将检索段落压缩为 N 个带溯源的原子命题，变化 N 和声明粒度，追踪各推理类型的准确率-比特率曲线。关键可发表负结果：若不存在稳定最优值
- **非显然性**: 更忠实的证据理应总是更安全——超过一个小比特率后，额外文本可能主要引入竞争词法路径和位置干扰
- **贡献类型**: new formulation + empirical finding
- **风险**: HIGH — 依赖可靠压缩且最优值可能因模型而异，但两种结果都检验了 RAG 的一个强假设
- **预估工作量**: 6-10 人周
- **最近似工作**: Baleen (Khattab et al.)、BRIEF (NAACL 2025) — Delta: Baleen/BRIEF 为效率压缩，这里将压缩视为干扰控制变量并搜索每类推理的最优比特率

---

## IDEA-10: Evidence Carrier or Attention Sink? Causal Mediation of Retrieved Tokens in Multi-Hop RAG
- **论点**: We show that 检索到的 token 通过可分离的有益和有害因果通路影响答案，通过补丁内部激活并测量 span 是传递证据还是仅转移注意力
- **Gap 对应**: G1、G4
- **核心机制**: 在可访问激活的开源模型上，patch 检索 span 或注意力头同时保持其余轨迹不变，估计证据传递 vs 草稿干扰的中介分数，检验这些分数是否能预测检索何时伤害
- **非显然性**: 机制性归因太底层不影响系统设计——若伤害集中在可识别的 span 或 head，立即暗示裁剪、遮蔽或格式化干预
- **贡献类型**: diagnostic / theoretical result
- **风险**: HIGH — 实验栈更难，模型选择影响大
- **预估工作量**: 8-12 人周
- **最近似工作**: Liu et al. (TACL 2024)、Quantifying reliance on external info (arXiv 2410.00857) — Delta: 从描述性注意力-位置效应/整体依赖量化到因果中介分析，区分有益 vs 有害通路
