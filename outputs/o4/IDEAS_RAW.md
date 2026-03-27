# Generated Research Ideas (Raw)

**方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制
**日期**: 2026-03-18
**模型**: gpt-5.4
**景观来源**: outputs/LANDSCAPE.md (完整文献调研)
**生成数量**: 10
**Codex thread ID**: 019cffff-efef-7a71-aca1-1aa9f7d14511

---

## IDEA-01: Decision-Conformal Leaderboards: Risk Certificates for LLM-as-a-Judge

- **论点**: We show that deployment-relevant leaderboard mistakes can be finite-sample controlled by conformalizing the final promotion/top-k decision rather than each individual judge score.
- **解决的Gap**: G1 (端到端不确定性传播), G10 (benchmark 缺失)
- **核心机制**: 将 nonconformity 定义在 top-k regret / wrong-promotion loss 上而非单条样本误差上；输出 partial order、top-k certificate、rank interval，而非单一排行榜。
- **非显然性**: 直觉会说"聚合后依赖性太强，单点评分的不确定性传不上去"；关键在于把 conformal 校准目标改成"决策损失"本身。
- **贡献类型**: 新方法 + 新问题定义
- **风险**: MEDIUM — 实证容易起步，但处理系统间相关性需理论设计
- **工作量**: 8-12 人周
- **最接近工作**: Conformal Risk Control (Angelopoulos et al.) — delta: 从 iid 预测错误推广到相关 judge 输出下的 leaderboard/top-k 决策风险控制

---

## IDEA-02: Rubric Copulas: Joint Uncertainty Sets for Multi-Dimensional LLM Evaluation

- **论点**: We show that rubric-level decision errors can be reduced by modeling correlated uncertainty across scoring dimensions rather than calibrating each dimension independently.
- **解决的Gap**: G2 (多维度联合UQ), G4 (复杂 rubric)
- **核心机制**: 为多维 rubric 残差学习低秩相关结构（copula 或 latent factor），做 joint conformal；下游决策基于 joint risk 而非边际区间拼接。
- **非显然性**: 反对者会说"每维都校准好了，联合就够用了"；但加权总分或阈值规则下，相关失误成串出现，边际覆盖 ≠ 联合决策安全。
- **贡献类型**: 新方法
- **风险**: LOW — 实验路径直接，负结果（相关性不重要）也有价值
- **工作量**: 6-8 人周
- **最接近工作**: Sheng et al. (EMNLP 2025) 单维 conformal — delta: 从单维 score interval 变成相关感知的多维 joint uncertainty set

---

## IDEA-03: When Conformal Fails for LLM Judges: Hidden Heterogeneity and Conditional Coverage

- **论点**: We show that standard conformal uncertainty for LLM judges can satisfy marginal coverage while failing badly on latent judge/item subpopulations, and recover conditional coverage by stratifying on learned heterogeneity.
- **解决的Gap**: G3 (Judge 异质性下的 conformal 保证)
- **核心机制**: 用 judge-aware BTL/IRT 估计 judge severity/discrimination/item difficulty，在潜在 strata 内做 weighted/conditional conformal；理论证明 pooled CP 只保 marginal coverage，在某些 judge 类型上灾难性失配。
- **非显然性**: "CP 天生 distribution-free，还需要管 heterogeneity 吗？"——错在 deployment 关心的是 subgroup coverage 而非总体平均。
- **贡献类型**: 理论结果 + 新方法
- **风险**: HIGH — 如果 latent strata 不可识别，可能变成 impossibility paper（但这本身也可发）
- **工作量**: 10-14 人周
- **最接近工作**: SCOPE (Badshah et al., 2026) — delta: 从同质 judge 过程扩展到异质 judge mixture 的条件覆盖与失效分析

---

## IDEA-04: Decompose-or-Escalate: Partial Human Intervention for Rubric-Based Evaluation

- **论点**: We show that human evaluation cost can be cut substantially by escalating only the rubric dimensions that change the final decision, instead of abstaining on the whole example.
- **解决的Gap**: G4 (复杂 rubric 下选择性评测), G6 (动态预算分配)
- **核心机制**: 定义 dimension-level value of information：每向人类请求一个维度标签能把最终决策风险降多少；做近似最优维度选择。
- **非显然性**: 直觉会说部分 rubric 会让流程很碎、节省不了多少；但很多真实规则是"关键维度一票否决"，只查关键维度最划算。
- **贡献类型**: 新问题定义 + 实证方法
- **风险**: LOW — 依赖现成 selective evaluation 框架，收益易测
- **工作量**: 5-7 人周
- **最接近工作**: Trust or Escalate (ICLR 2025) — delta: 从 example-level abstention 变成 rubric-dimension-level escalation

---

## IDEA-05: Why Is the Judge Unsure? Counterfactual Uncertainty Attribution for LLM Evaluation

- **论点**: We show that judge uncertainty can be decomposed into reducible causes by measuring intervention-induced uncertainty changes rather than relying on verbalized explanations.
- **解决的Gap**: G5 (不确定性根因归因)
- **核心机制**: 对每个样本做最小干预组（交换位置、改写 rubric、补充证据、增加 self-consistency、去掉 CoT），用 uncertainty reduction 的 Shapley/ANOVA 分解"位置偏置、知识缺口、任务歧义、rubric 冲突、采样噪声"等来源。
- **非显然性**: "这不还是事后解释故事吗？"——区别在于解释目标是干预效应而非 judge 自述理由，可外部验证。
- **贡献类型**: 诊断工具 + 新表述
- **风险**: MEDIUM — attribution 稳定性需小心，但"不确定性不可归因"也是有价值的负结果
- **工作量**: 6-9 人周
- **最接近工作**: CALM (Ye et al., ICLR 2025) — delta: 从全局 bias taxonomy 变成逐样本、可干预验证的 uncertainty source attribution

---

## IDEA-06: Regret-per-Dollar Evaluation: Active Budget Allocation for Uncertainty-Aware Leaderboards

- **论点**: We show that evaluation budgets can be allocated near-optimally by selecting the action with highest expected leaderboard-regret reduction per dollar.
- **解决的Gap**: G6 (动态预算分配), G1 (端到端传播)
- **核心机制**: 评测建成带成本的序贯决策问题：动作含更多 judge、自一致采样、更强 judge、人工复核；状态为当前 leaderboard posterior；目标为最小化 top-k identification regret under budget。
- **非显然性**: "多打点样本就好了"——但评测风险高度集中在边界样本和边界模型对上，均匀花钱几乎必然浪费。
- **贡献类型**: 理论结果 + 新方法
- **风险**: HIGH — 系统级 regret + 动作空间 + 成本统一并不简单
- **工作量**: 10-16 人周
- **最接近工作**: Trust or Escalate (ICLR 2025) — delta: 从每题信任/升级扩展到多种评测动作之间的预算最优分配，目标从局部 agreement 变成系统级 leaderboard regret

---

## IDEA-07: Uncertainty Transfers Better Than Scores: Cross-Lingual Calibration via Latent Difficulty Anchors

- **论点**: We show that judge uncertainty transfers across languages more reliably than raw scores by calibrating on language-invariant latent difficulty rather than preference labels directly.
- **解决的Gap**: G7 (跨语言 UQ 迁移)
- **核心机制**: 构造平行语料评测对，学习 language-invariant difficulty anchor；只在目标语言微调校准层而不重训 judge。
- **非显然性**: "score 都迁不动，uncertainty 更不可能"——但 latent difficulty 可能比 preference direction 更稳定。
- **贡献类型**: 经验发现 + 新方法
- **风险**: MEDIUM — transfer 彻底失败也是有价值的负结果
- **工作量**: 7-10 人周
- **最接近工作**: IRT-based diagnosis (2026) — delta: 把 latent difficulty 从诊断变量变成跨语言 uncertainty transport 的锚点

---

## IDEA-08: Confidently Wrong Under Attack: Adversarial Stress Testing for Judge Uncertainty

- **论点**: We show that current judge-UQ methods violate a basic safety desideratum by remaining overconfident under semantics-preserving manipulations, and repair this with worst-case augmentation-conformalization.
- **解决的Gap**: G8 (对抗鲁棒 UQ), G10 (benchmark)
- **核心机制**: 构造保持人类标签不变的攻击对（冗长包装、位置翻转、修辞增强、格式注入）；评估 uncertainty monotonicity under attack；用 equivalence-class worst-case nonconformity 做鲁棒校准。
- **非显然性**: "这不就是鲁棒性 benchmark"——关键不是 accuracy 降多少，而是模型被操纵时会不会更自信地错。
- **贡献类型**: 诊断 + 新方法
- **风险**: MEDIUM — benchmark 很快能起，鲁棒保证未必漂亮
- **工作量**: 4-6 人周
- **最接近工作**: Judge Reliability Harness (RAND, 2026) — delta: 从 bias stress test 变成 uncertainty stress test，加入 monotonicity 与 robust coverage 指标

---

## IDEA-09: Training Judges to Abstain for the Right Reasons

- **论点**: We show that judge finetuning improves deployment safety by training on calibrated abstention and uncertainty ordering targets, not just score correctness.
- **解决的Gap**: G9 (不确定性驱动微调)
- **核心机制**: 用强 ensemble/human disagreement 生成 uncertainty target，联合优化 score loss + AURC/selective risk + uncertainty ranking loss + 扰动一致性正则。
- **非显然性**: "加个 selection head 不就行了"——普通 selection 学的是"我会不会错"，而不是"下游决策风险是否值得 abstain"。
- **贡献类型**: 新方法
- **风险**: MEDIUM — 训练目标设计直接，但高质量 uncertainty target 需认真构造
- **工作量**: 8-12 人周
- **最接近工作**: SelectLLM (NeurIPS 2025) — delta: 把 selective prediction 目标换成 judge 部署中的 calibration/abstention/uncertainty ordering

---

## IDEA-10: JudgeUQ-Bench: Calibration, Coverage, and Decision Risk for LLM-as-a-Judge

- **论点**: We show that judge models are not consistently ordered across accuracy, calibration, coverage, and deployment decision risk, motivating a benchmark that measures uncertainty quality directly.
- **解决的Gap**: G10 (UQ benchmark 缺失)
- **核心机制**: 基准含 repeated human adjudication、隐藏攻击切片、跨语言切片、多维 rubric、系统级 leaderboard 任务；指标含 ECE、groupwise coverage、AURC、top-k regret、certificate size、attack monotonicity、attribution fidelity。
- **非显然性**: "benchmark 不够 ICML"——但如果 benchmark 显示领域当前优化目标错了（accuracy ≠ UQ 排名系统性反转），这本身是强贡献。
- **贡献类型**: 诊断/benchmark
- **风险**: LOW — 最小可行版本很快，负结果同样成立
- **工作量**: 5-8 人周
- **最接近工作**: Judge Reliability Harness (RAND, 2026) — delta: 从 reliability/bias 扩展到 calibration、coverage、decision risk 与 attack-aware uncertainty quality
