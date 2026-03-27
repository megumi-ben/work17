# Skeleton: HARMBENCH-Train

## Problem Anchor
- **Bottom-line problem**: 当前缺少一个统一的、可分解的 benchmark 来系统评测在线有害样本抑制方法。现有方法在不同 harm 类型上以不同原因失败，但没有诊断工具来揭示这些差异化失败模式。
- **Must-solve bottleneck**: 无法公平对比不同在线抑制方法，因为缺少标准化的有害样本类型学、可控的数据生成器、和统一的评测协议。
- **Non-goals**: 不是提出新的抑制方法；不是做 LLM 安全/红队评测；不是做离线数据集质量评估。
- **Constraints**: 基于公开数据集（CIFAR-10/100, TinyImageNet, text classification）；无需大规模计算；3-4 person-weeks 内首版可用；目标会议 ICML。
- **Success condition**: (1) benchmark 能显著重排现有方法的性能排名；(2) 揭示至少 2 个隐藏失败模式；(3) 社区可低门槛复用。

## State A → State B

**State A**: 在线有害样本抑制方法可以用标准噪声标签实验评测，且排名大致稳定。

**State B**: (1) "有害样本"包含至少 5 种本质不同的类型；(2) 现有方法在不同类型上排名剧烈翻转；(3) 需要因子化 benchmark 来诊断方法真实能力谱。

## Skeleton Path

Step 1: 有害样本远不止标签噪声 — 定义 5 种本质不同的训练时有害样本类型，论证机制不同
→ 不可跳过：有害类型异质性是整个因子化设计的前提

Step 2: 现有评测隐含"有害=标签噪声"假设 — 展示文献评测设置几乎全限于标签噪声
→ 不可跳过：必须让审稿人认为当前评测不足

Step 3: 因子化数据生成器 — 可控生成器独立操纵 harm type × severity × timing × phase-flip × batch interaction
→ 不可跳过：核心技术贡献

Step 4: 统一评测协议 — 标准化指标和评测流程
→ 不可跳过：没有统一指标无法比较

Step 5: 实证翻转 — 运行 5+ 方法展示性能排名剧烈翻转
→ 不可跳过：说服力关键
