# Research Proposal: Read Freshness vs Collective Lock-In in Multi-Agent Shared Memory

## Problem Anchor
- **根本问题**: 在多 agent LLM 系统的共享摘要记忆中，读取最新摘要是否总能最小化集体行为错误？还是在早期摘要含错时反而放大集体锁定？
- **必须解决的瓶颈**: 缺乏 read freshness 对集体锁定效应的因果实验证据。
- **非目标**: 不构建新架构；不做自适应 controller；不声称超出同步版本化摘要记忆的适用范围。
- **约束**: 公开 LLM API；3-4 周；ICML。
- **成功条件**: 实验证明 read-lag 与 lock-in 之间存在显著 U-shape，在控制 token budget 和随机多样性后仍成立。

## Method Thesis
我们提供首个受控因果证据：在多 agent 共享记忆中，read freshness 与集体锁定之间存在非单调关系——读取最新摘要在含错时最大化锁定，而读取略滞后的快照保留"正确少数派"实现自纠错。

## Contribution Focus
- **主要贡献**: 因果实验证据——read-lag 与集体锁定的 U-shape 关系，通过受控实验区分结构化滞后与随机多样性。
- **辅助分析**: Directional heuristic 显示 τ* 随 agent 数和 task horizon 正相关（作为分析工具，非独立贡献）。
- **基础设施（不声称）**: 版本化 append-only 共享记忆。
- **适用范围**: 仅限同步版本化摘要记忆。

## Read-Lag Policy L(τ) — 精确协议

**Round Protocol** (同步):
```
For each round t = 1, 2, ..., T:
  1. READ: Agent i 采样 lag k_i ~ Uniform(0, min(τ, t-1))，读取 snapshot v_{t-k_i}
  2. REASON: Agent i 产出响应 + structured belief JSON:
     {"fact_1": value, "fact_2": value, ...}（constrained structured output）
  3. WRITE: 确定性抽取式摘要器（固定 prompt, T=0）压缩响应为 s_t，追加为 v_t
  4. MEASURE: 从 JSON 提取信念，计算指标
```

**实验条件**:
| 条件 | τ | 语义 |
|------|---|------|
| FRESH | 0 | 所有 agent 读最新版 |
| LAGGED-2 | 2 | 读 0-2 步前版本 |
| LAGGED-4 | 4 | 读 0-4 步前版本 |
| LAGGED-8 | 8 | 读 0-8 步前版本 |
| LAGGED-16 | 16 | 读 0-16 步前版本 |
| RANDOM-MASK | 0 | 读最新版，随机 mask 50% 内容 |

**控制**: Token budget 跨条件匹配；Agents 使用冻结 LLM API（GPT-4o），相同 system prompt；摘要器确定性固定。

## Structured Measurement
- **Primary Endpoint (pre-registered)**: **Lock-in Fraction** = 注入后窗口中所有 agent 对注入事实持有相同错误信念的轮次比例
- **Secondary**: Recovery Time = 从注入到多数 agent 恢复正确信念的轮次数
- **Exploratory**: Belief Diversity = 每轮信念分布的 Shannon entropy

## Directional Heuristic（分析工具）
- FRESH (τ=0): 所有 N agent 读到错误 → lock-in ≈ 1
- LAGGED (τ>0): ~τ/(τ+1) 比例 agent 可能读到注入前版本 → 自纠错窗口
- **预测（仅方向性）**: τ* 与 N 正相关；τ* 与 T 正相关；存在 U-shape
- 从 pilot 数据用 lightweight hazard fit 验证方向性

## Evaluation

**Primary Task**: 多轮协作 QA (Evolving Facts)
- 4 agents，30 轮，t=10 注入 1 条高置信错误
- 20 seeds per condition
- Pilot sweep: τ ∈ {0,2,4,8,16} → 选 3 个 interesting τ for main study

**Transfer Task** (附录级别): Multi-agent debate (3 agents, MMLU subset, 15 轮)

**Non-injection Validity**: 1 组实验用 naturally ambiguous evidence 替代注入

**统计**: Bootstrap 95% CI, Wilcoxon rank-sum, pre-registered primary endpoint

**摘要器 Sanity Check**: 在合成 traces 上验证 minority-correct 证据不被摘要器系统性抹除

## Failure Modes（均可发表）
1. 无 U-shape: FRESH 总最优 → "read freshness 在错误下仍安全"（信息性负结果）
2. RANDOM-MASK ≈ LAGGED: 结构化历史不优于随机多样性（信息性负结果）
3. τ* 跨任务不稳定: 方向性趋势仍成立，主贡献（U-shape 存在性）不受影响

## Resource Estimate
- **Scale**: 3-4 person-weeks
- **Compute**: $300-500 API costs
- **Data**: 自建 evolving QA + MMLU subset
