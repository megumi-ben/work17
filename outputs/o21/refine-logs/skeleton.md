# Skeleton: Verifier Collapse Maps

## State A（审稿人当前认知）
审稿人相信：(1) 测试时计算（TTC）的关键在于"更多推理 + 验证器引导搜索"可以持续提升性能（Snell et al., ICLR 2025 Oral）；(2) 过程验证器（PRM）比生成器更稳定，因为验证比生成容易；(3) 计算最优策略可以安全假设验证器质量恒定。

## State B（审稿人读完后的认知）
审稿人理解：(1) 验证器在高复杂度区间与推理器**共同退化**，且退化具有可刻画的结构——受 proof length、错误链 plausibility、answer-space size 三个正交因子控制；(2) 假设 verifier 恒稳的计算最优策略在失效区间存在**可量化的系统性偏差**；(3) 一个简单的 complexity-aware calibration 即可部分修正该偏差。

## Skeleton Path

Step 1 → Step 2 → Step 3 → Step 4 → Step 5

### Step 1: 现有 TTC 框架隐含 verifier 恒稳假设
- 不可跳过因为：如果读者不理解该假设的普遍性和重要性，后续实验的动机就不成立。

### Step 2: 构造可控任务族，独立操纵三个复杂度因子
- 不可跳过因为：如果不能独立操纵因子，就无法区分"是推理器太差"还是"验证器也在骗你"。

### Step 3: 实验证明 verifier 和 reasoner 在高复杂度区间共同退化
- 不可跳过因为：这是核心实证结论——没有这个证据，一切后续分析都站不住。

### Step 4: 量化 verifier 恒稳假设的偏差对计算最优策略的影响
- 不可跳过因为：仅证明 verifier 退化不够；必须证明这导致**实际策略偏差**（过度信任高复杂度区间的 verifier 信号）。

### Step 5: 提出 complexity-aware verifier calibration 作为轻量缓解
- 不可跳过因为：纯诊断论文在 ICML 有风险（Theoretician 审稿人已指出）；轻量 mitigation 将论文从"发现问题"提升到"发现+初步解决"。
