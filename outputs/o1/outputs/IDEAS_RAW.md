# Generated Research Ideas (Raw)

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**日期**: 2026-03-19
**模型**: gpt-5.4
**Landscape 来源**: outputs/LANDSCAPE.md（28 篇论文的系统性调研）
**生成数量**: 10
**Codex thread ID**: 019d0362-4b79-79a0-9425-8f1a6b05c3e7

---

## IDEA-01: Worst-Slice Conformal Calibration for LLM Judges
- **Thesis**: 我们证明边际有效的 Judge 评分区间在隐含的困难子群上会灾难性地欠覆盖，通过审计 Judge 状态子群并对最差切片多校准 conformity scores 来修复此问题。
- **Gap addressed**: G1（条件覆盖保证缺失）
- **Core mechanism**: 在 Judge 嵌入、评分标准特征和难度代理上搜索覆盖缺陷最大的子群，然后在受限函数类下学习子群特定的分位数修正。
- **Non-obvious because**: 怀疑者会说"条件覆盖没有巨大校准集就不可能"——对于通用保证确实如此，但在受控子群类上的近似最差切片保证是可行的，且正好针对失败点。
- **Contribution type**: new method + theoretical result
- **Risk**: MEDIUM — 子群发现可能过拟合，但即使只证明隐含切片不稳定也有信息价值。
- **Effort**: 5-7 person-weeks
- **Closest work**: P07 (SCOPE) — delta: 在发现的子群上提供最差切片条件保证，而非边际 pairwise 覆盖。

---

## IDEA-02: Turnwise Risk Budgets for Multi-Turn LLM Evaluation
- **Thesis**: 我们证明最终对话评测风险主要由少数关键分支轮次主导，通过将轮次级 Judge 不确定性在潜在对话状态模型中传播，并在最能降低终端误差的位置分配抽检。
- **Gap addressed**: G2（多轮评测不确定性传播）
- **Core mechanism**: 将对话质量建模为潜在状态序列，轮次级 Judge 输出为噪声观测，使用粒子滤波 + 动态规划决定何处插入额外 Judge 调用或人工检查。
- **Non-obvious because**: 怀疑者认为"只有最终答案重要"——但这忽略了路径依赖：早期误解改变所有后续轮次的分布，产生超加性不确定性。
- **Contribution type**: new method
- **Risk**: HIGH — 当前 benchmark 可能没有足够强的传播效应；若没有，该负面结果本身就是对领域直觉的可发表校正。
- **Effort**: 8-12 person-weeks
- **Closest work**: P03 (Trust or Escalate) — delta: 跨完整对话轨迹的序贯不确定性传播，而非整体样本的一次性弃权。

---

## IDEA-03: Covariate-Conditioned Debiasing of Noisy LLM Judges
- **Thesis**: 我们证明异质性 Judge 偏差可以仅用几百条人工标注来校正，方法是将 TPR/FPR 建模为 Judge 内部难度和风格特征的收缩正则化函数。
- **Gap addressed**: G3（异质性偏差校正）
- **Core mechanism**: 用分层低秩测量误差模型替代标量混淆率，输入为隐状态探针或黑盒置信度特征，然后用双重稳健校正进行下游估计。
- **Non-obvious because**: "异质误差模型数据需求太大"——部分池化和低维充分特征控制了方差。
- **Contribution type**: new method
- **Risk**: MEDIUM — 收益取决于所选特征是否真的解释了偏差异质性。
- **Effort**: 5-8 person-weeks
- **Closest work**: P04 (ICLR 2026) — delta: 混淆率随协变量变化而非同质参数。

---

## IDEA-04: When More Judges Hurt: Correlation-Aware Aggregation for LLM Evaluation
- **Thesis**: 我们证明当 Judge 的盲点相关时，集成可以严格比单个 Judge 更差，通过推导额外 Judge 增加校准误差的相变边界，并用估计的残差协方差加权 Judge。
- **Gap addressed**: G4（集成最优聚合理论）
- **Core mechanism**: 从重叠判断中估计共享误差结构，推导相关噪声下的超额风险项，按逆残差协方差或子模选择聚合 Judge，而非朴素平均/融合。
- **Non-obvious because**: 领域默认信念是集成能平滑噪声——当 prompt 模板或共享预训练导致相同系统性错误时，这就失败了。
- **Contribution type**: theoretical result + new method
- **Risk**: LOW — 即使只是干净地实证证明相关性破坏集成增益也已经是有用的论文。
- **Effort**: 3-5 person-weeks
- **Closest work**: P09 (LLM-as-a-Fuser) — delta: 负迁移理论和相关感知加权规则，而非另一个融合架构。

---

## IDEA-05: Conformal Critique Sets for Open-Ended Generation Evaluation
- **Thesis**: 我们证明当目标是基于评分标准的最小缺陷假设集而非标量分数时，生成式评测的 conformal 不确定性变得有意义，通过将 critique 集对人工标注的失败标签进行校准。
- **Gap addressed**: G5（CP 在生成式评测中的应用空白）
- **Core mechanism**: 让 Judge 输出结构化的缺陷槽位（事实错误、无支持声明、指令遗漏、不安全建议等），然后 conformalize 以概率 1-α 覆盖真实人工标注缺陷的最小 critique 集。
- **Non-obvious because**: "开放式质量对集合预测太无结构了"——原始文本确实如此，但缺陷分类法是低熵且可操作的。
- **Contribution type**: new formulation + new method
- **Risk**: HIGH — 可能的失败模式是当前缺陷分类法太不稳定或不完整；该负面结果本身就暴露了生成式评测的核心局限。
- **Effort**: 8-10 person-weeks
- **Closest work**: P01 (Sheng et al.) — delta: 开放式输出的失败模式上的不确定性集，而非序数评分的区间。

---

## IDEA-06: Value-of-Information Control for Budgeted LLM Evaluation
- **Thesis**: 我们证明在固定风险下评测成本可以降低，方法是选择每美元最高期望风险降低的下一个信息源，而非使用固定 Judge 级联。
- **Gap addressed**: G6（成本-质量权衡框架缺失）
- **Core mechanism**: 将额外自一致性采样、额外 Judge、评分标准扩展、证据检索、人工升级建模为具有已知成本和学习 VOI 的行动，然后求解约束停止策略。
- **Non-obvious because**: 弃权工作假设唯一决策是"Judge 还是人工"——实际问题是"接下来降低哪个不确定性"。
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — VOI 估计可能有噪声，但与固定级联的对比干净且便宜。
- **Effort**: 4-6 person-weeks
- **Closest work**: P03 (Trust or Escalate) — delta: 多行动预算控制而非二元信任/升级。

---

## IDEA-07: Asymmetric Harm-Conformal Evaluation for High-Stakes Domains
- **Thesis**: 我们证明评测器校准应针对领域加权危害而非原始一致性，通过对非对称损失进行 conformalize，其中严重标准上的误放行主导所有其他错误。
- **Gap addressed**: G7（领域特定风险控制适配）
- **Core mechanism**: 定义评分标准和严重级别上的结构化危害矩阵，然后校准通过/弃权阈值以控制期望危害而非对称不一致。
- **Non-obvious because**: 听起来像简单的指标替换，但非对称校准可以在平均一致性几乎不变时逆转模型排名和升级行为。
- **Contribution type**: new formulation
- **Risk**: LOW — 技术门槛适中且实证问题可立即测试。
- **Effort**: 2-4 person-weeks
- **Closest work**: P12 (Conformal Risk Control) — delta: 高风险、危害加权的部署风险而非通用风险控制。

---

## IDEA-08: Anytime-Calibrated LLM Judges Under Prompt and Model Drift
- **Thesis**: 我们证明静态 Judge 校准在 prompt 或模型更新后会突然断裂，通过用 conformal martingales 监控校准残差并仅在检测到漂移时花费少量金丝雀标签预算。
- **Gap addressed**: G8（在线/持续校准）
- **Core mechanism**: 在残差上维护 e-process，使用廉价无标签不一致特征作为预警，仅在非平稳性证据超过阈值时触发重校准。
- **Non-obvious because**: "定期重新标注就够了"——但漂移是突发的，固定时间表要么浪费标签要么留下长时间不受保护的窗口。
- **Contribution type**: new method + diagnostic
- **Risk**: MEDIUM — 稀疏标签告警可能有噪声，但实际痛点是真实的。
- **Effort**: 4-6 person-weeks
- **Closest work**: P08 (Meta FAIR probe-based UQ) — delta: 非平稳性下的在线随时有效性，而非静态校准 UQ。

---

## IDEA-09: Counterfactual Decomposition of Judge Uncertainty
- **Thesis**: 我们证明 Judge 不确定性可以操作性地分解为语义歧义、评分标准欠规范和 Judge 能力不足，方法是测量对同一项目的定向干预下校准不确定性如何变化。
- **Gap addressed**: G9（不确定性可解释性不足）
- **Core mechanism**: 对每个项目运行三个反事实变体（释义规范化、评分标准澄清、证据增强），然后通过基于干预的方差分解归因不确定性降低。
- **Non-obvious because**: "不确定性来源不可识别"——精确因果识别可能失败，但如果操作归因能预测哪个干预实际降低错误，就足够了。
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 干预如果设计不当可能泄露标签信息。
- **Effort**: 3-5 person-weeks
- **Closest work**: P10 (IRT-GRM reliability diagnostics) — delta: 通过受控干预的来源级归因，而非全局可靠性分数。

---

## IDEA-10: A Shared Latent Utility Model for Pointwise and Pairwise LLM Judging
- **Thesis**: 我们证明 pairwise 和 pointwise 判断可以作为同一潜在效用的两个噪声视图进行联合校准，方法是拟合具有 Bradley-Terry 和序数观测头的共享效用模型。
- **Gap addressed**: G10（统一 pairwise vs pointwise 不确定性框架）
- **Core mechanism**: 联合推断潜在项目效用加上 Judge 特定噪声，然后用后验不确定性决定下一个最便宜的查询应该是评分还是比较。
- **Non-obvious because**: 尺度看起来不兼容，但一旦将它们视为同一潜变量的不同观测通道就变得可比。
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — 共享效用假设对某些评分标准可能不成立；证伪该假设仍然有价值。
- **Effort**: 4-6 person-weeks
- **Closest work**: P15 (generalized Bradley-Terry) — delta: 统一 pairwise 和 pointwise 校准/不确定性，而非仅改进 pairwise 样本效率。
