# Round 2 Review — IDEA-10 BoundaryBench

**Overall Score**: 7.4/10
**Verdict**: REVISE
**Thread ID**: 019d0095-73ae-77f2-a080-f7f2122a7007

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 8/10 |
| Method Specificity | 6/10 |
| Contribution Quality | 8/10 |
| Frontier Leverage | 7/10 |
| Feasibility | 8/10 |
| Validation Focus | 7/10 |
| Venue Readiness | 8/10 |
| **Overall** | **7.4/10** |

## Anchor / Focus / Simplicity Status

- **Problem Anchor**: Preserved ✓
- **Dominant contribution**: Sharper — single benchmark with concrete deployment rationale ✓
- **Method complexity**: Simpler, but still mildly overbuilt (bespoke per-editor scoring layer)

## Drift Warning: NONE

## CRITICAL Issue

### Method Specificity — 6/10

**具体弱点**：

1. **Edit-level 聚合缺失**：部署策略 π(e, τ) 定义在编辑层级，但当前方法仅产生查询层级分数 r(q)。从未定义编辑层级风险分数 R̂(e) 和真实编辑代价 C(e)。
2. **MEND 公式不正确**：`r_MEND(q) = cos(∇L_e, h_q)` 在维度上无效（梯度 ∇L_e 是权重空间向量，h_q 是激活空间向量，两者维度通常不同）。
3. **三个编辑器使用不同手工设计的分数，彼此不可比较**，且没有 dev 集读出/校准协议，负面结果可能被攻击为"分数设计差"而非"编辑器无边界感知"。

**具体修复**：
1. 定义编辑层级预测风险：`R̂(e) = mean_{q ∈ N(e)} p̂(q)`（预测边界密度），定义真实编辑代价：`C(e) = |B(e)| / |N(e)|`（真实边界密度）或 `1[∃q ∈ B(e)]`，用这两个量绘制选择性风险曲线
2. 将 ROME/MEMIT/MEND 统一为一个共享的一阶预期效应原语：`s(e, q) = |⟨Δθ_e, ∇_θ log p(a* | q)⟩|`（Δθ_e 是编辑引起的权重变化，∇_θ log p(a* | q) 是查询 q 对应正确答案的梯度）；SERAC 保留路由分数作为其原生信号
3. 在 dev 集上用低容量读出头（logistic regression over s(e,q)）校准分数，防止"负面结果=分数设计差"的攻击

**优先级**：CRITICAL

## Simplification Opportunities

1. 将 ROME、MEMIT、MEND 合并为统一一阶效应原语 `⟨Δθ_e, ∇θ s(q)⟩`，而非三套手工公式
2. 选择性风险曲线作为主要声明；局部性相关性分析降级为次要诊断
3. 人工验证仅覆盖查询语义和候选答案正确性；不扩展为额外的标注层

## Modernization Opportunities

1. 用线性化预测编辑效应 `⟨Δθ_e, ∇θ s(q)⟩` 作为默认原语（适用于 ROME/MEMIT/MEND）
2. 答案翻转在序列/实体层级带别名处理评分，而非未指定的 token 层级 argmax
3. SERAC 路由边距（routing margin）作为原生弃权信号，而非仅作为排序分数

## Remaining Action Items

1. 定义 π(e, τ) 所需的编辑层级聚合 R̂(e) — **主要缺失机制**
2. 修复 MEND 集成点（当前公式维度无效）
3. 添加 dev 集读出/校准协议，使负面结果不可被攻击为分数设计差
4. 说明多 token 实体和别名的候选答案评分方式
5. 明确"全量人工验证"的具体范围

<details>
<summary>完整原始评审响应</summary>

The revision is materially better. The original anchor is preserved, the dominant contribution is sharper, and the proposal is simpler. The main remaining blocker is now narrower: the benchmark still lacks a clean, fixed mechanism that maps raw editor-native pre-edit artifacts into a comparable risk score at the edit level. Until that is fixed, a low AUC can still be attacked as weak score engineering rather than absent boundary awareness.

[Full scores and verdict: see table above]

OVERALL SCORE: 7.4/10, Verdict: REVISE

</details>
