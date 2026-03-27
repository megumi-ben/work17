# Round 1 Refinement

## Problem Anchor
[Verbatim from round 0]
- Bottom-line problem: 长上下文LLM性能退化来自两类不同失败——"证据定位失败"和"证据使用失败"——但现有方法无法区分。
- Must-solve bottleneck: 仅从end-task accuracy观察，两类失败不可分离。需理论证明何时可/不可分离，并提供黑盒诊断协议。
- Non-goals: 不训练新模型；不提新架构；不构建新基准。
- Constraints: CPU/API-only；目标ICML。
- Success condition: (1)可辨识性定理 (2)BiPPL在6+模型产生可重复分解 (3)分解预测修复策略效果。

## Anchor Check
- Original bottleneck: 两类失败在黑盒下不可分离
- 修订后方法仍对准: 是。收窄任务范围和输出表述，但核心问题不变
- 拒绝的审稿人建议: 无需拒绝，所有建议都是收紧而非漂移

## Simplicity Check
- Dominant contribution: 可辨识性理论框架（含近似识别定理）
- Supporting: BiPPL 诊断协议
- 移除/合并: C4(relocation)降级为假设检查；Loong暂时移除（evidence span不可靠）；"实例级失败标签"改为"连续诊断分数+弃权区域"
- 修复预测只做一个最小验证（CoT vs 结构手柄的差异效应）

## Top-2 Issues Diagnosed

### Issue 1: 方法具体性不足 (5/10)
- Reader experience: 读到BiPPL时不知道具体怎么构造4种条件、公式是什么、输出格式是什么
- Hostile reviewer critique: "C1-C4的构造没有算法定义；logprob公式不明确；'instance-level failure attribution'过度承诺"
- Structural impact: Skeleton Step 4 (BiPPL诊断协议) 不够具体，无法让读者相信理论可执行

### Issue 2: 理论贡献过于"显然" (6/10)
- Reader experience: 定理1是分解恒等式，定理2在M3(oracle-short完美定位)下太顺理成章
- Hostile reviewer critique: "P(correct)=P(L)P(U|L)加上oracle给P(L)=1就得到P(U|L)——这不是定理，是代数"
- Structural impact: Skeleton Step 2-3 的理论核心不够锋利

## Skeleton Gap Check
| Skeleton Step | Covered? | Assessment | Action |
|---|---|---|---|
| Step 1: 操作化定义 | 有 | adequate | 无 |
| Step 2: 不可辨识性 | 有 | adequate但需更精确 | 加入信息论下界 |
| Step 3: 干预可辨识性 | 有 | 过于理想化 | 加入近似识别定理 |
| Step 4: BiPPL协议 | 有 | 不够具体 | 加算法级定义 |
| Step 5: 实证验证 | 有 | adequate | 收窄范围 |

## Changes Made

### 1. 理论升级: 加入近似识别定理
- Reviewer said: 定理2在M3下太顺理成章
- Action: 新增定理2'(近似可辨识性): 当M2不精确成立（高亮改变使用能力至多δ）时，给出识别误差的显式界
- Reasoning: 这把理论从"理想条件下的代数"升级为"现实条件下的鲁棒分析"
- Impact: Skeleton Step 3 从trivial变为non-trivial

### 2. BiPPL算法级定义
- Reviewer said: 4种条件构造和公式不够可执行
- Action: 给出每种条件的精确构造规则、长度归一化logprob公式、abstain条件
- Reasoning: 让工程师可以直接实现
- Impact: Skeleton Step 4 完全可执行

## Revised Proposal

# Research Proposal: When Can We Separate Localization from Utilization Failures in Long-Context LLMs?

## Problem Anchor
[同上，不变]

## Skeleton
[同上，不变。Step 3 升级为含近似识别。]

## Technical Gap
[同上，新增一条]: 
5. 现有所有分离尝试都在隐式假设干预是"完美的"（高亮不改变使用、oracle-short完全消除定位难度），但从未检验这些假设的鲁棒性。

## Method Thesis
One-sentence: 我们证明长上下文两类失败在黑盒观测下不可辨识，但在可检验的干预假设下可近似辨识（误差界显式可控），并据此设计 BiPPL——一个 API-only 的诊断协议，输出每题的连续定位/使用缺陷分数。

## Contribution Focus
- Dominant: 可辨识性理论框架——不可辨识性定理 + 干预下的精确和近似可辨识性定理 + 假设可检验性
- Supporting: BiPPL 诊断协议
- Non-contributions: 不提新模型/架构/基准

## Proposed Method

### 任务范围
限定为**证据驱动短答案/MCQ 问答**:
- 存在明确的 ground truth evidence spans (可程序化获得或已标注)
- 答案空间有限（短答案或选择题），确保 logprob 可比
- 示例: HotpotQA-long, NaturalQuestions-long, BABILong QA 子集, 合成控制集

### Core Mechanism: 可辨识性理论

**定义 1 (两阶段潜变量模型)**:
给定长上下文输入 X，定义:
- L(X) ∈ {0,1}: 模型内部是否成功定位了 ground truth evidence span
- U(X) ∈ {0,1}: 给定成功定位，模型是否成功使用证据产生正确答案

P(correct | X) = P(L=1|X) · P(U=1|L=1,X) + P(correct|L=0,X) · P(L=0|X)

简化假设 A0: P(correct|L=0,X) ≈ P_guess (常数猜测概率，对MCQ为1/k，对短答案≈0)

则有效分解: P(correct|X) - P_guess ≈ P(L=1|X) · [P(U=1|L=1,X) - P_guess]

**定理 1 (不可辨识性)**:
仅观察 {P(correct|X_i)} 对一组题目 {X_i}，在无额外干预下，P(L) 和 P(U|L) 不可辨识。
证明: 对任意 α ∈ (0,1]，令 P'(L) = P(L)/α, P'(U|L) = α·P(U|L)，乘积不变。
推论: 任何仅基于 task accuracy 的"失败归因"在无干预下是未定义的。

**定义 2 (干预集)**:
- **Oracle-Short** (I_os): 仅保留 ground truth evidence spans，删除所有其他上下文
  - 构造: context' = concat(evidence_span_1, ..., evidence_span_k)，保留原始相对顺序
  - 长度控制: |context'| ≤ 2048 tokens
- **Highlight** (I_hl): 在原始长上下文中用最小标记高亮 evidence spans
  - 构造: 在每个 evidence span 前后插入 ```[EVIDENCE]``` 和 ```[/EVIDENCE]```
  - 约束: 不插入摘要、不改变 span 内容、不改变其他 token

**定理 2 (精确可辨识性)**:
在以下假设下:
- M1: P(L=1|I_hl) ≥ P(L=1|original) [高亮不降低定位]
- M2: P(U=1|L=1,I_hl) = P(U=1|L=1,original) [高亮不改变使用能力]
- M3: P(L=1|I_os) = 1 [oracle-short保证定位]
则:
- P(U=1|L=1) = [P(correct|I_os) - P_guess] / [1 - P_guess]
- P(L=1) = [P(correct|original) - P_guess] / [P(U=1|L=1) - P_guess + ε]

**定理 2' (近似可辨识性, 本文核心理论贡献)**:
放松 M2 为: |P(U=1|L=1,I_hl) - P(U=1|L=1,original)| ≤ δ
则识别误差满足:
- |P̂(U|L) - P(U|L)| ≤ δ
- |P̂(L) - P(L)| ≤ δ · P(L) / [P(U|L) - P_guess]

关键意义: δ 是可经验估计的（通过比较 highlight 和 relocation 条件的一致性），因此识别误差是可控的。当 δ → 0 时退化为精确识别。

**假设可检验性协议**:
- M1 检验: 验证 P(correct|I_hl) ≥ P(correct|original)。若不成立，该题弃权。
- M2 近似检验: 令 δ̂ = |P(correct|I_hl) - P(correct|I_reloc)|，其中 I_reloc 将证据移至上下文开头。直觉: 如果高亮和重定位给出相似的提升，说明高亮主要修的是定位而非使用。
- M3 检验: 验证 P(correct|I_os) 显著高于 P(correct|original)。若不成立，说明原题的困难不在定位。

### BiPPL 诊断协议 (算法级定义)

**输入**: 题目集 D = {(q_i, context_i, answer_i, evidence_spans_i)}
**输出**: 每题的 (LD_i, UD_i, abstain_i)

```
Algorithm BiPPL(D, model_api):
  for each (q, ctx, ans, ev) in D:
    # Step 1: 构造条件上下文
    ctx_os = extract_and_concat(ev)                    # Oracle-Short
    ctx_hl = insert_markers(ctx, ev, "[EVIDENCE]")     # Highlight
    ctx_rl = move_to_front(ctx, ev)                    # Relocation (for M2 check)
    
    # Step 2: 采集 answer logprob (length-normalized)
    lp_orig = normalized_logprob(model_api, q, ctx, ans)    # C1
    lp_os   = normalized_logprob(model_api, q, ctx_os, ans) # C2
    lp_hl   = normalized_logprob(model_api, q, ctx_hl, ans) # C3
    lp_rl   = normalized_logprob(model_api, q, ctx_rl, ans) # C4
    
    # Step 3: 假设检验
    if lp_hl < lp_orig - ε:   # M1 violated
      abstain_i = True; continue
    delta_hat = |lp_hl - lp_rl|  # M2 approximate check
    
    # Step 4: 分解计算
    p_correct_orig = exp(lp_orig)
    p_correct_os   = exp(lp_os)
    p_correct_hl   = exp(lp_hl)
    
    P_U_given_L = (p_correct_os - P_guess) / (1 - P_guess)
    P_L = (p_correct_orig - P_guess) / max(P_U_given_L - P_guess, ε)
    P_L = clip(P_L, 0, 1)
    
    # Step 5: 输出诊断分数
    LD_i = 1 - P_L                  # Localization Deficit
    UD_i = 1 - P_U_given_L          # Utilization Deficit
    confidence_i = 1 / (1 + delta_hat / τ)  # 置信度随M2偏离下降
    
  return {(LD_i, UD_i, confidence_i, abstain_i)}
```

**normalized_logprob**: 对 answer tokens 的 logprob 取均值再除以 token 数，消除长度偏差。

**P_guess**: MCQ = 1/k; 短答案 = 0.01 (conservative lower bound)。

**输出解读**:
- LD ≈ 0, UD ≈ 0: 模型在该题表现良好
- LD >> UD: 定位是瓶颈 → 结构手柄/检索增强可能有效
- UD >> LD: 使用是瓶颈 → CoT/更强推理模型可能有效
- confidence < 0.5: M2 假设可能不成立，分解结果不可靠

### Failure Modes and Diagnostics
1. **M2 不精确成立**: 定理2'给出了误差界；δ̂ 提供了经验诊断；confidence score 反映可靠性
2. **Oracle 泄漏**: 检查 evidence spans 是否包含 answer string；若包含则 mask 或弃权
3. **API logprob 异质性**: 使用相对差值 (lp_hl - lp_orig) 而非绝对值；同一模型内部比较

### Novelty and Elegance Argument
- vs LongPPL: 单一salience → BiPPL双分解 + 理论保证
- vs Du et al. 2025: 单点对照 → 连续分数 + 近似识别界
- vs Loong: task-level类别 → instance-level诊断 + 弃权机制
- 核心新颖性: 首次给出近似可辨识性定理(定理2')，使分解不再依赖完美假设

## Evaluation Sketch
- **主实验**: 合成控制集(BABILong QA子集) + 自然集(HotpotQA-long或NQ-long)
- **模型**: 6个API模型: GPT-4o, GPT-4o-mini, Claude-3.5-Sonnet, Gemini-1.5-Pro, Llama-3.1-70B(via API), Qwen2.5-72B(via API)
- **Key验证**:
  1. 可辨识性条件满足率: M1通过比例、δ̂分布
  2. 跨模型LD/UD分布差异: 不同模型是否有不同的失败特征
  3. 最小修复预测: BiPPL诊断的LD-dominant题 vs UD-dominant题，分别用结构手柄和CoT干预，验证差异效应
- **Success**: LD/UD跨模型有显著差异；修复预测准确率显著高于随机
- **Failure**: M2假设系统性偏离(δ̂过大)；LD/UD无区分度

## Resource Estimate
- Scale: MEDIUM (3-4 person-weeks)
- Compute: LOW (API calls, ~$300-600)
- Data: Available (BABILong public; HotpotQA public with evidence spans)
