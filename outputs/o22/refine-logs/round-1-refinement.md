# Round 1 Refinement

## Problem Anchor
[与 round-0 完全一致 — 省略重复]

## Anchor Check
- 原始瓶颈: 黑盒 API 用户无法使用依赖内部信息的过度思考检测方法
- 修订后方法仍解决此问题: 是，进一步聚焦为 sequential stopping policy
- 因 drift 拒绝的建议: 审稿人建议加入 recalibration over API drift — 这是好建议但作为 robustness check 而非核心贡献

## Simplicity Check
- 修订后主导贡献: **Sequential Prefix Stopping (SPS)** — 一个纯黑盒的自适应停止规则
- 移除/合并的组件: (1) 删除独立的"检测器+控制器"双贡献，合并为统一的停止规则；(2) 将 cross-provider transfer 和 temporal stability 降级为 robustness check
- 拒绝的复杂性建议: 不加 recalibration 机制（属于 future work）
- 为何仍是最小充分方案: 从"先检测再决策"简化为"直接按序停止"，减少了一个完整的决策层

## Top-2 Issues

### Issue 1: 方法不够具体——缺少形式化定义和在线决策规则
- 读者体验: 看到"4 个 probe 然后决定"但不清楚如何做在线决策；"answer equivalence"未定义
- 敌对审稿人攻击: "这只是一个 offline 分析工具，不是 online controller"
- 骨架影响: Step 4（净正收益控制）缺乏具体支撑

### Issue 2: 成本可行性不令人信服——4 次 probe 可能太贵
- 读者体验: 1920 token probe 成本看起来很高；如果很多题还需要 fallback 到 T_max，节省消失
- 敌对审稿人攻击: "你的 expected cost equation 在哪？fallback rate 是多少？"
- 骨架影响: Step 2（低成本采集）和 Step 4（净正收益）同时受损

## Skeleton Gap Check
| 骨架步骤 | 对应章节 | 评估 | 需改进 |
|----------|---------|------|--------|
| Step 1: 行为痕迹存在 | Core Mechanism | 充分 | 否 |
| Step 2: 低成本采集 | 需重写 | 不足 | 是 — 改为 sequential 2-3 probe |
| Step 3: 可靠预测 | Stopping Rule | 需重写 | 是 — 改为直接停止规则 |
| Step 4: 净正收益 | Cost Model | 缺失 | 是 — 加入 expected cost equation |
| Step 5: 跨 provider 迁移 | Robustness | 降级为 check | 否 |

## Revised Proposal

# Research Proposal: Sequential Prefix Stopping (SPS) — 面向黑盒 API 的自适应推理停止

## Problem Anchor
[同上]

## Skeleton
State A → State B: 同上
Path: 行为痕迹 → 低成本序贯采集 → 直接停止决策 → 净正收益 → 跨 provider robustness

## Technical Gap
[同 round-0，略]

## Method Thesis
- **一句话论点**: 通过序贯递增地探测 LLM 的截断输出，可以在纯黑盒条件下判断"继续生成是否有害"，并在边际收益为负时立即停止。
- **为何最小充分**: 不需要独立的检测器和控制器——停止规则本身就是检测器。
- **为何适合当前时代**: Reasoning model API（o3、R1、Claude thinking mode）是 2025-2026 主流产品形态。

## Contribution Focus
- **主导贡献**: Sequential Prefix Stopping (SPS) — 一个纯黑盒的序贯自适应停止规则
- **支撑贡献**: Answer Oscillation Score (AOS) 作为 provider-agnostic 的过度思考行为不变量（R3 审稿人要求的理论锚点）
- **明确不做**: 不做独立检测器；不做 cross-domain transfer 声明；不做 temporal adaptation

## Proposed Method

### Complexity Budget
- **冻结/复用**: 目标 LLM API（黑盒）
- **新组件**: (1) Sequential stopping rule（无训练，纯算法）；(2) 答案提取器（regex/structured output，非训练）
- **有意不做**: 不用分类器（删除 logistic regression）；不用 proxy model

### System Overview: Sequential Prefix Stopping (SPS)

```
输入: query q, 最大预算 T_max, 截断序列 T = [T_1, T_2, T_3]
      其中 T_1 = 256, T_2 = 512, T_3 = 1024 (或 T_max/4, T_max/2, T_max)

算法:
  a_prev = None
  for i = 1, 2, 3:
    a_i = Extract_Answer(API_Call(q, max_tokens=T_i))
    if a_prev is not None and a_i == a_prev:
      # 答案已稳定 — 继续推理不会改变结论
      return a_i, T_i  # 在 T_i 停止
    a_prev = a_i

  # 所有截断点答案都在变化 — 可能是过度思考或正常难题
  # 计算 Oscillation Score
  AOS = |{i : a_i ≠ a_{i+1}}| / 2  # 对 3 个点，分母为 2
  if AOS >= 0.5:  # 答案在振荡，非收敛
    # 过度思考信号 — 返回出现最多的答案（majority vote over prefixes）
    return Majority(a_1, a_2, a_3), T_2
  else:
    # 答案在单调变化（可能是正常深化）— 允许 full generation
    return API_Call(q, max_tokens=T_max), T_max
```

### 形式化定义

**Answer Extraction**: `Extract_Answer(response) → canonical_answer`
- 对于 multiple-choice: 提取选项字母 (A/B/C/D)
- 对于数学: 提取 \boxed{} 或最后的数值
- 对于开放式: 提取最后一句摘要（或使用 structured output mode）
- 使用 API 的 structured output / JSON mode 时可精确提取

**Answer Equivalence**: `a_i == a_j` iff `Extract_Answer(response_i) == Extract_Answer(response_j)`
- 对于 canonical answer（数字、选项）: exact match
- 对于文本: semantic similarity > 0.9（使用 embedding，或简化为 first-sentence exact match）

**T_optimal**: 给定 ground truth，T_optimal = argmin_{T_i} [T_i : accuracy(T_i) == max accuracy across all T]。即达到最高准确率的最小截断点。

**过度思考标签**: overthinking(q) = 1 iff accuracy(T_max) < accuracy(T_optimal)。即 full generation 的准确率低于某个更短截断的准确率。

### Expected Cost Model

```
E[cost(SPS)] = P(stop@T1) * C(T1) + P(stop@T2) * C(T1+T2) + P(stop@T3) * C(T1+T2+T3)
             + P(fallback) * C(T1+T2+T3+T_max)

其中 C(T) = T * price_per_token

E[cost(baseline)] = T_max * price_per_token

Net saving = E[cost(baseline)] - E[cost(SPS)]
```

**关键观察**: 如果 P(stop@T1) + P(stop@T2) 足够高（>40%），即使 fallback 率为 60%，SPS 仍能实现净节省。

**数值示例** (T_max=4096, 价格=$0.06/1K token):
- Baseline cost = 4096 * $0.06/1K = $0.246/query
- SPS with 50% stop@T2: 0.5 * (256+512) * $0.06/1K + 0.5 * (256+512+1024+4096) * $0.06/1K = 0.5*$0.046 + 0.5*$0.353 = $0.200/query
- 净节省: 19%

当 stop 率更高或 T_max 更大时，节省更显著。

### AOS 作为行为不变量

**声明**: Answer Oscillation Score (AOS) 是一个 provider-agnostic 的过度思考指标。

**理论根据**: Cavalcante Dinardi et al. (2025) 证明了 LRM 存在两种 regime:
1. **Concise confident regime**: 模型快速收敛到正确答案，额外 token 不改变结论 → AOS ≈ 0
2. **Verbose overthinking regime**: 模型在选项间振荡，额外 token 增加不确定性 → AOS → 1

**跨 provider 不变性论证**: AOS 不依赖于具体的 token 表示、延迟模式或输出格式——它仅依赖于"给定更多 token 时答案是否改变"这一最基本的行为属性。只要过度思考的机制是"额外推理导致答案不稳定"，AOS 就应该在不同 provider 间保持预测力。

这回应了 R3 审稿人要求的"provider-agnostic behavioral invariant"。

### Failure Modes
1. **截断导致答案不完整**: → 使用 structured output mode 强制先输出答案
2. **所有截断点答案都相同但都错**: → SPS 会在 T1 停止，不会更差（本来就错）
3. **答案空间连续（非离散选项）**: → 用 numerical tolerance 或 semantic similarity 替代 exact match
4. **Probe 成本超过节省（短推理任务）**: → 加入 query length pre-filter: 如果 query 很短（<50 token），跳过 SPS 直接用 T_max

### Novelty and Elegance
- **与 EAT 的精确区别**: EAT = proxy model + post-</think> entropy + 黑盒; SPS = 纯行为 + 序贯停止 + 黑盒。SPS 完全不需要任何模型。
- **核心新颖性**: (1) 将 max_tokens 从生成参数重新定义为行为诊断工具; (2) 证明 AOS 是 provider-agnostic 的过度思考不变量; (3) 设计了经济可行的序贯停止规则。

## Evaluation Sketch
- **验证方式**: 在 3+ LLM API 上对 closed-answer 推理 benchmark (MATH-500, GPQA, AIME 2025) 运行 SPS
- **关键指标**: (1) 净 token 节省率（含 probe 成本）; (2) Δaccuracy; (3) AOS 的跨 provider AUROC; (4) 停止率分布
- **成功**: 净节省 > 15%，|Δacc| < 1%，跨 provider AOS AUROC > 0.70
- **失败**: AOS 在两种 regime 间无显著分离

## Resource Estimate
- Scale: SMALL (2-3 person-weeks)
- Compute: LOW ($500-$2000 API 费用)
- Data: Available (公开 benchmark)
