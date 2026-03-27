# 生成的研究 Ideas（原始）

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**日期**: 2026-03-18
**模型**: gpt-5.4 (xhigh reasoning)
**景观来源**: outputs/LANDSCAPE.json (27篇论文, 8个gaps)
**生成数量**: 12
**Codex thread ID**: 019d0117-59c6-7c63-baf3-c5f1f221f382

---

## IDEA-01: Belief-Statement Gap Probes
- **论点**: We show that CoT 不忠实性可以通过测量早期 answer-belief 激活与后续 step-support 信号之间的持续分歧来检测。
- **Gap 对应**: G1（从 truthfulness probing 到 faithfulness probing 的方法迁移）, G7（基准中缺少激活探针方法）
- **核心机制**: 在第一个 CoT token 之前训练 latent-answer probe；将每个生成步骤映射到其 answer-support 分布；不忠实性 = belief 稳定化之后跨层/跨种子的持续分歧。
- **非显然之处**: 质疑者："early answer 只是捷径"；但稳定化后跨层的持续分歧是机制性的，而非偶然的。
- **贡献类型**: 新方法 / 诊断工具
- **风险**: MEDIUM — step-to-answer mapping 的鲁棒性存疑
- **工作量**: 6-8 人周
- **最近相关工作**: Boppana et al. 2026 "Reasoning Theater" — 区别在于他们用 early decoding 做 early exit，而本工作将 belief-vs-explanation 分歧转化为忠实性检测器

---

## IDEA-02: Two Faithfulnesses, Not One
- **论点**: We show that 行为忠实性分数和激活忠实性分数并不估计同一个潜在量，通过在 intervention-controlled 样本上评估两者。
- **Gap 对应**: G2（行为方法与内部探针方法的系统比较）, G7（基准中缺少激活探针方法）
- **核心机制**: 2×3 intervention matrix 解耦"文本完整/不完整"×"因果必要/非必要"；同时运行 behavioral + activation 方法；系统性不匹配 = 测量误指定（measurement misspecification）。
- **非显然之处**: 质疑者："低相关只是噪声"；但如果不匹配被 intervention type 系统预测，则不是噪声。
- **贡献类型**: 新形式化 / 诊断工具 / 实证发现
- **风险**: LOW — 负面结果同样有价值（澄清假设）
- **工作量**: 4-6 人周
- **最近相关工作**: FaithCoT-Bench — 区别在于首次在同一受控设置下用 two-factor decomposition 比较 behavioral vs activation 方法

---

## IDEA-03: Which Step Was Theater?
- **论点**: We show that 单个 CoT 步骤可以通过将每步的隐含 answer update 与其在 activation patching 下的因果效应进行匹配来标记为忠实或不忠实。
- **Gap 对应**: G3（步骤级忠实性诊断）
- **核心机制**: 对每步探测 latent answer distribution 的前后变化；对该步进行 activation patch/ablate；比较文本声称的方向与因果方向。文本说"因此B"但 patching 无效 → 装饰性步骤（decorative）。
- **非显然之处**: 质疑者："token 级因果分析噪声太大"；但步骤级聚合显著更稳定。
- **贡献类型**: 新方法 / 诊断工具
- **风险**: MEDIUM — 步骤分割和 patching 成本
- **工作量**: 7-9 人周
- **最近相关工作**: SSAE 2026 — 区别在于 SSAE 解决步骤粒度表示问题，本工作将其转化为步骤级忠实性诊断

---

## IDEA-04: Faithfulness Is Not a Direction
- **论点**: We show that CoT 不忠实性由 answer-belief 和 narrative features 之间的稀疏交互编码，而非单一线性探针方向，使用 SAE feature circuits 验证。
- **Gap 对应**: G4（SAE 特征到忠实性分类器的转化）, G5（忠实性探针的泛化性问题）
- **核心机制**: 在推理轨迹上训练 SAE；分离 answer-related vs explanation-style features；比较线性探针 vs 稀疏 pairwise interaction model 在跨任务不忠实性检测上的表现。关键假设：忠实性是关系型变量，不是边缘型变量。
- **非显然之处**: 质疑者："answer 是线性可解码的，所以忠实性也应该是"；但忠实性是 belief 和 narrative 对齐的联合属性，不是边缘属性。
- **贡献类型**: 实证发现 / 新方法
- **风险**: MEDIUM — 如果线性探针足够，仍可作为可发表的负面结果
- **工作量**: 8-10 人周
- **最近相关工作**: Orgad et al. ICLR 2025 — 区别在于他们研究 truthfulness 的多面编码；本工作测试 faithfulness 是否固有地需要 feature interactions

---

## IDEA-05: In Search of a Universal Faithfulness Subspace
- **论点**: We show that 忠实性探针在推理域之间是否迁移，通过显式分离 invariant 和 dataset-specific 子空间。
- **Gap 对应**: G5（忠实性探针的泛化性问题）
- **核心机制**: Leave-one-domain-out IRM/domain-adversarial probe training，跨 arithmetic、commonsense、symbolic 域；配对 answer probe 作为对照。如果 answer probe 迁移但 faithfulness probe 不迁移 → 强发现。
- **非显然之处**: 质疑者："忠实性标签更嘈杂所以迁移自然失败"；配对的对照 answer probe 使用相同激活，消除了这个混淆因素。
- **贡献类型**: 实证发现 / 新形式化
- **风险**: LOW — 两种结果都对探针设计有信息量
- **工作量**: 5-7 人周
- **最近相关工作**: Orgad et al. ICLR 2025 — 区别在于从"truthfulness 是否通用？"转向"faithfulness 是否有可泛化子空间？"

---

## IDEA-06: Probe-Critic Fine-Tuning for Faithful Reasoning
- **论点**: We show that 推理忠实性可以在没有 gold rationales 的情况下得到改善，通过在微调期间惩罚与冻结的内部信念探针的分歧。
- **Gap 对应**: G6（训练时利用探针信号提升忠实性）
- **核心机制**: 冻结的 belief probe 作为训练 critic；在 SFT/LoRA 期间随机采样 layers/timepoints；对 CoT 步骤语义与 probe 的 latent answer trajectory 不一致添加损失。Probe 不是标签——而是 critic。
- **非显然之处**: 质疑者："模型会学会欺骗 probe"；如果它能骗过冻结的、跨层随机采样的 probe 且仍通过独立因果忠实性测试，那本身就是非常强的负面结果。
- **贡献类型**: 新方法 / 实证发现
- **风险**: HIGH — probe gaming 和训练不稳定性
- **工作量**: 10-14 人周
- **最近相关工作**: Controllable reasoning via SAE steering (2026) — 区别在于他们在推理时转向，本工作使 probe disagreement 成为训练目标

---

## IDEA-07: Premature Commitment Predicts Reasoning Theater
- **论点**: We show that 隐藏状态中异常早期的 answer stabilization 预测了后续 CoT 的不忠实性，控制准确率和题目难度。
- **Gap 对应**: G1（从 truthfulness probing 到 faithfulness probing 的方法迁移）, G3（步骤级忠实性诊断）
- **核心机制**: 定义 answer stabilization time（top answer probe 停止变化的层/时间步）；条件于难度和置信度，更早的稳定化 → 更不忠实、更不受步骤消融影响。廉价的在线红旗信号。
- **非显然之处**: 质疑者："简单题也会早期稳定"；所以必须做条件分析，而非原始时序。
- **贡献类型**: 诊断工具 / 实证发现
- **风险**: LOW — 清晰的分析路径，弱相关性也是明确的负面结果
- **工作量**: 3-5 人周
- **最近相关工作**: Boppana et al. 2026 "Reasoning Theater" — 区别在于将 early answer decoding 从效率信号转为不忠实性 biomarker

---

## IDEA-08: Uncertainty Collapse Before Verbal Search
- **论点**: We show that 不忠实 CoT 常常表现为早期内部不确定性坍塌，而文本仍在模拟对替代方案的显式搜索。
- **Gap 对应**: G1（从 truthfulness probing 到 faithfulness probing 的方法迁移）, G3（步骤级忠实性诊断）
- **核心机制**: 探测候选 answer distribution entropy（非仅 top-1）；如果 hidden-state entropy 早期坍塌但 CoT 文本仍"考虑 A，然后 B" → 事后搜索（post-hoc search）。通过因果 patching 验证"被考虑的分支"无因果效应。
- **非显然之处**: 质疑者："只是写作风格的犹豫"；但如果不匹配精确预测哪些分支因果惰性，则不是风格问题。
- **贡献类型**: 实证发现 / 诊断工具
- **风险**: MEDIUM — 多候选 probe 校准
- **工作量**: 6-8 人周
- **最近相关工作**: Boppana et al. 2026 "Reasoning Theater" — 区别在于从"它何时知道答案"转向"内部不确定性轨迹是否与外部搜索叙事匹配？"

---

## IDEA-09: Where Does Unfaithfulness Enter?
- **论点**: We show that 不忠实 CoT 至少有两种不同的起源——预规划分歧（preplanned divergence）和解码阶段虚构（decoder-stage confabulation）——通过定位 belief 和 rationale 语义分裂的首个层和时间点。
- **Gap 对应**: G1（从 truthfulness probing 到 faithfulness probing 的方法迁移）, G3（步骤级忠实性诊断）
- **核心机制**: Layer-by-token divergence map；定位 belief-vs-step 语义分裂的起始点；跨 prompt/模型聚类 onset patterns。如果许多案例在第一个 CoT token 之前就分歧 → 监控生成文本已经为时太晚。
- **非显然之处**: 质疑者："onset 只是 probe 噪声"；但跨种子和相邻层稳定 + 预测行为脆弱性。
- **贡献类型**: 诊断工具 / 新形式化
- **风险**: MEDIUM — 需要精细的仪器化
- **工作量**: 6-8 人周
- **最近相关工作**: Afzal et al. 2025 "Knowing Before Saying" — 区别在于他们预测"答案是否已知"，本工作定位"忠实性何时开始失败"

---

## IDEA-10: FaithCoT-Probe: Activation-Level Benchmarking
- **论点**: We show that 基于激活的忠实性检测器需要一个以 intervention sensitivity 为核心的基准，而非仅仅二元实例标签。
- **Gap 对应**: G7（基准中缺少激活探针方法）, G2（行为方法与内部探针方法的系统比较）
- **核心机制**: 扩展 FaithCoT-Bench，加入 hidden-state dumps、配对的忠实/不忠实 trace pairs、步骤级因果标签。评估指标 = 检测器正确排序 intervention-sensitivity 的能力，而非仅分类。
- **非显然之处**: 质疑者："添加 hidden states 是平凡的"；但将评估目标从表面标签改为 intervention sensitivity 实质性地改变方法排名。
- **贡献类型**: 基准 / 诊断工具
- **风险**: LOW — 即使小规模版本也填补了评估空白
- **工作量**: 5-7 人周
- **最近相关工作**: FaithCoT-Bench — 区别在于从 behavioral-only 转为 activation-aware benchmark，包含步骤级因果 ground truth

---

## IDEA-11: Can Faithfulness Be Edited?
- **论点**: We show that belief-explanation divergence 是可控内部变量，通过转向（steering）hidden activations 改变 CoT 忠实性同时保持最终答案不变。
- **Gap 对应**: G1（从 truthfulness probing 到 faithfulness probing 的方法迁移）, G4（SAE 特征到忠实性分类器的转化）, G6（训练时利用探针信号提升忠实性）
- **核心机制**: 找到配对轨迹（相同问题、相同答案，但一个忠实一个不忠实）；提取关键层/SAE features 的平均差异；在生成时转向。目标：仅改变忠实性，不改变答案。成功则提供强因果证据。
- **非显然之处**: 质疑者："忠实性只是输出表面，无法与正确性分离"；如果我们能改变忠实性而不改变答案，该假设被打破。
- **贡献类型**: 因果结果 / 新方法
- **风险**: HIGH — 低维可控方向可能不存在
- **工作量**: 10-12 人周
- **最近相关工作**: SAE+activation patching for CoT (arXiv 2507.22928) — 区别在于他们研究 CoT feature causality，本工作直接操控 belief-explanation alignment 且约束答案不变

---

## IDEA-12: Distilling Activation Faithfulness Monitors to Closed Models
- **论点**: We show that 部分 activation-level 忠实性信号可以导出到闭源模型，通过将开源模型 probe 分数蒸馏为黑盒 sequence-level monitors。
- **Gap 对应**: G8（闭源模型的探针替代方案）
- **核心机制**: Open-model activation probe 作为 teacher → 标注大型 prompt 集的 hidden-state divergence 分数 → 仅在 tokens/logprobs/self-consistency 上训练 student → 在闭源模型 API 上测试行为不忠实性预测。
- **非显然之处**: 质疑者："内部状态无法从输出恢复"；我们不需要完全恢复，只需部分信号；失败也是可发表的边界结果。
- **贡献类型**: 新方法 / 诊断工具
- **风险**: HIGH — 跨模型蒸馏和闭源迁移可能失败
- **工作量**: 8-10 人周
- **最近相关工作**: Afzal et al. 2025 "Knowing Before Saying" — 区别在于从 open-weight probing 转向 distilled black-box monitor

---

## 新颖性检查期间发现的新论文（不在原始景观中）

| 论文 | 来源 | 与本批 Ideas 的关系 |
|------|------|---------------------|
| "The Hypocrisy Gap" (arXiv:2602.02496, Feb 2026) | 新颖性搜索 | 使用 SAE-based probe 检测 belief-explanation divergence，AUROC 0.55-0.74。与 IDEA-01 研究问题高度重叠，但机制不同（SAE feature space comparison vs answer probe stabilization） |
| "Mechanistic Evidence for Faithfulness Decay in CoT" (arXiv:2602.11201, Feb 2026) | 新颖性搜索 | 多指标框架 (NLDD, RSA, TAS) 比较行为和表征度量。发现 Reasoning Horizon 在 70-85% chain length。与 IDEA-02 部分重叠但无系统性 2-factor intervention matrix |
| "FRIT: Using Causal Importance to Improve CoT Faithfulness" (arXiv:2509.13334, Sep 2025) | 新颖性搜索 | 通过步骤干预生成合成训练数据，使用 DPO 训练忠实推理。+3.4pp faithful reasoning, +7.6pp accuracy on GSM8K。使用因果干预但目标是训练而非诊断，与 IDEA-03 互补 |

---

## 方法说明
- 头脑风暴模型: gpt-5.4 (xhigh reasoning effort)
- 生成 pipeline: 景观加载 → Codex 头脑风暴（12 ideas）→ 可行性快检 → 新颖性 web search → Prof. He 四维评分 → 反模式检查
- 新颖性检查为快速检查（每 idea 2-3 次搜索）；运行 `/idea-screen` 进行深度新颖性验证
- He 评分反映研究者无关评估（未获得用户偏好信息，热情维度默认 3 分）
