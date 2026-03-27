# Research Proposal: Verifier Collapse Maps — When Process Verifiers Fail with Reasoners in High-Complexity Regimes

## Problem Anchor
- **Bottom-line problem**: 过程验证器（PRM）在高复杂度推理任务中是否与推理器一同退化？现有计算最优 TTC 策略的 verifier 恒稳假设是否存在系统性偏差？
- **Must-solve bottleneck**: Verifier-based TTC 方法隐含假设验证器在所有复杂度区间可靠，但这从未被系统验证。
- **Non-goals**: 不设计新 verifier 架构；不追求 SOTA 准确率。
- **Constraints**: 现有开源 reasoner + PRM；单机多 GPU；目标 ICML。
- **Success condition**: (1) Δ_select 在高复杂度区间为负；(2) 策略偏差 ≥ 5%；(3) selective trust 恢复 ≥ 50%。

## Central Object

**Δ_select(c, K) = Acc_verifier(c, K) − Acc_random(c, K)**

论文核心问题: Δ_select 在什么复杂度条件下变为负值（verifier-guided selection 反而有害）？

## Skeleton
- **State A**: 审稿人相信 verifier 比 generator 稳定，计算最优策略可安全假设 verifier 恒稳
- **State B**: 审稿人理解 verifier 与 reasoner 共同退化，该退化源于 deceptive negatives 的组合性增长，导致可量化的策略偏差，可通过 selective trust 部分修正
- **Path**: 隐含假设 → 可控任务族 + 受控链面板 → Δ_select collapse map → 策略偏差量化 → selective trust

## Theory: Three-Class Score Model

**三类推理链**:
- **Correct**: s_c ~ N(μ_c, σ²)，答案正确
- **Benign errors**: s_e ~ N(μ_e, σ²)，μ_e << μ_c，PRM 可轻松识别
- **Deceptive negatives**: s_d ~ N(μ_d, σ²_d)，μ_d ≈ μ_c，局部一致但答案错误

**候选池组成**: K 条链中 correct 比例 p_c(L), deceptive 比例 p_d(L,D), benign 比例 1 - p_c - p_d。

**核心结论**: 当 p_d > p_c 且 μ_d ≈ μ_c 时，PRM-guided top-1 selection 更可能选中 deceptive chain → Δ_select < 0。

**关键洞察**: Collapse 不是噪声性的（verifier "变笨"），而是组合性的（deceptive negatives 变得既多又逼真）。

## Task Family: Multi-Step Arithmetic Derivations

**问题模板**: f(x) = op_L(... op_2(op_1(x, a_1), a_2) ..., a_L)
- L ∈ {3, 6, 12, 24, 48}（proof length）
- Symbolic solver 提供精确中间值

**Deceptive Negative 构造**:
- 取正确链，在步骤 j 替换 op_j 为邻近运算符
- **从 step j+1 开始重新计算所有后续步骤**（链保持局部一致）
- D ∈ {0, 1, 3, 6, 12} 条 deceptive alternatives per correct chain
- 独立于 reasoner 输出

**⚠️ 已知弱点与改进方向**: 全上下文 PRM 可能通过对照原始问题检测运算符替换。应考虑更逼真的 deceptive 构造（如 wrong subgoal decomposition, semantically plausible algebraic rewrites）。若保持当前构造，需明确限定 claim 为"对 step-level derivational consistency PRM"。

**实验矩阵**: 5(L) × 5(D) = 25 cells, 100 instances each = 2500 instances

## Controlled Chain Panel

- 每 (L,D) cell 生成固定面板: 1 correct + D deceptive + 3 benign chains
- PRM 对面板打分 → intrinsic AUC_panel(L,D)
- 假说: AUC_panel 预测 Δ_select 的符号
- 验证: 跨 25 cells 计算 rank correlation

## Experiments

**Models**: DeepSeek-R1-Distill-7B, Qwen3-7B × Math-Shepherd-7B, Skywork-PRM-7B (4 组合)

**Core**: 每实例 K=32 条链 → PRM 打分 → Δ_select(L,D,K) 热力图 (K ∈ {8,32})
**主分析轴**: 使用 empirical p̂_d / p̂_c（候选池中 deceptive/correct 实际比例），而非仅 nominal D
**Strategy bias**: Oracle (知 Δ_select sign) vs Naive (始终 PRM-guided)
**Transfer**: MATH-500 按 difficulty 分 tier，检查 Δ_select 下降趋势（trend-only，不做 instance-level 迁移）
**Selective Trust**: Δ_select < 0 时 fallback to majority voting（仅 synthetic 评估）

## Success Criteria
- 至少 3/4 组合在 (L≥24, D≥6) 区间 Δ_select < 0
- Oracle − Naive 偏差 ≥ 5%
- Selective trust 恢复 ≥ 50% 偏差

## Contribution Focus
- **Dominant**: 首次系统证明 PRM 在受控高复杂度区间导致 Δ_select < 0 的 verifier collapse map
- **Supporting (consequence)**: Selective trust 作为 collapse map 的直接策略含义
- **Non-contribution**: 不是新 verifier; 不是 benchmark; 不是 SOTA

## Remaining Weaknesses (Honest Assessment)
1. Deceptive negative 构造的逼真度需进一步验证——全上下文 PRM 可能通过问题文本检测替换
2. Theory-experiment bridge 应通过 empirical pool composition 而非 nominal D 连接
3. 实例级 real-world trust estimation 留给 future work

## Resource Estimate
- **Scale**: SMALL-MEDIUM (3-4 person-weeks)
- **Compute**: MEDIUM (推理为主，无训练)
- **Data**: synthetic + MATH-500
