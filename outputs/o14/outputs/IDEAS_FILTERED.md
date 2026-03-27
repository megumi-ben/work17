# 筛选后的研究 Ideas

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**日期**: 2026-03-18
**Pipeline**: 生成 12 个 ideas → 可行性筛选 (12/12通过) → 新颖性快检 (12/12通过, 3个需深入检查) → 影响力筛选 (12/12通过) → Prof. He 四维筛选 (12/12通过, 阈值12/20, 最低13分) → 反模式检查 → 12 个存活
**景观来源**: outputs/LANDSCAPE.json (27篇论文, 8个gaps)
**Codex thread ID**: 019d0117-59c6-7c63-baf3-c5f1f221f382

---

## ⚠️ 反模式警告汇总

| IDEA | 反模式 | 说明 |
|------|--------|------|
| IDEA-01 | **Overly trendy** | "The Hypocrisy Gap" (arXiv:2602.02496) 已以非常相似的研究问题发表，需要在机制层面明确差异化 |
| IDEA-03 | 轻微 A+B stitching | 步骤语义 + activation patching，但匹配机制本身确实新颖 |
| IDEA-08 | 概念重叠 | 与 IDEA-07 在"内部-外部不匹配"主题上有实质性概念重叠 |
| IDEA-10 | 轻微 Overly niche | Benchmark 论文投稿困难，除非基准本身揭示出意外发现 |
| IDEA-12 | **Scale-dependent** | 依赖闭源模型 API 的 logprobs 可用性，平台政策变化有风险 |

---

## 推荐 Top 6（按 He 综合分降序排列）

### Rank 1: Can Faithfulness Be Edited? (IDEA-11)
- **论点**: We show that belief-explanation divergence 是可控内部变量，通过 steering hidden activations 改变 CoT 忠实性同时保持最终答案不变。
- **Gap 对应**: G1（truthfulness → faithfulness probing 迁移）, G4（SAE 特征 → 忠实性分类器）, G6（probe-in-the-loop 训练）
- **核心机制**: 找到配对轨迹（相同问题、相同答案、一忠实一不忠实）；提取关键层/SAE features 的平均差异；在生成时 steer。目标：仅改变忠实性，不改变答案。成功则提供强因果证据。
- **非显然之处**: 质疑者："忠实性只是输出表面，无法与正确性分离"；如果我们能改变忠实性而不改变答案，该假设被打破。
- **贡献类型**: 因果结果 / 新方法
- **风险**: HIGH — 低维可控方向可能不存在
- **工作量**: 10-12 人周
- **最近相关工作**: SAE+activation patching for CoT (arXiv 2507.22928) — 区别在于直接操控 belief-explanation alignment 且约束答案不变
- **He 评分**: 持久性 5 + 热情 3 + 应用 5 + 独特性 5 = **18/20**
- **反模式标记**: 无
- **新颖性状态**: NEEDS DEEPER CHECK — activation steering for truthfulness 已有先例，但以 answer invariance constraint 为条件的 belief-explanation alignment 操控是新颖的
- **为何排名第一**: 最高独特性分数（5/5），横跨三个 gaps，且正负结果都有极高信息量。如果成功，直接证明忠实性是内部可控变量；如果失败，证明忠实性不可简单分离，同样是重要发现。潜在影响力最大。

---

### Rank 2: Probe-Critic Fine-Tuning for Faithful Reasoning (IDEA-06)
- **论点**: We show that 推理忠实性可在没有 gold rationales 的情况下改善，通过在微调期间惩罚与冻结内部信念探针的分歧。
- **Gap 对应**: G6（训练时利用探针信号提升忠实性）
- **核心机制**: 冻结 belief probe 作为训练 critic；SFT/LoRA 期间随机采样 layers/timepoints；对 CoT 步骤语义与 probe 的 latent answer trajectory 不一致添加损失。Probe 不是标签——而是 critic。
- **非显然之处**: 质疑者："模型会学会欺骗 probe"；如果能骗过冻结的、跨层随机采样的 probe 且仍通过独立因果忠实性测试，那本身就是极强的负面结果。
- **贡献类型**: 新方法 / 实证发现
- **风险**: HIGH — probe gaming 和训练不稳定性
- **工作量**: 10-14 人周
- **最近相关工作**: Controllable reasoning via SAE steering (2026) — 区别在于他们推理时转向，本工作使 probe disagreement 成为训练目标；FRIT (arXiv:2509.13334) 用行为干预做训练，而非 probe-in-the-loop
- **He 评分**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **反模式标记**: 无
- **新颖性状态**: LIKELY NOVEL — FRIT 用行为干预训练忠实推理；probe-in-the-loop 作为训练 critic 是全新范式
- **为何排名第二**: 唯一填补 G6 的 idea，将检测工具转化为训练信号。持久性最高（5/5），因为 probe-as-critic 范式可推广到多种对齐目标。

---

### Rank 3: Which Step Was Theater? (IDEA-03)
- **论点**: We show that 单个 CoT 步骤可以通过将每步隐含 answer update 与其在 activation patching 下的因果效应匹配来标记为忠实或不忠实。
- **Gap 对应**: G3（步骤级忠实性诊断）
- **核心机制**: 对每步探测 latent answer distribution 的前后变化；activation patch/ablate 该步；比较文本声称方向与因果方向。文本说"因此B"但 patching 无效 → 装饰性步骤。
- **非显然之处**: 质疑者："token 级因果分析噪声太大"；但步骤级聚合显著更稳定。
- **贡献类型**: 新方法 / 诊断工具
- **风险**: MEDIUM — 步骤分割和 patching 成本
- **工作量**: 7-9 人周
- **最近相关工作**: SSAE 2026 — 步骤粒度表示 → 忠实性诊断；FRIT (arXiv:2509.13334) — 用步骤级因果干预做训练而非诊断
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 4 = **16/20**
- **反模式标记**: 轻微"A+B stitching"（步骤语义 + activation patching），但匹配机制本身是新颖的
- **新颖性状态**: LIKELY NOVEL — FRIT 用步骤级因果干预但目标是训练；步骤 implied answer update 与 patching causal effect 的匹配无先例
- **为何排名第三**: 直接填补高优先级 G3，产出（步骤级忠实性标签）对下游所有 ideas 都有用。应用分 5/5，因为步骤级诊断工具实际可用性极高。

---

### Rank 4: Premature Commitment Predicts Reasoning Theater (IDEA-07)
- **论点**: We show that 隐藏状态中异常早期的 answer stabilization 预测后续 CoT 不忠实性，控制准确率和题目难度。
- **Gap 对应**: G1（truthfulness → faithfulness probing 迁移）, G3（步骤级忠实性诊断）
- **核心机制**: 定义 answer stabilization time（top answer probe 停止变化的层/时间步）；条件于难度和置信度，更早稳定化 → 更不忠实、更不受步骤消融影响。廉价在线红旗信号。
- **非显然之处**: 质疑者："简单题也会早期稳定"；所以必须做条件分析，而非原始时序。
- **贡献类型**: 诊断工具 / 实证发现
- **风险**: LOW — 清晰的分析路径，弱相关也是明确的负面结果
- **工作量**: 3-5 人周
- **最近相关工作**: Boppana et al. 2026 "Reasoning Theater" — 区别在于将 early answer decoding 从效率信号转为不忠实性 biomarker
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 4 = **16/20**
- **反模式标记**: 无
- **新颖性状态**: LIKELY NOVEL — premature commitment 作为 faithfulness biomarker（条件于难度）是全新的
- **为何排名第四**: 工作量最小（3-5 人周）且风险最低，非常适合作为快速启动项目。即使是弱效应也能提供有意义的负面结果。与 IDEA-03 形成上下游互补关系。

---

### Rank 5: Two Faithfulnesses, Not One (IDEA-02)
- **论点**: We show that 行为忠实性分数和激活忠实性分数并不估计同一个潜在量，通过在 intervention-controlled 样本上同时评估两者。
- **Gap 对应**: G2（行为方法与内部探针方法的系统比较）, G7（基准中缺少激活探针方法）
- **核心机制**: 2×3 intervention matrix 解耦"文本完整/不完整"×"因果必要/非必要"；同时运行 behavioral + activation 方法；系统性不匹配 = measurement misspecification。
- **非显然之处**: 质疑者："低相关只是噪声"；但不匹配被 intervention type 系统预测则不是噪声。
- **贡献类型**: 新形式化 / 诊断工具 / 实证发现
- **风险**: LOW — 负面结果同样有价值（澄清假设）
- **工作量**: 4-6 人周
- **最近相关工作**: FaithCoT-Bench; "Mechanistic Evidence for Faithfulness Decay" (arXiv:2602.11201) — 有多指标框架但无 2-factor intervention matrix
- **He 评分**: 持久性 5 + 热情 3 + 应用 3 + 独特性 4 = **15/20**
- **反模式标记**: 无
- **新颖性状态**: NEEDS DEEPER CHECK — arXiv:2602.11201 有多指标比较框架（NLDD, RSA, TAS），但无系统性 2-factor intervention matrix。部分重叠，需确认差异化是否足够。
- **为何排名第五**: 持久性最高（5/5），因为"忠实性的定义不唯一"是基础性发现，影响整个领域的假设。低风险 + 中等工作量，正负结果都可发表。

---

### Rank 6: Belief-Statement Gap Probes (IDEA-01)
- **论点**: We show that CoT 不忠实性可以通过测量早期 answer-belief 激活与后续 step-support 信号之间的持续分歧来检测。
- **Gap 对应**: G1（truthfulness → faithfulness probing 迁移）, G7（基准中缺少激活探针方法）
- **核心机制**: 在第一个 CoT token 前训练 latent-answer probe；将每个生成步骤映射到 answer-support 分布；不忠实性 = belief 稳定化之后跨层/跨种子的持续分歧。
- **非显然之处**: 质疑者："early answer 只是捷径"；但稳定化后跨层的持续分歧是机制性的，非偶然。
- **贡献类型**: 新方法 / 诊断工具
- **风险**: MEDIUM — step-to-answer mapping 鲁棒性存疑
- **工作量**: 6-8 人周
- **最近相关工作**: Boppana et al. 2026 "Reasoning Theater"; "The Hypocrisy Gap" (arXiv:2602.02496) — SAE-based belief-explanation divergence metric, AUROC 0.55-0.74
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 2 = **14/20**
- **反模式标记**: ⚠️ **Overly trendy** — "The Hypocrisy Gap" (arXiv:2602.02496, Feb 2026) 使用 SAE-based probes 检测 belief-explanation divergence，研究问题高度相似。需要明确差异化：IDEA-01 使用 answer probe stabilization signal 而非 SAE feature space comparison，且关注持续分歧而非瞬时差异。
- **新颖性状态**: NEEDS DEEPER CHECK — 核心研究问题与 Hypocrisy Gap 重叠显著，但机制不同。必须在论文中清晰定位差异化。
- **为何仍入选**: 尽管新颖性有风险，应用分 5/5 说明该检测器在实际部署中极具价值。如果能清晰区分于 Hypocrisy Gap（聚焦 post-stabilization persistent divergence vs SAE-based instantaneous comparison），仍可发表。

---

## Honorable Mentions（按 He 综合分降序排列）

以下 6 个 ideas 均通过所有筛选（He 评分 ≥ 13/20），因综合分略低未进入 top 6，但各有独特价值。

### IDEA-04: Faithfulness Is Not a Direction — **14/20**
- **Gap**: G4, G5 | **风险**: MEDIUM | **工作量**: 8-10 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 测试忠实性是否需要 feature interactions 而非线性方向——基础性问题
- **为何未进 top 6**: 工作量较大（8-10 人周），且如果线性探针足够，负面结果虽可发表但影响力有限

### IDEA-05: In Search of a Universal Faithfulness Subspace — **14/20**
- **Gap**: G5 | **风险**: LOW | **工作量**: 5-7 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 系统回答"忠实性探针能否泛化"——探针设计的基础问题
- **为何未进 top 6**: 独特性分较低（3/5），跨域泛化测试的实验范式较成熟

### IDEA-08: Uncertainty Collapse Before Verbal Search — **14/20**
- **Gap**: G1, G3 | **风险**: MEDIUM | **工作量**: 6-8 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 内部不确定性轨迹 vs 外部搜索叙事的不匹配——直觉优美的诊断思路
- **为何未进 top 6**: 与 IDEA-07 概念上有实质性重叠（两者都关注"内部-外部不匹配"），建议合并或选其一

### IDEA-09: Where Does Unfaithfulness Enter? — **13/20**
- **Gap**: G1, G3 | **风险**: MEDIUM | **工作量**: 6-8 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 定位不忠实性的起源——区分 preplanned 和 decoder-stage confabulation
- **为何未进 top 6**: 独特性 3/5，应用 3/5；精细仪器化要求高，且发现可能因模型而异不易推广

### IDEA-10: FaithCoT-Probe: Activation-Level Benchmarking — **13/20**
- **Gap**: G7, G2 | **风险**: LOW | **工作量**: 5-7 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 填补 activation-aware faithfulness benchmark 空白
- **为何未进 top 6**: 轻微 "Overly niche"——benchmark 论文投稿困难，除非基准本身揭示出意外发现。持久性仅 3/5

### IDEA-12: Distilling Activation Faithfulness Monitors to Closed Models — **13/20**
- **Gap**: G8 | **风险**: HIGH | **工作量**: 8-10 人周 | **新颖性**: LIKELY NOVEL
- **核心价值**: 唯一针对闭源模型的 idea，实际影响力潜力大
- **为何未进 top 6**: ⚠️ **Scale-dependent**——依赖闭源 API 的 logprobs 可用性，风险不可控。持久性仅 3/5

---

## 淘汰的 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| — | 无淘汰 | — | 全部 12 个 ideas 通过所有筛选阶段（He 评分均 ≥ 13/20，全部 ≥ 12 阈值） |

---

## 存活者风险分布

| 风险级别 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 3 | IDEA-11 (Can Faithfulness Be Edited?), IDEA-06 (Probe-Critic Fine-Tuning), IDEA-12 (Distilling to Closed Models) |
| MEDIUM | 5 | IDEA-01 (Belief-Statement Gap), IDEA-03 (Which Step Was Theater?), IDEA-04 (Faithfulness Is Not a Direction), IDEA-08 (Uncertainty Collapse), IDEA-09 (Where Does Unfaithfulness Enter?) |
| LOW | 4 | IDEA-02 (Two Faithfulnesses), IDEA-05 (Universal Subspace), IDEA-07 (Premature Commitment), IDEA-10 (FaithCoT-Probe Benchmark) |

---

## 新颖性状态汇总

| 状态 | 数量 | Ideas |
|------|------|-------|
| LIKELY NOVEL | 9 | IDEA-03, 04, 05, 06, 07, 08, 09, 10, 12 |
| NEEDS DEEPER CHECK | 3 | IDEA-01（与 Hypocrisy Gap 重叠）, IDEA-02（与 arXiv:2602.11201 部分重叠）, IDEA-11（activation steering 已有先例） |

---

## 建议的后续步骤

1. **立即启动**: 运行 `/idea-screen` 对 top 6 ideas 进行深度多维筛选（新颖性深度验证 + 审稿人模拟 + 战略评估），**重点关注三个 NEEDS DEEPER CHECK 的 ideas**
2. **快速启动项目**: IDEA-07 (Premature Commitment) 工作量最小（3-5 人周）且风险最低，可作为团队热身项目同步推进
3. **高回报赌注**: IDEA-11 (Can Faithfulness Be Edited?) 和 IDEA-06 (Probe-Critic Fine-Tuning) 虽然风险 HIGH，但正负结果都有极高信息量，适合资源充裕时的主力攻坚方向
4. **合并建议**: IDEA-07 和 IDEA-08 概念重叠度高，建议选其一深入或合并为一篇——以 IDEA-07 的 stabilization time 为简单信号，IDEA-08 的 entropy trajectory 为丰富分析
5. **差异化准备**: 在 `/idea-screen` 阶段为 IDEA-01 准备与 "The Hypocrisy Gap" 的详细技术差异化论证
6. **运行 `/idea-refine`**: 对最终确认的 top 1 idea 进行迭代精炼至 venue-ready 状态

---

## Prof. He 四维评分总表

| Rank | IDEA | 持久性 | 热情 | 应用 | 独特性 | **总分** | 风险 | 新颖性状态 |
|------|------|--------|------|------|--------|----------|------|------------|
| 1 | IDEA-11 Can Faithfulness Be Edited? | 5 | 3 | 5 | 5 | **18** | HIGH | NEEDS DEEPER CHECK |
| 2 | IDEA-06 Probe-Critic Fine-Tuning | 5 | 3 | 5 | 4 | **17** | HIGH | LIKELY NOVEL |
| 3 | IDEA-03 Which Step Was Theater? | 4 | 3 | 5 | 4 | **16** | MEDIUM | LIKELY NOVEL |
| 4 | IDEA-07 Premature Commitment | 4 | 3 | 5 | 4 | **16** | LOW | LIKELY NOVEL |
| 5 | IDEA-02 Two Faithfulnesses | 5 | 3 | 3 | 4 | **15** | LOW | NEEDS DEEPER CHECK |
| 6 | IDEA-01 Belief-Statement Gap | 4 | 3 | 5 | 2 | **14** | MEDIUM | NEEDS DEEPER CHECK |
| 7 | IDEA-04 Faithfulness Not a Direction | 4 | 3 | 3 | 4 | **14** | MEDIUM | LIKELY NOVEL |
| 8 | IDEA-05 Universal Subspace | 4 | 3 | 4 | 3 | **14** | LOW | LIKELY NOVEL |
| 9 | IDEA-08 Uncertainty Collapse | 4 | 3 | 4 | 3 | **14** | MEDIUM | LIKELY NOVEL |
| 10 | IDEA-09 Where Does Unfaithfulness Enter? | 4 | 3 | 3 | 3 | **13** | MEDIUM | LIKELY NOVEL |
| 11 | IDEA-10 FaithCoT-Probe Benchmark | 3 | 3 | 4 | 3 | **13** | LOW | LIKELY NOVEL |
| 12 | IDEA-12 Distilling to Closed Models | 3 | 3 | 4 | 3 | **13** | HIGH | LIKELY NOVEL |

---

## 方法说明
- 头脑风暴模型: gpt-5.4 (xhigh reasoning effort)
- 筛选 pipeline: 可行性 → 新颖性快检（web search, 每 idea 2-3 次搜索）→ 影响力 → Prof. He 四维 (阈值: 12/20) → 反模式检查
- 新颖性检查为快速检查；运行 `/idea-screen` 进行深度新颖性验证（包括审稿人模拟）
- He 评分反映研究者无关评估（未获得用户偏好信息，热情维度默认 3 分）
- 所有 12 个 ideas 均通过全部筛选阶段，无淘汰
