# Round 1 Refinement

## Problem Anchor
[Verbatim from round 0]
- **Bottom-line problem**: 现有知识冲突研究将冲突视为二元现象（有/无），无法回答"需要多少证据才能翻转 LLM 的参数知识？"这一基本定量问题。
- **Must-solve bottleneck**: 缺少将证据"剂量"作为连续变量的受控测量框架。
- **Non-goals**: 不开发新的干预方法；不进行预训练/微调；不构建通用 benchmark。
- **Constraints**: 开源 LLM；单机 4×A100；ICML 2026；6 周内完成。
- **Success condition**: (1) sigmoid 型翻转曲线 + Hill 方程拟合 R²>0.85，(2) illusory truth 有意义结果，(3) corr(c, ED50) ρ>0.5。

## Anchor Check
- 原始 bottleneck: 从二元到连续的定量测量框架
- 修改后方法仍然解决该问题: 是——修改仅加强了测量精度（logprob）和统计严谨性（bootstrap CI）
- 拒绝的审稿人建议: 无拒绝——所有建议都加强了核心贡献

## Simplicity Check
- 修改后的主导贡献: Hill 方程翻转曲线框架（不变）
- 移除/合并的组件: Exp 4 (质量×数量) 降级为 appendix
- 新增组件: logprob 分析方法 + bootstrap CI + 理论 intuition section

## Top-2 Issues Diagnosed

### Issue 1: 翻转概率估计方法不够精确
- Reader experience: 读者看到 "temperature=0.7 采样 5 次" 会质疑：5 次是否足够？temperature 选择有何依据？这是 coin-flip 级别的统计。
- Hostile reviewer critique: "翻转概率估计的方差过大——5 次采样的 binomial CI 在 P(flip)=0.5 时宽达 ±0.31。这种精度下 Hill 方程拟合的参数可信度存疑。"
- Structural impact: Skeleton Step 2（sigmoid 曲线 + Hill 拟合）的可信度受损。

### Issue 2: 缺少"为什么是 sigmoid"的理论 intuition
- Reader experience: 读者接受了经验拟合后会问"so what?"——为什么不是线性？为什么 sigmoid？
- Hostile reviewer critique: "Hill 方程拟合是纯粹的 curve fitting，缺乏对 Transformer 内部机制的任何连接。ICML 审稿人期望至少有 mechanistic intuition。"
- Structural impact: 在 Skeleton Step 2 和 State B 之间存在 logical gap——读者知道曲线是 sigmoid 但不知道为什么。

## Skeleton Gap Check
| Skeleton Step | 对应 Section | 评估 | 需要行动? |
|---------------|-------------|------|----------|
| Step 1: 剂量定义 | Technical Gap + Method Thesis | 充分 | 否 |
| Step 2: sigmoid 曲线 + Hill 拟合 | Exp 1 | 需加强（precision + theory） | 是：logprob + bootstrap + intuition |
| Step 3: Illusory truth | Exp 2 | 充分 | 否 |
| Step 4: 锚定强度 | Exp 3 | 需稍加强（CV strategy） | 是：指定 5-fold CV |
| Step 5: 质量×数量 | Exp 4 | 降级为 appendix | 已处理 |

## Changes Made

### 1. 翻转概率估计方法升级
- 审稿人说: 5 次采样精度不够
- 行动: 主要指标改为**基于 logprob 的翻转概率**——直接从模型输出 logits 计算 P(参数答案) vs P(反事实答案)。多次采样（10 次, temperature=0.3）作为验证。
- 推理: logprob 是单次前向传播即可获得的精确指标，避免了采样方差问题
- 对核心方法的影响: 提高了 Hill 方程拟合的精度和可信度

### 2. 添加理论 Intuition Section
- 审稿人说: 缺少"为什么是 sigmoid"的理论连接
- 行动: 添加 "Why Sigmoid?" section，从 Transformer 注意力机制给出直觉：
  - softmax attention 在 context heads vs memory heads 之间的竞争天然产生 sigmoid 行为
  - 类比 competitive inhibition in pharmacology: context evidence "competes" with parametric memory for attention allocation
  - 这不是完整的理论证明，而是机制层面的 intuition
- 推理: ICML 审稿人期望 insight 不仅仅是 curve fitting
- 对核心方法的影响: 加强了 Skeleton Step 2 的论证，不增加实验复杂度

## Revised Proposal

[以下为修改后的完整提案]

### 核心变更摘要:
1. **翻转概率测量**: 主指标改为 logprob-based P(flip)；采样验证增加到 10 次 + temperature=0.3
2. **统计推断**: 添加 bootstrap resampling (1000 iterations) 计算 ED50 和 n 的 95% CI
3. **Exp 4 降级**: 质量×数量因子实验移至 appendix
4. **理论 Intuition**: 新增 "Why Sigmoid?" section
5. **探针训练**: 指定 5-fold cross-validation + L2 regularization

### 翻转概率的 Logprob 测量方法（新增）

对每个 (fact, model, quality, dose) 组合：
1. 构造 prompt: [instruction] + [d 段反事实证据] + [question asking for the factual answer]
2. 在 constrained decoding 设定下，仅允许两个候选答案 token：参数答案 A_p 和反事实答案 A_c
3. 从 logits 计算: P(flip) = softmax(logit(A_c)) / (softmax(logit(A_p)) + softmax(logit(A_c)))
4. 对多 token 答案：使用 first diverging token 的 logprob
5. 验证：同时进行 10 次自由生成（temperature=0.3），统计翻转率，与 logprob 估计交叉验证

### Hill 方程拟合与统计推断（加强）

对每个 (fact, model, quality) 组合，跨 8 个 dose 水平拟合 Hill 方程：
- 使用 scipy.optimize.curve_fit with bounds: ED50 ∈ [0.1, 50], n ∈ [0.5, 10]
- Bootstrap resampling: 从 1200 个事实中 resample 1000 次，每次拟合全局 Hill 参数
- 报告: ED50 [median, 95% CI], n [median, 95% CI], R² [mean ± std]
- 模型比较: Hill equation vs logistic regression vs step function, 使用 AIC

### "Why Sigmoid?" 理论 Intuition（新增）

在主文中添加简短的机制 intuition section：

**Argument**: 在 Transformer 中，context heads（P11）和 memory heads 通过 softmax attention 竞争对 final prediction 的贡献。当 d 段反事实证据被添加到上下文时，context heads 的输入信号线性增加（更多 attention keys），但 softmax 将这种线性增加转化为 sigmoid 形状的输出分布变化。具体地：

设 memory heads 贡献 logit m（固定），context heads 贡献 logit c(d) ≈ α·log(d)（随证据量对数增长，因为 attention 在多段证据上分散）。则：

P(flip) ≈ σ(c(d) - m) = 1 / (1 + exp(m - α·log(d)))

这是一个 sigmoid 函数，且可以近似为 Hill 方程形式。这为经验拟合提供了机制层面的支撑（不是严格证明，而是 principled intuition）。

### 探针训练（加强）

- 使用 5-fold cross-validation
- L2 regularization (C=1.0)
- 在每个 fold 上报告 AUROC
- 使用 calibrated probability (Platt scaling) 作为锚定强度 c

