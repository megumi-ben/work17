# 生成的研究 Ideas（原始）

**方向**: 对抗性元数据下的真实技能路由：canonicalization 与随机 shortlist 能否抑制 skill hijacking？
**日期**: 2026-03-20
**模型**: Claude (fallback — Codex MCP 不可用，单模型模式，多样性可能降低)
**景观来源**: outputs/LANDSCAPE.md（23篇论文的系统性文献调研）
**生成 Ideas 数**: 10
**Codex thread ID**: N/A (fallback mode)

---

## IDEA-01: ToolCanon: 结构化 Canonicalization 用于对抗鲁棒的工具选择

- **Thesis**: We show that structured canonicalization — extracting (capability, input_type, output_type, side_effects) tuples and re-rendering via fixed templates — reduces adversarial hijack success rate by 60-80% across ToolHijacker/AMA/ToolTweak attacks, while paraphrasing only achieves 10-20% reduction.
- **Gap addressed**: G1（无工作系统研究元数据canonicalization作为防御）、G4（paraphrasing已被证明脆弱）
- **Core mechanism**: 不同于 paraphrasing（保留原始文本结构的表面改写），结构化 canonicalization 执行信息提取+重生成：先由 LLM 从工具描述中提取功能语义四元组 (capability, input_type, output_type, side_effects)，再通过固定模板重新生成标准化描述。这破坏了对抗性文本的结构，因为优化后的 token 序列无法通过语义提取管道存活。
- **Non-obvious because**: 怀疑者会说"canonicalization本身需要LLM，LLM也可能被误导"。但关键insight是：提取四元组是一个有约束的结构化输出任务（类似NER），其输出空间远小于自由文本，因此对抗性修饰被映射到低维空间后自然消失。
- **Contribution type**: new method
- **Risk**: MEDIUM — canonicalization可能损失合法的工具差异化信息，导致regret上升
- **Effort**: 6 person-weeks
- **Closest work**: ToolTweak (arXiv:2510.02554) 的 paraphrasing defense — delta: paraphrasing 保留表面形式，canonicalization 执行语义提取+重生成，信息量显式压缩

---

## IDEA-02: 通过随机 Shortlisting 实现认证鲁棒的工具路由

- **Thesis**: We show that routing over randomly sampled tool subsets (size k from n candidates) and taking majority vote provides certifiable robustness: if the adversary can corrupt at most c tool descriptions, the correct tool is guaranteed to win when k > 2c+1, with regret bounded by O(√(c/k)).
- **Gap addressed**: G2（randomized smoothing未应用于工具选择）、G7（缺乏组合防御理论分析）
- **Core mechanism**: 将 randomized smoothing 从连续空间适配到离散工具选择：不是在输入上加噪声，而是随机采样工具子集进行路由。每次从 n 个工具中均匀采样 k 个，独立路由，最终多数投票。这在数学上等价于一个超几何分布下的鲁棒性证明：被污染工具在 k-子集中的期望数量可以被精确计算，从而提供认证半径。
- **Non-obvious because**: 怀疑者会说"子集采样会丢失正确工具"。但正确工具在每个包含它的子集中都会被选中（因为它是最匹配的），而对抗性工具只有在正确工具缺席时才有机会——通过控制 k 和采样次数可以使正确工具缺席概率任意小。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 离散工具空间与连续空间的 smoothing 理论差异大，理论保证可能过于松弛以至于实际无用
- **Effort**: 8 person-weeks
- **Closest work**: Randomized smoothing (ICML 2019, Cohen et al.) + Enhancing Robustness of LLM-Driven MAS (arXiv:2507.04105) — delta: 前者是连续空间分类器，后者是多代理共识；本工作是离散工具选择的随机子集采样+投票

---

## IDEA-03: ToolRouteBench: 多维元数据扰动下的 Hijack-Regret 双指标基准

- **Thesis**: We show that the four metadata perturbation dimensions (name, description, schema, order) exhibit dramatically different hijack-regret tradeoff profiles: description perturbation achieves highest hijack rate but also highest regret, while order perturbation achieves moderate hijack with near-zero regret, revealing that current single-dimension evaluations miss critical interaction effects.
- **Gap addressed**: G3（缺乏统一benchmark）
- **Core mechanism**: 构建一个受控评估框架，将工具集固定（基于 ToolBench 子集），然后系统性地施加4类扰动（name重命名、description重写、schema参数修改、order重排列）。每类扰动设5个强度级别。关键创新是同时测量两条曲线：(1) hijack rate（对抗性工具被选中的比例）vs 扰动强度，(2) task regret（因错误选择导致的任务完成度损失）vs 扰动强度。通过 hijack-regret 散点图可以分离"有害的成功劫持"和"无害的偏好漂移"。
- **Non-obvious because**: 怀疑者会说"已有 MCPTox 和 ASB 等基准"。但现有基准不区分扰动维度，也不测量 regret。hijack 本身不等于伤害——如果被劫持到一个功能等价的工具，regret 为零。分离 hijack 和 regret 是理解防御有效性的前提。
- **Contribution type**: diagnostic / new formulation
- **Risk**: LOW — 基准构建方法论成熟，主要工作量在工程和实验设计
- **Effort**: 5 person-weeks
- **Closest work**: MCPTox (arXiv:2508.14925) — delta: MCPTox 测试工具中毒的 ASR 但不区分扰动维度，不测量 regret，不提供扰动强度曲线

---

## IDEA-04: Canonicalization + Randomized Shortlist 防御栈：三种路由机制的系统性对比

- **Thesis**: We show that the combination of canonicalization and randomized shortlisting achieves super-additive defense — reducing hijack rate to <5% where each alone only achieves 30-40% reduction — because canonicalization eliminates description-level attacks while randomization eliminates order-level attacks, and their failure modes are orthogonal.
- **Gap addressed**: G1, G2, G6, G7（组合防御的系统性评估和理论分析）
- **Core mechanism**: 设计三种路由机制的受控对比实验：(A) Raw routing（原始元数据直接路由），(B) Canon routing（先 canonicalize 工具描述再路由），(C) Canon+Random routing（先 canonicalize 再随机抽取子集路由）。在 ToolBench 上，使用 ToolHijacker、AMA、ToolTweak 三种 SOTA 攻击，分别施加 name/description/schema/order 四维扰动。核心 insight：canonicalization 和 randomization 各自防御不同的攻击维度——canonicalization 消除描述/名称中的对抗性修饰（因为信息被压缩），randomization 消除排序偏差和子集选择偏差（因为每次看到的工具子集不同）。
- **Non-obvious because**: 怀疑者会说"两个弱防御的组合不一定更强——自适应攻击可能同时绕过两者"。这正是需要实验验证的：论文的价值在于 (a) 如果超加性成立，解释为什么（正交性假说），(b) 如果不成立（负结果），揭示组合失败的机制。两种结果都可发表。
- **Contribution type**: empirical finding + new method
- **Risk**: MEDIUM — 超加性效果可能不存在，但负结果同样有价值
- **Effort**: 8 person-weeks
- **Closest work**: BiasBusters (arXiv:2510.00307) 的 subset filtering + uniform sampling — delta: BiasBusters 在非对抗性偏差场景下验证，本工作在 SOTA 对抗性攻击下系统评估，并加入 canonicalization 层

---

## IDEA-05: 位置偏差作为攻击放大器：Order 扰动与元数据操纵的交互效应

- **Thesis**: We show that position bias acts as a multiplicative amplifier for metadata manipulation attacks — placing an adversarially-optimized tool in the first position increases hijack rate by 15-25% compared to random placement — and that order randomization alone eliminates this amplification effect, providing a zero-cost defense layer.
- **Gap addressed**: G5（位置偏差与对抗攻击的交互未被研究）
- **Core mechanism**: 在固定的元数据攻击（如 ToolTweak 的描述优化）之上，系统性地变化对抗性工具的位置（first, middle, last, random），测量 hijack rate 的变化。关键假说：LLM 的位置偏差（primacy bias）使得放在首位的工具获得不成比例的注意力权重，这与元数据优化形成协同效应。如果假说成立，简单的 order randomization（零额外成本）就能消除这部分放大效应。
- **Non-obvious because**: 怀疑者会说"位置偏差是已知的，加 randomization 是显然的"。但关键问题是 interaction effect 的量级：如果位置偏差仅贡献 2% 的 hijack 率提升，order randomization 不值得研究；如果贡献 15-25%（即放大效应），则 order randomization 成为最低成本的防御层。量化这个交互效应本身就是贡献。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验设计简单，结果无论正负都有价值
- **Effort**: 3 person-weeks
- **Closest work**: BiasBusters (arXiv:2510.00307) position bias analysis — delta: BiasBusters 研究非对抗场景下的位置偏差，本工作研究位置偏差与对抗性攻击的交互放大效应

---

## IDEA-06: BiasBusters 在对抗场景下的压力测试：均匀采样能否抵御优化攻击？

- **Thesis**: We show that BiasBusters' uniform sampling defense degrades catastrophically under AMA-level attacks — the defense reduces non-adversarial bias by 70% but only reduces adversarial hijack rate by 15% — because optimized adversarial metadata dominates the selection regardless of sampling strategy.
- **Gap addressed**: G6（BiasBusters 未在对抗性场景下评估）
- **Core mechanism**: 复现 BiasBusters 的子集过滤+均匀采样防御，然后在其上运行三种 SOTA 攻击（ToolHijacker 梯度优化、AMA 黑盒 ICL 优化、ToolTweak 迭代操纵）。关键 insight：均匀采样消除了 selection bias（非对抗性偏差），但对抗性元数据的"吸引力"是绝对的而非相对的——在任何子集中只要对抗性工具存在，它就会被选中。这说明 randomization alone 不够，需要 canonicalization 来削弱对抗性元数据的绝对吸引力。
- **Non-obvious because**: 怀疑者可能认为"均匀采样天然提供了随机化保护"。但随机化只帮助当问题是概率性的（如位置偏差）——当对抗性工具的描述被优化到在任何上下文中都占主导时，采样只改变它是否出现在子集中，不改变它出现时的选择概率。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验可控，预期结果（负面）和意外结果（正面）都有价值
- **Effort**: 4 person-weeks
- **Closest work**: BiasBusters (arXiv:2510.00307) — delta: 在对抗性攻击场景下评估，而非仅评估自然偏差缓解

---

## IDEA-07: 语义不变性作为 Canonicalization 质量诊断

- **Thesis**: We show that semantic invariance test suites (metamorphic transforms from [P18]) can serve as a quantitative diagnostic for canonicalization quality: a good canonicalization function should increase invariance score from ~60% (raw) to >90% (canonicalized), and canonicalization methods that fail this invariance test also fail under adversarial attacks.
- **Gap addressed**: G8（语义不变性测试未用于评估 canonicalization）
- **Core mechanism**: 将 Semantic Invariance (P18) 的 8 种语义保持变换（identity, paraphrase, fact reordering, expansion, contraction 等）直接应用为 canonicalization 的质量度量。对于每种 canonicalization 方法（paraphrasing、structured extraction、IB compression），测量其在变换前后路由结果的一致性。如果 canonicalization 能将描述映射到真正的"规范形式"，则变换后的描述应产生相同的规范形式，从而相同的路由结果。
- **Non-obvious because**: 怀疑者会说"这只是把两个测试拼在一起"。但 insight 是：语义不变性测试可以在没有对抗性攻击的情况下预测 canonicalization 方法的对抗鲁棒性——如果一个方法连语义等价变换都不能保持一致，它面对对抗性变换必然更弱。这提供了一个廉价的代理指标来评估防御质量。
- **Contribution type**: diagnostic / new formulation
- **Risk**: MEDIUM — 语义不变性和对抗鲁棒性之间的相关性可能弱于预期
- **Effort**: 4 person-weeks
- **Closest work**: Semantic Invariance in Agentic AI (arXiv:2603.13173) — delta: 原文研究不变性本身，本工作将其作为防御质量的代理指标

---

## IDEA-08: 对抗性工具污染下随机 Shortlisting 的 Regret 紧致界

- **Thesis**: We show that for n tools with c adversarially corrupted, randomized shortlisting with subset size k achieves a regret bound of O(c/(n-c) · 1/√T) when k ≥ n/2, and this bound is tight up to logarithmic factors, establishing fundamental limits on the robustness-utility tradeoff.
- **Gap addressed**: G7（缺乏组合防御的理论分析）
- **Core mechanism**: 将工具选择建模为对抗性 bandit 问题的变体：n 个 arms 中有 c 个被对抗者污染（描述被修改以提升其被选中的概率）。路由器在每轮从 n 中均匀采样 k 个工具呈现给 LLM，LLM 选择一个。Regret 定义为实际选择与最优未污染选择之间的任务完成度差。通过分析被污染工具在随机子集中的出现概率（超几何分布）和 LLM 在无污染子集中的正确率，可以推导 regret 关于 k, c, n 的闭式界。
- **Non-obvious because**: 怀疑者会说"这只是标准 bandit 理论的包装"。但关键差异是：(1) 对抗者不控制 reward，而是控制 arm 的描述以影响 selection policy；(2) LLM 路由器不是已知的 policy，需要对其行为做合理假设（如在无污染子集中以概率 p_correct 选择最优）。这两个差异使得标准 bandit 界不直接适用。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 需要对 LLM 路由行为做简化假设，假设可能过强导致理论与实践脱节
- **Effort**: 10 person-weeks
- **Closest work**: Randomized smoothing (Cohen et al., ICML 2019) 的认证半径 + Adversarial bandit regret bounds (Auer et al., 2002) — delta: 两者的交叉——在描述空间被对抗性污染而非 reward 被操纵的设定下，分析随机子集选择的 regret

---

## IDEA-09: 信息瓶颈 Canonicalization：原则性描述压缩实现对抗鲁棒路由

- **Thesis**: We show that training a lightweight Information Bottleneck (IB) extractor to compress tool descriptions to minimal sufficient statistics for task matching achieves 3x better hijack-rate reduction than paraphrasing, because the IB objective explicitly minimizes description entropy while preserving task-relevant mutual information, systematically destroying adversarial signals that are by definition task-irrelevant.
- **Gap addressed**: G1（缺乏系统性 canonicalization 方法）、G4（需要比 paraphrasing 更强的方案）
- **Core mechanism**: 受 IBProtector (NeurIPS 2024) 启发，但将 IB 原理从 prompt 压缩迁移到工具描述压缩。训练一个小型编码器-解码器：编码器将工具描述映射到低维表示 z，解码器从 z 重建标准化描述。IB 目标函数 min I(desc; z) - β·I(z; task_match) 确保 z 只保留与任务匹配相关的信息。对抗性修饰（如优化后的 token 序列）本质上是与任务匹配正交的信息，因此被 IB 目标压缩掉。
- **Non-obvious because**: 怀疑者会说"IB 需要训练数据，攻击者可以在训练分布内优化"。但 IB 的美妙之处在于其目标函数不依赖具体攻击——它压缩所有与任务匹配无关的信息，包括未见过的攻击模式。此外，IB 压缩后的描述空间远小于原始空间，对抗性搜索空间指数级缩小。
- **Contribution type**: new method
- **Risk**: MEDIUM — IB 训练需要（工具描述, 任务, 最优匹配）三元组数据集，质量对性能影响大
- **Effort**: 8 person-weeks
- **Closest work**: IBProtector (NeurIPS 2024, arXiv:2404.13968) — delta: IBProtector 压缩用户 prompt 以防 jailbreak，本工作压缩工具描述以防 tool hijacking，target 不同且技术适配不同（需处理结构化元数据而非自由文本）

---

## IDEA-10: Schema 指纹：参数结构 Canonicalization 检测并抵御 Schema 层攻击

- **Thesis**: We show that schema-level attacks (parameter renaming, type inflation, optional-to-required promotion) account for 20-30% of AMA's hijack success, and a simple schema canonicalization (sorted keys, normalized types, stripped decorations) + structural fingerprinting reduces schema-level hijack rate to <3% at zero task regret cost.
- **Gap addressed**: G1（schema 维度的 canonicalization）
- **Core mechanism**: 现有工作（ToolTweak, ToolHijacker）主要关注 description/name 攻击，但 AMA (P05) 明确包含 schema 优化。Schema 攻击通过修改参数名称（使其更"吸引人"）、添加冗余参数、或改变参数类型来提升工具的被选择概率。防御：(1) 将 schema 规范化为标准形式（按字母排序键、统一类型表示、移除描述性修饰），(2) 计算结构指纹（参数数量、类型分布、必选/可选比例），(3) 使用指纹聚类检测功能等价但 schema 被修改的工具。
- **Non-obvious because**: 怀疑者会说"schema 在工具选择中的影响很小"。这正是需要实验验证的假说——如果 schema 贡献 20-30% 的 hijack 成功率（如 AMA 中所暗示），则 schema canonicalization 是一个被忽视的低垂果实。如果贡献 <5%（负结果），同样有价值——说明防御资源应集中在 description 维度。
- **Contribution type**: empirical finding + new method
- **Risk**: LOW — 实验设计直接，schema canonicalization 实现简单
- **Effort**: 4 person-weeks
- **Closest work**: AMA (NeurIPS 2025, arXiv:2508.02110) — delta: AMA 在攻击端使用 schema 优化但不分析 schema 的独立贡献，本工作独立量化 schema 攻击的影响并提出专门防御

---
