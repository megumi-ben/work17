# 筛选报告

**方向**: 基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）
**目标会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6
**综合权重**: 新颖性=0.25, 会议=0.35, 战略=0.20, 可行性=0.20

## 执行摘要

本轮筛选对 6 个经过 Prof. He 框架预筛的候选 Idea 进行了三维评估（新颖性 + 会议审稿模拟 + 战略适配）。**2 个 Idea 达到 PROCEED 标准（综合分 ≥ 7.0），4 个 PROCEED WITH CAUTION**，无 ABANDON。

最强推荐是 **IDEA-10（BoundaryBench）**（综合分 7.26）和 **IDEA-07（Locality-Editability Frontier）**（综合分 7.04）。前者重新定义了"好的编辑器"的评估标准，有强烈的基准论文潜力；后者挑战了领域的核心假设，具有范式转移的潜力。

意外发现：**IDEA-06（Activation Preflight）**尽管实用性最强（战略分 8.0、可行性 8.5），但在会议模拟中被 R2（经验主义者）判为 Reject，原因是"高 AUC 可能主要来自编辑器特异性指纹而非真实边界预测"——这是一个可修复的方法论问题，建议通过对比实验解决后再推进。

**组合推荐**：IDEA-10（基准框架）+ IDEA-07（理论主张）可形成互补，合并为一篇完整论文的可能性值得探讨。

---

## 综合评分汇总

| Idea | 新颖性 | 会议分 | 战略分 | 可行性 | 综合分 | 推荐 |
|------|--------|--------|--------|--------|--------|------|
| IDEA-10 BoundaryBench | 8.0 | 6.0 | 7.8 | 8.0 | **7.26** | PROCEED |
| IDEA-07 Locality-Editability Frontier | 8.5 | 6.67 | 7.4 | 5.5 | **7.04** | PROCEED |
| IDEA-06 Activation Preflight | 8.5 | 4.33 | 8.0 | 8.5 | **6.94** | CAUTION |
| IDEA-01 Influence Kernels | 8.0 | 6.0 | 7.2 | 7.0 | **6.94** | CAUTION |
| IDEA-08 Geometry of Boundaries | 9.0 | 6.0 | 7.2 | 5.0 | **6.79** | CAUTION |
| IDEA-09 Certified Locality | 9.0 | 6.0 | 7.2 | 4.5 | **6.69** | CAUTION |

---

## 逐 Idea 详细报告

### Idea 1: BoundaryBench（IDEA-10）— PROCEED

#### Module A: 新颖性评估

**核心声明**:
1. 将"编辑前边界预测能力"作为编辑器评估的主要维度——**新颖性: HIGH**（无直接先例）
2. 要求编辑器输出校准概率分布而非事后预测——**新颖性: HIGH**（ECE 在编辑场景未被使用）
3. 类型化知识邻域（语义蕴含/逻辑推论/属性共享）——**新颖性: MEDIUM**（UniEdit 有邻域概念但目标不同）

**最近先行工作**:
| 论文 | 年份 | 会议 | 重叠程度 | 关键差异 |
|------|------|------|----------|----------|
| RippleEdits (Cohen et al.) | 2024 | TACL | 低 | 事后度量涟漪 vs. 事前边界预测能力 |
| Knowledge Spectrum (2025) | 2025 | — | 低 | 诊断编辑难度 vs. 测量预测能力 |
| UniEdit (Chen et al.) | 2025 | NeurIPS | 低 | 开放域基准 vs. 预测能力评估框架 |

**新颖性分数**: 8.0/10
**关键差异化**: 首次将"自我预测"（self-prediction of side effects）作为编辑器设计目标
**定位建议**: 强调从"测量副作用"到"要求预测副作用"的范式转变；类比软件工程中的"静态分析 vs. 运行时测试"

#### Module B: ICML 审稿人模拟

**R1（应用研究者）**
- 校准层级: Tier 2
- 优点: 把"会不会出事"前移到编辑前，这是可信编辑真正需要的维度；允许弃权比单纯追逐 edit score 更接近部署
- 关键弱点: 更像 benchmark paper 而非方法 paper；要求编辑器输出边界分布，可能测到的是外挂预测器而不是编辑器本身；类型化知识邻域如果构造不好，会变成 ontology engineering
- Verdict: **Weak Reject**
- 怎样才能让我给 Accept: 证明 benchmark 的高分与真实部署故障率强相关，给出清晰低门槛的 evaluation protocol

**R2（经验主义者）**
- 校准层级: Tier 1
- 优点: 评估目标终于从事后打分变成事前校准，方向非常对；AUC/ECE/abstention 天然支持受控比较和统计检验
- 关键弱点: 邻域构造、负例采样和边界真值定义必须极其严格；需要强人类验证和多粒度协议
- Verdict: **Accept**
- 怎样才能让我给 Accept: 给出可复现数据生成、人工审校、一致性分析，以及跨编辑器的显著失败结论

**R3（理论家）**
- 校准层级: Tier 2
- 优点: "编辑器应能预测自身副作用"是比现有 edit score 更接近可信性的 formulation；引入 calibrated boundary distribution 和 abstention 有研究延展性
- 关键弱点: "自我预测"不是编辑问题的自然第一性目标，理论正当性仍偏弱；如果没有简洁 formal model，容易被批评为评估口味变化
- Verdict: **Weak Accept**
- 怎样才能让我给 Accept: 补一个简洁理论框架，说明为何边界预测是比事后 locality 分数更基础的对象

**Meta Review**
- 核心争议: R2 认为会重置领域评估坐标系；R1 担心只是"多了一个 benchmark"；R3 质疑"自我预测"是否足够基础
- 最终裁决: **Weak Accept**
- 执行中 Top 3 风险: (1) 边界分布定义不稳定；(2) 邻域构造泄漏答案或过拟合 ontology；(3) 被当成 dataset 工程而非研究问题重构
- 冲击 Best Paper: 让 benchmark 不只揭示失败，还能预测真实编辑事故，并催生"会谨慎弃权"的第一批编辑器

#### Module C: 战略适配

| 维度 | 评分 | 说明 |
|------|------|------|
| 长远性 | 9/10 | 评估框架往往有 5 年以上影响期；可信 AI 编辑会持续重要 |
| 路线图可行性 | 8/10 | Paper 1: BoundaryBench；Paper 2: 高分新型编辑器；Paper 3: 理论解释框架 |
| 应用落地 | 9/10 | 直接赋能负责任的 LLM 知识更新部署 |
| 执行独特性 | 6/10 | 需要知识图谱+NLP+评估设计整合，中等竞争壁垒 |
| 迭代就绪度 | 7/10 | 数据集构建完成后实验快速；初版可基于 CounterFact |

**战略分数**: 7.8/10
**战略建议**: 这是建立研究领域标准的好机会。基准论文在 ICML 的引用率往往超过方法论文。

#### 综合评分

| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.0 | 0.25 | 2.00 |
| 会议分 | 6.0 | 0.35 | 2.10 |
| 战略分 | 7.8 | 0.20 | 1.56 |
| 可行性 | 8.0 | 0.20 | 1.60 |
| **综合** | | | **7.26** |

**推荐**: **PROCEED** — 进入 `/idea-refine`

---

### Idea 2: The Locality-Editability Frontier（IDEA-07）— PROCEED

#### Module A: 新颖性评估

**核心声明**:
1. 某些事实存在本质稠密的影响边界，任何成功编辑必然引起广泛涟漪——**新颖性: HIGH**（仅有经验讨论，无形式化）
2. 局部性-可编辑性 Pareto 不可能性边界的首个经验估计——**新颖性: HIGH**（无先例）
3. "边界密度"作为从事实到影响范围的预测量——**新颖性: MEDIUM**（Wikidata 中心度代理是启发式）

**最近先行工作**:
| 论文 | 年份 | 会议 | 重叠程度 | 关键差异 |
|------|------|------|----------|----------|
| The Mirage of Model Editing (Yang et al.) | 2025 | ACL | 中 | 评估伪影批判 vs. 机理不可能性边界 |
| Efficiently Quantifying Ripple Effects | 2024 | arXiv | 低 | 事后量化 vs. 事前不可能性估计 |
| RippleEdits (Cohen et al.) | 2024 | TACL | 低 | 事后评估 vs. 内在限制分析 |

**新颖性分数**: 8.5/10

#### Module B: ICML 审稿人模拟

**R1（应用研究者）**: **Accept** — 对工业界有直接决策价值；多编辑器收敛则结论非常硬
**R2（经验主义者）**: **Weak Reject** — 需要合成控制验证；收敛不等于内在不可能
**R3（理论家）**: **Accept** — 把核心争论向前推进；需要最小模型下的 impossibility result
**Meta Review**: **Accept** — R1/R3 认为这是对领域核心问题的正面回答

会议审稿分数: (8 + 4 + 8) / 3 = **6.67/10**

#### Module C: 战略适配

| 维度 | 评分 | 说明 |
|------|------|------|
| 长远性 | 9/10 | 基础理论问题，5 年以上相关性 |
| 路线图可行性 | 9/10 | Paper 2: 理论下界；Paper 3: 边界感知编辑设计原则 |
| 应用落地 | 6/10 | 主要是理论，间接指导实践 |
| 执行独特性 | 7/10 | 需要可解释性+知识编辑+理论的罕见组合 |
| 迭代就绪度 | 6/10 | 电路分析+多编辑器实验有一定开销 |

**战略分数**: 7.4/10

#### 综合评分

| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.5 | 0.25 | 2.125 |
| 会议分 | 6.67 | 0.35 | 2.334 |
| 战略分 | 7.4 | 0.20 | 1.48 |
| 可行性 | 5.5 | 0.20 | 1.10 |
| **综合** | | | **7.04** |

**推荐**: **PROCEED** — 进入 `/idea-refine`

---

### Idea 3: Activation Preflight（IDEA-06）— PROCEED WITH CAUTION

#### Module A: 新颖性评估

**新颖性分数**: 8.5/10（无直接先例，但需要严格区分"预测边界"vs"学习编辑器指纹"）

#### Module B: ICML 审稿人模拟

**R1**: **Weak Accept** (6) | **R2**: **Reject** (3) | **R3**: **Weak Reject** (4)
**Meta**: **Weak Reject**

⚠️ R2 的核心批评：高 AUC 可能主要来自学习特定编辑器的伪影，而非预测真实编辑边界。这是可修复的方法论问题，但需要先完成对照实验。

会议审稿分数: (6 + 3 + 4) / 3 = **4.33/10**

#### Module C: 战略分数: 8.0/10（可行性最高的 idea）

#### 综合评分: **6.94** — PROCEED WITH CAUTION

**修复路径**: 增加 leave-one-editor-out 实验；证明跨编辑器的预测转移性；与简单梯度 baseline 的对比

---

### Idea 4: Counterfactual Influence Kernels（IDEA-01）— PROCEED WITH CAUTION

**新颖性**: 8.0/10 | **会议分**: 6.0/10 | **战略分**: 7.2/10 | **可行性**: 7.0/10

**会议模拟**: R1 Weak Reject (4) / R2 Weak Accept (6) / R3 Accept (8) → 平均 6.0
**Meta**: Weak Accept

**关键风险**: 被廉价梯度内积 baseline（如 gradient similarity between edit target and query）追平

**综合评分**: **6.94** — PROCEED WITH CAUTION

---

### Idea 5: Geometry of Edit Boundaries（IDEA-08）— PROCEED WITH CAUTION

**新颖性**: 9.0/10 | **会议分**: 6.0/10 | **战略分**: 7.2/10 | **可行性**: 5.0/10

**会议模拟**: R1 Weak Accept (6) / R2 Weak Reject (4) / R3 Accept (8) → 平均 6.0
**Meta**: Weak Accept

**关键风险**: κ 相关性强但因果性弱；线性化假设限制了理论范围

**综合评分**: **6.79** — PROCEED WITH CAUTION

---

### Idea 6: Certified Locality（IDEA-09）— PROCEED WITH CAUTION

**新颖性**: 9.0/10 | **会议分**: 6.0/10 | **战略分**: 7.2/10 | **可行性**: 4.5/10

**会议模拟**: R1 Weak Reject (4) / R2 Weak Accept (6) / R3 Accept (8) → 平均 6.0
**Meta**: Weak Accept

**关键风险**: 证书可能是 vacuous（上界太松）；实验规模受限于小模型

**综合评分**: **6.69** — PROCEED WITH CAUTION
