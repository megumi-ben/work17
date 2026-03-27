# Round 1 Refinement

## Problem Anchor
（与 round-0 一致，逐字复制）
- 根本问题: 多 agent LLM 系统中的共享记忆一致性策略如何影响集体行为漂移？
- 必须解决的瓶颈: 缺乏对一致性强度作为设计变量的因果实验证据。
- 非目标: 不构建新记忆架构；不解决单agent退化；不追求全场景 controller。
- 约束: 单 GPU；公开 API；3-5周；ICML。
- 成功条件: 实验证明 staleness-performance U-shape，控制 token budget/latency/随机多样性后仍显著。

## Anchor Check
- 原始瓶颈: 一致性强度对漂移的因果效应未知。修订后方法仍直接攻击这一问题。
- 审稿人建议中的漂移风险: "drop CAUSAL" 不改变核心问题；"modest theory" 降低野心但不改变方向。无漂移。

## Simplicity Check
- 主要贡献: 因果实验证据——read-lag policy 与集体锁定的非单调关系
- 移除/合并: 移除 CAUSAL 条件（在同步 round-based 设置中不可区分）；合并多个随机 baseline 为一个
- 拒绝: 无——所有审稿人建议均合理
- 为何机制仍最小: 仅改变 read policy，不改 write path，不加新模块

## Top-2 Issues Diagnosed

### Issue 1: 独立变量定义不精确（Method Specificity 6/10）
- 审稿人体验: 读到 CAUSAL/BOUNDED-STALE 时困惑——在同步 round-based log 中 CAUSAL 与 STRONG 有何区别？BOUNDED-STALE 到底是一致性模型还是 read-lag 采样规则？
- 敌对审稿人攻击: "作者从分布式系统借术语但不借语义，CAUSAL 在这里是空壳"
- 结构影响: Skeleton Step 3 的"有界陈旧引入结构化多样性"缺乏精确协议支撑

### Issue 2: 实验范围过宽（Feasibility 6, Validation Focus 6）
- 审稿人体验: 3 task types × 6 τ values × multiple baselines 看起来像 benchmark 论文而非因果研究
- 敌对审稿人攻击: "作者在用广度掩盖深度——为什么不在一个 canonical setting 里把因果关系讲清楚？"
- 结构影响: Skeleton Step 5 的"因果实验验证"分散为多个不完整的验证

## Skeleton Gap Check
| Step | 覆盖? | 评估 | 需要行动? |
|------|--------|------|----------|
| Step 1 | System Overview | 充分 | 否 |
| Step 2 | Technical Gap | 充分 | 否 |
| Step 3 | Core Mechanism | 需精确化 | 是——重新定义 IV 为 read-lag policy |
| Step 4 | Dynamics Model | 过度承诺 | 是——降级为 directional heuristic |
| Step 5 | Evaluation | 过宽 | 是——聚焦到 1 primary + 1 transfer |

## Changes Made

### 1. 重新定义独立变量为 Read-Lag Policy
- 审稿人说: CAUSAL 不可区分；BOUNDED-STALE 只是 read-lag 采样规则
- 行动: 删除 CAUSAL 条件。重新定义 IV 为 Read-Lag Policy L(τ)，其中 τ=0 即 STRONG。指定精确的 round protocol：每轮开始时，agent i 从 memory log 中采样 snapshot v_{t-k_i}，k_i ~ Uniform(0, min(τ, t))。写入始终追加到最新版。加入完整的 round timing diagram。
- 推理: 避免术语陷阱，直接用操作定义
- 对核心方法影响: 更清晰，无损失

### 2. 聚焦实验到 1 Primary + 1 Transfer
- 审稿人说: 3 tasks × 多 baselines 太宽
- 行动: Primary task = 多轮协作 QA（evolving facts with state changes），因为它自然产生可注入和可追踪的信念状态。Transfer task = 多 agent debate（不同交互结构）。τ 先 pilot sweep 5 values (0,2,4,8,16)，main study 聚焦 3 interesting values。Baseline 简化为 STRONG (τ=0) + RANDOM-MASK (读 latest 但 mask 50%) + STALE(τ*)。每个条件 20 seeds。
- 推理: 深度 > 广度，因果研究需要每个条件充分复现
- 对核心方法影响: 更可执行，叙事更聚焦

### 3. τ* 预测降级为 Directional Heuristic
- 审稿人说: "predictable optimal τ*" 承诺过高
- 行动: 动力学模型从"预测 τ*"降级为"预测 τ* 的方向性趋势"——即 τ* 随 agent 数增加、随 task horizon 增加。用 lightweight hazard model 从 pilot data 拟合，而非闭式理论。
- 推理: 保留理论味道但不过度承诺
- 对核心方法影响: 降低风险，保留贡献

### 4. Structured Output 替代 Semantic Distance
- 审稿人说: 用 structured outputs 提取信念状态
- 行动: 每个 agent 在每轮输出中明确声明其对 key facts 的 belief（通过 JSON schema 约束），直接统计 belief 一致率/多样性，而非算语义距离
- 推理: 更精确、更可复现的因变量
- 对核心方法影响: 测量改善，不增加复杂度

## Revised Proposal

# Research Proposal: Stale but Stable — Why Strong Memory Consistency Can Increase Multi-Agent Drift

## Problem Anchor
（同上，不再重复）

## Skeleton
（同上，Step 3 更新为"read-lag policy 引入结构化多样性窗口"，Step 4 更新为"directional heuristic 预测 τ* 趋势"）

## Technical Gap
现有多 agent 共享记忆系统（G-Memory, Collaborative Memory, INMS, Multi-Agent Memory Architecture）均默认追求最新读取。无工作将一致性强度作为因果变量操纵。DReaMAD 在推理层面操作多样性，不触及记忆读取策略。朴素修复（random masking, communication throttling）改变的是信息量或随机性，而非结构化的历史版本保留。

## Method Thesis
通过构建版本化共享记忆并操纵 read-lag policy L(τ)，提供首个因果证据：一致性强度与集体锁定之间存在非单调关系，附带 directional heuristic 预测 τ* 随 agent 数和 task horizon 的变化趋势。

## Contribution Focus
- **主要贡献**: 因果实验证据——read-lag 与集体锁定的非单调关系（U-shape）
- **辅助贡献**: Directional heuristic for τ* trends
- **非贡献**: 多版本记忆实现（视为实验基础设施，非贡献）

## Proposed Method

### Read-Lag Policy L(τ) — 精确协议

**Round Protocol**:
```
For each round t = 1, 2, ..., T:
  1. READ PHASE: Each agent i samples snapshot version:
     k_i ~ Uniform(0, min(τ, t-1))  // read-lag
     memory_i = snapshot(v_{t - k_i})
  2. REASON PHASE: Agent i produces response r_i given memory_i
     r_i includes structured belief declaration (JSON):
     {"fact_1": "believed_value", "fact_2": "believed_value", ...}
  3. WRITE PHASE: Summarizer compresses all {r_i} into summary s_t
     Append s_t as v_t to memory log
  4. MEASURE: Extract belief states, compute lock-in and diversity metrics
```

**Conditions**:
| 条件 | τ | 语义 |
|------|---|------|
| STRONG | 0 | 所有 agent 读最新版 |
| STALE-2 | 2 | 读 0-2 步前的版本 |
| STALE-4 | 4 | 读 0-4 步前的版本 |
| STALE-8 | 8 | 读 0-8 步前的版本 |
| STALE-16 | 16 | 读 0-16 步前的版本 |
| RANDOM-MASK | 0 | 读最新版但随机 mask 50% 内容 |

**Token Budget 控制**: 所有条件的 memory prompt 截断到相同 token 数。STALE 条件读旧版但不获得更多 tokens。

### Minimal Dynamics Model（Directional Heuristic）

在 round t_inject 注入错误后：
- 强一致 (τ=0): 所有 N 个 agent 下轮读到错误 → 锁定概率 ≈ 1
- 有界陈旧 (τ>0): 约 τ/(τ+1) 比例的 agent 可能读到注入前版本 → "正确少数派"概率 > 0

**Directional Predictions** (不做精确拟合，只预测趋势):
1. τ* 随 N (agent 数) 正相关——更多 agent 需更宽多样性窗口防锁定
2. τ* 随 T (task horizon) 正相关——长任务中锁定危害更大
3. 存在 U-shape: 小 τ → 锁定风险高; 大 τ → 信息过时

从 pilot sweep 数据用 lightweight hazard model 拟合，验证方向性是否成立。

### Measurement — Structured Belief Extraction

每 agent 每轮输出 JSON schema 声明对 K 个关键事实的当前信念值。

**指标**:
- **Lock-in Fraction**: 所有 agent 持有相同错误信念的轮次占比
- **Recovery Time**: 从注入到多数 agent 恢复正确信念的轮次数
- **Belief Diversity**: 每轮中不同信念值的 agent 数（Shannon entropy）

### Failure Modes
1. 无 U-shape → 任务过易，错误自然消失 → 选择更难任务或更强错误注入（可发表负结果）
2. RANDOM-MASK ≈ STALE → 结构化历史不优于随机多样性 → 可发表负结果
3. τ* 强依赖任务 → 方向性趋势仍成立但精确值不可迁移 → 降低但不消除贡献

## Evaluation Sketch

**Primary Task**: 多轮协作 QA (Evolving Facts)
- 4 agents 协作回答关于 evolving knowledge base 的问题
- 每 5 轮更新 2-3 个事实；在 t_inject 注入 1 条高置信错误摘要
- 30 轮 horizon，20 seeds per condition
- Pilot sweep: τ ∈ {0,2,4,8,16}，选 3 个 interesting values for main study

**Transfer Task**: Multi-Agent Debate
- 3 agents debate on knowledge-intensive questions (MMLU subset)
- Same injection protocol, same metrics
- 验证效应在不同交互结构中的鲁棒性

**非注入外部效度检查**: 1 组实验不做注入，用 naturally ambiguous evidence 替代，验证效应非人工制品

**统计**: 每条件 20 seeds，报告 bootstrap 95% CI，Wilcoxon rank-sum test for pairwise comparisons

## Resource Estimate
- Scale: SMALL (2-3 person-weeks for primary; +1 week for transfer)
- Compute: LOW (LLM API calls, ~$200-500 total)
- Data: Available (自建 evolving QA + MMLU subset)
