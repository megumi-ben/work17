# Skeleton: Faithfulness Is Not a Direction

## State A（审稿人当前认知）
审稿人相信 CoT 忠实性可以通过线性探针（linear probe）从模型中间层激活中读出——如同 truthfulness、sentiment 等属性一样。现有工作（CCS, Knowing Before Saying, Reasoning Theater）均使用线性探针成功预测答案正确性和 CoT 成功率，强化了"忠实性是一个线性可读方向"的假设。

## State B（审稿人读后应达到的认知）
审稿人理解：忠实性不是单一线性方向，而是 answer-belief features 与 narrative-style features 之间的稀疏交互。线性探针之所以部分有效，是因为它捕获了忠实性的边际投影，但系统性地遗漏了 off-diagonal 交互信号。使用 SAE feature interaction 模型可以显著提升跨任务忠实性检测。

## Skeleton Path

**Step 1** → 线性探针在忠实性检测上有一个"玻璃天花板"
- 不可跳过因为：如果线性探针已经足够好，就没有动机引入更复杂的模型。

**Step 2** → 忠实性本质上是两类特征的关系属性，不是边际属性
- 不可跳过因为：必须让审稿人理解为什么线性探针不够——conceptual argument，不只是 empirical gap。

**Step 3** → SAE 可以将这两类特征分离成可解释的稀疏表示
- 不可跳过因为：需要说明技术路径——如何从纠缠的激活中提取 answer-belief 和 narrative features。

**Step 4** → 稀疏二阶交互模型在忠实性检测上显著超越线性探针
- 不可跳过因为：这是核心实验证据。

**Step 5** → 交互模型优势在跨任务设置下保持（而线性探针退化更严重）
- 不可跳过因为：如果优势只在单任务上成立，论文变成方法微调。
