# Research Proposal: When Can We Separate Localization from Utilization Failures in Long-Context LLMs?

## Problem Anchor
- **核心问题**: 长上下文 LLM 的性能退化来自两类不同失败——"证据定位失败"（找不到相关信息）和"证据使用失败"（找到但无法正确利用）——但现有评测和诊断方法无法区分它们。
- **必须解决的瓶颈**: 仅从 end-task accuracy 观察，两类失败的贡献不可分离。需要理论上证明何时可分离、何时不可分离，并提供实用的黑盒诊断协议。
- **非目标**: 不训练新模型；不提出新的长上下文架构；不构建新的基准数据集。
- **约束**: CPU/API-only（无GPU训练）；所有实验通过 API logprob 完成；目标会议 ICML。
- **成功条件**: (1) 形式化定理证明不可辨识性和干预下近似可辨识性 (2) BiPPL 诊断协议在 4-6 个模型上产生可重复的两类失败分解 (3) 分解结果可预测修复策略的差异效果。

## Skeleton
- **State A**: 审稿人默认 task-level accuracy 可直接归因失败类型
- **State B**: 审稿人认识到这在统计上不可辨识，但在可检验的干预假设下可近似辨识（误差界显式可控），BiPPL 提供了 API-only 的实用诊断
- **Path**: 操作化定义 → 不可辨识性定理 → 近似可辨识性定理 → BiPPL 诊断协议 → 跨模型实证

## Technical Gap
1. 现有基准（Loong, RULER）在 task 级别区分定位和推理，不提供 instance-level 的自动失败归因
2. Du et al. 2025 证明"完美检索不阻止退化"但不提供诊断工具
3. LongPPL 只有单一 salience 分数，不区分两类失败
4. 所有现有分离尝试隐式假设干预是"完美的"，从未检验假设的鲁棒性

## Method Thesis
我们证明长上下文两类失败在黑盒观测下不可辨识，但在可检验的干预假设下可近似辨识（误差界显式可控），并据此设计 BiPPL——一个 API-only 的诊断协议，输出每题的连续定位/使用缺陷分数（含置信度和弃权机制）。

## Contribution Focus
- **Dominant**: 可辨识性理论框架——不可辨识性定理 + 近似可辨识性定理 + partial identification + 假设可检验性
- **Supporting**: BiPPL 诊断协议（理论的可执行实例化）
- **Non-contributions**: 不提新模型/训练方法/新基准

## Proposed Method

### 任务范围
**Primary**: MCQ 格式的长上下文问答（k 个选项）
- P(correct) = P(answer = option_j) = softmax(logprob of option tokens)
- 语义清晰：选项概率之和 = 1，无 surface form 歧义
- 数据: BABILong MCQ 子集 + 合成 MCQ 控制集 + QuALITY (长文档 MCQ QA)
- 限定 near-unique evidence 任务（单链推理）

### Core Theory

**定义 1 (两阶段潜变量模型)**:
- L(X) ∈ {0,1}: 模型是否成功定位 ground truth evidence span
- U(X) ∈ {0,1}: 给定成功定位，是否成功使用证据
- P(correct|X) = P(L=1|X) · P(U=1|L=1,X) + P(correct|L=0,X) · P(L=0|X)
- 假设 A0: P(correct|L=0,X) = P_guess = 1/k（失败时退化为随机猜测）

**定理 1 (不可辨识性)**:
仅观察 P(correct|X)，P(L) 和 P(U|L) 不可辨识。对任意 α ∈ (0,1]，令 P'(L) = P(L)/α, P'(U|L) = α·P(U|L)，乘积不变。
→ 推论：任何仅基于 task accuracy 的"失败归因"在无干预下是未定义的。

**定义 2 (干预集)**:
- Oracle-Short (I_os): 仅保留 evidence spans，删除其他上下文。设计不变量: 保留原始 span 顺序、不添加额外信息。
- Highlight (I_hl): 在 evidence spans 前后插入 [EVIDENCE]/[/EVIDENCE] 标记。设计不变量: 不改变 span 内容、不插入摘要。
- Relocation (I_rl): 将 evidence spans 移至上下文开头。仅用于 M2 假设检查。

**定理 2 (精确可辨识性)**:
在 M1(高亮不降低定位), M2(高亮不改变使用), M3(oracle-short 保证定位) 下:
- P(U|L) = (P(correct|I_os) - 1/k) / (1 - 1/k)
- P(L) = (P(correct|original) - 1/k) / (P(U|L) · (1 - 1/k))

**定理 2' (近似可辨识性, 核心理论贡献)**:
放松 M2 为 |P(U|L, I_hl) - P(U|L, original)| ≤ δ:
- |P̂(U|L) - P(U|L)| ≤ δ
- |P̂(L) - P(L)| ≤ δ · P(L) / [P(U|L) · (1 - 1/k)]
- 当 δ → 0 退化为精确识别

**Corollary 1 (Partial Identification)**:
当 δ 未知时，P(U|L) ∈ [P̂(U|L) - δ_max, P̂(U|L) + δ_max]，相应 P(L) 的识别集为一个可计算区间。

### BiPPL 诊断协议

```
Algorithm BiPPL-MCQ(D, model_api):
  for each (q, ctx, options, ans_idx, ev) in D:
    # 构造条件上下文
    ctx_os = extract_and_concat(ev)
    ctx_hl = insert_markers(ctx, ev, "[EVIDENCE]")
    ctx_rl = move_to_front(ctx, ev)
    
    # 采集选项概率
    p_orig = option_prob(model_api, q, ctx, options)[ans_idx]
    p_os   = option_prob(model_api, q, ctx_os, options)[ans_idx]
    p_hl   = option_prob(model_api, q, ctx_hl, options)[ans_idx]
    p_rl   = option_prob(model_api, q, ctx_rl, options)[ans_idx]
    P_guess = 1/k
    
    # Mandatory abstain checks
    if p_hl < p_orig - ε: abstain("M1 violated")
    P_U_L = (p_os - P_guess) / (1 - P_guess)
    if P_U_L < P_guess + margin_threshold: abstain("denominator unstable")
    
    # Point estimate
    P_L = (p_orig - P_guess) / (P_U_L * (1 - P_guess))
    P_L = clip(P_L, 0, 1)
    
    # Sensitivity proxy (explicitly NOT a bound estimator)
    delta_hat = |p_hl - p_rl|
    
    # Multi-factor confidence
    confidence = min(
      sigmoid((P_U_L - P_guess) / σ_denom),
      sigmoid((p_hl - p_orig) / σ_m1),
      sigmoid(-delta_hat / σ_delta)
    )
    
    # Output mode
    LD = 1 - P_L; UD = 1 - P_U_L
    if delta_hat > δ_threshold:
      output (LD_interval, UD_interval, confidence, "interval")
    else:
      output (LD, UD, confidence, "point")
```

### 输出解读
- **LD >> UD**: 定位是瓶颈 → 结构手柄/检索增强可能有效
- **UD >> LD**: 使用是瓶颈 → CoT/更强推理能力可能有效
- **Interval mode**: 假设偏离较大，给出区间估计
- **Abstain**: 分解不可靠，不输出

### Failure Modes
1. **M2 不精确成立**: 定理2'给出误差界；δ̂ 作为 sensitivity proxy 提供诊断
2. **Oracle 泄漏**: 检查 evidence spans 是否包含 answer；若包含则 mask
3. **Denominator instability**: P(U|L) 接近 P_guess 时 mandatory abstain
4. **多链证据**: 限定为 near-unique evidence；多链标注为 limitation

## Evaluation Sketch
- **合成控制集**: BABILong MCQ 子集 — 验证 BiPPL 在 ground truth 已知时的准确性
- **自然集**: QuALITY (长文档 MCQ QA，带证据段落标注)
- **模型**: 4-6 个 API 模型，rank-based 跨模型比较
- **最小修复预测**: LD-dominant 题加行号 vs UD-dominant 题加 CoT，仅此一对
- **Success**: 跨模型 LD/UD 排序有显著差异；修复预测准确率显著高于随机
- **Failure**: M2 系统性偏离；LD/UD 无区分度；大量 abstain

## Resource Estimate
- Scale: MEDIUM (3-4 person-weeks)
- Compute: LOW (API calls, ~$300-600)
- Data: Available (BABILong public; QuALITY public)

## Limitations
- 限于 MCQ/短答案，不适用于生成式任务
- 限于 near-unique evidence
- δ̂ 是 sensitivity proxy，不是 δ 的无偏估计器
- 跨模型比较基于排序
- A0 假设(失败=猜测)对某些任务可能过强——Corollary 1 的 partial identification 可部分缓解
