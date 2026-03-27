# Generated Research Ideas (Raw)

**Direction**: 固定评测预算下非传递大语言模型评测器的极小极大赛制设计
**Date**: 2026-03-20
**Model**: Claude (单模型模式 — Codex MCP 不可用，gpt-5.4 用量已耗尽)
**Landscape source**: outputs/LANDSCAPE.md (25 篇论文，10 个研究空白)
**Ideas generated**: 10

---

## IDEA-01: Minimax Tournament Design for Biased Non-Transitive LLM Judges
- **Thesis**: We show that 在 LLM judge 存在系统偏差和非传递性的条件下，round-robin 和 Swiss 赛制均非极小极大最优，通过构造一种偏差感知自适应赛制，可在相同预算下将排序恢复误差降低至信息论下界的常数倍。
- **Gap addressed**: G2 (固定预算下 LLM 评测的最优赛制设计完全空白) + G5 (非传递比较下的极小极大最优聚合器未知)
- **Core mechanism**: 将 LLM judge 建模为 "BTL + 位置偏差项 + 低秩反对称非传递扰动矩阵"，在此噪声模型下推导极小极大信息论下界（Fano 不等式），然后设计自适应赛制：每轮根据当前后验不确定性选择最大化 Fisher 信息的比较对，同时交换位置以消除偏差。证明该赛制的排序恢复误差匹配下界至常数因子。
- **Non-obvious because**: 怀疑者会认为"自适应配对在理论上已被研究（P12），只是换了噪声模型"。但关键创新在于：(1) 非传递扰动使得 Fisher 信息矩阵的结构根本改变——某些比较对的信息量为负（因为它们引入循环混淆），自适应设计必须主动回避这些对；(2) 位置偏差与非传递性之间存在交互效应，不能分别处理。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 信息论下界在非传递模型下的推导技术难度大，且最优赛制可能没有简洁的闭式解
- **Effort**: 16-20 person-weeks
- **Closest existing work**: Heckel et al. (AoS 2019, P12) "Active Ranking" — delta: P12 假设无系统偏差且满足 WST；我们的噪声模型允许系统偏差和非传递性，且针对 LLM judge 场景校准

---

## IDEA-02: Adaptive Pair Selection for LLM Evaluation: Beyond Query Repetition
- **Thesis**: We show that 在 LLM 评测中，选择比较哪些模型对（pair selection）比优化每对查询次数（query repetition）带来更大的预算效率增益，通过将主动排名理论（P12, P15）适配到 LLM judge 的异质噪声结构中。
- **Gap addressed**: G4 (自适应配对选择未应用于 LLM 评测)
- **Core mechanism**: 与 "LLM-as-Judge on a Budget" (arXiv:2602.15481) 形成对比——该工作优化每对的查询次数（repetition allocation），而我们优化 **哪些对被比较**（pair selection）。关键洞察：LLM judge 对不同模型对的区分能力高度异质——实力相近的模型对提供最多排序信息（类似 Swiss 原理），而实力悬殊的对是"浪费预算"。设计两阶段算法：(1) 小规模 pilot round 估计粗略排序；(2) 基于 UCB 策略自适应选择最大化排序信息的比较对。
- **Non-obvious because**: "LLM-as-Judge on a Budget" 的作者可能认为 pair selection 和 query repetition 是正交的。我们要证明的是：在固定总预算下，pair selection 的边际收益远大于 query repetition，因为 LLM judge 的方差主要来自模型对之间的区分难度差异，而非同一对的随机噪声。
- **Contribution type**: new method + empirical finding
- **Risk**: MEDIUM — 理论部分可参考 P12，实证部分使用 Chatbot Arena 公开数据
- **Effort**: 8-12 person-weeks
- **Closest existing work**: "LLM-as-Judge on a Budget" (Saha et al., arXiv:2602.15481) — delta: 他们优化 repetition allocation（每对查几次），我们优化 pair selection（比较哪些对）

---

## IDEA-03: Non-Transitivity Diagnostic: A Pre-Evaluation Probe for LLM Judges
- **Thesis**: We show that 仅需 O(n log n) 次比较（远少于完整 round-robin 的 O(n²)）即可可靠估计 LLM judge 的非传递性程度，从而在正式评测前自适应选择最合适的赛制和聚合器。
- **Gap addressed**: G9 (缺少针对 LLM judge 特性的标准诊断工具)
- **Core mechanism**: 设计 "循环探测" 采样策略：随机选择 O(n log n) 个三元组 (A,B,C)，对每个三元组执行三次成对比较 (A vs B, B vs C, A vs C)，统计违反传递性的三元组比例（cycle density）。该统计量是整体非传递扰动矩阵 Frobenius 范数的一致估计量。基于估计的非传递性程度，输出推荐：低非传递 → BT+round-robin 足够；中等非传递 → Copeland+Swiss；高非传递 → Condorcet-consistent 方法。
- **Non-obvious because**: 怀疑者会说"只要做完整 round-robin 就能测非传递性"。但完整 round-robin 需要 O(n²) 预算，而我们的诊断只需 O(n log n)——相当于总预算的一小部分。更重要的是，诊断结果可以指导后续预算的分配策略。
- **Contribution type**: diagnostic + new method
- **Risk**: LOW — 统计量的构造和分析相对直接，实验可用 AlpacaEval/MT-Bench 数据
- **Effort**: 6-8 person-weeks
- **Closest existing work**: P01 "Investigating Non-Transitivity" (ICML 2025) — delta: P01 事后分析非传递性；我们设计高效的事前诊断工具

---

## IDEA-04: The Price of Intransitivity: How Cyclic Comparisons Degrade Minimax Ranking Rates
- **Thesis**: We show that 非传递性对排序恢复有可量化的信息论代价：当比较矩阵的循环密度（cycle density）为 ε 时，极小极大排序恢复误差相比传递情形增加 Θ(ε·n) 的附加项，且存在一个相变阈值 ε* 以下 Copeland 仍然近最优、以上则需要新的聚合器。
- **Gap addressed**: G5 (非传递比较下的极小极大最优聚合器未知) + G1 (非传递性缺乏理论刻画)
- **Core mechanism**: 定义 "循环密度" ε 为违反弱随机传递性的三元组比例。在 BTL+ε-扰动模型下，使用 Fano 不等式推导 Kendall tau 距离的极小极大下界，展示下界如何随 ε 增长。上界侧，证明 Copeland 算法在 ε < ε* 时仍达到与无循环情形相同的速率（up to additive ε·n），但当 ε > ε* 时，Copeland 的误差爆炸，需要切换到基于锦标赛解（tournament solution）的聚合器。
- **Non-obvious because**: 怀疑者会引用 arXiv:2501.07437 "无随机传递性的成对比较"——但该工作关注 **模型拟合和预测**（给定数据估参数），而我们关注 **排序恢复的信息论极限**（无论用什么方法，最低误差是多少）。这是根本不同的问题。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 相变阈值的精确刻画可能需要新的技术工具；即使只能给出阶数而非精确常数，仍有价值
- **Effort**: 12-16 person-weeks
- **Closest existing work**: Lee & Chen (arXiv:2501.07437, 2025) — delta: 他们建模非传递数据；我们量化非传递性对排序恢复极限的代价

---

## IDEA-05: Debiased Copeland: Minimax Ranking Under Systematically Biased LLM Comparisons
- **Thesis**: We show that 当 LLM judge 的成对比较存在可估计的系统偏差（如位置偏差 δ）时，标准 Copeland 计数的极小极大误差会退化 Θ(δ²·n) 量级，但通过先估计偏差再去偏的 "Debiased Copeland" 算法，可以恢复到无偏情形的极小极大速率，仅付出 O(偏差估计成本) 的额外样本代价。
- **Gap addressed**: G3 (带系统偏差的非参数排名恢复缺乏理论)
- **Core mechanism**: LLM judge 的位置偏差是已知结构的系统偏差：P(A>B|A 在前) = P_true(A>B) + δ。利用 "位置交换" 技巧（每对比较两次，交换位置），可以估计 δ 并去偏。关键理论贡献：(1) 证明未去偏 Copeland 的极小极大速率如何随 δ 退化；(2) 证明去偏 Copeland 恢复无偏速率，且位置交换的额外成本是 2× 的常数因子（而非更高阶）；(3) 推广到长度偏差等其他可估计偏差。
- **Non-obvious because**: 位置交换似乎很简单（P01, P03 都用了），但没人证明它在极小极大意义下是最优的去偏策略。我们要证明：对于排序恢复目标，位置交换是极小极大最优的去偏策略，其 2× 成本不可避免。
- **Contribution type**: theoretical result + new method
- **Risk**: MEDIUM — 理论框架沿用 P11 (Shah & Wainwright)，偏差估计的统计分析相对标准
- **Effort**: 10-14 person-weeks
- **Closest existing work**: Shah & Wainwright (JMLR 2018, P11) — delta: P11 假设无系统偏差；我们扩展到带已知结构偏差的情形

---

## IDEA-06: Swiss-vs-Arena: Budget-Efficient Tournament Design for Pairwise LLM Evaluation
- **Thesis**: We show that Swiss 赛制在 LLM pairwise judge 评测中比 Chatbot Arena 的随机配对和 AlpacaEval 的 baseline 比较效率高 2-3 倍（相同排序准确度所需比较次数），但 Swiss 的 "基于当前胜负记录配对" 规则会放大位置偏差，需要改进的 debiased-Swiss 变体。
- **Gap addressed**: G2 (固定预算下最优赛制设计) + G6 (Swiss 缺乏理论分析)
- **Core mechanism**: 不同于 "LLM Swiss Round" (arXiv:2512.21010) 研究多 benchmark 聚合，我们研究 **单一 LLM judge 的 pairwise 比较赛制**。实验设计：(1) 使用 Chatbot Arena 公开数据作为 ground truth 排序；(2) 模拟不同赛制（随机配对、round-robin、Swiss、knockout、adaptive UCB）在固定预算下的排序恢复质量；(3) 注入校准过的位置偏差和非传递性；(4) 提出 Debiased-Swiss：每轮 Swiss 配对后，对选中的对进行位置交换双重比较，消除偏差。
- **Non-obvious because**: P16 (Sziklai et al.) 已证明 Swiss 在体育赛制中最优，但他们假设比较器无偏。LLM judge 有位置偏差，Swiss 的 "强强对决" 原则会让位置偏差在关键比较中被放大（因为实力相近的对更容易被偏差翻转）。Debiased-Swiss 的关键是将有限的 "额外预算" 精确分配给 Swiss 选中的高信息量配对。
- **Contribution type**: new method + empirical finding
- **Risk**: LOW — 仿真+实证，技术难度可控，且无论结果如何（Swiss 优/劣）都有价值
- **Effort**: 6-10 person-weeks
- **Closest existing work**: Sziklai et al. (C&OR 2022, P16) + "LLM Swiss Round" (arXiv:2512.21010) — delta: P16 不考虑比较器偏差；LLM Swiss Round 研究多 benchmark 聚合而非 pairwise judge 赛制

---

## IDEA-07: A Unified Noise Model for LLM Judges: Disentangling Position Bias, Length Bias, and Intransitivity
- **Thesis**: We show that LLM judge 的三类主要偏差（位置偏差、长度偏差、非传递性）并非独立——它们之间存在显著交互效应，联合建模可以比分别去偏提升 15-25% 的排序恢复准确度。
- **Gap addressed**: G7 (多偏差联合建模缺失)
- **Core mechanism**: 提出统一模型 P(A>B|judge) = σ(s_A - s_B + δ_pos·I[A在前] + δ_len·(len_A - len_B) + E_{AB})，其中 E 是低秩反对称矩阵建模非传递性（受 arXiv:2501.07437 启发）。关键发现假设：(1) 位置偏差和长度偏差之间存在交互（长响应在前时偏差更大）；(2) 非传递循环与模型实力差距相关（实力相近的模型更容易形成循环）；(3) 联合估计比分步去偏更高效，因为共享信息。
- **Non-obvious because**: P03、P08、P01 分别研究三类偏差并各自提出去偏方法。直觉上 "各个击破" 应该够了。但交互效应意味着：先去位置偏差可能改变长度偏差的估计，反之亦然。联合模型避免了这种级联误差。
- **Contribution type**: new formulation + empirical finding
- **Risk**: MEDIUM — 模型拟合可能过度参数化；需要足够多的数据来估计交互项
- **Effort**: 8-12 person-weeks
- **Closest existing work**: P20 "Justice or Prejudice?" — delta: P20 分别量化多类偏差；我们联合建模并证明交互效应

---

## IDEA-08: Topology Matters: Connecting Comparison Graph Spectra to LLM Tournament Efficiency
- **Thesis**: We show that 不同赛制产生的比较图拓扑结构（round-robin=完全图, Swiss=自适应稀疏图, knockout=树）在极小极大排序速率中有可证明的效率差异，且当 LLM judge 噪声异质时，自适应稀疏图（Swiss-like）可实现比完全图（round-robin）更好的谱间隙-预算权衡。
- **Gap addressed**: G8 (比较图拓扑与 LLM 评测效率的联系未建立)
- **Core mechanism**: P24 (Gao et al.) 证明极小极大速率依赖比较图的谱间隙。但 P24 分析的是固定图，而赛制产生的是动态图（每轮配对依赖前轮结果）。我们的创新：(1) 将 Swiss 赛制的动态配对过程建模为随机图序列；(2) 分析该随机图序列的 "时间平均谱间隙"；(3) 证明在异质噪声下（比较器对不同对有不同噪声水平），Swiss 的自适应稀疏图可以实现比完全图更好的有效谱间隙（因为它将比较预算集中在信息量最大的对上）。
- **Non-obvious because**: 完全图（round-robin）的谱间隙最大（1-1/n），直觉上应该最优。但 P24 的下界中，谱间隙只是一个因子——另一个因子是每条边的观测次数。在固定预算下，稀疏图可以让每条边被观测更多次，从而在 "谱间隙 × 每边观测数" 的乘积上超越完全图。
- **Contribution type**: theoretical result
- **Risk**: MEDIUM — 随机图谱间隙分析技术要求高，但已有工具可用（如 Erdős-Rényi 图谱间隙的经典结果）
- **Effort**: 10-14 person-weeks
- **Closest existing work**: Gao et al. (JMLR 2017, P24) — delta: P24 分析固定图；我们分析赛制产生的动态图序列

---

## IDEA-09: How Suboptimal Is Chatbot Arena? An Information-Theoretic Efficiency Audit
- **Thesis**: We show that Chatbot Arena 当前的随机配对策略浪费了约 40-60% 的比较预算（即使用信息论最优策略可以用一半的预算达到相同排序准确度），主要原因是大量比较花在了排序已确定的实力悬殊模型对上。
- **Gap addressed**: G10 (Chatbot Arena 预算分配可能远非最优)
- **Core mechanism**: 使用 Chatbot Arena 公开数据：(1) 计算每次比较的后验信息增益（使用 BT 模型作为基线）；(2) 绘制信息增益随比较数的递减曲线，识别 "信息饱和" 拐点；(3) 计算理论最优分配（基于 P12 和 P22 的理论）与实际分配的 KL 散度；(4) 估计使用自适应策略（Swiss 或 UCB）可节省的预算百分比。这是一个审计/诊断贡献，类似 P06 (Leaderboard Illusion) 但从信息论效率角度。
- **Non-obvious because**: Chatbot Arena 团队可能认为随机配对是有意为之（避免 gaming 和偏差）。我们不否认随机配对的公平性优势，但要量化其信息效率代价。如果代价很高，就有动机设计 "公平但高效" 的混合策略。
- **Contribution type**: diagnostic + empirical finding
- **Risk**: LOW — 数据公开，分析方法标准，且无论结果如何（浪费多/少）都有价值
- **Effort**: 4-6 person-weeks
- **Closest existing work**: "The Leaderboard Illusion" (Singh et al., NeurIPS 2025, P06) — delta: P06 审计公平性和 gaming；我们审计信息效率

---

## IDEA-10: When Does Bradley-Terry Fail? Condorcet-Consistent Aggregation Under Non-Transitive LLM Judgments
- **Thesis**: We show that 当 LLM judge 的非传递循环密度超过某阈值时，BT 模型的排序恢复误差急剧退化，而 Condorcet-consistent 方法（Schulze, Kemeny-Young）的误差仅线性增长，并在 Chatbot Arena 和 AlpacaEval 数据上验证这一理论预测。
- **Gap addressed**: G5 (非传递比较下的极小极大最优聚合器)
- **Core mechanism**: BT 模型假设存在全序（s_1 > s_2 > ... > s_n），当非传递循环存在时，BT 的 MLE 被迫将循环 "投影" 到最近的全序上，导致系统性误差。Condorcet-consistent 方法不假设全序，天然处理循环。理论贡献：推导 BT-MLE 在 ε-非传递模型下的误差界（展示随 ε 的二次退化），与 Schulze/Kemeny-Young 的线性退化对比。实证贡献：在 Chatbot Arena 数据上人工注入不同程度的非传递性，绘制 "非传递性 vs 排序误差" 的相变图。
- **Non-obvious because**: "Soft Condorcet Optimization" (AAMAS 2025) 已探索 Condorcet 用于 agent 排名，但没有分析 BT 何时失败以及失败程度。我们的贡献是给出 BT vs Condorcet 的精确 phase transition——这决定了何时值得从 BT 切换到 Condorcet。
- **Contribution type**: theoretical result + empirical finding
- **Risk**: MEDIUM — 理论部分需要 BT-MLE 在 model misspecification 下的分析，这有一定难度但有先例
- **Effort**: 10-14 person-weeks
- **Closest existing work**: "Soft Condorcet Optimization" (Lanctot et al., AAMAS 2025) — delta: 他们提出 Condorcet 优化用于 agent 排名；我们证明 BT vs Condorcet 的相变阈值
