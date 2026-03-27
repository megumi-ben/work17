# Filtered Research Ideas

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**日期**: 2026-03-19
**流程**: 生成 10 个 ideas → 可行性筛选 → 新颖性快查 → 影响力筛选 → He 四维打分 (阈值 12/20) → 反模式检查 → 6 个存活
**Landscape 来源**: outputs/LANDSCAPE.md（28 篇论文）
**Codex thread ID**: 019d0362-4b79-79a0-9425-8f1a6b05c3e7

---

## 存活 Ideas（按 He 综合分排序，降序）

### Rank 1: Conformal Critique Sets for Open-Ended Generation Evaluation (IDEA-05)
- **Thesis**: 我们证明当目标是基于评分标准的最小缺陷假设集而非标量分数时，生成式评测的 conformal 不确定性变得有意义。
- **Gap addressed**: G5（CP 在生成式评测中的应用空白）
- **Core mechanism**: 让 Judge 输出结构化缺陷槽位（事实错误、无支持声明、指令遗漏、不安全建议等），然后 conformalize 以概率 1-α 覆盖真实人工标注缺陷的最小 critique 集。
- **Non-obvious because**: "开放式质量太无结构"——原始文本确实如此，但缺陷分类法是低熵且可操作的。
- **Contribution type**: new formulation + new method
- **Risk**: HIGH — 缺陷分类法可能太不稳定；负面结果本身暴露生成式评测核心局限。
- **Effort**: 8-10 person-weeks
- **Closest work**: P01 (Sheng et al.) — delta: 开放式输出的失败模式不确定性集 vs 序数评分区间。
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: ⚠️ 轻度"overly niche"——0 篇直接相关论文，但缺陷分类法在 hallucination/safety 评测中有坚实基础。
- **Quick novelty**: LIKELY NOVEL
- **为何排名第一**: 开创性地将 CP 从标量评分扩展到结构化生成评测，新颖度最高。无论成功（有效 conformal critique sets）还是失败（缺陷分类法不稳定），都是高价值结果。ICML 审稿人偏好新 formulation。

---

### Rank 2: Anytime-Calibrated LLM Judges Under Prompt and Model Drift (IDEA-08)
- **Thesis**: 我们证明静态 Judge 校准在 prompt/模型更新后突然断裂，通过 conformal martingales 监控校准残差并仅在检测到漂移时花费金丝雀标签。
- **Gap addressed**: G8（在线/持续校准）
- **Core mechanism**: 在残差上维护 e-process，使用廉价无标签不一致特征作预警，仅在非平稳性证据超阈值时触发重校准。
- **Non-obvious because**: "定期重标注就够了"——漂移是突发的，固定时间表要么浪费标签要么留不受保护窗口。
- **Contribution type**: new method + diagnostic
- **Risk**: MEDIUM — 稀疏标签告警可能有噪声，但实际痛点真实存在（GPT-4o 行为漂移事件已被记录）。
- **Effort**: 4-6 person-weeks
- **Closest work**: P08 (Meta FAIR) — delta: 非平稳性下的在线随时有效性 vs 静态校准。
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — conformal martingale 在概念漂移中已有应用，但未用于 LLM Judge 校准。
- **为何排名第二**: 解决真实的生产痛点（API 模型静默更新），理论工具成熟（e-process），实验设计清晰（before/after 模型更新的 ECE 变化）。

---

### Rank 3: Turnwise Risk Budgets for Multi-Turn LLM Evaluation (IDEA-02)
- **Thesis**: 我们证明最终对话评测风险由少数关键轮次主导，通过粒子滤波传播轮次级不确定性并用动态规划分配抽检。
- **Gap addressed**: G2（多轮评测不确定性传播）
- **Core mechanism**: 对话质量 = 潜在状态序列，轮次级 Judge 输出 = 噪声观测，粒子滤波 + DP 决定何处插入额外检查。
- **Non-obvious because**: "只有最终答案重要"——路径依赖使早期误解产生超加性不确定性。
- **Contribution type**: new method
- **Risk**: HIGH — 当前 benchmark 可能传播效应不够强；负面结果同样可发表。
- **Effort**: 8-12 person-weeks
- **Closest work**: P03 (Trust or Escalate) — delta: 跨对话轨迹的序贯传播 vs 单次弃权。
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: ⚠️ 轻度"overly niche"——多轮评测不确定性 0 篇直接先例，但多轮评测本身是快速增长的话题。
- **Quick novelty**: LIKELY NOVEL
- **为何排名第三**: 首次将序贯决策理论引入对话评测，随 Agent 评测的兴起长期价值极高。努力量偏大但骨架实验可在 1 周内完成。

---

### Rank 4: When More Judges Hurt: Correlation-Aware Aggregation for LLM Evaluation (IDEA-04)
- **Thesis**: 我们证明 Judge 盲点相关时集成严格劣于单 Judge，推导相变边界并用逆残差协方差加权。
- **Gap addressed**: G4（集成最优聚合理论）
- **Core mechanism**: 从重叠判断估计共享误差结构，推导相关噪声超额风险项，按逆残差协方差聚合。
- **Non-obvious because**: 默认信念是集成平滑噪声——共享预训练导致相同系统性错误时失败。
- **Contribution type**: theoretical result + new method
- **Risk**: LOW — 干净实证 + 理论即可成文。
- **Effort**: 3-5 person-weeks
- **Closest work**: P09 (LLM-as-a-Fuser) — delta: 负迁移理论 + 相关感知权重 vs 融合架构。
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: 无 — "Consensus is Not Verification" (2026) 提供了经验观察但缺乏理论分析，本 idea 填补理论空白。
- **Quick novelty**: NEEDS DEEPER CHECK — 经验观察已有 (correlated errors hurt ensembles)，但形式化理论和相变边界是新的。
- **为何排名第四**: 最快可完成的 idea（3-5 周），LOW risk，论文结构清晰（理论 + 实证验证），回答领域基本问题。

---

### Rank 5: Value-of-Information Control for Budgeted LLM Evaluation (IDEA-06)
- **Thesis**: 我们证明在固定风险下，按每美元最高期望风险降低选择下一信息源可以降低评测成本。
- **Gap addressed**: G6（成本-质量权衡框架）
- **Core mechanism**: 多行动（额外采样、额外 Judge、标准扩展、证据检索、人工升级）+ 已知成本 + 学习 VOI → 约束停止策略。
- **Non-obvious because**: 弃权工作假设二元决策——实际问题是"接下来降低哪个不确定性"。
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — VOI 估计有噪声，但与固定级联的对比清晰。
- **Effort**: 4-6 person-weeks
- **Closest work**: P03 (Trust or Escalate) — delta: 多行动预算控制 vs 二元信任/升级。
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 决策论 VOI 框架未在 LLM 评测中被形式化。
- **为何排名第五**: 实际价值极高（直接节省评测成本），与产业界痛点完美对齐。骨架实验简单（模拟成本 + 对比固定级联）。

---

### Rank 6: Counterfactual Decomposition of Judge Uncertainty (IDEA-09)
- **Thesis**: 我们证明 Judge 不确定性可操作性地分解为语义歧义、评分标准欠规范、Judge 能力不足，通过定向干预测量变化。
- **Gap addressed**: G9（不确定性可解释性不足）
- **Core mechanism**: 每项目三个反事实变体（释义规范化、标准澄清、证据增强），基于干预的方差分解归因。
- **Non-obvious because**: "不确定性来源不可识别"——操作归因不需要精确因果识别，只需预测哪个干预降低错误。
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 干预设计需避免标签泄露。
- **Effort**: 3-5 person-weeks
- **Closest work**: P10 (IRT-GRM) — delta: 干预级来源归因 vs 全局可靠性分数。"Uncertainty Profiles" (2025) 做来源分解但非干预式。
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — "Uncertainty Profiles for LLMs" (2025) 分解不确定性为 4 个来源，但其方法是统计分解而非干预式，角度不同。
- **为何排名第六**: 独特的 diagnostic 贡献，可操作性强（告诉你该改 prompt、改标准还是换 Judge），骨架实验仅需 200 个歧义项目。

---

## 淘汰 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-01 | Worst-Slice Conformal Calibration for LLM Judges | He Filter | 得分 14/20 (Longevity 4 + Passion 3 + Application 4 + Uniqueness 3)。技术可行但与 IDEA-05 (rank 1) 在 CP 方向上竞争，子群发现的独特性偏低。 |
| IDEA-03 | Covariate-Conditioned Debiasing of Noisy LLM Judges | He Filter + Anti-pattern | 得分 13/20 (Uniqueness 2)。⚠️ Overly trendy：Judge 去偏差空间已有 5+ 篇论文（P04, P05, P06, UDA, Bias-Bounded Evaluation）竞争激烈，差异化困难。 |
| IDEA-07 | Asymmetric Harm-Conformal Evaluation for High-Stakes Domains | He Filter + Anti-pattern | 得分 14/20 (Uniqueness 2)。⚠️ A+B stitching 嫌疑：Conformal Risk Control (P12) + 危害矩阵拼接感较强，技术增量有限。虽然排名逆转的发现有趣，但 ICML 审稿人可能认为贡献偏窄。 |
| IDEA-10 | Shared Latent Utility Model for Pointwise and Pairwise LLM Judging | He Filter + Anti-pattern | 得分 12/20 (Longevity 3, Application 3)。⚠️ A+B stitching 嫌疑：Bradley-Terry + 序数模型的联合拟合较机械。已有工作通过权重合并（weight merging）统一 pairwise/pointwise 训练，差异化不足。 |

---

## 存活 Ideas 风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-05, IDEA-02 |
| MEDIUM | 3 | IDEA-08, IDEA-06, IDEA-09 |
| LOW | 1 | IDEA-04 |

---

## 建议后续步骤
1. 运行 `/idea-screen` 对 Top 6 ideas 进行深度多维筛选（新颖性验证、审稿人模拟、竞争力分析）
2. 运行 `/idea-refine` 对 Rank 1-2 的 idea 进行迭代精炼
3. **近期最佳选择**（快速出成果）: IDEA-04 (3-5 周, LOW risk), IDEA-08 (4-6 周, MEDIUM risk)
4. **最高上限**（定义子领域）: IDEA-05 (conformal critique sets), IDEA-02 (turnwise risk budgets)

---

## 方法论说明
- 头脑风暴模型: gpt-5.4 with xhigh reasoning effort
- 过滤流程: 可行性 → 新颖性快查 (2-3 searches/idea) → 影响力 → Prof. He 四维打分 (阈值: 12/20) → 反模式检查
- 新颖性快查为初步结果；运行 `/idea-screen` 获得深度新颖性验证
- He 分数中 Passion 维度默认为 3（未获取用户偏好信息）
