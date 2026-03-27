# Filtered Research Ideas

**Direction**: 固定评测预算下非传递大语言模型评测器的极小极大赛制设计
**Date**: 2026-03-20
**Pipeline**: Generated 10 ideas -> Feasibility filter (10 pass) -> Novelty quick-check (10 pass, 4 NEEDS DEEPER CHECK) -> Impact filter (10 pass) -> Prof. He 4-dimension filter (threshold 12/20, 10 pass, keep top 6) -> Anti-pattern check -> 6 surviving
**Landscape source**: outputs/LANDSCAPE.md (25 篇论文, 10 个研究空白)
**Codex thread ID**: N/A (⚠️ Codex MCP 不可用，使用 Claude 单模型模式)

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: Minimax Tournament Design for Biased Non-Transitive LLM Judges (IDEA-01)
- **Thesis**: 在 LLM judge 存在系统偏差和非传递性的条件下，round-robin 和 Swiss 赛制均非极小极大最优，通过构造偏差感知自适应赛制，可在相同预算下将排序恢复误差降低至信息论下界的常数倍。
- **Gap addressed**: G2 (最优赛制设计空白) + G5 (非传递下的极小极大最优聚合器未知)
- **Core mechanism**: 将 LLM judge 建模为 "BTL + 位置偏差项 + 低秩反对称非传递扰动"，推导 Fano 下界，设计最大化 Fisher 信息的自适应赛制。关键创新：非传递扰动使某些比较对的信息量为负，赛制必须主动回避；位置偏差与非传递性的交互效应不可分别处理。
- **Non-obvious because**: 虽然主动排名已有理论（P12），但非传递扰动使 Fisher 信息结构根本改变——不是简单的噪声模型替换。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 信息论下界推导技术难度大
- **Effort**: 16-20 person-weeks
- **Closest work**: Heckel et al. (AoS 2019, P12) — delta: 他们假设无偏+WST；我们允许系统偏差+非传递
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 唯一交叉点
- **Why this ranks #1**: 这是最具理论深度的 idea，直接回答了研究方向的核心问题（什么赛制最优），且处于两个不互引的领域的交叉点上，具有最高的 uniqueness 分数

---

### Rank 2: The Price of Intransitivity: How Cyclic Comparisons Degrade Minimax Ranking Rates (IDEA-04)
- **Thesis**: 当比较矩阵的循环密度为 ε 时，极小极大排序恢复误差相比传递情形增加 Θ(ε·n)，且存在相变阈值 ε* 以下 Copeland 近最优、以上需新聚合器。
- **Gap addressed**: G5 (极小极大最优聚合器) + G1 (非传递性理论刻画)
- **Core mechanism**: 定义循环密度 ε，在 BTL+ε-扰动模型下推导 Kendall tau 距离的极小极大下界。上界：Copeland 在 ε < ε* 时匹配速率，ε > ε* 时爆炸。
- **Non-obvious because**: arXiv:2501.07437 研究无传递性的成对比较模型，但关注模型拟合/预测，而非排序恢复的信息论极限——这是根本不同的问题。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 相变阈值精确刻画需要新技术工具
- **Effort**: 12-16 person-weeks
- **Closest work**: Lee & Chen (arXiv:2501.07437, 2025) — delta: 他们建模非传递数据；我们量化非传递性对排序恢复极限的代价
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — arXiv:2501.07437 在模型侧很近，但我们的信息论极限问题是不同的
- **Why this ranks #2**: 回答了一个根本性的理论问题（非传递性的代价），即使只能给出阶数（而非精确常数），对领域的理论理解也有重大推进

---

### Rank 3: Debiased Copeland: Minimax Ranking Under Systematically Biased LLM Comparisons (IDEA-05)
- **Thesis**: LLM judge 位置偏差 δ 使标准 Copeland 极小极大误差退化 Θ(δ²·n)，但 "先估偏差再去偏" 的 Debiased Copeland 恢复无偏速率，仅付出 2× 常数因子额外成本，且该成本不可避免。
- **Gap addressed**: G3 (带系统偏差的非参数排名恢复理论)
- **Core mechanism**: 利用位置交换技巧估计和消除偏差，证明去偏 Copeland 的极小极大最优性，并证明 2× 成本是信息论不可避免的。
- **Non-obvious because**: 位置交换看似简单（已被广泛使用），但没人证明它在极小极大意义下最优。我们证明这一点，并推广到其他可估计偏差（长度偏差）。
- **Contribution type**: theoretical result + new method
- **Risk**: MEDIUM — 沿用 P11 的框架，技术难度可控
- **Effort**: 10-14 person-weeks
- **Closest work**: Shah & Wainwright (JMLR 2018, P11) — delta: 无偏 → 有偏
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: ⚠️ 轻微 "A+B stitching" 风险 — Copeland + 去偏。但理论贡献（极小极大最优性证明 + 2× 不可避免性）超越简单组合。
- **Quick novelty**: NEEDS DEEPER CHECK — "Bias-aware ranking" (DMKD 2024) 存在但关注群体公平偏差，非 LLM 位置偏差
- **Why this ranks #3**: 理论优雅 + 直接可部署，极小极大最优性证明为位置交换这一广泛使用的启发式方法提供理论基础

---

### Rank 4: Swiss-vs-Arena: Budget-Efficient Tournament Design for Pairwise LLM Evaluation (IDEA-06)
- **Thesis**: Swiss 赛制在 LLM pairwise judge 评测中比随机配对效率高 2-3 倍，但 Swiss 的配对规则会放大位置偏差，需要 debiased-Swiss 变体。
- **Gap addressed**: G2 (最优赛制) + G6 (Swiss 理论分析)
- **Core mechanism**: 使用 Chatbot Arena 数据模拟 Swiss/round-robin/random/knockout/UCB 赛制的排序恢复质量。提出 Debiased-Swiss：位置交换仅应用于 Swiss 选中的高信息量配对。
- **Non-obvious because**: 不同于 "LLM Swiss Round" (arXiv:2512.21010) 研究多 benchmark 聚合，我们研究单一 LLM judge 的 pairwise 比较赛制。更重要的是，Swiss 的 "强强对决" 会在关键比较中放大偏差。
- **Contribution type**: new method + empirical finding
- **Risk**: LOW — 仿真+实证，无论结果如何（Swiss 优/劣）都有价值
- **Effort**: 6-10 person-weeks
- **Closest work**: Sziklai et al. (C&OR 2022, P16) — delta: 无偏比较器 → 有偏 LLM judge
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — "LLM Swiss Round" 做 benchmark 聚合，完全不同
- **Why this ranks #4**: 最易实现且最有实践影响力的 idea，是 IDEA-01 理论工作的自然实证伴侣

---

### Rank 5: Adaptive Pair Selection for LLM Evaluation: Beyond Query Repetition (IDEA-02)
- **Thesis**: 在 LLM 评测中，选择比较哪些模型对（pair selection）比优化每对查询次数（query repetition）带来更大的预算效率增益。
- **Gap addressed**: G4 (自适应配对选择未应用于 LLM 评测)
- **Core mechanism**: 与 "LLM-as-Judge on a Budget" (arXiv:2602.15481) 对比——他们优化每对查几次，我们优化比较哪些对。两阶段算法：pilot round 粗排 + UCB 自适应配对。
- **Non-obvious because**: pair selection 和 query repetition 看似正交，但在固定总预算下它们竞争资源。我们要证明 pair selection 的边际收益更大。
- **Contribution type**: new method + empirical finding
- **Risk**: MEDIUM — 需区分于 arXiv:2602.15481
- **Effort**: 8-12 person-weeks
- **Closest work**: "LLM-as-Judge on a Budget" (Saha et al., arXiv:2602.15481) — delta: repetition allocation → pair selection
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: ⚠️ 需谨慎区分于 arXiv:2602.15481，否则审稿人可能视为增量工作
- **Quick novelty**: NEEDS DEEPER CHECK — arXiv:2602.15481 很近但不同轴
- **Why this ranks #5**: 实用价值高，但独创性略低于 top 4，需通过理论或实证证明 pair selection > repetition allocation

---

### Rank 6: Topology Matters: Connecting Comparison Graph Spectra to LLM Tournament Efficiency (IDEA-08)
- **Thesis**: 不同赛制产生的比较图拓扑在极小极大速率中有可证明的效率差异，自适应稀疏图（Swiss-like）可实现比完全图（round-robin）更好的谱间隙-预算权衡。
- **Gap addressed**: G8 (比较图拓扑与 LLM 评测效率)
- **Core mechanism**: 将 Swiss 动态配对建模为随机图序列，分析 "时间平均谱间隙"。在固定预算下，稀疏图让每边观测更多次，在 "谱间隙 × 每边观测数" 乘积上可超越完全图。
- **Non-obvious because**: 完全图谱间隙最大（1-1/n），直觉上应最优。但在固定预算约束下，谱间隙只是一个因子。
- **Contribution type**: theoretical result
- **Risk**: MEDIUM — 随机图谱间隙分析有现成工具
- **Effort**: 10-14 person-weeks
- **Closest work**: Gao et al. (JMLR 2017, P24) — delta: 固定图 → 动态图序列
- **He Score**: Longevity 4 + Passion 3 + Application 3 + Uniqueness 4 = **14/20**
- **Anti-pattern flags**: ⚠️ 轻微 "overly niche" 风险 — 受众可能偏窄
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #6**: 理论贡献扎实，为 IDEA-01 和 IDEA-06 提供分析工具，但独立发表时受众偏窄

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-09 | How Suboptimal Is Chatbot Arena? 信息论效率审计 | He Filter | 14/20 — Longevity 3 (特定于当前系统), Uniqueness 3 (审计方法非高度独特)；排名第 7，未进入 top 6 |
| IDEA-10 | BT vs Condorcet 相变分析 | He Filter | 14/20 — Uniqueness 3 ("Soft Condorcet Optimization" AAMAS 2025 已探索 Condorcet 用于排名)；排名第 8 |
| IDEA-03 | 非传递性诊断探针 | He Filter | 13/20 — Longevity 3, Uniqueness 3 (统计量构造相对直接)；排名第 9 |
| IDEA-07 | 统一噪声模型 | He Filter | 13/20 — Longevity 3 (建模贡献可能被超越), Uniqueness 3 (增量式改进)；排名第 10 |

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-01, IDEA-04 |
| MEDIUM | 2 | IDEA-05, IDEA-02 |
| LOW | 2 | IDEA-06, IDEA-08 (MEDIUM) |

修正：
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-01, IDEA-04 |
| MEDIUM | 3 | IDEA-05, IDEA-02, IDEA-08 |
| LOW | 1 | IDEA-06 |

---

## Suggested Next Steps
1. Run `/idea-screen` on所有 6 个 surviving ideas 进行深度多维筛选
2. Run `/idea-refine` on #1 (IDEA-01) 和 #3 (IDEA-05) 进行迭代精炼
3. 考虑将 IDEA-01 (理论) + IDEA-06 (实证) 合并为一篇完整论文

---

## Methodology Notes
- ⚠️ Codex MCP 不可用 (gpt-5.4 用量耗尽)。头脑风暴由 Claude 完成（单模型模式，多样性可能降低）。
- Filtering pipeline: Feasibility -> Novelty quick-check -> Impact -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- Novelty checks 为快速检查（每 idea 2-3 次搜索）；需运行 `/idea-screen` 进行深度新颖性验证
- Prof. He scores 反映研究者无关评估（用户未提供个人偏好信息，Passion 默认 3 分）
