# Screening Results: Ranked Ideas

**Direction**: 面向"过度思考"失效区间的测试时计算分配机制
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Rankings

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-05 Verifier Collapse Maps | 7.5 | 6.0 | 7.2 | 9.0 | **7.2** | PROCEED |
| 2 | IDEA-04 Phase Diagram | 8.5 | 6.0 | 6.8 | 5.0 | **6.6** | CAUTION |
| 3 | IDEA-02 Micro-Probes | 7.5 | 5.3 | 7.0 | 6.0 | **6.3** | CAUTION |
| 4 | IDEA-09 Two-Axis Scaling Law | 8.0 | 5.0 | 6.8 | 5.0 | **6.1** | CAUTION |
| 5 | IDEA-03 Give-Up-and-Switch | 6.5 | 4.3 | 7.4 | 7.0 | **6.0** | CAUTION |
| 6 | IDEA-10 Heterogeneous Portfolios | 6.0 | 4.3 | 6.4 | 7.0 | **5.7** | CAUTION |

---

## Detailed Per-Idea Reports

### Rank 1: Verifier Collapse Maps (IDEA-05) — PROCEED

#### Module A: Novelty
- **Score**: 7.5/10
- **Key differentiator**: 不是新算法，而是受控因子分解——独立操纵 proof length、错误链 plausibility、answer-space size，把"verifier 不稳"从 anecdote 变成 failure surface
- **Closest prior work**: Snell et al. (ICLR 2025 Oral) — 本工作检验其核心隐含假设（verifier 质量恒定）在失效区间是否成立

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Accept** — 对所有 verifier-guided 系统直接相关；建议加简单 mitigation 如 complexity-aware verifier calibration
- **Reviewer 2** (Empiricist): **Accept** — 六个 idea 中实验设计最清晰；变量可独立操纵，最适合做 full-factorial 统计分析
- **Reviewer 3** (Theoretician): **Weak Reject** — 更像 measurement paper 而非 theory paper；需最小理论模型解释 collapse 原因
- **Meta-review**: **Weak Accept** — 最稳的主会候选之一；加轻量 mitigation 或 reporting protocol 可明显提高录用率
- **Top risk**: synthetic-real gap；collapse 可能仅在特定 verifier 上成立

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 只要 verifier-based TTC 方法流行就持续相关 |
| Roadmap | 6/10 | Paper 1: collapse maps; Paper 2: mitigation methods; 后续空间有限 |
| Application | 8/10 | 直接影响所有 PRM/verifier-guided 推理系统的可靠性评估 |
| Execution Uniqueness | 6/10 | 可控任务族构造需要精心设计但不需特殊资源 |
| Iteration Readiness | 9/10 | 最快迭代周期——1 周出第一张关键图 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5 | 0.25 | 1.88 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 7.2 | 0.20 | 1.44 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **7.2** |

**Recommendation**: PROCEED — 低风险、高确定性、快速出结果。Empiricist 审稿人直接给 Accept。加上轻量理论模型和 mitigation 即为强稿。

---

### Rank 2: When Breadth Beats Depth — Phase Diagram (IDEA-04) — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 8.5/10
- **Key differentiator**: 现有工作是 empirical comparison；本工作导出可测阈值的 phase boundary，说明何时从 depth 切到 breadth
- **Closest prior work**: Snell et al. + Virtues of Brevity — delta: 给出显式相变图而非启发式

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Accept** — phase diagram 比 heuristic 更可操作
- **Reviewer 2** (Empiricist): **Weak Reject** — synthetic 相图与真实 LLM trace 对不上是最大风险
- **Reviewer 3** (Theoretician): **Accept** — 形式化"何时 breadth 胜过 depth"是强问题，理论张力好
- **Meta-review**: **Weak Accept** — 高风险高回报；若 synthetic 和真实任务上同时成立，主会有竞争力
- **Top risk**: theory-to-practice 断层；proxy 估计开销可能过高

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础理论问题，并行vs串行的权衡是永恒话题 |
| Roadmap | 7/10 | Paper 1: phase diagram; Paper 2: 更多统计量; Paper 3: 在线切换系统 |
| Application | 7/10 | 指导推理策略选择，间接部署价值 |
| Execution Uniqueness | 5/10 | 理论工作，不需特殊资源但需理论功底 |
| Iteration Readiness | 6/10 | 理论推导+synthetic+real 验证，中等迭代速度 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.5 | 0.25 | 2.13 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 6.8 | 0.20 | 1.36 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **6.6** |

**Recommendation**: PROCEED WITH CAUTION — 新颖性最高 (8.5)，Theoretician 直接给 Accept，但需解决 theory-practice gap。

---

### Rank 3: Twenty Tokens Beat Zero — Micro-Probes (IDEA-02) — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 7.5/10
- **Key differentiator**: "零步不可识别，但极短 probe 足够"的阈值论断；若能做出 lower bound + regret 上界 + 跨模型泛化，明显高于普通 heuristic
- **Closest prior work**: TALE / Zero-Step Thinking — delta: Zero-Step 证明了困难但未提出替代方案

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Accept** — 额外开销极小，部署友好
- **Reviewer 2** (Empiricist): **Weak Reject** — probe family 可能过拟合；需预注册和 held-out 验证
- **Reviewer 3** (Theoretician): **Weak Accept** — 信息不可识别性+最小观测 sufficiency 很 ICML
- **Meta-review**: **Weak Accept** — 理论与实证能闭环则有主会边缘接收机会
- **Top risk**: 下界过于风格化；probe family 过拟合

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 难度估计是推理系统基本问题 |
| Roadmap | 7/10 | Paper 1: 不可能性+probes; Paper 2: 跨模型泛化; Paper 3: 在线 adaptive probing |
| Application | 8/10 | 直接减少 API 成本 |
| Execution Uniqueness | 5/10 | 信息论证明需技能但不需特殊资源 |
| Iteration Readiness | 7/10 | micro-probe 实验快速迭代 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5 | 0.25 | 1.88 |
| Venue | 5.3 | 0.35 | 1.86 |
| Strategic | 7.0 | 0.20 | 1.40 |
| Feasibility | 6.0 | 0.20 | 1.20 |
| **Composite** | | | **6.3** |

**Recommendation**: PROCEED WITH CAUTION — 理论+方法双贡献，但需严格的信息论证明和跨任务验证。

---

### Rank 4: Two-Axis Scaling Law (IDEA-09) — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 8.0/10
- **Key differentiator**: 若两轴能解释大多数跨任务差异，是 organizing principle 级贡献
- **Closest prior work**: Thinking-Optimal Scaling — delta: 从 per-domain 独立曲线到统一低维 scaling law

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Reject** — 估计两轴可能很贵；可能只是描述性
- **Reviewer 2** (Empiricist): **Reject** — 极易沦为 post-hoc regression；需严格 train/test task split
- **Reviewer 3** (Theoretician): **Accept** — 统一性强，上限最高；容易与 search/verification 理论对接
- **Meta-review**: **Weak Reject** — 上限极高但证据门槛极高；建议写成"hypothesis"而非宣称"law"
- **Top risk**: universality claim 过强；轴估计与难度共线

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | Scaling law 级别，极为持久 |
| Roadmap | 8/10 | 自然延伸到更多任务、更多轴、自动配置 |
| Application | 8/10 | 直接指导部署决策 |
| Execution Uniqueness | 4/10 | 大量跨任务评估，大实验室更有优势 |
| Iteration Readiness | 5/10 | 跨任务验证较慢 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 5.0 | 0.35 | 1.75 |
| Strategic | 6.8 | 0.20 | 1.36 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **6.1** |

**Recommendation**: PROCEED WITH CAUTION — 最高上限但最高风险。建议降级为 "cross-task organizing hypothesis" 以降低证据门槛。

---

### Rank 5: Give-Up-and-Switch (IDEA-03) — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 6.5/10
- **Key differentiator**: 将动作空间从 {stop, continue} 扩展到 {stop, continue, switch}，明确处理 failure regime
- **Closest prior work**: Dynamic Early Exit + AbstentionBench — 新颖性泄漏到 cascade/routing 文献

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Accept** — production 系统最在意 catastrophic failure
- **Reviewer 2** (Empiricist): **Weak Reject** — oracle switch arm 可能放大效果
- **Reviewer 3** (Theoretician): **Reject** — 缺乏第一性原理，需写成预算化 MDP
- **Meta-review**: **Weak Reject** — 系统方向值得做，但需加 formal decision model
- **Top risk**: novelty 泄漏到 cascade literature；compute accounting 不公平

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 失效处理是永恒问题 |
| Roadmap | 8/10 | Paper 1: 控制器; Paper 2: 理论; Paper 3: 多模态/agent 扩展 |
| Application | 9/10 | 生产系统最关心灾难性失败 |
| Execution Uniqueness | 5/10 | 标准方法论 |
| Iteration Readiness | 7/10 | 失效轨迹可快速采样 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.5 | 0.25 | 1.63 |
| Venue | 4.3 | 0.35 | 1.51 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **6.0** |

**Recommendation**: PROCEED WITH CAUTION — 实践价值极高但 ICML 新颖性不足。加 formal MDP 框架可提升理论分。

---

### Rank 6: Heterogeneous Compute Portfolios (IDEA-10) — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 6.0/10
- **Key differentiator**: portfolio allocation 视角，但与 FrugalGPT / Language Model Cascades 的差异不够硬
- **Closest prior work**: LLM Cascades with Mixture of Thoughts — novelty 泄漏严重

#### Module B: Venue Simulation (ICML)
- **Reviewer 1** (Applied Researcher): **Weak Accept** — 贴近工程实践
- **Reviewer 2** (Empiricist): **Weak Reject** — baseline surface 太大，易挑对手
- **Reviewer 3** (Theoretician): **Reject** — 第一性原理较弱
- **Meta-review**: **Weak Reject** — 更像 systems/benchmark paper
- **Top risk**: novelty 泄漏；baseline 不公平

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 多策略组合是通用范式 |
| Roadmap | 6/10 | 后续扩展空间有限 |
| Application | 9/10 | 直接可部署 |
| Execution Uniqueness | 4/10 | 大公司更有优势 |
| Iteration Readiness | 6/10 | 需要多模型部署 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.0 | 0.25 | 1.50 |
| Venue | 4.3 | 0.35 | 1.51 |
| Strategic | 6.4 | 0.20 | 1.28 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **5.7** |

**Recommendation**: PROCEED WITH CAUTION — 实践价值高但 ICML 学术新颖性不足。需要反直觉理论条件或尖锐结论。

---

## Next Steps

### For PROCEED ideas (IDEA-05):
- Run `/idea-refine` 进行详细研究方案开发
- 建议 1 周内完成 skeleton experiment（第一张 verifier collapse 图）

### For top CAUTION ideas (IDEA-04, IDEA-02):
- IDEA-04: 加强理论推导，确保 phase boundary 在 synthetic 和 real 上同时成立
- IDEA-02: 先完成信息论下界证明（核心贡献），再做 micro-probe 实验
- 两者均可考虑精炼后冲 ICML

### For lower CAUTION ideas (IDEA-09, IDEA-03, IDEA-10):
- IDEA-09: 降级为 "hypothesis" framing 以降低证据门槛
- IDEA-03: 加 formal MDP 框架提升 ICML 适配度
- IDEA-10: 更适合 systems venue 或 workshop
