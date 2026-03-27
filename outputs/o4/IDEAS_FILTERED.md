# 筛选后的研究 Ideas

**方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制
**日期**: 2026-03-18
**流程**: 生成 10 个 ideas → 可行性过滤(10→10) → 新颖性快速检查(10→10) → 影响力过滤(10→9) → Prof. He 四维过滤(9→6) → 反模式检查 → 6 个存活
**景观来源**: outputs/LANDSCAPE.md (完整文献调研, 25 篇论文)
**Codex thread ID**: 019cffff-efef-7a71-aca1-1aa9f7d14511

---

## 存活 Ideas（按 Prof. He 综合评分排序，降序）

### 排名 1: Decision-Conformal Leaderboards: Risk Certificates for LLM-as-a-Judge (IDEA-01)

- **论点**: We show that deployment-relevant leaderboard mistakes can be finite-sample controlled by conformalizing the final promotion/top-k decision rather than each individual judge score.
- **解决的Gap**: G1 (端到端不确定性传播), G10 (benchmark 缺失)
- **核心机制**: 将 nonconformity 定义在 top-k regret / wrong-promotion loss 上而非单条样本误差上；输出 partial order、top-k certificate、rank interval 而非单一排行榜。骨架实验：JudgeBench 上比较 point leaderboard 与 certified leaderboard 的错误晋级率和证书宽度。
- **非显然性**: 直觉会说"聚合后依赖性太强，不确定性传不上去"；关键在于把 conformal 校准目标改成决策损失本身而非中间分数。
- **贡献类型**: 新方法 + 新问题定义
- **风险**: MEDIUM — 实证容易起步，但处理系统间相关性需理论设计
- **工作量**: 8-12 人周
- **最接近工作**: Conformal Risk Control (Angelopoulos et al.) — delta: 从 iid 预测错误推广到相关 judge 输出下的 leaderboard/top-k 决策风险控制
- **He 评分**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未找到将 conformal risk control 应用于 leaderboard 决策层的工作
- **排名第 1 的理由**: 直接解决最高置信度的 Gap (G1)，同时具有极强的应用价值（每个 LLM 排行榜都需要这个）。新颖的问题定义+"理论+实证"双重贡献使其高度适合 ICML。

---

### 排名 2: Regret-per-Dollar Evaluation: Active Budget Allocation for Uncertainty-Aware Leaderboards (IDEA-06)

- **论点**: We show that evaluation budgets can be allocated near-optimally by selecting the action with highest expected leaderboard-regret reduction per dollar.
- **解决的Gap**: G6 (动态预算分配), G1 (端到端传播)
- **核心机制**: 评测建成带成本序贯决策问题：动作含更多 judge、自一致采样、更强 judge、人工复核；状态为当前 leaderboard posterior；目标最小化 top-k identification regret under budget。骨架实验：固定预算下对比 uniform allocation、Trust-or-Escalate、regret-per-dollar policy。
- **非显然性**: "多打点样本就好了"——但评测风险高度集中在边界样本和边界模型对上，均匀花钱几乎必然浪费。
- **贡献类型**: 理论结果 + 新方法
- **风险**: HIGH — 系统级 regret + 动作空间 + 成本统一并不简单
- **工作量**: 10-16 人周
- **最接近工作**: Trust or Escalate (ICLR 2025) — delta: 从每题信任/升级扩展到多种评测动作之间的预算最优分配
- **He 评分**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **反模式标记**: 无
- **新颖性快查**: NEEDS DEEPER CHECK — adaptive budget allocation 存在于 LLM routing 中(EMNLP 2025)，但目标和动作空间完全不同
- **排名第 2 的理由**: 解决了最实际的问题——评测预算怎么花最有效。理论深度高(序贯决策+regret bound)，ICML 审稿人会欣赏。虽然 HIGH risk，但负结果（"uniform 已经足够好"）也可发。

---

### 排名 3: When Conformal Fails for LLM Judges: Hidden Heterogeneity and Conditional Coverage (IDEA-03)

- **论点**: We show that standard conformal uncertainty for LLM judges can satisfy marginal coverage while failing badly on latent judge/item subpopulations, and recover conditional coverage by stratifying on learned heterogeneity.
- **解决的Gap**: G3 (Judge 异质性下的 conformal 保证)
- **核心机制**: 用 judge-aware BTL/IRT 估计 judge severity/discrimination/item difficulty，在潜在 strata 内做 weighted/conditional conformal；理论证明 pooled CP 只保 marginal coverage，在某些 judge 类型上灾难性失配。骨架实验：合成 heterogeneity + 真实 multi-judge 数据上看 subgroup miscoverage。
- **非显然性**: "CP 天生 distribution-free，还需要管 heterogeneity 吗？"——deployment 关心的是 subgroup coverage 而非总体平均。
- **贡献类型**: 理论结果 + 新方法
- **风险**: HIGH — 如果 latent strata 不可识别则变成 impossibility paper（但这本身也可发）
- **工作量**: 10-14 人周
- **最接近工作**: SCOPE (2026) — delta: 从同质 judge 过程扩展到异质 judge mixture 的条件覆盖与失效分析
- **He 评分**: 持久性 5 + 热情 3 + 应用 3 + 独特性 5 = **16/20**
- **反模式标记**: 无
- **新颖性快查**: NEEDS DEEPER CHECK — conditional coverage CP 是活跃领域，但针对 LLM judge 异质性的分析角度新颖
- **排名第 3 的理由**: 最具理论深度的 idea，直接挑战领域隐含假设（"CP 保证足够用"）。即使 impossibility result 也是 ICML 级别贡献。

---

### 排名 4: Why Is the Judge Unsure? Counterfactual Uncertainty Attribution for LLM Evaluation (IDEA-05)

- **论点**: We show that judge uncertainty can be decomposed into reducible causes by measuring intervention-induced uncertainty changes rather than relying on verbalized explanations.
- **解决的Gap**: G5 (不确定性根因归因)
- **核心机制**: 对每个样本做最小干预组（交换位置、改写 rubric、补充证据、增加 self-consistency、去掉 CoT），用 uncertainty reduction 的 Shapley/ANOVA 分解来源（位置偏置、知识缺口、任务歧义、rubric 冲突、采样噪声）。骨架实验：可控合成扰动上验证 attribution 能否恢复真实扰动源。
- **非显然性**: "这不还是事后解释故事吗？"——区别在于解释目标是干预效应而非 judge 自述理由，可外部验证。
- **贡献类型**: 诊断工具 + 新表述
- **风险**: MEDIUM — attribution 稳定性需小心，但"不确定性不可归因"也是有价值的负结果
- **工作量**: 6-9 人周
- **最接近工作**: CALM (ICLR 2025) — delta: 从全局 bias taxonomy 变成逐样本、可干预验证的 uncertainty source attribution
- **He 评分**: 持久性 4 + 热情 3 + 应用 4 + 独特性 4 = **15/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未找到对 LLM judge 不确定性做因果/反事实归因的工作
- **排名第 4 的理由**: 回答了领域里一个被忽视但极其实用的问题："为什么不确定？"而非仅仅"有多不确定"。工作量适中，骨架实验清晰。

---

### 排名 5: Decompose-or-Escalate: Partial Human Intervention for Rubric-Based Evaluation (IDEA-04)

- **论点**: We show that human evaluation cost can be cut substantially by escalating only the rubric dimensions that change the final decision, instead of abstaining on the whole example.
- **解决的Gap**: G4 (复杂 rubric 下选择性评测), G6 (动态预算分配)
- **核心机制**: 定义 dimension-level value of information：每向人类请求一个维度标签能把最终决策风险降多少；做近似最优维度选择。骨架实验：比较"整题升级""不升级""只升级关键维度"三种策略的 cost-risk 曲线。
- **非显然性**: 直觉会说部分 rubric 会让流程很碎、节省不了多少；但"关键维度一票否决"的规则下只查关键维度最划算。
- **贡献类型**: 新问题定义 + 实证方法
- **风险**: LOW — 依赖现成 selective evaluation 框架，收益易测
- **工作量**: 5-7 人周
- **最接近工作**: Trust or Escalate (ICLR 2025) — delta: 从 example-level abstention 变成 rubric-dimension-level escalation
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 3 = **15/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未找到 dimension-level selective evaluation 的工作
- **排名第 5 的理由**: 最实用、最快出结果的 idea（5-7 人周）。LOW risk + 清晰的实际价值。作为保底选项非常安全。

---

### 排名 6: JudgeUQ-Bench: Calibration, Coverage, and Decision Risk for LLM-as-a-Judge (IDEA-10)

- **论点**: We show that judge models are not consistently ordered across accuracy, calibration, coverage, and deployment decision risk, motivating a benchmark that measures uncertainty quality directly.
- **解决的Gap**: G10 (UQ benchmark 缺失)
- **核心机制**: 基准含 repeated human adjudication、隐藏攻击切片、跨语言切片、多维 rubric、系统级 leaderboard 任务。指标含 ECE、groupwise coverage、AURC、top-k regret、certificate size、attack monotonicity、attribution fidelity。骨架实验：5 个 judge 在同一批数据上跑，检验 accuracy 排名与 UQ 排名是否系统性反转。
- **非显然性**: "benchmark 不够 ICML"——但如果 benchmark 显示优化目标错了（accuracy ≠ UQ），这本身就是强贡献。
- **贡献类型**: 诊断/benchmark
- **风险**: LOW — 最小可行版本很快，负结果同样成立
- **工作量**: 5-8 人周
- **最接近工作**: Judge Reliability Harness (RAND, 2026) — delta: 从 reliability/bias 扩展到 calibration、coverage、decision risk 与 attack-aware uncertainty quality
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 3 = **15/20**
- **反模式标记**: ⚠️ 可能被视为 "incremental over JudgeBench/Reliability Harness"——需要确保核心发现（accuracy vs UQ 排名反转）足够 surprising
- **新颖性快查**: NEEDS DEEPER CHECK — JudgeBench 存在但聚焦 accuracy；Reliability Harness 聚焦 reliability/bias。专注 UQ quality 的 benchmark 新颖，但需证明差异化
- **排名第 6 的理由**: 与排名 1 (Decision-Conformal) 和排名 4 (Attribution) 形成互补——前者提方法，后者诊断原因，本 idea 提供评测基础设施。LOW risk 使其成为优秀搭配。

---

## 淘汰的 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-02 | Rubric Copulas: Joint Uncertainty Sets | He 过滤 | 评分 14/20 — 独特性 3（copula-based CP 在多目标回归中已有大量工作，技术增量有限），存在 A+B stitching 风险 |
| IDEA-07 | Cross-Lingual Calibration via Latent Difficulty | He 过滤 | 评分 12/20 — 持久性 3（跨语言评测的重要性可能随多语 LLM 能力提升而下降），独特性 3 |
| IDEA-08 | Adversarial Stress Testing for Judge Uncertainty | He 过滤 | 评分 14/20 — 独特性 3（与 Judge Reliability Harness + RobustJudge 差异化不够清晰） |
| IDEA-09 | Training Judges to Abstain for the Right Reasons | He 过滤 | 评分 14/20 — 独特性 3（与 SelectLLM 重叠度高），需要更强的差异化论证 |

---

## 存活 Ideas 的风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-06 (Regret-per-Dollar), IDEA-03 (Hidden Heterogeneity) |
| MEDIUM | 2 | IDEA-01 (Decision-Conformal), IDEA-05 (Counterfactual Attribution) |
| LOW | 2 | IDEA-04 (Decompose-or-Escalate), IDEA-10 (JudgeUQ-Bench) |

---

## 建议下一步
1. 对排名前 2-3 的 ideas 运行 `/idea-screen` 进行深度多维度筛选
2. 对排名第 1 的 idea 运行 `/idea-refine` 进行迭代精炼
3. **ICML 策略建议**: IDEA-01 + IDEA-05 是最佳搭档——Decision-Conformal 提供方法框架，Attribution 提供诊断解释，两者可以合成一篇更强的论文

---

## 方法说明
- 头脑风暴模型：gpt-5.4 (xhigh reasoning effort)
- 过滤流程：可行性 → 新颖性快查 → 影响力 → Prof. He 四维过滤 (阈值: 12/20) → 反模式检查
- 新颖性检查为快速检查 (每个 idea 2-3 次搜索)；运行 `/idea-screen` 可获得深度新颖性验证
- Prof. He 评分中"热情"维度默认为 3（用户未提供个人偏好信息）
