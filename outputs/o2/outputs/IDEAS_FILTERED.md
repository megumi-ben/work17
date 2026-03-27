# 筛选后的研究 Ideas

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**日期**: 2026-03-19
**Pipeline**: 生成 10 ideas → 可行性筛选（10/10 通过）→ 新颖性快检（10/10 通过）→ 影响力筛选（10/10 通过）→ Prof. He 四维评分（10/10 通过，阈值 12/20）→ 反模式检查 → 10 个存活，推荐 top 6
**景观来源**: outputs/LANDSCAPE.md（25 篇论文，10 个 gaps）
**Codex Thread ID**: 019d0362-ca51-74f2-9a71-579514c6ff1a

---

## 存活 Ideas（按 Prof. He 综合分降序排列）

### Rank 1: Cascade Audits: Optimal Compute-Accuracy Tradeoffs for Online Harm Detection (IDEA-08)
- **Thesis**: 在 wall-clock 预算下最优检测器是廉价筛查 + 稀疏昂贵审计的级联，而非单一均匀精度评分
- **Gap addressed**: G4（计算-精度-延迟权衡理论空白）, G5（可扩展性瓶颈）
- **Core mechanism**: 将检测建模为带 audit cost 的 streaming decision：第一层用免费信号 (loss/entropy/grad norm) 筛掉明显安全/危险样本，第二层仅对灰区做 projected-influence 或 microstep audit，推导阈值与 harm prevalence、audit latency 的关系
- **Non-obvious because**: "检测越准越好"忽略了 detector 自己会吞掉训练步数；最终目标是 fixed-time end accuracy，不是 fixed-step detector AUC
- **Contribution type**: 新 formulation + 理论结果 + 实用策略
- **Risk**: MEDIUM — 理论模型要足够简化又不失真
- **Effort**: 5-7 person-weeks
- **Closest work**: PDS (Gu et al., ICLR 2025 Oral) — delta: PDS 优化样本控制，本工作优化"何时值得计算更贵的检测信号"本身。另外 "Computational Budget Should Be Considered in Data Selection" (2510.16806) 提出预算感知选择但未涉及级联检测框架
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无直接竞品
- **Why this ranks #1**: 兼具理论深度和实用价值。计算-精度权衡是所有在线方法的根本瓶颈，但从未被形式化。级联框架可直接指导工程实践，且负结果（如证明某些信号对灰区无信息量）同样有价值

---

### Rank 2: Sentinel Subspaces: Streaming Validation-Aligned Gradient Residuals for Scalable Harm Detection (IDEA-04)
- **Thesis**: 有害样本的特征是在可信梯度子空间之外持续存在反对齐残差，可通过流式 sketch 追踪
- **Gap addressed**: G5（可扩展性瓶颈）, G8（早期预警机制）
- **Core mechanism**: 用 Oja/CountSketch 维护"最近帮助验证集下降"的低秩梯度子空间；新样本若同时具有高正交残差和对验证方向反对齐则触发抑制（只保留 in-subspace 分量）
- **Non-obvious because**: "正交 = 多样性"只对一半情况成立；只有"正交 + 反验证对齐 + 持续出现"同时成立才是 harm 信号
- **Contribution type**: 新方法
- **Risk**: MEDIUM — trusted subspace 可能被早期噪声污染
- **Effort**: 4-6 person-weeks
- **Closest work**: OGA (Chhabra et al., ICML 2025) — delta: 从离线 gradient outlier detection 变成验证对齐、流式、带抑制动作的在线 detector
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #2**: 流式 sketch 保证 O(k) 内存开销，直接部署于大规模训练。skeleton 实验明确（k=8/16/32 报 AUC 和 overhead），4 周内可完成

---

### Rank 3: Loss is Not Enough: Impossibility and Sufficiency Results for Online Harmful Sample Detection (IDEA-05)
- **Thesis**: 仅使用当前 loss 的检测器在混合损害下无法可靠区分有害和有益样本，而梯度方向统计量是充分的
- **Gap addressed**: G7（检测信号最优性理论空白）, G4（计算-精度权衡）
- **Core mechanism**: 在线性化/teacher-student 模型下构造 clean + shifted + mislabeled + redundant-but-misleading 混合分布，证明 loss 分布可重叠但未来效用符号相反；给出基于 validation-gradient correlation 的可达界
- **Non-obvious because**: "大家都知道 loss 粗糙"不等于论文；formal impossibility 直接给出边界条件，解释为何一大类在线方法必然失效
- **Contribution type**: 理论结果 + diagnostic
- **Risk**: LOW — 即使是纯负结果也有清晰价值
- **Effort**: 3-5 person-weeks
- **Closest work**: Dynamic Loss-Based Reweighting (Sow et al., 2025) — delta: 不是改进 loss-based weighting，而是证明其何时必然失败
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 该领域无 impossibility result
- **Why this ranks #3**: 理论结果永不过时。直接否定当前最流行的 loss-based 方法在混合损害下的可靠性，对整个领域的方法选择有导向意义。低风险、低 effort，适合快速产出

---

### Rank 4: Batch-2 Warning: Predicting Detrimental Samples Within Two Updates (IDEA-06)
- **Thesis**: 有害样本可在前两步内通过其相对于预训练 Fisher 本征空间的残差能量预测
- **Gap addressed**: G8（早期预警机制）, G5（可扩展性）
- **Core mechanism**: 训练起始阶段提取样本 Jacobian/Fisher 投影，度量其落在"将被优化器放大"的主子空间之外的残差能量 + augmentation consistency 形成早预警分数；仅在前 N steps 启用
- **Non-obvious because**: "前两步模型什么都没学到"；但预训练模型的谱结构已编码哪些方向会被放大，随机特征模型也有稳定谱偏置
- **Contribution type**: 经验发现 + 新方法
- **Risk**: HIGH — 可能只在预训练模型上成立，但失败本身也是有价值的边界性结论
- **Effort**: 5-7 person-weeks
- **Closest work**: EL2N/GraNd (Paul et al., NeurIPS 2021) — delta: 从"若干 epoch 后"推进到"1-2 step 内的未来伤害预警"
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #4**: 极高实用价值 — LLM 预训练 1 step = 数万美元计算，若能在 2 步内预警可节省巨大成本。HIGH risk 但负结果同样可发表（"前两步信号不足以预测长期危害"本身就是重要发现）

---

### Rank 5: Suppress, Correct, or Clip? Type-Conditioned Online Interventions for Harmful Training Data (IDEA-07)
- **Thesis**: 一小组在线特征签名可以将样本路由到正确的干预措施，优于任何统一的删除/降权策略
- **Gap addressed**: G6（抑制策略比较缺失）, G3（有害类型学缺失）, G1（端到端框架）
- **Core mechanism**: 用 loss slope、gradient alignment、邻域一致性、augmentation consistency、logit entropy 五类特征识别 harm archetype，在 delete/downweight/relabel/projection-clip 四个动作间做路由；router 在程序化混合损害上训练
- **Non-obvious because**: "没有 harm-type 标签怎么学 router"；router 学的是"哪个动作更有效"而非精确命名 corruption type
- **Contribution type**: 新方法 / diagnostic
- **Risk**: MEDIUM — synthetic-to-real transfer 是主要不确定性
- **Effort**: 6-8 person-weeks
- **Closest work**: Learning to Reweight (Ren et al., ICML 2018) — delta: 从标量权重元学习变成无 clean-val 的离散干预策略选择
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #5**: 直接回答 G6（"什么时候该用哪种抑制策略？"），贡献了可复用的有害样本类型学和干预路由框架

---

### Rank 6: HARMBENCH-Train: A Taxonomy and Benchmark for Online Detrimental Sample Suppression (IDEA-09)
- **Thesis**: 当前在线数据选择方法在不同 harm 类型上以不同原因失败，通过引入可分解的 benchmark 揭示
- **Gap addressed**: G3（有害类型学缺失）, G6（抑制策略比较）
- **Core mechanism**: 构建可控基准，显式操纵 harm type（intrinsic noise, distribution shift, misleading redundancy, poisoning, interaction-induced harm）、severity、出现时机、阶段翻转与 batch interaction；统一报告 final accuracy、wall-clock、false suppression rate、phase recovery
- **Non-obvious because**: "又一个 benchmark"的问题在于常常只增规模不增诊断性；这里缺的是可分解的因果 taxonomy
- **Contribution type**: diagnostic / benchmark
- **Risk**: LOW — 即便结果只是"现有方法普遍不稳"也很有价值
- **Effort**: 3-4 person-weeks
- **Closest work**: AGT (2025) + HarmBench (2024, LLM 安全) — delta: AGT 做认证，HarmBench 面向 LLM 安全红队而非训练数据质量。本工作是首个面向训练时有害样本在线抑制的统一 benchmark
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 3 = **16/20**
- **Anti-pattern flags**: ⚠️ 轻度 "overly trendy" — benchmark 论文近年很多，但本方向（训练时有害样本类型学）确实无此类 benchmark，差异化充分
- **Quick novelty**: LIKELY NOVEL — HarmBench 面向 LLM 安全推理阶段，与训练数据质量无关
- **Why this ranks #6**: 低风险高回报的基础设施贡献。为整个研究领域提供统一评测平台，后续所有方法论文都需要引用。effort 最低（3-4 周首版）

---

## 额外存活 Ideas（通过 He 评分但未进入 top 6 推荐）

### Rank 7: Quarantine, Don't Prune (IDEA-01)
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Risk**: MEDIUM | **Novelty**: LIKELY NOVEL | **Anti-pattern**: 无
- **简评**: 延迟重放概念新颖，但需要精确估计"何时重放"，调参风险较高

### Rank 8: Harm is Relational — Antagonism Graphs (IDEA-02)
- **He Score**: Longevity 4 + Passion 3 + Application 3 + Uniqueness 5 = **15/20**
- **Risk**: MEDIUM | **Novelty**: LIKELY NOVEL | **Anti-pattern**: ⚠️ 轻度 "overly niche" — 成对梯度对抗在样本级研究中无先例，审稿人可能需要更多说服
- **简评**: 概念最新颖，但实验设计复杂（需要构造 batch interaction 场景），effort 偏高

### Rank 9: One-Step Counterfactual Auditing (IDEA-03)
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Risk**: HIGH | **Novelty**: LIKELY NOVEL | **Anti-pattern**: 无
- **简评**: 因果伤害估计框架优美，但 HIGH risk（符号稳定性）使其需要更多理论支撑

### Rank 10: Gradient Firebreaks (IDEA-10)
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Risk**: MEDIUM | **Novelty**: NEEDS DEEPER CHECK — "Beyond Memorization: Gradient Projection Enables Selective Learning in Diffusion Models" (arXiv:2512.11194) 在扩散模型上做了类似的梯度投影选择性学习，需确认差异化
- **Anti-pattern**: 无
- **简评**: 方向级裁剪 vs 标量降权的区分清晰有力，但需进一步确认与梯度投影文献的差异

---

## 淘汰 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| — | 无淘汰 | — | 所有 10 个 ideas 均通过可行性、新颖性、影响力和 He 评分（≥15/20, 阈值 12/20）|

---

## 存活 Ideas 风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-03 (Counterfactual Auditing), IDEA-06 (Batch-2 Warning) |
| MEDIUM | 6 | IDEA-01, IDEA-02, IDEA-04, IDEA-07, IDEA-08, IDEA-10 |
| LOW | 2 | IDEA-05 (Loss Impossibility), IDEA-09 (HARMBENCH-Train) |

---

## 建议的下一步
1. 运行 `/idea-screen` 对 top 6 ideas 进行深度多维筛选（新颖性交叉验证 + 审稿人模拟 + 战略评估）
2. 运行 `/idea-refine` 对 #1 (Cascade Audits) 和 #2 (Sentinel Subspaces) 进行迭代精炼
3. 景观数据充分（已运行 `/lit-survey`），无需重跑

---

## 方法论说明
- 头脑风暴模型: gpt-5.4, xhigh reasoning effort
- 筛选 pipeline: 可行性 → 新颖性快检 (2-3 searches/idea) → 影响力 → Prof. He 四维 (阈值 12/20) → 反模式检查
- 新颖性检查为快速检索；运行 `/idea-screen` 可获得深度新颖性验证
- He 评分为研究者无关评估（未获取用户偏好信息），Passion 维度默认 3 分
