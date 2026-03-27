# Skeleton: Evidence Channel Capacity of Long-Context LLMs

## State A
审稿人知道长上下文模型退化严重(context rot, lost in the middle)，也知道"know but don't tell"现象。但他们只把这些当作描述性观察——没有统一的量化框架来度量"模型能从长上下文中提取多少可用信息"。

## State B
审稿人认识到长上下文退化可以被刻画为一个信息瓶颈问题：模型从证据到答案的"通道"有有限容量，且这个容量可以被分解为定位容量（能找到多少独立证据片段）和使用容量（能对找到的证据做多复杂的运算）。两个容量的缩放律形状不同，这解释了为什么不同任务/模型的退化模式不同。

## Skeleton Path
Step 1 → Step 2 → Step 3 → Step 4

### Step 1: 定义证据通道容量
形式化定义 Localization Capacity (C_L) 和 Utilization Capacity (C_U) 为可测量的量。
**不可跳过**: 没有定义就无法测量。

### Step 2: 构造可控的测量任务
设计 synthetic tasks，通过嵌入受控 bit 字段，独立测量 C_L 和 C_U。
**不可跳过**: 没有干净的测量工具，容量只是概念。

### Step 3: 经验测量 + 缩放律
在多个模型和上下文长度下测量 C_L 和 C_U，画出容量-长度缩放曲线。
**不可跳过**: 经验证据是论文的核心贡献。

### Step 4: 迁移验证
证明 synthetic 测量的容量可以预测真实 benchmark 的退化模式。
**不可跳过**: 没有迁移，synthetic 容量只是玩具。
