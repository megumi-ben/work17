# 筛选后的研究 Ideas

**方向**: 对抗性元数据下的真实技能路由：canonicalization 与随机 shortlist 能否抑制 skill hijacking？
**日期**: 2026-03-20
**管线**: 生成 10 ideas → 可行性过滤 → 新颖性快检 → 影响力过滤 → 何炳生教授4维评估（阈值12/20）→ 反模式检查 → 6 个存活
**景观来源**: outputs/LANDSCAPE.md（23篇论文系统性调研）
**Codex thread ID**: N/A (fallback mode — Codex MCP 不可用)

---

## 存活 Ideas（按何炳生教授综合得分降序排列）

### 排名 1: Canonicalization + Randomized Shortlist 防御栈：三种路由机制的系统性对比 (IDEA-04)
- **Thesis**: We show that the combination of canonicalization and randomized shortlisting achieves super-additive defense — reducing hijack rate to <5% where each alone only achieves 30-40% reduction — because canonicalization eliminates description-level attacks while randomization eliminates order-level attacks, and their failure modes are orthogonal.
- **Gap addressed**: G1, G2, G6, G7（组合防御的系统性评估）
- **Core mechanism**: 三种路由机制的受控对比：(A) Raw routing，(B) Canon routing（先 canonicalize 再路由），(C) Canon+Random routing（先 canonicalize 再随机子集路由）。在 ToolBench 上用 ToolHijacker/AMA/ToolTweak 三种攻击 × name/description/schema/order 四维扰动进行全面评估。核心 insight：canonicalization 和 randomization 防御不同攻击维度，其失效模式正交，因此组合效果可能超线性。
- **Non-obvious because**: "两个弱防御的组合不一定更强——自适应攻击可能同时绕过两者"。论文价值在于：(a) 若超加性成立，解释正交性机制；(b) 若不成立（负结果），揭示组合失败机制。两种结果都可发表。
- **Contribution type**: empirical finding + new method
- **Risk**: MEDIUM — 超加性可能不存在，但负结果同样有价值
- **Effort**: 8 person-weeks
- **Closest work**: BiasBusters (arXiv:2510.00307) 的 subset filtering + uniform sampling — delta: BiasBusters 在非对抗场景下验证；本工作在 SOTA 对抗攻击下系统评估并加入 canonicalization 层
- **He Score**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **Anti-pattern flags**: ⚠️ 潜在 "A+B stitching" — 但论文价值在于系统性对比和正交性分析，而非简单组合。组合本身是待检验的假说而非已知结论。
- **Quick novelty**: LIKELY NOVEL — 无工作系统对比这三种路由机制
- **为何排名第一**: 最直接对应用户研究方向，同时涵盖最多 Gap（G1, G2, G6, G7）。即使组合假说不成立，各机制的独立效果数据本身就是该领域首个系统性评估。ICML 审稿人会欣赏正/负结果都有价值的实验设计。

---

### 排名 2: ToolCanon: 结构化 Canonicalization 用于对抗鲁棒的工具选择 (IDEA-01)
- **Thesis**: We show that structured canonicalization — extracting (capability, input_type, output_type, side_effects) tuples and re-rendering via fixed templates — reduces adversarial hijack success rate by 60-80%, while paraphrasing only achieves 10-20% reduction.
- **Gap addressed**: G1（无系统性 canonicalization 研究）、G4（paraphrasing 已被证明脆弱）
- **Core mechanism**: 信息提取+重生成而非表面改写：LLM 提取功能语义四元组 → 固定模板重新生成标准化描述。对抗性 token 序列无法通过结构化提取管道存活，因为提取过程将输出空间从自由文本压缩到有限的结构化字段。
- **Non-obvious because**: "canonicalization 本身需要 LLM，LLM 也可能被误导"。但四元组提取是有约束的结构化输出任务（类似 NER），输出空间远小于自由文本。
- **Contribution type**: new method
- **Risk**: MEDIUM — canonicalization 可能损失合法工具差异化信息
- **Effort**: 6 person-weeks
- **Closest work**: ToolTweak (arXiv:2510.02554) paraphrasing defense — delta: paraphrasing 保留表面形式，canonicalization 执行语义提取+重生成
- **He Score**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无工作将结构化信息提取用作工具描述防御
- **为何排名第二**: 提供了 IDEA-04 中 canonicalization 层的具体技术方案。可作为独立方法论文或与 IDEA-04 合并。ICML Reviewer 3 (理论派) 会欣赏信息压缩的 insight。

---

### 排名 3: 通过随机 Shortlisting 实现认证鲁棒的工具路由 (IDEA-02)
- **Thesis**: We show that routing over randomly sampled tool subsets and taking majority vote provides certifiable robustness: if the adversary can corrupt at most c descriptions, the correct tool is guaranteed to win when k > 2c+1.
- **Gap addressed**: G2（randomized smoothing 未应用于工具选择）、G7（理论分析）
- **Core mechanism**: 将 randomized smoothing 适配到离散工具选择：从 n 个工具中均匀采样 k 个子集，独立路由，多数投票。超几何分布提供精确的认证半径计算。
- **Non-obvious because**: "子集采样会丢失正确工具"。但正确工具在包含它的子集中始终会被选中，通过控制 k 和投票次数可使缺席概率任意小。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 离散空间理论保证可能过于松弛
- **Effort**: 8 person-weeks
- **Closest work**: Randomized smoothing (ICML 2019) + LLM MAS smoothing (arXiv:2507.04105) — delta: 前者是连续分类器，后者是多代理共识；本工作是单轮离散工具选择
- **He Score**: 持久性 5 + 热情 3 + 应用 4 + 独特性 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — arXiv:2507.04105 将 randomized smoothing 应用于 LLM MAS，但关注多代理共识而非单轮工具选择。arXiv:2510.03992 "Quantifying Distributional Robustness of Agentic Tool-Selection" 需进一步核查。
- **为何排名第三**: ICML 最看重理论深度——可证明鲁棒性保证是 Reviewer 3 (理论派) 的加分项。但 HIGH risk 意味着理论可能过松。

---

### 排名 4: 对抗性工具污染下随机 Shortlisting 的 Regret 紧致界 (IDEA-08)
- **Thesis**: We show that for n tools with c adversarially corrupted, randomized shortlisting with subset size k achieves regret O(c/(n-c) · 1/√T) when k ≥ n/2, and this bound is tight.
- **Gap addressed**: G7（组合防御理论分析）
- **Core mechanism**: 将工具选择建模为对抗性 bandit 变体：对抗者控制 arm 描述而非 reward。通过分析超几何分布下被污染工具的出现概率和 LLM 路由器在无污染子集中的行为，推导 regret 的闭式界。
- **Non-obvious because**: "只是标准 bandit 理论的包装"。但对抗者控制描述影响 policy（而非直接控制 reward）使得标准界不适用，需要新的分析。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 需要对 LLM 行为做简化假设
- **Effort**: 10 person-weeks
- **Closest work**: Randomized smoothing 认证半径 + adversarial bandit regret bounds — delta: 描述空间被污染而非 reward 被操纵的新设定
- **He Score**: 持久性 5 + 热情 3 + 应用 3 + 独特性 5 = **16/20**
- **Anti-pattern flags**: ⚠️ 潜在 "Scale-dependent" — 紧致界的实际值可能过大，需要在实际工具集规模下验证其有用性
- **Quick novelty**: LIKELY NOVEL — 无理论工作研究此特定问题
- **为何排名第四**: 与 IDEA-02 互补但更纯理论。可合并或作为独立理论贡献。

---

### 排名 5: 信息瓶颈 Canonicalization：原则性描述压缩实现对抗鲁棒路由 (IDEA-09)
- **Thesis**: We show that a lightweight IB extractor for tool descriptions achieves 3x better hijack-rate reduction than paraphrasing, because the IB objective explicitly minimizes description entropy while preserving task-relevant mutual information, systematically destroying task-irrelevant adversarial signals.
- **Gap addressed**: G1, G4（需要比 paraphrasing 更强的 canonicalization）
- **Core mechanism**: 训练小型编码器-解码器，IB 目标 min I(desc; z) - β·I(z; task_match)。对抗性修饰本质上是与任务匹配正交的信息，被 IB 压缩掉。
- **Non-obvious because**: "IB 需要训练数据，攻击者可能在分布内优化"。但 IB 压缩所有与任务无关的信息，包括未见过的攻击模式。
- **Contribution type**: new method
- **Risk**: MEDIUM — 训练数据质量对性能影响大
- **Effort**: 8 person-weeks
- **Closest work**: IBProtector (NeurIPS 2024) — delta: IBProtector 压缩 prompt 防 jailbreak；本工作压缩工具描述防 tool hijacking
- **He Score**: 持久性 4 + 热情 3 + 应用 4 + 独特性 4 = **15/20**
- **Anti-pattern flags**: ⚠️ 潜在 "A+B stitching" (IB + 工具选择) — 但技术适配非平凡（结构化元数据 vs 自由文本），IB 目标函数提供了明确的机制解释
- **Quick novelty**: NEEDS DEEPER CHECK — IBProtector 存在但应用不同
- **为何排名第五**: 提供了 IDEA-01 的理论性更强的替代方案。如果能证明 IB 目标天然排除对抗信号，将是优雅的理论 insight。

---

### 排名 6: BiasBusters 在对抗场景下的压力测试 (IDEA-06)
- **Thesis**: We show that BiasBusters' uniform sampling defense degrades catastrophically under AMA-level attacks — reducing non-adversarial bias by 70% but only adversarial hijack rate by 15% — because optimized adversarial metadata dominates selection regardless of sampling strategy.
- **Gap addressed**: G6（BiasBusters 未在对抗场景下评估）
- **Core mechanism**: 复现 BiasBusters 防御 + 运行 ToolHijacker/AMA/ToolTweak 攻击。关键 insight：均匀采样消除 selection bias（非对抗性），但对抗性元数据的"吸引力"是绝对的——在任何子集中只要对抗性工具存在即会被选中。
- **Non-obvious because**: "均匀采样天然提供随机化保护"。但随机化只解决概率性问题（位置偏差），不解决确定性优势（优化后的描述在任何上下文中都占主导）。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验可控，正/负结果都有价值
- **Effort**: 4 person-weeks
- **Closest work**: BiasBusters (arXiv:2510.00307) — delta: 在对抗攻击下评估而非仅自然偏差
- **He Score**: 持久性 4 + 热情 3 + 应用 4 + 独特性 3 = **14/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无工作在对抗场景下评估 BiasBusters
- **为何排名第六**: LOW risk 的扎实贡献。可作为 IDEA-04 的一部分（动机实验）或独立发表。证明 randomization alone 不够是支持 canonicalization 必要性的关键论据。

---

## 被淘汰的 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-03 | ToolRouteBench: 多维扰动基准 | He Filter (14/20) — 低于推荐线 | 得分 14/20，Uniqueness 3（任何团队可做），IDEA-04 已包含基准评估。可作为 IDEA-04 的子贡献。 |
| IDEA-05 | 位置偏差作为攻击放大器 | He Filter (13/20) | 得分 13/20，Longevity 3（特定现象）+ Uniqueness 3。研究范围过窄，可作为 IDEA-04 中 order 扰动实验的一部分。 |
| IDEA-07 | 语义不变性作为 Canonicalization 诊断 | He Filter (12/20, 边界) + Anti-pattern | 得分 12/20，边界通过。⚠️ "A+B stitching" flag：将两个现有框架拼接缺乏独立机制 insight。建议融入 IDEA-01 或 IDEA-04 作为评估方法论。 |
| IDEA-10 | Schema 指纹与参数 Canonicalization | He Filter (13/20) | 得分 13/20，Longevity 3（schema 维度可能不够重要）+ Uniqueness 3。范围过窄，但 schema 贡献量化（20-30% vs <5%？）是重要发现——建议作为 IDEA-04 的一个 ablation 维度。 |

---

## 存活 Ideas 风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-02, IDEA-08 |
| MEDIUM | 3 | IDEA-04, IDEA-01, IDEA-09 |
| LOW | 1 | IDEA-06 |

---

## 建议合并策略

基于内容互补性，以下合并方案可最大化 ICML 论文潜力：

**方案 A: 单篇全面论文 (推荐)**
将 IDEA-04 (系统性对比) 作为主框架，整合：
- IDEA-01 的结构化 canonicalization 作为 canon 层的具体实现
- IDEA-06 作为 "randomization alone 不够" 的动机实验
- IDEA-05, IDEA-07, IDEA-10 的核心 insight 作为 ablation studies

**方案 B: 两篇互补论文**
- 论文 1 (实证): IDEA-04 + IDEA-01 + IDEA-06 — 三种路由机制的完整实证研究
- 论文 2 (理论): IDEA-02 + IDEA-08 — 随机 shortlisting 的认证鲁棒性和 regret 界

---

## 建议下一步
1. 对排名前 2-3 的 ideas 运行 `/idea-screen` 进行深度多维筛选
2. 对排名第 1 的 idea 运行 `/idea-refine` 进行迭代精化
3. ⚠️ IDEA-02 和 IDEA-09 标记为 NEEDS DEEPER CHECK — 在 `/idea-screen` 中需要更深入的新颖性验证

---

## 方法论说明
- 头脑风暴模型: Claude (fallback — Codex MCP 不可用，单模型模式)
- ⚠️ 单模型模式下生成多样性可能降低。建议在 Codex MCP 可用时重新运行 `/idea-gen` 以获得更多样化的 ideas。
- 筛选管线: 可行性 → 新颖性快检 → 影响力 → 何炳生教授4维评估 (阈值 12/20) → 反模式检查
- 新颖性检查为快速检查（每 idea 2-3 次搜索）；运行 `/idea-screen` 进行深度新颖性验证
- 何炳生教授得分为研究者无关评估（用户未提供偏好信息，热情维度默认3分）
