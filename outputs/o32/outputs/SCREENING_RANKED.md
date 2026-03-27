# Screening Results: Ranked Ideas

**Direction**: 固定评测预算下非传递大语言模型评测器的极小极大赛制设计
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6

## Rankings

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-06: Swiss-vs-Arena | 8.0 | 5.3 | 7.6 | 9.0 | **7.2** | PROCEED |
| 2 | IDEA-05: Debiased Copeland | 7.5 | 5.3 | 7.4 | 8.0 | **6.8** | CAUTION |
| 3 | IDEA-01: Minimax Tournament | 8.0 | 5.3 | 7.2 | 6.0 | **6.5** | CAUTION |
| 4 | IDEA-04: Price of Intransitivity | 8.0 | 5.3 | 6.4 | 5.0 | **6.1** | CAUTION |
| 5 | IDEA-02: Adaptive Pair Selection | 6.5 | 4.3 | 6.6 | 7.0 | **5.9** | CAUTION |
| 6 | IDEA-08: Topology Matters | 7.5 | 3.7 | 5.6 | 6.0 | **5.5** | CAUTION |

**⚠️ 注意**: Venue scores 因 Codex MCP 不可用而应用 0.8× 惩罚（自审模式）。实际 ICML 审稿人可能给出更高的理论分（R3 理论组对 IDEA-01/04 非常积极）。

## Detailed Per-Idea Reports

### Rank 1: IDEA-06 Swiss-vs-Arena — PROCEED

#### Module A: Novelty
- Score: 8.0/10
- Key differentiator: 首次将赛制设计理论引入 LLM pairwise judge 评测，发现 Swiss 偏差放大效应
- Closest prior work: "LLM Swiss Round" (2025) — 多 benchmark 聚合，完全不同场景

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Accept — 直接可部署，节省 50%+ 评测预算
- Reviewer 2 (Empiricist): Accept — 实验矩阵丰富（5 赛制 × 多偏差水平）
- Reviewer 3 (Theoretician): Weak Reject — 缺乏理论深度
- Meta-review: Weak Accept — 加入理论分析可冲 Accept
- Top risk: R3 要求理论；纯实证可能 borderline

#### Module C: Strategic Fit
- Longevity: 7/10 — 评测方法论持续演化
- Roadmap Viability: 7/10 — 3 篇论文路线图清晰
- Application Grounding: 10/10 — 立即可部署
- Execution Uniqueness: 5/10 — 仿真研究门槛不高
- Iteration Readiness: 9/10 — 小时级反馈循环

---

### Rank 2: IDEA-05 Debiased Copeland — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.5/10
- Key differentiator: 首次证明位置交换在极小极大意义下最优 + 2× 不可避免下界
- Closest prior work: Shah & Wainwright (JMLR 2018) — 无偏 → 有偏扩展

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Accept — 2× 代价结论直接可用
- Reviewer 2 (Empiricist): Weak Accept — 需要实验验证
- Reviewer 3 (Theoretician): Weak Accept — 干净但可能 incremental
- Meta-review: Weak Accept — 2× 下界若需新技术则更强
- Top risk: 被视为 Shah & Wainwright 的 straightforward extension

#### Module C: Strategic Fit
- Longevity: 8/10 | Roadmap: 8/10 | Application: 9/10 | Uniqueness: 5/10 | Iteration: 7/10

---

### Rank 3: IDEA-01 Minimax Tournament Design — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 8.0/10
- Key differentiator: 唯一桥接极小极大排序理论 + 赛制设计 + LLM judge 偏差的工作
- Closest prior work: Heckel et al. (AoS 2019) — 无偏+WST → 有偏+非传递

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — 有实践动机
- Reviewer 2 (Empiricist): Weak Accept — 需仿真验证
- Reviewer 3 (Theoretician): Accept — "负信息" 比较对是深刻洞察
- Meta-review: Weak Accept — tight bounds 是关键
- Top risk: 技术难度可能导致 bounds 不 tight

#### Module C: Strategic Fit
- Longevity: 9/10 | Roadmap: 9/10 | Application: 7/10 | Uniqueness: 6/10 | Iteration: 5/10

---

### Rank 4: IDEA-04 Price of Intransitivity — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 8.0/10
- Key differentiator: 首次量化非传递性对排序恢复的信息论代价
- Closest prior work: Lee & Chen (arXiv:2501.07437) — 建模 vs 量化代价

#### Module B: Venue Simulation (ICML)
- Reviewer 1: Weak Accept | Reviewer 2: Weak Accept | Reviewer 3: Accept
- Top risk: 纯理论，需要非显然的证明技术

#### Module C: Strategic Fit
- Longevity: 9/10 | Roadmap: 7/10 | Application: 5/10 | Uniqueness: 7/10 | Iteration: 4/10

---

### Rank 5: IDEA-02 Adaptive Pair Selection — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 6.5/10
- Key differentiator: Pair selection vs repetition allocation 的对比
- Closest prior work: "LLM-as-Judge on a Budget" (Feb 2026) — 极近但不同轴

#### Module B: Venue Simulation (ICML)
- R1: Weak Accept | R2: Weak Accept | R3: Weak Reject
- Top risk: 与 arXiv:2602.15481 区分度不足

#### Module C: Strategic Fit
- Longevity: 7/10 | Roadmap: 6/10 | Application: 8/10 | Uniqueness: 4/10 | Iteration: 8/10

---

### Rank 6: IDEA-08 Topology Matters — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.5/10
- Key differentiator: 动态图序列的时间平均谱间隙分析
- Closest prior work: Gao et al. (JMLR 2017) — 固定图 → 动态图

#### Module B: Venue Simulation (ICML)
- R1: Weak Reject | R2: Weak Reject | R3: Weak Accept
- Top risk: 受众过窄；建议合并入其他论文

#### Module C: Strategic Fit
- Longevity: 7/10 | Roadmap: 6/10 | Application: 4/10 | Uniqueness: 6/10 | Iteration: 5/10

---

## Next Steps

### For PROCEED ideas (IDEA-06):
- 立即运行 `/idea-refine` 进行详细研究计划开发
- 建议加入 IDEA-08 的拓扑理论分析作为子节以增强理论深度
- 建议加入 IDEA-05 的 Debiased-Swiss 理论分析以增强理论贡献

### For PROCEED WITH CAUTION ideas:
- **IDEA-05 和 IDEA-01**: 这两个 idea 可以合并为一篇理论+实证的完整论文
  - IDEA-05 提供 "去偏 Copeland 理论"
  - IDEA-01 提供 "自适应赛制设计理论"
  - IDEA-06 提供实证验证
- **IDEA-04**: 建议作为 IDEA-01 的前置子问题，不独立发表
- **IDEA-02**: 建议吸收为 IDEA-06 的一个实验变量
- **IDEA-08**: 建议合并入 IDEA-01 的理论分析

### 推荐论文打包策略:
**论文 A (推荐)**: IDEA-06 (实证) + IDEA-05 (去偏理论) = "Debiased Swiss Tournaments for LLM Evaluation"
- 理论：Debiased Copeland 极小极大最优性
- 方法：Debiased-Swiss 赛制
- 实证：Chatbot Arena 数据验证

**论文 B (备选)**: IDEA-01 (理论框架) + IDEA-04 (子结果) + IDEA-08 (子结果) = "Minimax Tournament Design for Non-Transitive LLM Judges"
- 纯理论论文，适合 ICML 理论 track
