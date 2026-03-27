# Research Proposal: Stale but Stable — Why Strong Memory Consistency Can Increase Multi-Agent Drift

## Problem Anchor
- **根本问题**: 多 agent LLM 系统中的共享记忆一致性策略如何影响集体行为漂移？当前所有共享记忆系统默认追求强一致性（所有 agent 读最新版本），但这是否反而加速了错误的集体锁定？
- **必须解决的瓶颈**: 多 agent 系统缺乏对一致性强度作为设计变量的理解。没有人做过因果实验来测量一致性强度对漂移的影响方向和幅度。
- **非目标**: 不构建新的记忆架构；不解决单 agent 记忆退化；不追求全场景最优 staleness controller。
- **约束**: 单 GPU 可跑的实验规模；使用公开 LLM API；3-5周完成骨架实验；目标会议 ICML。
- **成功条件**: 实验证明存在 staleness-performance 的 U-shape 或 regime shift，且该效应在控制了 token budget、latency、随机多样性后仍然显著。

## Skeleton
- **State A**: 审稿人认为共享记忆应追求强一致性。
- **State B**: 审稿人理解到强一致性放大集体锁定，有界陈旧通过结构化多样性窗口打破锁定，且存在可预测的最优 τ*。
- **Skeleton Path**: (1)强一致性有隐性代价 → (2)早期错误+强一致性=锁定 → (3)有界陈旧引入结构化多样性 → (4)最优τ*可预测 → (5)因果实验验证

## Technical Gap

**当前方法的失败点**: 现有多 agent 共享记忆系统（G-Memory, Collaborative Memory, INMS）均假设"agent 读到最新状态是最优的"。Multi-Agent Memory Architecture (Yu et al., 2026) 识别了一致性为关键挑战，但仅从体系结构角度分类（强/因果/最终），未分析一致性强度对行为漂移的因果效应。

**朴素修复为何不够**: (a) 简单加噪声（dropout on memory reads）引入的是随机扰动，不保留历史结构；(b) 降低通信频率（communication throttling）改变的是信息量而非一致性语义；(c) DReaMAD (2025) 的多样性强制在推理层面操作，不触及记忆一致性层面。

**核心技术声明**: 在多 agent 共享记忆系统中，一致性强度与集体漂移之间存在非单调关系——强一致性在早期错误存在时加速锁定，而有界陈旧 (bounded staleness) 通过保留错误写入前的正确历史版本，为系统提供结构化的自纠错窗口。

## Method Thesis
- **一句话**: 我们通过构建多版本共享记忆并系统操纵 agent 的读一致性级别（强一致/因果一致/τ步有界陈旧），首次提供因果证据证明一致性强度与集体漂移之间的非单调关系，并给出预测最优 τ* 的最小动力学模型。
- **为何是最小充分干预**: 不构建新架构，仅在现有共享记忆系统上加入版本控制层和一致性策略切换器——修改的是 read policy，不是 write path。
- **为何适合当下**: 多 agent LLM 系统正从原型走向生产部署，一致性策略的选择直接影响系统可靠性，但缺乏原则性指导。

## Contribution Focus
- **主要贡献**: 首个因果实验证据——一致性强度与集体漂移的非单调关系（U-shape 或 regime shift），以及最优 staleness 的预测模型。
- **辅助贡献**: 多版本共享记忆的轻量实现，可集成到现有多 agent 框架。
- **明确不做**: 不构建自适应 controller（留给 future work）；不做全场景 benchmark；不尝试统一所有漂移理论。

## Proposed Method

### Complexity Budget
- **冻结/复用**: 底层 LLM（API 调用）、任务定义、基础多 agent 框架（如 AutoGen/CrewAI）
- **新组件**: (1) 多版本记忆存储层（append-only log + 版本索引）(2) 一致性策略切换器（控制 agent 读哪个版本）
- **诱人但不做的**: 自适应 staleness controller、记忆质量评估模块、漂移检测器

### System Overview

```
共享记忆存储（Append-Only Log）
  │
  ├── 版本 v_t (当前)
  ├── 版本 v_{t-1}
  ├── ...
  └── 版本 v_{t-τ}
  │
  ├─── Agent A ──→ 读 v_t        [强一致性条件]
  ├─── Agent B ──→ 读 v_t        [强一致性条件]
  │
  ├─── Agent A ──→ 读 v_{t-τ_A}  [有界陈旧条件，τ_A ~ Uniform(0,τ)]
  ├─── Agent B ──→ 读 v_{t-τ_B}  [有界陈旧条件，τ_B ~ Uniform(0,τ)]
  │
  └─── 写入路径不变：所有 agent 写入最新版本
```

### Core Mechanism

**输入**: 多 agent 协作任务（如多轮 QA、协作规划、辩论）中的共享记忆状态序列。

**实验设计（因果操纵）**:
1. **独立变量**: 一致性策略 ∈ {STRONG（读 v_t）, CAUSAL（读因果依赖的最新版）, BOUNDED-STALE-τ（读 v_{t-k}，k ~ Uniform(0,τ)）}，其中 τ ∈ {1, 2, 4, 8, 16, 32}
2. **控制变量**: (a) Token budget 固定——所有条件读相同数量的 memory tokens (b) Latency 匹配——stale 条件不获得额外时间 (c) 随机多样性 baseline——agent 读当前版本但随机 mask 30%/50% 内容
3. **干预**: 在轮次 t_inject 注入一条高置信度错误摘要到共享记忆，观察后续 N 轮的行为
4. **因变量**: (a) 任务准确率随轮次的变化曲线 (b) 信念多样性（agent 输出之间的语义距离）(c) 错误持续度（注入错误被纠正所需轮次）(d) 锁定指标（所有 agent 同时持有相同错误信念的轮次比例）

**最小动力学模型**:

定义 agent i 在轮次 t 的信念状态 b_i(t) ∈ {correct, incorrect}。在强一致性下：
- P(b_i(t+1) = incorrect | memory has error) ≈ 1 for all i（因为所有 agent 读同一版本）
- 错误纠正需要所有 agent 同时产生独立的正确推理——概率随 agent 数指数衰减

在有界陈旧 τ 下：
- 部分 agent 读到错误写入前的版本，保持 P(b_i(t+1) = correct) > 0
- 这些"正确少数派"在后续轮次中有机会将正确信息写回共享记忆
- 最优 τ* 平衡两个力：τ 太小 → 锁定（所有 agent 读到错误）；τ 太大 → 信息过时（agent 用无关旧信息）

**预测**: 最优 τ* ≈ f(error_injection_recency, agent_count, task_horizon)，具体：
- τ* 随 agent 数增加而增加（更多 agent 需要更宽的多样性窗口）
- τ* 随任务 horizon 增加而增加（长任务中错误锁定危害更大）
- 存在 U-shape：performance 先随 τ 增加而上升，在 τ* 处达峰，然后因信息过时而下降

### Modern Primitive Usage
- **LLM 角色**: 作为 agent 的推理引擎（冻结，通过 API 调用）
- **不需要训练**: 整个方法是关于 read policy 的因果实验，不涉及模型微调
- **为何不用 RL**: 一致性策略切换是离散的实验条件，不需要策略学习

### Failure Modes and Diagnostics
- **失败模式 1**: U-shape 不显著 → 可能任务中错误自然被纠正，需要选择"错误更持久"的任务类型
- **失败模式 2**: staleness 效应被随机 masking 完全解释 → 说明结构化历史保留不比随机多样性更好，这本身是可发表的负结果
- **失败模式 3**: 最优 τ* 强依赖任务 → 动力学模型需要任务特定参数，降低但不消除贡献（因果发现本身仍然成立）

### Novelty and Elegance Argument
- **最近相关工作**: Multi-Agent Memory Architecture (Yu et al., 2026) 分类一致性模型但不做因果实验；DReaMAD (2025) 在推理层面强制多样性但不触及记忆一致性；分布式系统中 bounded staleness 概念成熟但从未应用于 LLM agent 记忆
- **精确差异**: 首次将一致性强度作为可操纵的因果变量，而非架构属性
- **为何聚焦**: 只做一件事——测量一致性-漂移因果关系。不构建 controller，不优化架构，不追求 SOTA。

## Evaluation Sketch
- **验证方式**: 在 3 类任务（多轮 QA with evolving facts, 协作规划 with state changes, 多 agent debate）上对比 STRONG / CAUSAL / BOUNDED-STALE-{1,2,4,8,16,32} / RANDOM-MASK-{30%,50%} 条件
- **关键指标**: 错误注入后的任务准确率恢复速度、锁定轮次比例
- **成功标志**: (1) BOUNDED-STALE 在某个 τ 范围显著优于 STRONG 和 RANDOM-MASK (2) 存在清晰 U-shape (3) 动力学模型预测的 τ* 趋势与实验一致
- **失败标志**: (1) STRONG 在所有条件下都最优 → 发表负结果 (2) RANDOM-MASK 与 BOUNDED-STALE 无差异 → 发表"结构化历史不比随机多样性更好"的负结果

## Resource Estimate
- **Scale**: SMALL-MEDIUM (2-4 person-weeks)
- **Compute**: LOW-MEDIUM (LLM API 调用，无训练)
- **Data**: Available (HotpotQA, TriviaQA for QA; ALFWorld for planning; 自建 state-change tasks)
