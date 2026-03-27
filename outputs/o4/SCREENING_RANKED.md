# 筛选结果：排名

**方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测
**会议**: ICML
**日期**: 2026-03-18
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名表

| 排名 | Idea | 新颖性 | 会议评分 | 战略性 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|--------|--------|--------|------|
| 1 | IDEA-01: Decision-Conformal Leaderboards | 7.0 | 5.3 | 7.6 | 8.0 | **6.7** | PROCEED WITH CAUTION |
| 2 | IDEA-04: Decompose-or-Escalate | 8.0 | 4.3 | 6.8 | 9.0 | **6.7** | PROCEED WITH CAUTION |
| 3 | IDEA-05: Counterfactual Uncertainty Attribution | 8.0 | 4.3 | 7.2 | 8.0 | **6.5** | PROCEED WITH CAUTION |
| 4 | IDEA-03: Hidden Heterogeneity Breaks Conformal | 6.0 | 6.0 | 7.2 | 7.0 | **6.4** | PROCEED WITH CAUTION |
| 5 | IDEA-06: Regret-per-Dollar Evaluation | 6.5 | 6.0 | 6.8 | 6.0 | **6.3** | PROCEED WITH CAUTION |
| 6 | IDEA-10: JudgeUQ-Bench | 6.5 | 5.7 | 6.2 | 7.0 | **6.3** | PROCEED WITH CAUTION |

> 所有 ideas 的综合分落在 6.3-6.7 区间（PROCEED WITH CAUTION），反映 ICML 的高竞争性。前 4 名质量接近，任选其一深化都是合理策略。

## 各 Idea 详细报告

### 排名 1: IDEA-01 Decision-Conformal Leaderboards — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7/10
- **关键差异化**: 将 conformal 校准从单点评分转移到 top-k/promotion 决策层
- **最接近工作**: Conformal Risk Control (Angelopoulos), Judge-Aware Ranking (2026), Two-stage Risk Control for Ranking
- **核心 claims 新颖性**:
  - C1 (决策层 nonconformity): HIGH — 无完全匹配
  - C2 (相关 judge 下 conformal): MEDIUM — 相关技术存在但未针对 leaderboard 决策
  - C3 (实用性): MEDIUM — Judge-Aware Ranking 已有排名置信区间
- **建议定位**: "finite-sample certified leaderboard decisions under dependent judge uncertainty"

#### Module B: ICML 审稿模拟
- R1 (应用): **Weak Accept** — 问题定义有工业相关性，输出有实际决策价值
- R2 (实证): **Weak Reject** — 担心仅靠更保守的证书换来"保证"
- R3 (理论): **Weak Accept** — 需要 necessity result 证明决策层 conformal 本质更优
- **Meta Review**: Weak Accept — R1/R3 认可问题价值，R2 要求更扎实实验
- **最大风险**: 相关 judge 假设过强导致 guarantee 变空；证书太宽失去实用性

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 排行榜是 ML 评测基础设施，问题将长期存在 |
| 路线图 | 8/10 | Paper 1: 基础证书 → Paper 2: 多轮扩展 → Paper 3: 系统实现 |
| 应用性 | 9/10 | 每个 leaderboard 维护者都需要决策风险控制 |
| 独特性 | 5/10 | 需要 conformal + ranking 双重专长，但非独占优势 |
| 迭代速度 | 8/10 | 可在现有 benchmark 上快速实验 |

---

### 排名 2: IDEA-04 Decompose-or-Escalate — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8/10
- **关键差异化**: 从 example-level abstention 到 dimension-level selective escalation
- **最接近工作**: Trust or Escalate (ICLR 2025), LLM-Rubric (2025)
- **核心 claims 新颖性**: 全部 HIGH — 无直接匹配
- **建议定位**: "value-of-information selective human escalation for multidimensional evaluation"

#### Module B: ICML 审稿模拟
- R1 (应用): **Weak Accept** — 产品团队直接可用
- R2 (实证): **Reject** — 担心"太简单"，提升来自标注界面而非方法
- R3 (理论): **Weak Reject** — 缺非平凡理论结果
- **Meta Review**: Weak Reject — 应用价值认可但 novelty ceiling 和理论深度不足
- **最大风险**: 被降维为"产品优化 note"而非科学贡献

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 人机协作评测是持久需求 |
| 路线图 | 6/10 | 范围较窄，后续论文需要扩展方向 |
| 应用性 | 9/10 | 直接降低评测成本 |
| 独特性 | 4/10 | 概念直接，易被复制 |
| 迭代速度 | 8/10 | 实验快速 |

---

### 排名 3: IDEA-05 Counterfactual Uncertainty Attribution — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8/10
- **关键差异化**: 因果归因 uncertainty（不是 bias/accuracy），基于干预效应而非自述解释
- **最接近工作**: CALM (ICLR 2025), RobustJudge (2025)
- **核心 claims 新颖性**: 全部 HIGH — Shapley/ANOVA 分解 uncertainty reduction 无匹配
- **建议定位**: "interventional diagnosis of uncertainty sources in LLM judges"

#### Module B: ICML 审稿模拟
- R1 (应用): **Weak Accept** — per-sample attribution 可驱动系统改造
- R2 (实证): **Weak Reject** — 干预不够"最小"时归因失真
- R3 (理论): **Reject** — 缺 structural causal model 和 identifiability statement
- **Meta Review**: Weak Reject — 创新点新颖但缺 ICML 要求的理论核心
- **最大风险**: attribution 稳定性差；被视为工具论文而非方法论文

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 理解 uncertainty 来源是长期需求 |
| 路线图 | 7/10 | Paper 1: 框架 → Paper 2: 自动修复 → Paper 3: 跨域 |
| 应用性 | 8/10 | 直接指导系统改进方向 |
| 独特性 | 6/10 | 需要精细实验设计 |
| 迭代速度 | 8/10 | 干预实验在现有 benchmark 上快速 |

---

### 排名 4: IDEA-03 Hidden Heterogeneity Breaks Conformal — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6/10
- **关键差异化**: 首个证明 LLM judge 场景下 marginal coverage ≠ subgroup safety 的工作
- **最接近工作**: SCOPE (2026), Automatically Adaptive CRC, Conditional Coverage CP literature
- **核心 claims 新颖性**:
  - C1 (subgroup miscoverage): HIGH 作为 LLM-judge 发现
  - C2 (IRT/BTL strata 恢复): MEDIUM
  - C3 (本质局限性): LOW — 一般 CP 领域已知类似结论
- **建议定位**: "conditional-validity failure modes of judge-UQ under latent heterogeneity"

#### Module B: ICML 审稿模拟
- R1 (应用): **Weak Reject** — 方法像"教科书式修补"
- R2 (实证): **Weak Accept** — failure-case paper 可做得很有说服力
- R3 (理论): **Accept** — 六个里最接近 ICML 理论偏好，negative result 有价值
- **Meta Review**: Weak Accept — R3 力挺理论价值，R1 担心部署收益
- **最大风险**: latent strata 学不稳；理论过度依赖 IRT/BTL 可实现性

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 基础统计问题，不受模型迭代影响 |
| 路线图 | 8/10 | Paper 1: failure 分析 → Paper 2: 修复方法 → Paper 3: 一般理论 |
| 应用性 | 6/10 | 偏理论，短期部署价值有限 |
| 独特性 | 6/10 | 需要 CP 理论 + IRT 双重专长 |
| 迭代速度 | 7/10 | 可从合成数据起步 |

---

### 排名 5: IDEA-06 Regret-per-Dollar Evaluation — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.5/10
- **关键差异化**: 以 leaderboard regret 而非通用 routing utility 为目标的预算分配
- **最接近工作**: Trust or Escalate (ICLR 2025), Adaptive LLM Routing (EMNLP 2025), Confident Rankings with Fewer Items
- **核心 claims 新颖性**:
  - C1 (序贯决策框架): HIGH 作为评测特定 formulation
  - C2 (边界集中): MEDIUM — 类似直觉已在 active learning 中
  - C3 (regret bounds): MEDIUM — 需区别于已有 budgeted bandit
- **建议定位**: "decision-theoretic active evaluation with heterogeneous label costs"

#### Module B: ICML 审稿模拟
- R1 (应用): **Accept** — 最有"平台级方法"味道
- R2 (实证): **Weak Reject** — 担心仅在 simulator 中强
- R3 (理论): **Weak Accept** — 需要真正新的 formal problem 不只是换皮
- **Meta Review**: Weak Accept — R1 力挺工业价值，R2/R3 观望 formalization
- **最大风险**: 沦为 bandit 应用题；成本模型不真实

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 评测成本是永久关切 |
| 路线图 | 7/10 | Paper 1: 框架 + 理论 → Paper 2: 系统实现 → Paper 3: 扩展到其他域 |
| 应用性 | 9/10 | 评测平台直接受益 |
| 独特性 | 5/10 | 需要良好 formalization 但非独占资源 |
| 迭代速度 | 5/10 | 需成本模型和可能的人类研究，迭代较慢 |

---

### 排名 6: IDEA-10 JudgeUQ-Bench — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.5/10
- **关键差异化**: 聚焦 UQ quality 而非 accuracy 的 benchmark
- **最接近工作**: Judge Reliability Harness (RAND, 2026), JudgeBench, Calibrating LLM Judges
- **核心 claims 新颖性**:
  - C1 (排名反转): HIGH — 未见系统验证
  - C2 (现有 benchmark 不足): MEDIUM — Harness 已有部分覆盖
  - C3 (新结论): MEDIUM — 取决于执行
- **建议定位**: "a benchmark that changes judge-selection conclusions once UQ is first-class"

#### Module B: ICML 审稿模拟
- R1 (应用): **Weak Accept** — 指标组合合理
- R2 (实证): **Accept** — 多维指标 + repeated adjudication 符合复现性诉求
- R3 (理论): **Reject** — 资源论文，非 ICML 主会偏好
- **Meta Review**: Weak Reject — R2 认可但 R3 认为不够理论化
- **最大风险**: 标注质量不够导致结论不稳；缺 formal insight 难过 ICML

#### Module C: 战略匹配
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 好 benchmark 可持续被引用 |
| 路线图 | 5/10 | Benchmark 为单篇贡献，后续更多是维护 |
| 应用性 | 8/10 | 实践者需要评测工具 |
| 独特性 | 4/10 | 需大量标注，资源密集但非独占 |
| 迭代速度 | 7/10 | 可增量构建 |

---

## 下一步建议

### PROCEED WITH CAUTION ideas（全部 6 个）:
所有 idea 都落在 PROCEED WITH CAUTION 区间，需在精炼阶段解决审稿人提出的关键弱点。

### 推荐精炼策略:
1. **IDEA-01 (Decision-Conformal)** + **IDEA-03 (Hidden Heterogeneity)** 可合并为更强论文：先证明 marginal conformal 在异质 judge 下不保 leaderboard 决策安全（negative result），再提出 decision-level conformal 作为解决方案。
2. **IDEA-05 (Attribution)** 需补充 structural causal model 以满足 ICML 理论要求。
3. **IDEA-06 (Regret-per-Dollar)** 需区别于已有 budgeted bandit 并提供 real human-in-the-loop 验证。
4. **IDEA-04 (Decompose-or-Escalate)** 和 **IDEA-10 (JudgeUQ-Bench)** 更适合 EMNLP/NeurIPS D&B track，而非 ICML 主会。

### 最终 ICML 主会推荐（按优先级）:
1. **IDEA-01** — 最平衡（novelty + venue + strategic + feasibility）
2. **IDEA-03** — 最高理论上限（单个 R3 给了 Accept）
3. **IDEA-06** — 最强工业价值（单个 R1 给了 Accept）
