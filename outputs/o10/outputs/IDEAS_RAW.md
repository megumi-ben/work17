# 生成的研究 Idea（原始列表）

**方向**: 基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）
**日期**: 2026-03-18
**模型**: gpt-5.4
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成 Idea 数**: 11
**Codex thread ID**: 019d0045-b67c-7122-8096-1e4ba3ebb373

---

## IDEA-01: Counterfactual Influence Kernels Predict Edit Boundaries

- **Thesis**: We show that 编辑事实 x 后受扰动的事实集合可以通过一个编辑条件化的影响核（edit-conditioned influence kernel）在更新前预测，实现对影响边界的事前估计。
- **Gap addressed**: G1（影响函数未用于预测编辑影响边界）、G3（缺乏事前预测框架）、G8（参数编辑场景下的影响函数有效性）
- **Core mechanism**: 对每个候选查询 q 计算 K_e(q) = g_q^T H^{-1} P_e g_e，其中 P_e 投影到因果追踪或电路确定的编辑子空间。用 500 条 CounterFact 编辑在 RippleEdits 正例/负例上评估 AUC。
- **Non-obvious because**: 怀疑者会说影响函数脆弱且只适用于训练数据归因；反驳是边界预测只需在编辑局部子空间内做相对排序，比全局归因稳定得多。
- **Contribution type**: new formulation + diagnostic
- **Risk**: MEDIUM — 逆Hessian近似可能有噪声
- **Effort**: 4-6 person-weeks
- **Closest work**: LANCET (AAAI 2025) — delta: 预测编辑前的事实涟漪集合，而非事后行为矫正归因

---

## IDEA-02: Circuit Min-Cut Editing for Local Yet Propagative Updates

- **Thesis**: We show that 编辑知识电路中对象特异性因果最小割集（minimum causal cut-set）比全层更新具有更好的局部性，同时保留必要的传播。
- **Gap addressed**: G2（缺乏电路级编辑方法）、G4（定位与编辑粒度不匹配）
- **Core mechanism**: 构建事实特异的知识电路，识别分离主语检索主干和旧对象分支的最小割集，仅优化割集上的参数。在 100 条 CounterFact 编辑上用 RippleEdits 评估 ROME/MEMIT vs. 割集掩码。
- **Non-obvious because**: 默认假设是电路是描述性的而非可操作的；但割集恰好是干预原语——每条相关因果路径必须通过它。
- **Contribution type**: new method
- **Risk**: MEDIUM — 鲁棒的电路提取仍有不确定性
- **Effort**: 6-8 person-weeks
- **Closest work**: Knowledge Circuits (NeurIPS 2024) + CaKE (EMNLP 2025) — delta: 将图论最小割转化为显式编辑规则，而非用电路分析指导数据策展

---

## IDEA-03: Boundary-Conditioned Locality Control

- **Thesis**: We show that 当每次编辑的保留强度根据其预测的边界扩散（而非全局统一设定）自适应调整时，编辑成功率和局部性同时改善。
- **Gap addressed**: G5（缺乏自适应局部性控制）
- **Core mechanism**: 估计每次编辑的事前边界熵或扩散范围，据此自适应调整更新范数、层跨度和保留权重。快速验证：将此控制器接入 MEMIT 或 MEMOIR，检验中心事实（hub-like facts）是否需要更广传播而叶节点事实不需要。
- **Non-obvious because**: 怀疑者会说这只是逐样本超参调优；反驳是控制信号是预测传播必要性的机理量，而非事后搜索循环。
- **Contribution type**: new method + empirical finding
- **Risk**: LOW — 即使微小但一致的权衡改善也可发表
- **Effort**: 3-4 person-weeks
- **Closest work**: SPHERE (ICLR 2026) — delta: 逐编辑自适应控制而非全局正则化

---

## IDEA-04: Boundary-Orthogonal Updates for Stable Sequential Editing

- **Thesis**: We show that 顺序编辑中的遗忘更好地由影响边界的重叠（而非权重重叠）预测，通过将新编辑在无关边界方向上正交化可以减少干扰。
- **Gap addressed**: G1、G5、G8
- **Core mechanism**: 维护先前编辑在探测查询上的边界Jacobian低秩基，将新更新投影到偏离这些方向的空间，同时保留两个编辑应共同传播的方向上的重叠。
- **Non-obvious because**: 自然反对意见是参数正交性应已解决干扰问题；事实并非如此，因为两次编辑可以触及不同权重但仍扰动相同的下游事实流形。
- **Contribution type**: new method
- **Risk**: MEDIUM — 大规模基维护有挑战
- **Effort**: 5-7 person-weeks
- **Closest work**: O-Edit (2024) / MOSE (2026) — delta: 在边界/函数空间而非参数空间中正交化

---

## IDEA-05: Depth-Limited Ripple Editing via Query-Value Chain Truncation

- **Thesis**: We show that 通过仅编辑事实推理链的前 d 个 query-value 跳，传播深度可以成为可控变量。
- **Gap addressed**: G7（多跳推理链的自动化传播控制）、G2
- **Core mechanism**: 使用 ACE 风格的 Q-V 链发现加上电路提取，按跳深度分割计算路径，然后仅更新前缀或选定跳段。最小实验：合成多跳基准 + RippleEdits。
- **Non-obvious because**: 第一反对意见是"跳深度"对 transformer 太符号化了；ACE 已证明 Q-V 链是可以直接干预的操作结构。
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — 真实事实上的跳分割可能有噪声
- **Effort**: 6-8 person-weeks
- **Closest work**: ACE (2025) — delta: 编辑的深度控制而非推理路径分析

---

## IDEA-06: Activation Preflight: Forecasting Ripple Effects Before Model Edits

- **Thesis**: We show that 瞬态激活干预可以在永久权重编辑前预测涟漪模式，足以拒绝坏的编辑。
- **Gap addressed**: G3（缺乏事前预测框架）、G8
- **Core mechanism**: 对目标编辑进行局部线性化，仅在定位电路的推理过程中注入预期的残差/KV差异作为临时干预，将其作为最终权重编辑的廉价代理。一周内可完成前飞涟漪分数与实际 ROME/MEMIT 结果的相关性测试。
- **Non-obvious because**: 显然的批评是激活补丁不是权重编辑；反驳是对查询流形上的局部一阶扰动，两者是同一因果对象（线性化误差以内）。
- **Contribution type**: diagnostic + lightweight method
- **Risk**: LOW — 即使中等预测相关性也改变部署工作流
- **Effort**: 2-3 person-weeks
- **Closest work**: ROME causal tracing — delta: 编辑前涟漪预测而非模块定位

---

## IDEA-07: The Locality-Editability Frontier of Factual Knowledge

- **Thesis**: We show that 某些事实本质上是非局部的：任何成功编辑必然引起广泛涟漪，因为其影响边界拓扑稠密——存在一个不可逾越的局部性-可编辑性 Pareto 下界。
- **Gap addressed**: G5（涟漪严重性差异）、G6（参数几何与知识拓扑的关系）
- **Core mechanism**: 从电路可达性和影响扩散定义边界密度或熵，然后在多个编辑器上估计编辑效力和附带变化之间的 Pareto 下界。如果不同编辑器在相同事实上命中相同下界，则限制在模型而非算法中。
- **Non-obvious because**: 领域隐含假设差的局部性意味着差的编辑方法；本 idea 直接挑战这一假设，即使答案是否定的也可发表。
- **Contribution type**: diagnostic + theoretical result
- **Risk**: HIGH — 分离内在不可能性与优化器弱点很难
- **Effort**: 5-7 person-weeks
- **Closest work**: The Mirage of Model Editing (ACL 2025) — delta: 机理不可能性前沿而非评估伪影批判

---

## IDEA-08: A Geometry of Edit Boundaries: Unifying Covariance Collapse and Hyperspherical Stability

- **Thesis**: We show that 编辑传播由白化键值几何中的各向异性支配，这同时解释了 RoSE 的协方差崩溃观察和 SPHERE 的稳定性增益。
- **Gap addressed**: G6（参数空间几何与知识拓扑的关系）、G3
- **Core mechanism**: 在线性化 transformer 中推导出编辑后 logit 变化分解为电路重叠 × 协方差白化对齐项，然后在 ROME/MEMIT/SPHERE 变体上测试该项是否预测泛化崩溃和顺序干扰。
- **Non-obvious because**: 今天这些论文看起来是不相关的经验故事；如果相同的几何量预测两者，领域就获得了真正的理论而非断裂的启发式。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 理论可能只在局部或简化块中成立
- **Effort**: 7-10 person-weeks
- **Closest work**: RoSE (2026) — delta: 统一理论连接协方差几何与涟漪拓扑

---

## IDEA-09: Certified Locality Outside the Influence Boundary

- **Thesis**: We show that 通过将更新限制在电路子空间内并约束不可达路径，可以对编辑预测边界外的查询的输出变化进行上界认证。
- **Gap addressed**: G3（缺乏事前预测框架）、G2
- **Core mechanism**: 使用电路掩码枚举编辑到查询的路径，用逐层算子范数约束其增益，证明没有高增益路径的查询变化量至多 ε。初始版本可针对小型 transformer 或单一可编辑层族。
- **Non-obvious because**: 标准反应是 transformer 太非线性无法认证任何有用的东西；全模型全局证书确实不现实，但局部的、编辑特异的、电路限制的证书可能足够紧。
- **Contribution type**: theoretical result + new formulation
- **Risk**: HIGH — 证书紧度不确定
- **Effort**: 8-10 person-weeks
- **Closest work**: Knowledge Circuits (NeurIPS 2024) — delta: 形式化局部性保证而非描述性可达性

---

## IDEA-10: BoundaryBench: Evaluate Whether Editors Can Predict Their Own Side Effects

- **Thesis**: We show that 模型编辑器不可信赖，除非它能在编辑前预测自己的涟漪集合；现有编辑器即使事后编辑分数看起来不错，在此轴上也会严重失败。
- **Gap addressed**: G1（影响函数预测编辑边界）、G3（缺乏事前预测框架）
- **Core mechanism**: 构建带有编辑事实周围类型化邻域的基准，要求编辑器输出校准的边界分布或弃权，同时评分边界预测和最终编辑质量。从 CounterFact + RippleEdits 邻域开始构建。
- **Non-obvious because**: 通常认为只有最终输出重要；这忽略了部署问题——未知副作用比平均编辑准确率更关键。
- **Contribution type**: new benchmark + new formulation
- **Risk**: LOW — 数据集构建直接，零结果也有价值
- **Effort**: 3-5 person-weeks
- **Closest work**: RippleEdits (TACL 2024) — delta: 编辑前边界预测作为主要评估目标

---

## IDEA-11: Consensus Boundary Editing from Influence-Circuit Agreement

- **Thesis**: We show that 最可靠的编辑子空间是影响敏感性和电路可达性一致的交集；不一致区域应触发弃权或弱更新。
- **Gap addressed**: G1、G2、G4
- **Core mechanism**: 计算影响热点图和电路可达性掩码，仅编辑其交集，将不一致质量视为不确定性。快速试点：将共识掩码与 MEMOIR 风格稀疏掩码和单视角定位器比较。
- **Non-obvious because**: 第一反对意见是交集掩码会编辑不足；反驳是不一致区域恰好是当前编辑器最不校准的地方，选择性弃权即使降低覆盖也能提高可靠性。
- **Contribution type**: new method
- **Risk**: MEDIUM — 掩码可能过于保守
- **Effort**: 4-6 person-weeks
- **Closest work**: MEMOIR (NeurIPS 2025) — delta: 双视角、编辑前机理掩码而非仅激活稀疏性
