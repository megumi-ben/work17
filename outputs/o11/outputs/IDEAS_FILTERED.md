# 筛选后的研究 Ideas

**方向**: 上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏
**日期**: 2026-03-18
**流水线**: 生成 11 个 ideas → 可行性筛选(11存活) → 新颖性快检(11存活) → 影响力筛选(11存活) → Prof. He 四维过滤(10存活, 阈值12/20) → 反模式检查 → 最终 10 个存活
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**Codex Thread ID**: 019d00d0-cd55-7ce2-b6be-33d73c252f40

---

## 存活 Ideas（按 Prof. He 综合分降序排列）

### Rank 1: Nullspace Projection Against Order Nuisance in Frozen Language Models (IDEA-05)
- **论点**: 冻结LM可以通过将后层query状态投影到由相邻交换扰动估计的低秩排列敏感子空间的零空间来单次自去偏。
- **Gap**: G3（免训练表示空间干预缺失）, G7（TR/TL头的排列敏感性差异）
- **核心机制**: 用少量swap产生的激活差异估计干扰基底（nuisance basis），然后仅在TL-heavy层/头移除该基底，保持稳定任务子空间完整。关键洞察：swap-difference方向与稳定任务子空间近乎正交。
- **非显然性**: 减去方向会破坏任务信号？不会——如果干扰子空间与任务子空间正交。此正交性本身就是可证伪的假设。
- **贡献类型**: new method + diagnostic
- **风险**: HIGH — 低秩干扰分离可能失败，但失败仍可发表（证明干扰不是低秩的也有价值）
- **工作量**: 5-7 人周
- **最近工作**: Xiang et al. (2024) — delta: 免训练隐状态干预 vs 需要微调的对比学习
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 5 = **18/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 未找到在ICL隐状态层面做免训练零空间投影去偏的工作。最近的"Beyond Hidden-Layer Manipulation"(2025)关注社会偏差而非排序偏差，且最终回退到logits干预。
- **为何排名第一**: 直接填补最大空白（G3），技术路线清晰，正/负结果均可发表，且实用价值极高——如果成功，为所有冻结LLM提供即插即用的顺序去偏方案。

---

### Rank 2: Permutation Orbit Phase Transitions in In-Context Learning (IDEA-01)
- **论点**: 排序敏感的prompt集在排列空间中诱导出不可收缩的query状态轨道——通过对sampled排列的隐状态点云运行persistent homology检测。
- **Gap**: G1（缺乏几何/拓扑统一理论）, G2（PH从未用于ICL排列分析）, G9（长上下文行为）
- **核心机制**: query token在排列空间中的轨道作为连续激活空间中的点云，当因果掩码为不同排列创建不兼容的传输路径时出现拓扑空洞。
- **非显然性**: 排列是离散的所以拓扑是人为的？不——轨道存在于连续激活空间中。空结果干净地否证拓扑作为解释层次。
- **贡献类型**: diagnostic + new formulation
- **风险**: MEDIUM — PH可能有噪声但骨架实验规模小
- **工作量**: 4-6 人周
- **最近工作**: Hidden Holes (Fitz et al. 2024) — delta: 排列推理时轨道 vs 训练轨迹
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 无任何工作将PH应用于ICL排列引起的隐状态分析
- **为何排名第二**: 开创性的分析框架——首次将拓扑数据分析引入ICL排序问题，为后续工作（IDEA-05, IDEA-10）提供理论基础。

---

### Rank 3: Adjacent-Swap Holonomy Localizes Permutation-Sensitive Heads (IDEA-06)
- **论点**: 排序敏感性是逐头的非交换现象——通过测量哪些头在不同相邻转置序列（但导致相同最终排列）下产生路径依赖的query变换。
- **Gap**: G1（几何/拓扑理论）, G7（TR/TL头的排列敏感性差异）
- **核心机制**: 将相邻交换视为对称群生成元，计算逐头holonomy。非零holonomy标记不可约编码顺序的头（而非加性编码）。
- **非显然性**: 排序效应是弥散噪声？如果只有稀疏头集合有强路径依赖，则定向干预（如IDEA-05）有了精确目标。
- **贡献类型**: new formulation + diagnostic
- **风险**: HIGH — 群作用框架新颖，可能干净地失败
- **工作量**: 6-8 人周
- **最近工作**: Localizing TR and TL (2025) — delta: swap路径的逐头非交换性 vs 功能分类
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — holonomy在transformer分析中从未使用。JoFormer (2025)使用非交换位置变换但目的完全不同（架构设计而非诊断）。
- **为何排名第三**: 数学上最优雅的框架——将对称群理论引入ICL分析，且直接指导IDEA-05的干预目标选择。

---

### Rank 4: Alignment Fails Before Separability: A Layerwise Theory of Order Sensitivity (IDEA-02)
- **论点**: 排列敏感性主要发生在任务子空间形成之后——TR-like separability在排列间稳定而TL-like label alignment在后层急剧旋转。
- **Gap**: G1（统一理论）, G4（排列-几何因果实验缺失）, G7（头的排列敏感性差异）
- **核心机制**: Grassmann/CCA overlap度量任务子空间稳定性 + 角度变化度量标签读出方向偏移 → 哪个预测精度崩溃？
- **非显然性**: 默认故事是坏排列完全无法诱导任务；如果任务子空间出现但方向改变，则问题更精细。
- **贡献类型**: empirical finding + diagnostic
- **风险**: LOW — 直接扩展已有探针方法
- **工作量**: 2-4 人周
- **最近工作**: Localizing TR and TL (2025) — delta: 排列条件下的阶段分解
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL — 无工作系统研究排列对separability vs alignment的差异化影响
- **为何排名第四**: 低风险高信息量——1-2周可完成骨架实验，结果直接指导所有后续方法设计（应该在哪些层/哪些头做干预）。

---

### Rank 5: When Permutation Invariance Hurts: Separating Useful from Harmful Position Bias (IDEA-08)
- **论点**: 完全排列不变性并非总是可取的——可在隐空间中将排序效应分解为任务对齐的课程成分和任务正交的干扰成分。
- **Gap**: G1（统一理论）, G3（免训练去偏）, G6（不变性的代价）
- **核心机制**: 构造配对任务（排序有信息量 vs 排序任意），分解位置效应为帮助任务诱导的方向和仅产生方差的方向。
- **非显然性**: 领域将不变性视为无条件好事？如果某些位置结构在少样本歧义下充当课程先验则不成立。
- **贡献类型**: empirical finding + new formulation
- **风险**: MEDIUM — 需仔细任务构造，两种结果均可发表
- **工作量**: 4-6 人周
- **最近工作**: InvICL (Fang et al. 2025) — delta: 有益vs有害排序效应的可证伪分解
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 3 = **15/20**
- **反模式标记**: 无
- **新颖性快检**: NEEDS DEEPER CHECK — InvICL讨论了不变性的好处但未系统分解有益vs有害成分
- **为何排名第五**: 挑战领域基本假设——如果不变性有时有害，将重塑整个去偏策略设计。

---

### Rank 6: RoPE Phase Re-centering for Training-Free Order Debiasing (IDEA-09)
- **论点**: RoPE-based LM中排序敏感性的很大部分是几何相位漂移，通过在推理时重新居中demo块内的旋转相位可减少primacy和recency偏差。
- **Gap**: G1（理论）, G3（免训练去偏）, G6（位置编码的角色）
- **核心机制**: 保持局部token顺序不变但重映射绝对旋转相位，使所有示例相对query等距定位，均衡接受域几何。
- **非显然性**: 推理时改位置会破坏模型？如果有害信号主要是全局相位偏移且干预限于结构化demo段则不会。
- **贡献类型**: new method + mechanistic test
- **风险**: MEDIUM — 模型特异性（仅RoPE），但可尖锐证伪
- **工作量**: 3-5 人周
- **最近工作**: Xiang et al. (2024) — delta: 推理时位置几何干预 vs 微调
- **He Score**: Longevity 3 + Passion 3 + Application 5 + Uniqueness 4 = **15/20**
- **反模式标记**: ⚠️ **模型特异性** — 仅适用于RoPE-based模型（LLaMA系列），不适用于ALiBi或其他位置编码。但RoPE是当前主流。
- **新颖性快检**: NEEDS DEEPER CHECK — 位置重置（position resetting）在长上下文训练中已有研究，但专门用于ICL排序去偏的相位重居中是新颖的
- **为何排名第六**: 最实用的免训练方法——如果有效，零额外推理开销、即时可部署。但Longevity受限于RoPE架构。

---

### Rank 7: Topology-Aware Order Selection Without Labels (IDEA-10)
- **论点**: 好的示例排列可以无标签、无穷举搜索地预测——选择在早-中层query轨道拓扑上最简单的排列。
- **Gap**: G2（PH工具应用）, G8（标准化评估）
- **核心机制**: 通过persistence mass或Betti复杂度对候选排列评分，假设拓扑简单轨道意味着稳定任务诱导。
- **非显然性**: 这只会重新发现长度或熵启发式？如果长度匹配和熵匹配对比仍然显示拓扑更好预测精度则不成立。
- **贡献类型**: new method + diagnostic
- **风险**: MEDIUM — 可能需廉价PH近似
- **工作量**: 3-5 人周
- **最近工作**: Lu et al. (2022) — delta: 隐状态拓扑评分 vs 输出熵评分
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL

---

### Rank 8: The Dead Zone Is Rank-Deficient: Hidden-State Geometry of Middle Demonstrations (IDEA-03)
- **论点**: 阶乘死区在推理时有几何签名——中间位置示例贡献更低的Jacobian秩、更低的影响和局部坍塌的邻域。
- **Gap**: G5（拓扑死区理论的推理时后果）, G9（长上下文）
- **核心机制**: 估计每个示例对query状态的逐example影响，测试中间位置是否占据更低内在维度。
- **非显然性**: lost-in-the-middle只是注意力不足？如果表示本身低秩，输出校准永远无法修复。
- **贡献类型**: empirical finding + theory bridge
- **风险**: LOW — 空结果直接测试P06推论
- **工作量**: 2-3 人周
- **最近工作**: Lost in the Middle at Birth (2026) — delta: 推理时几何 vs 初始化时代数
- **He Score**: Longevity 4 + Passion 3 + Application 3 + Uniqueness 4 = **14/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL

---

### Rank 9: Long-Context ICL Undergoes a Topological Regime Shift (IDEA-07)
- **论点**: 超过临界示例数后，排序敏感性从平滑旋转漂移质变为断裂的表示盆地。
- **Gap**: G1（理论）, G2（拓扑工具）, G9（长上下文行为）
- **核心机制**: 扫描demo数量，追踪排列引起的query流形的连通性——是否从一个连通流形分裂为多个聚类。
- **非显然性**: 长上下文只是更强的U形？如果存在离散体制变化，短上下文去偏器将范畴性失败。
- **贡献类型**: empirical finding + new formulation
- **风险**: MEDIUM — 阈值可能不存在，但两种结果都有意义
- **工作量**: 3-5 人周
- **最近工作**: Lost in the Middle (2023) — delta: 排列条件拓扑 vs 输出精度曲线
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = **14/20**
- **反模式标记**: 无
- **新颖性快检**: LIKELY NOVEL

---

### Rank 10: Permutation Barycenter Steering for Training-Free ICL Debiasing (IDEA-04)
- **论点**: 从少量采样排列提取in-context vectors，以几何中位数聚合为排列重心，steering query状态以减少排序方差。
- **Gap**: G3（免训练表示空间干预）, G8, G10
- **核心机制**: 将每个排列分解为稳定任务成分+排列干扰漂移，鲁棒聚合取消干扰。
- **非显然性**: 只是昂贵的提示集成？如果K小且增益来自表示干预而非输出投票则不同。
- **贡献类型**: new method
- **风险**: MEDIUM
- **工作量**: 4-6 人周
- **最近工作**: In-context Vectors (2024) + I2CL (ICLR 2025)
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 2 = **13/20**
- **反模式标记**: ⚠️ **与I2CL重叠** — Implicit In-Context Learning (ICLR 2025) 已经做了排列不变的示例向量聚合。本idea的delta是"多排列鲁棒聚合用于去偏"而非"单次排列不变编码"，但审稿人可能认为差异不够大。⚠️ **A+B stitching风险** — in-context vectors + geometric median，需要证明聚合产生了超越简单平均的新机制。**⚠️ 双标记：强烈建议将此idea与IDEA-05合并或作为备选。**
- **新颖性快检**: NEEDS DEEPER CHECK — I2CL已实现排列不变的向量聚合
- **为何排名末位**: 与I2CL的重叠降低了独特性；如果没有比I2CL更深的机制洞察，很难通过审稿。

---

## 被淘汰的 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-11 | OrderBench: Cayley-Graph Evaluation for ICL Debiasing | He Filter | 11/20 — Longevity 3（基准会过时）+ Uniqueness 2（StaICC已存在类似评估框架）|

---

## 存活者风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 2 | IDEA-05, IDEA-06 |
| MEDIUM | 5 | IDEA-01, IDEA-04, IDEA-07, IDEA-08, IDEA-09 |
| LOW | 3 | IDEA-02, IDEA-03, IDEA-10 |

---

## 推荐 Top 6（供 /idea-screen 深度筛选）

| Rank | Idea | He Score | 风险 | 核心贡献 |
|------|------|----------|------|----------|
| 1 | IDEA-05: Nullspace Projection | 18/20 | HIGH | 首个免训练隐状态去偏方法 |
| 2 | IDEA-01: Permutation Orbit PH | 16/20 | MEDIUM | 首次将拓扑分析引入ICL排序 |
| 3 | IDEA-06: Swap Holonomy | 16/20 | HIGH | 对称群理论定位排列敏感头 |
| 4 | IDEA-02: Alignment Before Separability | 15/20 | LOW | 低风险核心诊断实验 |
| 5 | IDEA-08: Invariance Hurts | 15/20 | MEDIUM | 挑战基本假设 |
| 6 | IDEA-09: RoPE Phase Re-centering | 15/20 | MEDIUM | 零开销实用方法 |

---

## 建议下一步
1. 对 Top 6 运行 `/idea-screen` 进行深度多维筛选（新颖性验证 + 审稿人模拟 + 战略评估）
2. 对排名第1的 IDEA-05 运行 `/idea-refine` 进行迭代精炼
3. IDEA-02 和 IDEA-03 可作为"1周快速实验"优先执行，其结果直接为 IDEA-05 和 IDEA-06 提供信息

---

## 方法论说明
- 头脑风暴模型: gpt-5.4，xhigh reasoning effort
- 筛选流水线: 可行性 → 新颖性快检 → 影响力 → Prof. He 四维过滤 (阈值12/20) → 反模式检查
- 新颖性检查为快速版（每个idea 2-3次搜索）；运行 `/idea-screen` 获取深度新颖性验证
- Prof. He 评分为研究者无关评估（Passion默认3分），如提供偏好信息可调整
- I2CL (ICLR 2025) 是IDEA-04的关键竞争者，建议在 `/idea-screen` 中重点对比
