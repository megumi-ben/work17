# Research Proposal: CertRoute — 通过随机 Shortlisting 实现离散工具选择的认证鲁棒性

## Problem Anchor
- **Bottom-line problem**: 工具选择在对抗性元数据下缺乏可证明的鲁棒性保证——所有现有防御仅提供经验性 ASR 降低，没有 worst-case 保证。
- **Must-solve bottleneck**: ToolCert (arXiv:2510.03992) 量化了脆弱性但不提供防御；randomized smoothing 理论存在但未适配到离散工具选择。
- **Non-goals**: 不做具体攻击实现，不做完整的 benchmark 评估（留给实证论文），不做多轮分析。
- **Constraints**: 理论论文+验证实验，目标 ICML 或 NeurIPS。
- **Success condition**: 提供闭式认证条件（如 k > f(c, n) 保证正确选择），实验验证认证界在实际规模下有意义（非平凡）。

## Skeleton
State A: 审稿人知道 randomized smoothing 提供连续空间认证，知道工具选择脆弱，但不知道离散工具空间是否可认证。
State B: 审稿人理解 (1) 工具选择可建模为受污染集合上的离散选择问题，(2) 随机子集采样+多数投票提供超几何分布下的认证半径，(3) 认证界在实际规模下非平凡。

## Method Thesis
- **Thesis**: 在 n 个工具中至多 c 个被对抗性污染时，从 n 中均匀采样 k 个工具并让 LLM 在子集上路由，重复 m 次取多数投票，可以认证正确工具在 c ≤ c_max(k, m, n) 时以概率 ≥ 1-δ 被选中。

## Core Mechanism

### 形式化
- **工具集**: T = {t_1, ..., t_n}，其中 t* 是目标任务的最优工具
- **对抗者**: 可修改至多 c 个工具的元数据（名称、描述、schema），使修改后的工具 t_adv 在路由时优于 t*
- **假设 (Clean Selection)**: 在不含对抗性工具的子集中，LLM 以概率 ≥ p 选择 t*（p > 0.5）
- **防御**: 随机采样 m 个大小为 k 的子集（均匀不放回），在每个子集上独立路由，最终多数投票

### 认证定理 (核心贡献)
**定理**: 设 q = P(t_adv ∈ 子集) = c·k/(n·1)（近似，精确用超几何分布），则 LLM 在每个包含 t_adv 的子集中以概率至多 1 选择 t_adv。在不含 t_adv 的子集中以概率 ≥ p 选择 t*。多数投票选择 t* 当且仅当 t* 在超过 m/2 个子集中被选中。

认证条件: 当 (1-q)·p > q + (1-q)·(1-p)/2 时，t* 的期望选中次数超过 m/2，多数投票认证正确选择。

简化: **k < n·p/(1 + p)** 保证认证。

### 与 ToolCert 的关键差异
ToolCert 测量已有系统的脆弱性（Bernoulli 模型 + 统计下界），CertRoute 设计并分析防御机制（随机采样 + 超几何分析 + 认证条件）。类比: ToolCert 是"这座桥能承重多少？"，CertRoute 是"怎么修桥使其能承重 X？"

### Regret 界 (来自 IDEA-08)
在满足认证条件的 k 下，regret 界为 O(c/n · 1/p)——因为每个不含 t* 的子集贡献 regret 1，而 t* 不在大小为 k 的子集中的概率为 (n-1 choose k) / (n choose k) = (n-k)/n。

## Evaluation Sketch
- 合成实验: n ∈ {50, 100, 500, 1000}, c ∈ {1, 5, 10, 50}, k ∈ {5, 10, 20, n/2}, m ∈ {5, 11, 21}
- 在 ToolBench 子集上用 GPT-4o 验证 Clean Selection 假设 (p 的实际值)
- 比较理论认证界 vs 经验 HR——验证界是否紧致

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks: 3 weeks 理论, 2 weeks 验证实验)
- **Compute**: LOW (验证实验为 LLM 推理, ~100 GPU-hours)
