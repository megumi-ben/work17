# Skeleton: Prefix-Only Impossibility of Omission Detection

## State A (审稿人当前认知)
审稿人相信：(1) 意图遗漏是LLM的一个实证问题，更大/更好的模型最终能解决；(2) AbsenceBench等工作显示检测遗漏很难，但这被归因于模型能力不足而非结构性限制；(3) 现有的prefix-based检测方法（entropy、attention、hidden-state probes）如果做得更好就应该能解决问题。

## State B (审稿人阅读后应有的认知)
审稿人相信：(1) prefix-local信息在原理上不足以保证低遗漏错误率——这是结构性限制而非能力不足；(2) 存在自然的指令族使得任何仅依赖前缀局部可观察量的检测器必然失败；(3) 显式的覆盖状态（explicit coverage state）是实现可靠遗漏控制的架构必要条件；(4) 该理论结论在真实LLM上得到了经验验证。

## Skeleton Path

Step 1 → Step 2 → Step 3 → Step 4 → Step 5

### Step 1: 定义prefix-local观察模型
形式化定义什么是"prefix-local可观察量"（token概率、隐状态、注意力模式等），以及基于这些可观察量的检测器类。
**不可跳过因为**: 如果不精确定义检测器类，不可能性定理无处锚定——读者无法判断定理的范围和力度。

### Step 2: 构造等价前缀指令族
构造一族指令对，使得它们在前k步的prefix-local统计量不可区分，但未满足约束集不同。
**不可跳过因为**: 这是定理成立的核心技术构造——没有它就没有反例，也就没有不可能性。

### Step 3: 证明任何prefix-local检测器的遗漏下界
基于Step 2的构造，证明任何仅依赖prefix-local可观察量的检测器在该指令族上的遗漏错误率有非平凡下界。
**不可跳过因为**: 这是核心定理——从构造到定理的推导是论文的数学核心。

### Step 4: 在开源LLM上验证经验见证
在真实开源LLM上构造符合Step 2条件的指令实例，验证prefix-local检测器确实在这些实例上失败。
**不可跳过因为**: 纯理论结果可能被批为"仅在人工构造上成立"——经验验证证明定理反映真实现象。

### Step 5: Coverage-state decoder的constructive对比
展示一个简单的stateful decoder（维护显式覆盖状态）在Step 4的测试用例上成功检测/避免遗漏。
**不可跳过因为**: 只有负结果没有建设性后续会被审稿人视为"interesting but not useful"——constructive对比将理论洞察转化为架构指导。
