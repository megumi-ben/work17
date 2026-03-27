# 生成的研究 Ideas（原始版）

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**日期**: 2026-03-19
**模型**: gpt-5.4 (xhigh reasoning)
**景观来源**: outputs/LANDSCAPE.md（25 篇论文，10 个 gaps）
**生成数量**: 10
**Codex Thread ID**: 019d0362-ca51-74f2-9a71-579514c6ff1a

---

## IDEA-01: Quarantine, Don't Prune: Stage-Aware Deferred Replay for Online Harmful Sample Suppression
- **Thesis**: We show that 具有短期负效用的样本应被暂时隔离而非删除，通过在线估计阶段条件效用翻转实现延迟重放
- **Gap addressed**: G1（端到端框架缺失）, G2（动态性建模不足）, G6（抑制策略比较缺失）
- **Core mechanism**: 维护每个样本的短期效用轨迹（基于 validation-aligned gradient 的边际贡献），决定隔离或释放；当梯度子空间漂移显著时重放被隔离样本
- **Non-obvious because**: 直觉认为"现在有害就是脏数据，删掉即可"，但少数类、长尾和晚期才有用的难样本会发生效用翻转
- **Contribution type**: 新方法 + 经验发现
- **Risk**: MEDIUM — 阶段边界估计可能是任务相关的
- **Effort**: 5-6 person-weeks
- **Closest work**: EL2N/GraNd (Paul et al., NeurIPS 2021) — delta: 从"几轮后永久静态剪枝"变成"训练中可逆、阶段感知的延迟重放"

---

## IDEA-02: Harm is Relational: Online Antagonism Graphs for Co-Occurrence-Aware Sample Suppression
- **Thesis**: We show that 许多有害样本仅在组合时有害，通过在线建模持续性成对梯度对抗关系实现感知
- **Gap addressed**: G9（样本间交互效应）, G1（端到端框架）
- **Core mechanism**: 对 minibatch 内样本的投影梯度构建流式 antagonism graph，边权是持续性负 cosine 或 validation anti-alignment；动作是重新打包 batch、拆开对抗对，仅高冲突 hub 降权
- **Non-obvious because**: 反对点是"pairwise signal 太噪太贵"，但低秩投影 + 多次共现累积足够稳定，只需 top conflict edges
- **Contribution type**: 新 formulation + 新方法
- **Risk**: MEDIUM — 需要足够重复共现
- **Effort**: 6-7 person-weeks
- **Closest work**: D2 Pruning (ICLR 2024) — delta: 图不再编码静态多样性/难度，而是编码在线梯度对抗并作用于 co-batching

---

## IDEA-03: One-Step Counterfactual Auditing: Causal Harm Estimation During Training Without Shadow Runs
- **Thesis**: We show that 因果伤害可以近乎常数代价估计，通过预条件器近似单步验证集损失变化为每个样本评分
- **Gap addressed**: G1（端到端框架）, G5（可扩展性）, G7（检测信号最优性）
- **Core mechanism**: 用当前优化器预条件器和小 validation micro-set 近似 ΔL_val ≈ -η g_val^T P^{-1} g_i，据此路由 delete/downweight/quarantine，极少量周期性 audit 校准阈值
- **Non-obvious because**: 常见质疑"一阶局部量不能代表长期影响"；但这里需要的是可反复重估的短时符号判断，不是精确长期归因
- **Contribution type**: 新方法
- **Risk**: HIGH — 深层网络非线性下符号稳定性可能不足
- **Effort**: 6-8 person-weeks
- **Closest work**: In-Run Data Shapley (Wang et al., ICLR 2025) — delta: 不是在线归因，而是可操作的即时反事实伤害估计

---

## IDEA-04: Sentinel Subspaces: Streaming Validation-Aligned Gradient Residuals for Scalable Harm Detection
- **Thesis**: We show that 有害样本的特征是在可信梯度子空间之外持续存在反对齐残差，可通过流式 sketch 追踪
- **Gap addressed**: G5（可扩展性）, G8（早期预警）
- **Core mechanism**: 用 Oja/CountSketch 维护"最近帮助验证集下降"的低秩梯度子空间；新样本若同时具有高正交残差和对验证方向反对齐，则触发抑制（只保留 in-subspace 分量）
- **Non-obvious because**: "正交 = 多样性"只对一半情况成立；只有"正交 + 反验证对齐 + 持续出现"同时成立才是 harm 信号
- **Contribution type**: 新方法
- **Risk**: MEDIUM — trusted subspace 可能被早期噪声污染
- **Effort**: 4-6 person-weeks
- **Closest work**: OGA (Chhabra et al., ICML 2025) — delta: 从离线 gradient outlier detection 变成验证对齐、流式、带抑制动作的在线 detector

---

## IDEA-05: Loss is Not Enough: Impossibility and Sufficiency Results for Online Harmful Sample Detection
- **Thesis**: We show that 仅使用当前 loss 的检测器在混合损害下无法可靠区分有害和有益样本，而梯度方向统计量是充分的
- **Gap addressed**: G7（检测信号最优性）, G4（计算-精度权衡理论）
- **Core mechanism**: 在线性化/teacher-student 模型下构造 clean + shifted + mislabeled + redundant-but-misleading 混合分布，证明 loss 分布可重叠但未来效用符号相反；给出基于 validation-gradient correlation 的可达界
- **Non-obvious because**: "大家都知道 loss 粗糙"不等于论文；formal impossibility 直接给出边界条件，解释为何一大类在线方法必然失效
- **Contribution type**: 理论结果 + diagnostic
- **Risk**: LOW — 即使是纯负结果也有清晰价值
- **Effort**: 3-5 person-weeks
- **Closest work**: Dynamic Loss-Based Reweighting (Sow et al., 2025) — delta: 不是改进 loss-based weighting，而是证明其何时必然失败、什么额外信号才是必要的

---

## IDEA-06: Batch-2 Warning: Predicting Detrimental Samples Within Two Updates
- **Thesis**: We show that 有害样本可在前两步内通过其相对于预训练 Fisher 本征空间的残差能量预测
- **Gap addressed**: G8（早期预警）, G5（可扩展性）
- **Core mechanism**: 在训练起始阶段提取样本 Jacobian/Fisher 投影，度量其落在"将被优化器放大"的主子空间之外的残差能量 + augmentation consistency 形成早预警分数；仅在前 N steps 启用
- **Non-obvious because**: 反对点"前两步模型什么都没学到"；但预训练模型的谱结构已编码哪些方向会被放大，随机特征模型也有稳定谱偏置
- **Contribution type**: 经验发现 + 新方法
- **Risk**: HIGH — 可能只在预训练模型上成立，但失败本身也形成边界性结论
- **Effort**: 5-7 person-weeks
- **Closest work**: EL2N/GraNd (Paul et al., NeurIPS 2021) — delta: 从"若干 epoch 后的重要性"推进到"1-2 step 内的未来伤害预警"

---

## IDEA-07: Suppress, Correct, or Clip? Type-Conditioned Online Interventions for Harmful Training Data
- **Thesis**: We show that 一小组在线特征签名可以将样本路由到正确的干预措施，优于任何统一的删除/降权策略
- **Gap addressed**: G6（抑制策略比较）, G3（有害类型学）, G1（端到端框架）
- **Core mechanism**: 用 loss slope、gradient alignment、邻域一致性、augmentation consistency、logit entropy 五类特征识别 harm archetype，在 delete/downweight/relabel/projection-clip 四个动作间做路由；router 在程序化混合损害上训练，不需干净验证集
- **Non-obvious because**: 质疑"没有 harm-type 标签怎么学 router"；router 学的是"哪个动作更有效"，不是语义上精确命名 corruption type
- **Contribution type**: 新方法 / diagnostic
- **Risk**: MEDIUM — synthetic-to-real transfer 是主要不确定性
- **Effort**: 6-8 person-weeks
- **Closest work**: Learning to Reweight (Ren et al., ICML 2018) — delta: 从标量权重元学习变成无 clean-val 的离散干预策略选择

---

## IDEA-08: Cascade Audits: Optimal Compute-Accuracy Tradeoffs for Online Harm Detection
- **Thesis**: We show that 在 wall-clock 预算下最优检测器是廉价筛查 + 稀疏昂贵审计的级联，而非单一均匀精度评分
- **Gap addressed**: G4（计算-精度-延迟权衡）, G5（可扩展性）
- **Core mechanism**: 将检测建模为带 audit cost 的 streaming decision：第一层用免费信号 (loss/entropy/grad norm) 筛掉明显安全/危险样本，第二层仅对灰区做 projected-influence 或 microstep audit，推导阈值与 harm prevalence、audit latency 的关系
- **Non-obvious because**: "检测越准越好"忽略了 detector 自己会吞掉训练步数；最终目标是 fixed-time end accuracy，不是 fixed-step detector AUC
- **Contribution type**: 新 formulation + 理论结果 + 实用策略
- **Risk**: MEDIUM — 理论模型要足够简化又不失真
- **Effort**: 5-7 person-weeks
- **Closest work**: PDS (Gu et al., ICLR 2025 Oral) — delta: PDS 优化样本控制，Cascade Audits 优化"何时值得计算更贵的检测信号"本身

---

## IDEA-09: HARMBENCH-Train: A Taxonomy and Benchmark for Online Detrimental Sample Suppression
- **Thesis**: We show that 当前在线数据选择方法在不同 harm 类型上以不同原因失败，通过引入可分解的 benchmark 揭示
- **Gap addressed**: G3（有害类型学缺失）, G6（抑制策略比较）
- **Core mechanism**: 构建可控基准，显式操纵 harm type（intrinsic noise, distribution shift, misleading redundancy, poisoning, interaction-induced harm）、severity、出现时机、阶段翻转与 batch interaction；统一报告 final accuracy、wall-clock、false suppression rate、phase recovery
- **Non-obvious because**: "又一个 benchmark"的问题在于常常只增规模不增诊断性；这里缺的是可分解的因果 taxonomy，不是更多数据
- **Contribution type**: diagnostic / benchmark
- **Risk**: LOW — 即便结果只是"现有方法普遍不稳"也很有价值
- **Effort**: 3-4 person-weeks
- **Closest work**: AGT (2025) — delta: AGT 做统一认证，HARMBENCH-Train 做统一在线评测并覆盖非攻击型 harm

---

## IDEA-10: Gradient Firebreaks: Direction-Selective Suppression of Harmful Sample Updates
- **Thesis**: We show that 部分有害样本应被方向性裁剪而非全局降权，通过仅移除验证反对齐梯度分量保留其有益信息
- **Gap addressed**: G1（端到端框架）, G6（抑制策略）, G5（可扩展性）
- **Core mechanism**: 将单样本梯度分解为 validation-aligned 与 anti-aligned 两部分，只裁掉后者或投影出 trusted subspace，保留有益分量；对部分污染、弱毒化、错上下文但仍有表征价值的样本尤其关键
- **Non-obvious because**: "这和 reweighting 等价"是错的；标量权重只能整体缩放，不能保留同一样本内的有益方向并去掉有害方向
- **Contribution type**: 新方法
- **Risk**: MEDIUM — 需要稳定的 reference direction 才能做分解
- **Effort**: 4-6 person-weeks
- **Closest work**: Dynamic Loss-Based Reweighting (Sow et al., 2025) — delta: 从 sample-level scalar weighting 变成 direction-level update surgery
