# 筛选结果：Idea 排名

**方向**: 基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）
**目标会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6
**综合权重**: 新颖性=0.25, 会议=0.35, 战略=0.20, 可行性=0.20
**审稿模拟模型**: gpt-5.4 (xhigh 推理)

## 综合排名

| 排名 | Idea | 新颖性 | 会议分数 | 战略分数 | 可行性 | 综合分 | 推荐 |
|------|------|--------|----------|----------|--------|--------|------|
| 1 | IDEA-10: BoundaryBench | 8.0 | 6.0 | 7.8 | 8.0 | **7.26** | PROCEED |
| 2 | IDEA-07: Locality-Editability Frontier | 8.5 | 6.67 | 7.4 | 5.5 | **7.04** | PROCEED |
| 3 | IDEA-06: Activation Preflight | 8.5 | 4.33 | 8.0 | 8.5 | **6.94** | PROCEED WITH CAUTION |
| 4 | IDEA-01: Counterfactual Influence Kernels | 8.0 | 6.0 | 7.2 | 7.0 | **6.94** | PROCEED WITH CAUTION |
| 5 | IDEA-08: Geometry of Edit Boundaries | 9.0 | 6.0 | 7.2 | 5.0 | **6.79** | PROCEED WITH CAUTION |
| 6 | IDEA-09: Certified Locality | 9.0 | 6.0 | 7.2 | 4.5 | **6.69** | PROCEED WITH CAUTION |

---

## 详细报告

### 排名 1: BoundaryBench（IDEA-10）— PROCEED

#### Module A: 新颖性
- **评分**: 8.0/10
- **核心差异**: 首次将"编辑器能否预测自身副作用"作为主要评估维度（而非事后涟漪度量）
- **最近先行工作**: RippleEdits (TACL 2024) — delta: 边界预测能力（而非事后度量）是评估目标；Knowledge Spectrum (2025) — delta: 针对副作用预测而非编辑难度诊断

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Weak Reject — 更像基准工程；需要证明高分与真实部署故障率相关
- R2（经验主义者）: Accept — 评估目标从事后打分变成事前校准，方向非常正确
- R3（理论家）: Weak Accept — 需要补充"自我预测"的理论正当性框架
- Meta Review: **Weak Accept** — R2 认为会重置领域坐标系；R1 担心只是新增了一个基准
- 最高执行风险: 邻域构造泄漏答案或过拟合特定 ontology

#### Module C: 战略适配
- 长远性: 9/10 — 评估框架往往有 5 年以上的影响期
- 路线图可行性: 8/10 — Paper 2: 基于 BoundaryBench 的新型编辑器；Paper 3: 理论解释
- 应用落地: 9/10 — 直接赋能负责任的 LLM 知识更新部署
- 执行独特性: 6/10 — 需要知识图谱+NLP 整合，中等竞争壁垒
- 迭代就绪度: 7/10 — 数据集构建完成后实验快速

---

### 排名 2: The Locality-Editability Frontier（IDEA-07）— PROCEED

#### Module A: 新颖性
- **评分**: 8.5/10
- **核心差异**: 首次提出局部性-可编辑性 Pareto 不可能性边界的经验估计；区分"算法弱"vs"知识本体难"
- **最近先行工作**: The Mirage of Model Editing (ACL 2025) — delta: 机理不可能性前沿而非评估伪影批判

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Accept — 对工业界有直接决策价值（何时放弃局部编辑）
- R2（经验主义者）: Weak Reject — "多编辑器收敛"不等于"模型本身不可能"；需要合成控制
- R3（理论家）: Accept — 有机会把核心争论向前推进；需要最小模型下的 impossibility result
- Meta Review: **Accept** — R1/R3 认为是领域核心问题的正面回答
- 最高执行风险: 前沿曲线可能由编辑器不充分优化而非模型本质限制造成

#### Module C: 战略适配
- 长远性: 9/10 — 基础理论问题，5 年以上相关性
- 路线图可行性: 9/10 — Paper 2: 理论下界；Paper 3: 边界感知编辑设计原则
- 应用落地: 6/10 — 主要是理论，间接指导实践
- 执行独特性: 7/10 — 需要可解释性+知识编辑+理论的罕见组合
- 迭代就绪度: 6/10 — 电路分析+多编辑器实验有一定开销

---

### 排名 3: Activation Preflight（IDEA-06）— PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8.5/10
- **核心差异**: 首次用激活补丁作为编辑前涟漪预测的一阶代理
- **最近先行工作**: ROME causal tracing — delta: 预测涟漪模式而非定位知识存储模块

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Weak Accept — 低成本安全闸门有实用价值
- R2（经验主义者）: **Reject** — 需要证明不是在学编辑器指纹；需要配对统计检验
- R3（理论家）: Weak Reject — 缺少将激活补丁排序与真实边界排序联系的形式化条件
- Meta Review: **Weak Reject** — 可能只是在拟合特定编辑器的局部伪影
- ⚠️ **关键警告**: R2 给出 Reject（映射分数 3），导致会议分数被大幅拉低（4.33/10）
- 最高执行风险: 高 AUC 主要来自 editor-specific leakage 而非真实边界预测

#### Module C: 战略适配
- 长远性: 8/10 — 编辑前验证是基础问题
- 路线图可行性: 8/10 — 自然扩展到多编辑器、多模型、产品集成
- 应用落地: 9/10 — 直接改变生产 LLM 的编辑工作流
- 执行独特性: 6/10 — 需要可解释性+编辑技能的组合
- 迭代就绪度: 9/10 — 2 周内可得出初步结论

**⚠️ 注意**: 尽管实用性高，R2 的 Reject 反映了核心方法论漏洞——需要严格证明激活代理预测的是真实编辑边界而非编辑器特异性模式。建议先完成对比实验再投稿。

---

### 排名 4: Counterfactual Influence Kernels（IDEA-01）— PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8.0/10
- **核心差异**: 首次将影响函数应用于编辑前边界预测（而非训练数据归因）
- **最近先行工作**: LANCET (AAAI 2025) — delta: 事前涟漪预测而非事后行为矫正

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Weak Reject — H^{-1} 近似成本和稳定性可疑
- R2（经验主义者）: Weak Accept — 核心量定义清楚；需要证明胜过廉价梯度 baseline
- R3（理论家）: Accept — 六个 idea 里最"ICML 正统"的 formulation；理论对象明确
- Meta Review: **Weak Accept** — 理论优雅；关键问题是实际优于简单 baseline
- 最高执行风险: 被廉价梯度内积 baseline 追平

#### Module C: 战略适配
- 长远性: 8/10 — 影响函数+知识编辑是持久的交叉领域
- 路线图可行性: 8/10 — Paper 2: 多跳编辑扩展；Paper 3: 统一安全编辑框架
- 应用落地: 7/10 — 间接改善编辑决策质量
- 执行独特性: 6/10 — 需要两个领域的专业知识
- 迭代就绪度: 7/10 — KFAC 实现可在 2-3 周完成

---

### 排名 5: Geometry of Edit Boundaries（IDEA-08）— PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 9.0/10
- **核心差异**: 首次提出统一 RoSE 协方差崩溃和 SPHERE 超球面稳定性的几何理论
- **最近先行工作**: RoSE (arXiv 2026) — delta: 统一解释理论而非单一修复方案

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Weak Accept — 统一理论有工程整合价值
- R2（经验主义者）: Weak Reject — 担心是 post-hoc 曲线拟合；需要干预实验
- R3（理论家）: Accept — 统一两条分离经验线索；如果推导出κ可解释/可预测/可干预则是顶级理论
- Meta Review: **Weak Accept**
- 最高执行风险: κ相关性强但因果性弱；被当成"数学味解释论文"而非核心贡献

#### Module C: 战略适配
- 长远性: 9/10 — 统一几何理论影响长远
- 路线图可行性: 8/10 — Paper 2: κ引导的编辑算法
- 应用落地: 6/10 — 主要理论
- 执行独特性: 8/10 — 理论+机理可解释性+数学的罕见组合
- 迭代就绪度: 5/10 — 理论推导+验证耗时

---

### 排名 6: Certified Locality（IDEA-09）— PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 9.0/10
- **核心差异**: 首次为知识电路外的查询提供形式化 ε-locality 证书
- **最近先行工作**: Knowledge Circuits (NeurIPS 2024) — delta: 形式化保证而非描述性可达性

#### Module B: 会议模拟（ICML）
- R1（应用研究者）: Weak Reject — GPT-2/单层范围太小；证书可能空泛
- R2（经验主义者）: Weak Accept — 需要 tightness 分布和规模扩展曲线
- R3（理论家）: Accept — 首次将知识电路与 formal locality guarantee 接上；理论价值明确
- Meta Review: **Weak Accept**
- 最高执行风险: 上界过松（vacuous certificate）；被归类为"小模型 verification"

#### Module C: 战略适配
- 长远性: 9/10 — AI 安全领域对形式化保证的需求持续增长
- 路线图可行性: 7/10 — 向更大模型扩展有明确路径
- 应用落地: 8/10 — AI 安全和可信赖 AI 是产业热点
- 执行独特性: 7/10 — 形式化方法+知识编辑的罕见组合
- 迭代就绪度: 5/10 — 理论开发周期长

---

## 后续步骤

### 推荐精炼（PROCEED）的 Idea：
进入 Phase 4（`/idea-refine`），优先精炼：
1. **IDEA-10（BoundaryBench）** — 综合分 7.26，风险可控，可与方法论文组合
2. **IDEA-07（Locality-Editability Frontier）** — 综合分 7.04，领域级贡献潜力

### PROCEED WITH CAUTION 的 Idea：
- **IDEA-06**：先解决 R2 的"编辑器指纹泄露"问题，补充对比实验再推进
- **IDEA-01**：需要证明胜过廉价梯度内积 baseline
- **IDEA-08**：需要从相关性升级为干预因果性
- **IDEA-09**：需要证明证书非平凡（non-vacuous），可先做小模型完整版本

### 注意事项
- 无 ABANDON idea — 所有 6 个 idea 技术上均可行，但 IDEA-06 和 IDEA-01 在执行前需要先解决关键方法论问题
- IDEA-10 + IDEA-01 + IDEA-06 组合论文（基准+方法+理论）的综合竞争力将超过单篇
