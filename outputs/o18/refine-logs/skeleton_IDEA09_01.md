# Skeleton: Separable Modeling of Evidence Localization and Utilization Failures

## State A (审稿人当前信念)
审稿人知道长上下文 LLM 性能随上下文增长而退化（Lost in the Middle, Context Rot）。他们知道 retrieval heads 存在（DuoAttention, Wu et al.）。他们也知道 Du et al. 证明了"完美检索不能阻止退化"。但他们默认长上下文基准的 task-level 分数可以直接归因失败类型，且没有意识到这种归因在统计上可能不可辨识。

## State B (读完论文后的信念转变)
审稿人认识到：(1) 仅从 end-task accuracy 无法分离定位失败和使用失败——这在数学上不可辨识；(2) 加入特定干预集（oracle-highlight + matched relocation）后可辨识；(3) BiPPL 提供了基于 API logprob 的实用诊断协议，能在任意黑盒模型上量化两类失败的贡献；(4) 跨6+模型的实证验证了理论预测。

## Skeleton Path
Step 1 → Step 2 → Step 3 → Step 4 → Step 5

### Step 1: 两类失败的操作化定义
定义 L（定位成功）和 U（给定定位成功后使用成功）为潜变量。形式化 P(correct) = P(L) · P(U|L)。
**不可跳过因为**: 没有形式定义，后续不可辨识性定理无法陈述。

### Step 2: 不可辨识性定理
证明仅从 end-task binary outcome 观察 P(correct)，P(L) 和 P(U|L) 不可辨识。
**不可跳过因为**: 这是论文的核心否定性结果——打破"task score = failure diagnosis"的默认假设。

### Step 3: 干预下的可辨识性定理
证明在 oracle-highlight 和 matched relocation 两类干预下，P(L) 和 P(U|L) 可辨识（在弱单调性假设下）。
**不可跳过因为**: 没有这个结果，Step 2 只是否定性的，没有建设性出路。

### Step 4: BiPPL 诊断协议
基于 Step 3 的理论，设计 API-only 的诊断协议：在 full/oracle-short/oracle-highlight/relocation 条件下采集 logprob，用证据锚点 logprob 估计 P(L)，用答案 logprob 残差估计 P(U|L)。
**不可跳过因为**: 理论需要可执行的实例化才能让审稿人相信它是可操作的。

### Step 5: 跨模型实证验证
在 6+ 个模型（GPT-4o, Claude, Llama-3, Qwen 等）上运行 BiPPL，展示：(a) 两类失败的比例在模型间差异显著，(b) 理论预测的干预效果与实际一致，(c) BiPPL 分解可预测哪种修复策略（CoT vs 结构手柄）有效。
**不可跳过因为**: 没有实证，理论是空中楼阁；没有跨模型，审稿人会质疑泛化性。
