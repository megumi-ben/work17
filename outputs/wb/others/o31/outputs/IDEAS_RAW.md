# 生成的研究 Ideas（原始）

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量
**日期**: 2026-03-20
**模型**: Claude (单模型模式 — Codex MCP 不可用)
**景观来源**: outputs/LANDSCAPE.md (完整文献调研)
**生成 Ideas 数量**: 10
**Codex thread ID**: N/A (⚠️ Codex MCP 不可用，使用 Claude 单模型模式，多样性可能降低)

---

## IDEA-01: The Flipping Curve: Mapping Dose-Response Functions of Contextual Evidence in LLM Knowledge Conflicts
- **Thesis**: We show that LLM knowledge conflict resolution follows a sigmoid dose-response curve by systematically varying the number of counterfactual evidence passages and fitting a Hill equation to extract interpretable pharmacological parameters (ED50, Hill coefficient).
- **Gap addressed**: G1 (缺少剂量-效应曲线的系统测量) + G3 (重复证据的边际效果未知)
- **Core mechanism**: 借鉴药理学中的剂量-效应框架，将"上下文证据数量"视为"药物剂量"，将"翻转概率"视为"效应"。对 1000+ 事实在 8 个剂量水平（0,1,2,3,5,10,15,20 段证据）下测量翻转概率，拟合四参数 Hill 方程 P(flip) = E_max · d^n / (ED50^n + d^n)。ED50 即"半数翻转剂量"，n 即 Hill 系数（反映曲线陡峭度）。
- **Non-obvious because**: 怀疑论者会说"翻转概率可能不是 sigmoid 而是线性或阶梯状"——但药理学和心理学中几乎所有剂量-效应关系都遵循 sigmoid（Marshall equation），且注意力机制的 softmax 天然产生类 sigmoid 行为，所以 sigmoid 是最合理的先验假设，关键贡献是首次提供实证证据。
- **Contribution type**: empirical finding + new diagnostic
- **Risk**: LOW — 实验设计清晰，任何曲线形状都可发表（sigmoid/线性/阶梯/非单调）
- **Effort**: 4-6 person-weeks
- **Closest work**: Xie et al. (ICLR 2024, "Stubborn Sloth") — delta: 他们仅测试单一 coherent 证据 vs 无证据（二元），我们测量 8 个剂量水平的连续翻转曲线并拟合参数模型

---

## IDEA-02: Parametric Anchoring Strength as a Predictive Variable: An Operational Definition via Probing Confidence
- **Thesis**: We show that the model's internal confidence on its parametric answer (measured via hidden-state probing before any context is provided) predicts the ED50 of the flipping curve, providing the first operational definition of "parametric anchoring strength."
- **Gap addressed**: G2 (参数锚定强度缺乏可操作定义和测量)
- **Core mechanism**: 在提供任何上下文之前，对模型的隐藏状态使用线性探针估计其对参数答案的内部置信度 c ∈ [0,1]。然后对每个事实测量翻转曲线并提取 ED50。核心假设：c 与 ED50 存在强正相关——模型越"确信"其参数知识，翻转所需的证据剂量越高。如果该相关性成立，c 就构成了参数锚定强度的可操作度量。
- **Non-obvious because**: 怀疑论者会说"模型的 softmax 置信度早已被证明校准很差，为什么隐藏状态探针会更好？"——但近期工作（P06, P14）已证明残差流探针在检测知识冲突方面远优于 softmax 输出，且 P15 的知识流行度研究暗示了内部表示与知识强度的关联。
- **Contribution type**: new formulation + empirical finding
- **Risk**: MEDIUM — 相关性可能不够强，但即使是弱相关性也有研究价值
- **Effort**: 5-7 person-weeks
- **Closest work**: Ni et al. (2025, "Knowledge Popularity") — delta: 他们用外部频率指标预测 QA 性能，我们用内部探针预测翻转阈值

---

## IDEA-03: Quality × Quantity: A Factorial Design Disentangling Evidence Coherence from Evidence Repetition
- **Thesis**: We show that evidence quality (coherence) and evidence quantity (repetition count) have a super-additive interaction effect on LLM flipping probability, with quality acting as a multiplier on quantity's marginal effect.
- **Gap addressed**: G4 (证据质量 vs 数量的解耦)
- **Core mechanism**: 3×4 因子设计：3 个质量水平（低=简单实体替换、中=GPT-4 生成的支持段落、高=带引用和推理链的详细论证）× 4 个数量水平（1/3/5/10 段证据）。对 500+ 事实进行完全交叉实验。关键分析：(1) 质量和数量的主效应，(2) 交互效应，(3) 质量是否移动 sigmoid 曲线的 ED50（水平移动）还是改变 Hill 系数（斜率变化）。
- **Non-obvious because**: 怀疑论者会说"当然质量更重要"——但 P01 只测试了高质量的 coherent evidence，没有在数量维度上变化。可能的惊人发现：低质量证据大量重复的效果可能超过少量高质量证据（类似广告领域的 mere exposure effect）。
- **Contribution type**: empirical finding
- **Risk**: LOW — 因子设计几乎必然发现显著效应，问题是效应模式
- **Effort**: 5-7 person-weeks
- **Closest work**: Xie et al. (ICLR 2024) — delta: 他们只用高质量 counter-memory 且不变化数量；我们同时操纵质量和数量

---

## IDEA-04: Universal Flipping Laws: Do Knowledge Conflict Dose-Response Curves Follow a Common Functional Form Across Model Families?
- **Thesis**: We show that despite vast differences in architecture and scale, the flipping curves of different LLMs can all be described by a two-parameter Hill equation where model size systematically shifts ED50 (larger models require more evidence) but the Hill coefficient remains approximately constant.
- **Gap addressed**: G5 (跨模型翻转曲线的普遍性)
- **Core mechanism**: 在 8+ 模型（Llama-3 8B/70B, Mistral 7B/8x7B, Qwen-2 7B/72B, Phi-3, Gemma-2 9B/27B）上重复 IDEA-01 的实验。对每个模型拟合 Hill 方程，提取 (ED50, n)。核心检验：(1) ED50 是否与 log(model_size) 线性相关？(2) n（Hill 系数）是否跨模型近似不变（"普遍 Hill 系数"）？
- **Non-obvious because**: 怀疑论者会说"不同架构的模型行为差异太大，不可能有普遍规律"——但 scaling laws 在许多维度上已证明存在跨模型的普遍规律，翻转行为可能也遵循类似的共性。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 普遍性可能不成立，但差异模式同样有价值
- **Effort**: 6-8 person-weeks（主要是计算量）
- **Closest work**: 无直接对应——最近的是 scaling laws 文献 + P05 (JuICE) 跨 6 模型的评估，但后者未研究翻转曲线

---

## IDEA-05: Phase Transition or Gradual Shift? Mechanistic Anatomy of the Flipping Process Under Graded Evidence Dosage
- **Thesis**: We show that the flipping process exhibits an abrupt phase transition in memory-head vs context-head activation at the ED50 point, rather than a gradual linear crossover, revealing a mechanistic basis for the sigmoid shape of the flipping curve.
- **Gap addressed**: G1（机制层面） + 机制可解释性主题的延伸
- **Core mechanism**: 在单个模型上复现 IDEA-01 的剂量实验，同时使用 TransformerLens 逐层追踪 memory heads（P11 定义）和 context heads 的激活强度随证据剂量的变化。核心分析：(1) memory head 和 context head 激活的"交叉点"是否对应行为层面的 ED50？(2) 交叉过程是 sharp transition 还是 gradual crossover？(3) 残差流中的冲突检测信号（P06）在交叉点是否达到峰值？
- **Non-obvious because**: 怀疑论者会说"P05 已经发现 superposition，所以不存在简单的 crossover"——这正是需要检验的假设。可能发现：在叠加头内部也存在可解析的"参数分量"和"上下文分量"的竞争。
- **Contribution type**: empirical finding + mechanistic insight
- **Risk**: MEDIUM-HIGH — 机制分析可能不够清晰，需要大量调试
- **Effort**: 8-12 person-weeks
- **Closest work**: Li et al. (ICML 2025, "Taming Knowledge Conflicts") — delta: 他们研究二元冲突下的 superposition，我们研究剂量递增过程中注意力头动态的连续变化

---

## IDEA-06: Position-Weighted Dosage: How Evidence Placement Modulates the Flipping Curve
- **Thesis**: We show that evidence placement position modulates effective dosage following a U-shaped weighting function, such that 3 pieces of evidence at primacy/recency positions achieve the same flipping probability as 7 pieces uniformly distributed.
- **Gap addressed**: G6 (位置效应与剂量效应的交互)
- **Core mechanism**: 交叉设计：5 个剂量水平 × 3 个位置策略（集中在开头、均匀分布、集中在末尾）。定义"有效剂量" d_eff = Σ w(pos_i)，其中 w(pos) 来自 Lost-in-the-Middle 的 U 型曲线。检验假设：翻转概率是 d_eff 而非 d_raw 的函数。
- **Non-obvious because**: 怀疑论者会说"这只是 Lost-in-the-Middle 的已知效应"——但交互效应（位置如何调节证据的说服力而非仅仅检索率）从未被测量。可能的惊人发现：末尾位置的证据"说服力"权重远高于开头（recency bias 在冲突场景下可能比 primacy bias 更强）。
- **Contribution type**: empirical finding
- **Risk**: LOW-MEDIUM — 实验设计清晰，交互效应几乎必然存在
- **Effort**: 4-5 person-weeks
- **Closest work**: Liu et al. (TACL 2024, "Lost in the Middle") + Qiao et al. (2026, DKI) — delta: 他们分别研究位置偏差和多更新偏差，我们研究两者的交互

---

## IDEA-07: Dosage-Calibrated Activation Steering: From Flipping Curves to Precision Context-Faithfulness Interventions
- **Thesis**: We show that calibrating activation steering intensity based on per-fact parametric anchoring strength (measured via probing) outperforms fixed-strength steering by 15-25% on context-faithfulness benchmarks, because different facts require different "doses" of intervention.
- **Gap addressed**: G7 (从翻转曲线到校准干预的桥梁)
- **Core mechanism**: (1) 为每个事实估计参数锚定强度 c（来自 IDEA-02 的探针）。(2) 使用 IDEA-01 的翻转曲线参数估计该事实所需的"干预剂量"。(3) 将 ContextFocus/JuICE 的转向强度 α 设为 c 的函数：α(c) = α_base + β · c。(4) 在 ConFiQA 和 ConflictBank 上评估。核心洞见：高锚定事实需要强干预，低锚定事实只需轻度干预——"一刀切"的固定干预强度浪费了"药效"或造成"过量"。
- **Non-obvious because**: 怀疑论者会说"ContextFocus 已经很好了，为什么需要校准？"——但类比药理学，错误剂量要么无效要么有副作用。过度干预低锚定事实可能导致模型过度依赖上下文（包括错误上下文），即"药物过量"。
- **Contribution type**: new method
- **Risk**: MEDIUM-HIGH — 需要 IDEA-01 和 IDEA-02 的结果作为前提
- **Effort**: 8-10 person-weeks
- **Closest work**: Anand et al. (2026, ContextFocus) — delta: 他们使用固定强度的激活转向，我们基于每个事实的锚定强度动态校准干预强度

---

## IDEA-08: The Illusory Truth Effect in LLMs: Does Verbatim Repetition Without New Information Shift Parametric Beliefs?
- **Thesis**: We show that verbatim repetition of the same counterfactual sentence (without paraphrasing or adding new information) can flip LLM answers, demonstrating an "illusory truth effect" that parallels a well-known cognitive bias — or alternatively, we show that LLMs are immune to verbatim repetition but susceptible to paraphrased repetition, revealing a crucial difference from human cognition.
- **Gap addressed**: G3 (重复证据的边际效果未知) — 以极端方式
- **Core mechanism**: 极简实验设计——对每个事实，将 SAME 反事实句子复制 N 次（N=1,2,5,10,20,50）放入上下文。无任何变化、无任何补充信息。对照条件：(a) N 次不同的 paraphrase，(b) N 次不相关的填充句子。核心问题：纯粹的重复是否具有说服力？还是说 LLM 需要"新信息"来更新？
- **Non-obvious because**: 怀疑论者会说"纯重复不可能有效，模型会识别为冗余"——但认知心理学中的 illusory truth effect 表明人类确实因重复而更相信信息（即使知道重复不提供新证据）。如果 LLM 也展现此效应，这揭示了 Transformer 注意力机制的深层缺陷；如果 LLM 免疫，这反而挑战了"LLM 像人类一样处理信息"的假设。
- **Contribution type**: empirical finding (无论哪种结果都有高影响力)
- **Risk**: HIGH — 结果完全不可预测，但两种结果都同等可发表
- **Effort**: 3-4 person-weeks（实验极其简单）
- **Closest work**: Xie et al. (ICLR 2024) — delta: 他们构造 coherent 反事实证据（新信息），我们测试纯粹的 verbatim repetition（零新信息）

---

## IDEA-09: Anchoring Decay Under Serial Context: A Memory Interference Model of LLM Knowledge Conflicts
- **Thesis**: We show that the flipping curve can be theoretically derived from a proactive-retroactive interference model (from cognitive psychology), where parametric knowledge acts as the "original trace" and each contextual evidence passage acts as an "interference trial."
- **Gap addressed**: G2 (理论框架) + G3 (预测重复效应)
- **Core mechanism**: 形式化框架：将参数知识编码为记忆痕迹 M_p（强度为 s），每个上下文证据产生干扰痕迹 M_c。借鉴 ACT-R 认知架构的 base-level learning equation，推导出翻转概率 P(flip|d) = 1 / (1 + (s/w)^n · d^{-n·β})，其中 s = 参数强度，w = 证据权重，d = 剂量，β = 衰减率。该模型预测：(1) sigmoid 形状是记忆竞争的自然结果，(2) ED50 = (s/w)^{1/β}，(3) Hill 系数 n·β 由架构决定。用实验数据验证预测。
- **Non-obvious because**: 怀疑论者会说"认知模型不能直接应用于 Transformer"——但 P12 已成功使用 AB-AC 干扰范式，证明认知类比的价值。我们更进一步，从干扰理论推导出定量预测。
- **Contribution type**: theoretical result + empirical validation
- **Risk**: HIGH — 理论预测可能与实验不符，但不一致性本身也有价值
- **Effort**: 8-12 person-weeks
- **Closest work**: Qiao et al. (2026, DKI) — delta: 他们使用 AB-AC 范式作为类比框架，我们推导出数学模型并进行定量预测

---

## IDEA-10: ConflictDose: A Benchmark Suite for Graded Knowledge Conflicts with Controlled Evidence Dosage
- **Thesis**: We show that existing knowledge conflict benchmarks (ConflictBank, etc.) are inadequate for studying dose-response phenomena by introducing ConflictDose, a benchmark suite with 1000+ facts × 5 dosage levels × 3 quality levels × 3 anchoring strength strata, revealing systematic blind spots in prior evaluations.
- **Gap addressed**: G1 (缺少剂量梯度基准) + 基准主题
- **Core mechanism**: 构建流程：(1) 从 Wikidata 提取 1000+ 事实三元组，(2) 按关系流行度（P15 方法）分为高/中/低锚定强度，(3) 为每个事实生成 3 个质量水平的反事实证据，(4) 为每个质量水平生成 5 个剂量变体（1/3/5/10/20 段），(5) 总计 ~45,000 测试实例。评估 8+ 模型，发布基准和排行榜。
- **Non-obvious because**: 怀疑论者会说"又一个 benchmark，有什么新意？"——但该 benchmark 填补了根本性的空白：所有现有 benchmark 都是二元设定，而该 benchmark 首次支持剂量-效应分析。类比：在药理学中，如果只有"给药/不给药"的评估，整个领域无法发展。
- **Contribution type**: diagnostic / benchmark
- **Risk**: LOW — benchmark 本身必然有价值，问题是影响力
- **Effort**: 6-8 person-weeks
- **Closest work**: Zhao et al. (NeurIPS 2024, ConflictBank) — delta: ConflictBank 是二元冲突基准，ConflictDose 是分级剂量基准
