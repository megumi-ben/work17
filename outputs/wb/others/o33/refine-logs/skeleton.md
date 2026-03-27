# Skeleton: SchemaSpread

## Problem Anchor

- **Bottom-line problem**: LLM tool-calling 的准确率受 tool schema 表面形式（参数名、字段顺序、描述措辞）的影响程度完全未知，但每个 tool-calling 部署都隐含地假设了 schema 表面形式不影响行为。
- **Must-solve bottleneck**: 缺少一个受控的因子实验框架，能够隔离并量化三种语义等价 schema 扰动维度（参数名重命名、字段重排、描述改写）各自的独立效应。
- **Non-goals**: (1) 不训练或微调任何模型 (2) 不提出新的 tool-calling 方法 (3) 不做安全性/对抗性攻击研究
- **Constraints**: 纯推理评估，零 GPU 训练；所有实验通过 API 调用完成；目标 ICML 2026/2027
- **Success condition**: (1) 发布 SchemaSpread-Bench（含等价 schema 变体生成器 + 评估框架）(2) 绘制出三维扰动的独立误差曲线 + 交互效应 (3) 提出 SIS 指标并证明其区分度 (4) 发现至少一个非显然的定量规律（如相变点或位置偏差）

## Skeleton

**State A**: 审稿人认为 tool-calling 的 schema 格式是标准化的、无关紧要的，评估 benchmark（BFCL 等）使用固定 schema，模型对等价的 schema 变体应该是鲁棒的。

**State B**: 审稿人认识到 schema 表面形式是 tool-calling 中被忽视的关键变量——不同扰动维度有差异化影响，存在可量化的规律（剂量-响应、位置偏差），并且 SIS 指标是评估 schema 鲁棒性的必要补充维度。

**Skeleton Path**:

1. **Schema 表面形式是一个被忽视的自由度** — 证明 JSON schema 的三种等价变换（naming, ordering, description）在 LLM 处理中不等价。如果读者不接受这一步，后续所有测量都无意义。

2. **因子实验可以隔离各维度的独立效应** — 展示受控因子设计如何将混合效应分解为主效应和交互效应。如果读者不理解方法论，他们无法评估结果的可信度。

3. **三维扰动的效应大小和模式呈现非平凡结构** — 展示核心实验结果：哪个维度影响最大？效应是线性还是相变式？字段位置是否有 U 型偏差？如果读者看不到 dramatic 的数据，论文就只是 "确认了一个显而易见的假设"。

4. **SIS 指标提供了准确率之外的新评估维度** — 展示 SIS 如何隔离 schema 敏感性与任务难度，以及它在模型间的区分度。如果没有指标，这只是一个实验报告而非可复用的贡献。

5. **这些发现对 schema 设计有直接的实用指导意义** — 将实验结果转化为可操作的 schema 设计准则（如 "将关键参数放在首位"、"snake_case 在 X 模型上最优"）。如果没有实用价值，ICML R1（Applied Researcher）会质疑影响力。
