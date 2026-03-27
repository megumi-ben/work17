# 筛选结果: 排名 Ideas

**方向**: 面向意图遗漏型幻觉的约束覆盖建模
**会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名

| 排名 | Idea | 新颖性 | 会议得分 | 战略 | 可行性 | 综合 | 建议 |
|------|------|--------|----------|------|--------|------|------|
| 1 | IDEA-10: Prefix-Only Impossibility | 9.0 | 8.0 | 6.8 | 5.0 | **7.4** | PROCEED |
| 2 | IDEA-02: Constraint Hazard Functions | 8.5 | 5.7 | 7.2 | 9.0 | **7.4** | PROCEED |
| 3 | IDEA-04: Budgeted Coverage Frontier | 8.0 | 6.7 | 7.0 | 6.0 | **7.0** | PROCEED |
| 4 | IDEA-01: Soft Set-Cover Decoding | 7.5 | 6.0 | 7.4 | 7.0 | **6.9** | CAUTION |
| 5 | IDEA-03: Closure-Aware Graphs | 7.5 | 4.3 | 6.0 | 8.0 | **6.2** | CAUTION |
| 6 | IDEA-06: Counterfactual Recoverability | 6.5 | 4.3 | 5.4 | 6.0 | **5.4** | CAUTION |

## 详细逐 Idea 报告

### 排名 1: IDEA-10 — Prefix-Only Impossibility of Omission Detection — PROCEED

#### Module A: 新颖性
- **得分**: 9.0/10
- **关键差异化**: 首个关于遗漏检测的形式不可能性结果；将 AbsenceBench 的经验困难升级为形式下界
- **最近似工作**: AbsenceBench (Fu et al., 2025) — delta: 从经验困难到形式化不可能性定理
- **建议定位**: "A lower bound for omission detection and a constructive case for coverage-state decoders"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Weak Accept** — 负结果本身不是产品，但排除了整类错误路线有实践价值
- R2 (实证派): **Accept** — 理论强，需跨模型跨任务验证stress tests
- R3 (理论派): **Strong Accept** (Tier 1) — 最像ICML强理论paper；prefix-local不足以保证低遗漏的必要性下界
- **Meta Review**: **Accept**。理论ceiling最高，最像"能留下来"的ICML paper
- **核心争议**: 下界是否在自然假设下成立，还是只在刻意构造的指令族上
- **Top风险**: (1) 构造过于人工 (2) 与transformer实际推理脱节 (3) 只有负结果缺少建设性后续

#### Module C: 战略评估
- **战略得分**: 6.8/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 基础理论结果可引用数十年，不受模型版本或架构变化影响 |
| 路线图可行性 | 8/10 | Paper 1: 不可能性定理; Paper 2: constructive stateful decoder; Paper 3: 扩展到其他幻觉类型 |
| 应用锚定 | 5/10 | 理论结果不直接应用，但强指导架构设计方向 |
| 执行独特性 | 8/10 | 需要理论CS+LLM交叉背景，此组合稀缺 |
| 迭代速度 | 4/10 | 形式化证明迭代慢，需要反复打磨构造和假设 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 9.0 | 0.25 | 2.25 |
| 会议 | 8.0 | 0.35 | 2.80 |
| 战略 | 6.8 | 0.20 | 1.36 |
| 可行性 | 5.0 | 0.20 | 1.00 |
| **综合** | | | **7.4** |

**建议**: **PROCEED** — 高风险高回报的理论贡献，如果成功则是本批最有影响力的工作。建议与 IDEA-02 配合：先用 IDEA-02 的实证发现支撑理论假设。

---

### 排名 2: IDEA-02 — Constraint Hazard Functions for Early Omission Warning — PROCEED

#### Module A: 新颖性
- **得分**: 8.5/10
- **关键差异化**: 生存分析首次应用于LLM约束遗漏预测；动态逐约束早期预警信号
- **最近似工作**: AbsenceBench (2025) — delta: 在线预测而非后验检测
- **建议定位**: "Survival-style forecasting of intent omission in autoregressive models"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Accept** — 天然适合fallback/abstain/human-in-the-loop，部署价值明确
- R2 (实证派): **Weak Accept** — 标准"实验决定生死"paper，需打败简单baseline (entropy, attention)
- R3 (理论派): **Reject** — 更像"给现象换了个survival名字"，缺 identifiability 论证
- **Meta Review**: **Weak Accept**。作为ICML analysis/diagnostic paper可过线
- **核心争议**: 有用的在线诊断 vs. 理论包装过度的时序分类器
- **Top风险**: (1) censoring定义含糊 (2) 被简单baseline打平 (3) 没有闭环干预价值

#### Module C: 战略评估
- **战略得分**: 7.2/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 生成过程实时监控是持久需求，但具体framing可能演变 |
| 路线图可行性 | 7/10 | Paper 1: hazard detection; Paper 2: 闭环干预; Paper 3: 跨模态扩展 |
| 应用锚定 | 8/10 | 直接用于LLM服务实时质量监控和fallback触发 |
| 执行独特性 | 6/10 | 需要隐状态访问+survival analysis专业知识 |
| 迭代速度 | 8/10 | 开源模型上快速原型验证，3-4人周 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.5 | 0.25 | 2.13 |
| 会议 | 5.7 | 0.35 | 2.00 |
| 战略 | 7.2 | 0.20 | 1.44 |
| 可行性 | 9.0 | 0.20 | 1.80 |
| **综合** | | | **7.4** |

**建议**: **PROCEED** — 最佳启动项目：风险最低、工作量最小(3-4周)、正负结果均可发表。为其他idea提供实证基础。

---

### 排名 3: IDEA-04 — The Budgeted Coverage Frontier — PROCEED

#### Module A: 新颖性
- **得分**: 8.0/10
- **关键差异化**: 将遗漏从"错误"重定义为"预算约束下的理性权衡"
- **最近似工作**: FAITHQA (ACL 2025) — delta: 相对于预算覆盖重新定义遗漏
- **建议定位**: "A normative oracle for budget-constrained intent coverage"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Weak Reject** — 概念有趣但容易落成"不实用的正确理论"
- R2 (实证派): **Accept** — Pareto gap可测，但oracle必须可复现可审计
- R3 (理论派): **Accept** (Tier 1) — 少数真正可能改写问题定义的题
- **Meta Review**: **Accept**。高风险但ceiling明显高于incremental methods
- **核心争议**: 深刻的重定义 vs. 高明的语义游戏
- **Top风险**: (1) utility设定武断 (2) oracle不可计算 (3) 被读成"给遗漏洗白"

#### Module C: 战略评估
- **战略得分**: 7.0/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 重新定义问题框架是最持久的贡献类型 |
| 路线图可行性 | 8/10 | Paper 1: frontier定义+oracle; Paper 2: practical algorithms; Paper 3: 扩展到其他hallucination类型 |
| 应用锚定 | 6/10 | 理论导向，但可指导评测设计和模型选择 |
| 执行独特性 | 7/10 | 需要形式化+实证能力的独特组合 |
| 迭代速度 | 5/10 | 需要人工偏好研究和oracle计算，迭代较慢 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.0 | 0.25 | 2.00 |
| 会议 | 6.7 | 0.35 | 2.35 |
| 战略 | 7.0 | 0.20 | 1.40 |
| 可行性 | 6.0 | 0.20 | 1.20 |
| **综合** | | | **7.0** |

**建议**: **PROCEED** — 挑战整个领域基本假设的高回报方向。建议与IDEA-02配合验证"部分遗漏是理性的"假设。

---

### 排名 4: IDEA-01 — Soft Set-Cover Decoding for Intent Coverage — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 7.5/10
- **关键差异化**: 次模语义覆盖作为解码时优化目标
- **最近似工作**: Anticipatory Text Generation (EMNLP 2024) — delta: 加权集合覆盖 vs. 固定约束满足
- **建议定位**: "Intent-faithful decoding as submodular semantic coverage optimization"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Weak Reject** — verifier+marginal gain计算可能让latency爆炸
- R2 (实证派): **Weak Accept** — 需等长度等预算等搜索宽度对照
- R3 (理论派): **Accept** — 若能写成带噪次模优化有理论锚点
- **Meta Review**: **Weak Accept**。idea成立但acceptance完全取决于等预算对照
- **核心争议**: "更合理的解码目标" vs. "用更多算力买更少遗漏"
- **Top风险**: (1) verifier失准 (2) latency不可部署 (3) 约束抽取噪声污染目标

#### Module C: 战略评估
- **战略得分**: 7.4/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 解码目标设计是持久研究方向 |
| 路线图可行性 | 8/10 | Paper 1: set-cover decoding; Paper 2: 理论保证; Paper 3: 系统优化; Paper 4: 跨任务 |
| 应用锚定 | 9/10 | 直接改善LLM多约束查询响应质量，工业界痛点 |
| 执行独特性 | 5/10 | 需constraint verifier训练，任何有ML能力的团队可做 |
| 迭代速度 | 7/10 | 可在FAITHQA/RECAST上快速测试beam search变体 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.5 | 0.25 | 1.88 |
| 会议 | 6.0 | 0.35 | 2.10 |
| 战略 | 7.4 | 0.20 | 1.48 |
| 可行性 | 7.0 | 0.20 | 1.40 |
| **综合** | | | **6.9** |

**建议**: **PROCEED WITH CAUTION** — 方法paper潜力最大但需解决latency问题。建议在IDEA-02的hazard signal基础上设计更高效的约束验证器。

---

### 排名 5: IDEA-03 — Closure-Aware Constraint Graphs — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 7.5/10
- **关键差异化**: 闭包覆盖率修正双重计数和互斥误标
- **最近似工作**: ConInstruct (2025) — delta: 用于覆盖率度量修正而非冲突检测
- **建议定位**: "Structured semantic coverage for multi-constraint instruction following"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Weak Accept** — 低风险实用，但野心不够大
- R2 (实证派): **Weak Reject** — 很容易变成"人为定义更讨喜的metric"
- R3 (理论派): **Reject** — 更好的bookkeeping不是新学习原理
- **Meta Review**: **Weak Reject**。天花板太像metric/resource paper
- **核心争议**: 必要的语义修正 vs. "更精致的评分协议"
- **更适合**: ACL/EMNLP Findings 或 ICML Workshop

#### Module C: 战略评估
- **战略得分**: 6.0/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 约束建模是持久问题 |
| 路线图可行性 | 5/10 | Paper 1: metric; Paper 2: graph-aware training; 后续有限 |
| 应用锚定 | 7/10 | 改善评估准确性，间接帮助训练 |
| 执行独特性 | 4/10 | 图建模是成熟技术 |
| 迭代速度 | 7/10 | 合成数据可快速测试 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.5 | 0.25 | 1.88 |
| 会议 | 4.3 | 0.35 | 1.51 |
| 战略 | 6.0 | 0.20 | 1.20 |
| 可行性 | 8.0 | 0.20 | 1.60 |
| **综合** | | | **6.2** |

**建议**: **PROCEED WITH CAUTION** — 低风险但ICML天花板不够高。考虑作为IDEA-01或IDEA-04的子组件发表，或投ACL/EMNLP。

---

### 排名 6: IDEA-06 — Counterfactual Recoverability Search — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 6.5/10
- **关键差异化**: 搜索未来可行意图集而非已满足约束
- **最近似工作**: NeuroLogic A*esque (NAACL 2022) — delta: 语义约束集的可恢复性而非字面约束的满足
- **建议定位**: "Recoverability-aware search for semantic constrained generation"

#### Module B: ICML 审稿模拟
- R1 (应用派): **Reject** — rollout+A*在真实系统里基本不可用
- R2 (实证派): **Weak Reject** — 必须做equal-FLOP/latency对照
- R3 (理论派): **Weak Accept** — 若heuristic有admissibility保证尚可
- **Meta Review**: **Weak Reject**。不是坏idea但太容易被extra compute解释掉
- **更适合**: Workshop / systems-style paper / 小会议
- **核心争议**: recoverability是真新信号还是旧搜索方法的高价重命名

#### Module C: 战略评估
- **战略得分**: 5.4/10

| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 6/10 | 可能被更高效方法取代 |
| 路线图可行性 | 5/10 | 后续有限，除非解决计算效率 |
| 应用锚定 | 6/10 | 计算成本制约部署 |
| 执行独特性 | 4/10 | 搜索方法任何团队可做 |
| 迭代速度 | 6/10 | rollout计算需要一定基础设施 |

#### 综合得分
| 维度 | 得分 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.5 | 0.25 | 1.63 |
| 会议 | 4.3 | 0.35 | 1.51 |
| 战略 | 5.4 | 0.20 | 1.08 |
| 可行性 | 6.0 | 0.20 | 1.20 |
| **综合** | | | **5.4** |

**建议**: **PROCEED WITH CAUTION** — 需先解决计算效率问题。考虑作为IDEA-01的ablation组件而非独立paper。

---

## 后续步骤

### PROCEED ideas (IDEA-10, IDEA-02, IDEA-04):
- 运行 `/idea-refine` 开发详细研究方案、实验设计和论文大纲
- 推荐执行顺序: IDEA-02 (3-4周, 低风险启动) → IDEA-10 (7-10周, 高回报理论) → IDEA-04 (补充视角)

### PROCEED WITH CAUTION ideas (IDEA-01, IDEA-03, IDEA-06):
- IDEA-01: 解决latency问题后可升级为PROCEED；考虑与IDEA-02的hazard signal结合
- IDEA-03: 更适合投ACL/EMNLP，或作为IDEA-01/04的子组件
- IDEA-06: 需计算效率突破才有独立发表价值

### 组合策略建议:
IDEA-02 + IDEA-10 构成互补的"诊断+理论"组合：IDEA-02 提供实证证据（遗漏可预测），IDEA-10 解释为什么这不够（需要显式覆盖状态）。两篇可独立发表但互相支撑叙事。

