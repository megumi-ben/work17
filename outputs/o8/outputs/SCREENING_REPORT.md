# 筛选结果：Ideas 排名

**方向**: 长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）
**目标会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 9 个 ideas（6 个完整筛选 + 3 个简化筛选）
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| 排名 | Idea | 新颖性 | 会议评分 | 战略评分 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|----------|--------|--------|------|
| 1 | IDEA-08: Compositional Position Bias in Multi-Hop | 7.5 | 6.7 | 7.6 | 7.0 | **7.1** | PROCEED |
| 2 | IDEA-01: Counterfactual Mediation Framework | 8.0 | 4.3 | 7.0 | 9.0 | **6.7** | PROCEED WITH CAUTION |
| 3 | IDEA-05: Plan-Then-Cite Causal Test | 7.0 | 5.0 | 6.5 | 8.0 | **6.4** | PROCEED WITH CAUTION |
| 4 | IDEA-04: CiteArena Benchmark | 6.5 | 4.3 | 6.8 | 8.0 | **6.1** | PROCEED WITH CAUTION |
| 5 | IDEA-02: Debate Does Not Debias | 7.5 | 4.3 | 6.6 | 6.0 | **5.9** | PROCEED WITH CAUTION |
| 6 | IDEA-03: Bias Echoes | 7.0 | 4.5 | 6.0 | 6.0 | **5.7** | PROCEED WITH CAUTION |
| 7 | IDEA-10: Set-Then-Say | 6.5 | 4.3 | 6.4 | 5.0 | **5.4** | PROCEED WITH CAUTION |
| 8 | IDEA-06: Scaling Laws | 6.0 | 4.0 | 5.5 | 7.0 | **5.4** | PROCEED WITH CAUTION |
| 9 | IDEA-09: Impossibility Theorem | 4.0 | 2.7 | 5.8 | 4.0 | **3.9** | ABANDON |

---

## 逐 Idea 详细报告

### Rank 1: IDEA-08 — Compositional Position Bias in Multi-Hop Long-Context Reasoning — PROCEED

#### Module A: 新颖性
- **评分**: 7.5/10
- **关键区分点**: "位置偏置通过修剪可达证据图在跳数间超线性复合"是未被发表的具体声明
- **最近似工作**: Yu et al. (NAACL Findings 2025) — 展示了多跳对位置和顺序敏感，但未提出超线性复合假设
- **定位建议**: 将多跳形式化为 evidence graph reachability，提出 hop-wise pruning factor 的形式化指标

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Accept — 多跳长上下文是高价值痛点，逐跳重校准有部署价值
- **Reviewer 2 (Empiricist)**: Accept — 仅交换桥接证据位置的实验设计干净，现象+方法一体
- **Reviewer 3 (Theoretician)**: Weak Reject — "超线性"可能是图结构工件而非位置偏置本身
- **Meta Review**: Accept。六个idea中最像ICML正式录用
- **核心争议**: 超线性是真现象还是任务构造诱导的图结构工件
- **Top 3 执行风险**: (1) 超线性结论不稳定 (2) 合成→真实迁移失败 (3) 方法被简单baseline吃掉

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 多跳推理是LLM核心能力挑战，3-5年内持续相关 |
| 路线图 | 8/10 | 现象论文→方法论文→理论论文→系统论文，自然4篇arc |
| 应用性 | 9/10 | RAG/agent的核心场景，工业界直接痛点 |
| 执行独特性 | 6/10 | 任务设计insight给出一定优势，但大实验室也可做 |
| 迭代速度 | 7/10 | 多跳任务构建需要时间，但实验反馈中等速度 |
| **战略评分** | **7.6/10** | |

#### 综合评分
| 成分 | 评分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.5 | 0.25 | 1.88 |
| 会议 | 6.7 | 0.35 | 2.35 |
| 战略 | 7.6 | 0.20 | 1.52 |
| 可行性 | 7.0 | 0.20 | 1.40 |
| **综合** | | | **7.1** |

**建议**: **PROCEED** — 直接进入 `/idea-refine` 进行深度精炼

---

### Rank 2: IDEA-01 — From Position Bias to Citation Distortion: A Counterfactual Mediation Framework — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8.0/10
- **关键区分点**: "position→attention→evidence choice→citation distortion" 的因果中介链条，以 citation（而非 answer accuracy）为 outcome
- **最近似工作**: Found-in-the-Middle (注意力校准提升准确率) + Causal Walk (front-door adjustment for multi-hop)
- **定位建议**: 使用多 mediator proxy，不要仅依赖 raw attention；配稳健性分析

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Weak Reject — 只诊断不修复，落地弱
- **Reviewer 2 (Empiricist)**: Weak Accept — 因果设计优雅，三层观测互校验
- **Reviewer 3 (Theoretician)**: Reject — "attention是因果中介"不站得住，更像精致probing
- **Meta Review**: Weak Accept。执行极其扎实时有ICML机会
- **核心争议**: 是"真因果框架"还是"更高级的counterfactual probing"
- **Top 3 执行风险**: (1) 中介变量定义不严谨 (2) retrieval/长度混淆 (3) 只诊断无改进贡献感弱

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 因果分析框架的基础性工作 |
| 路线图 | 7/10 | 框架→干预→理论保证，自然延展 |
| 应用性 | 7/10 | RAG引用质量审计的直接工具 |
| 执行独特性 | 5/10 | 需要因果推断方法论功底 |
| 迭代速度 | 8/10 | 2-3周，极快验证 |
| **战略评分** | **7.0/10** | |

#### 综合评分: **6.7** — PROCEED WITH CAUTION
**关键改进**: 需添加 mitigation 组件（不只诊断），并加强 mediator 定义的严谨性

---

### Rank 3: IDEA-05 — Plan-Then-Cite: Causal Test of Input-Output Position-Bias Coupling — PROCEED WITH CAUTION

#### 简化评估
- **新颖性**: 7.0/10 — 因果干预设计新颖，无直接先前工作
- **会议估分**: 5.0/10 — HIGH风险，负结果虽可发表但ICML偏好正向贡献
- **战略评分**: 6.5/10 — 快速验证（3-4周），但后续路线图取决于结果方向
- **可行性**: 8.0/10 — 无需重训练，同一基础模型即可
- **综合**: **6.4** — PROCEED WITH CAUTION

---

### Rank 4: IDEA-04 — CiteArena Benchmark — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.5/10
- **最近似**: LongBench-Cite (citation benchmark) + LONGFORMFACT (faithfulness+顺序扰动) — 各做了部分，但四轴联合诊断未见

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Weak Reject — benchmark依赖社区采纳
- **Reviewer 2**: Weak Accept — 因子化设计好，排列控制干净
- **Reviewer 3**: Reject — 本质仍是benchmark paper，ICML门槛高
- **Meta Review**: Weak Reject — 要求非常高，需写成"诊断科学"论文

#### 综合: **6.1** — PROCEED WITH CAUTION
**关键改进**: 与IDEA-01合并效果更好——基准+因果框架=完整论文。单独投ICML偏弱，考虑ACL/EMNLP

---

### Rank 5: IDEA-02 — Debate Does Not Debias — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7.5/10 — "shared positional prior导致辩论放大偏置"未见发表

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Weak Accept — 挑战常见信仰，可部署
- **Reviewer 2**: Weak Reject — 多agent高方差，难控制confound
- **Reviewer 3**: Reject — shared priors未形式化
- **Meta Review**: Weak Accept — 时效性强但需极干净控制实验

#### 综合: **5.9** — PROCEED WITH CAUTION
**关键改进**: 做异构agent/retrieval/judge控制实验；形式化correlated-agent bias

---

### Rank 6-8: 简化评估

| Rank | Idea | 综合 | 关键瓶颈 |
|------|------|------|----------|
| 6 | IDEA-03: Bias Echoes | 5.7 | 追踪机制精密复杂，应用性弱，ICML偏工程 |
| 7 | IDEA-10: Set-Then-Say | 5.4 | 被审为A+B缝合（Set Transformer+LongCite），需更强理论支撑 |
| 8 | IDEA-06: Scaling Laws | 5.4 | 独特性弱，大实验室更有优势，描述性工作 |

---

### Rank 9: IDEA-09 — Impossibility Theorem — ABANDON

- **新颖性**: 4.0/10 — Inverse Permutation Learning已给出类似结果
- **会议评分**: 2.7/10 — 三位审稿人一致认为与已有工作重叠过高
- **综合**: **3.9** — ABANDON
- **原因**: 核心声明与 Inverse Permutation Learning (2025) 的 Theorem 1 高度重叠；当前表述还被该工作的§1.1可行构造部分反驳

---

## 下一步建议

### PROCEED ideas:
- **IDEA-08** (综合 7.1): 立即进入 `/idea-refine` 进行深度精炼

### PROCEED WITH CAUTION ideas (推荐精炼):
- **IDEA-01** (综合 6.7): 第二优先精炼。添加 mitigation 组件后综合分可升至 PROCEED
- **推荐组合**: IDEA-08 (多跳复合偏置) + IDEA-01 (因果中介框架) 可作为两篇互补论文

### ABANDON ideas:
- **IDEA-09**: 已记录。若需理论方向，建议改为"效率分离"（decoder-only需O(n²) scratch tokens vs set memory O(n)）而非"绝对不可能"
