# Screening Results: Ranked Ideas

**Direction**: Shift-Aware Selective Conformal Prediction
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Rankings

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-02: Weight Clipping = Abstention | 8.0 | 6.0 | 7.6 | 10.0 | **7.6** | PROCEED |
| 2 | IDEA-09: Exchangeability by Trimming | 7.5 | 6.0 | 8.0 | 7.0 | **7.0** | PROCEED |
| 3 | IDEA-04: Score Sufficiency Characterization | 7.5 | 4.7 | 7.4 | 5.0 | **6.0** | CAUTION |
| 4 | IDEA-03: Phase Transition / Necessary Rejection | 8.0 | 4.3 | 7.4 | 5.0 | **6.0** | CAUTION |
| 5 | IDEA-08: RC Curve Transport Warps | 6.5 | 4.0 | 7.0 | 8.0 | **6.0** | CAUTION |
| 6 | IDEA-01: N_eff Gating | 5.0 | 3.7 | 6.6 | 9.0 | **5.7** | CAUTION |

## Detailed Per-Idea Reports

### Rank 1: IDEA-02 — Weight Clipping Becomes Valid When It Is an Abstain Policy — PROCEED

#### Module A: Novelty
- **Score**: 8.0/10
- **Key differentiator**: 将裁剪区域本身重新解释为拒判集，使 clipping 从有偏启发式变为精确的选择性 CP 规则。CLISF (2025) 做 inflation correction，本工作做 subset validity。
- **Closest prior work**: CLISF weight clipping (OpenReview 2025) — delta: 裁剪是决策规则而非方差 reduction
- **建议定位**: Short, sharp, exact theorem paper — 简洁且可记忆的核心定理

#### Module B: Venue Simulation (ICML)
- R1 (应用研究者): **Weak Accept** — 极简单可部署，可直接嵌入现有 WCP/CLISF pipeline；弱点是会拒掉最难但最重要的尾部样本
- R2 (实验主义者): **Weak Accept** — baseline 清晰结果稳定；需要和 CLISF inflation 修正正面比较，报 selective coverage
- R3 (理论家): **Weak Accept** — 定理干净结论可记忆，heuristic→valid rule 转换优雅；需要加 near-optimal frontier
- **Meta-review**: **Weak Accept** — 最像 ICML 可过的短平快 paper。三位审稿人一致 Weak Accept。
- **Top risk**: 需要证明比 CLISF+inflation 更优而非仅仅"不同"

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 权重裁剪是 ubiquitous 的实践，重新解释有持久价值 |
| Roadmap Viability | 6/10 | Paper 2: 最优 τ 选择; Paper 3: 多源偏移扩展 |
| Application Grounding | 9/10 | 实践者已经在 clip weights，可立即 retrofit |
| Execution Uniqueness | 6/10 | 简洁但他人也可能独立发现 |
| Iteration Readiness | 10/10 | 1-2 周即可完成全部实验 |

---

### Rank 2: IDEA-09 — Exchangeability by Trimming: Abstention as Distribution Repair — PROCEED

#### Module A: Novelty
- **Score**: 7.5/10
- **Key differentiator**: 将拒判重新理解为"分布修复"——选择性修剪目标分布直到可交换，而非全局膨胀预测集。IPM 对偶性给出具体的 witness-based 拒判得分。
- **Closest prior work**: WR-CP (ICLR 2025), OT-CP (NeurIPS 2025) — delta: selective trimming vs global reweighting/inflation
- **建议定位**: "Selective CP as distribution repair" — 强调范式转换而非 OT 技巧

#### Module B: Venue Simulation (ICML)
- R1 (应用研究者): **Weak Accept** — 无标签即可工作；弱点是 IPM/witness 估计成本和 ε 调参
- R2 (实验主义者): **Weak Reject** — 必须打满 WR-CP/OT-CP/RLCP/CLISF 四个强 baseline；需要 witness 误估鲁棒性
- R3 (理论家): **Accept** — Primal-dual 叙事优美，O(ε) 覆盖松弛有理论味；需要等价定理和有限样本版本
- **Meta-review**: **Weak Accept** — 理论审稿人拉高分，实验审稿人拉低。争议："新范式还是 OT+selection 的重写？"
- **Top risk**: 等价定理的证明完整性决定论文成败

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | CP 有效性 = 采样方案有效性，修复分布这个视角是基础性的 |
| Roadmap Viability | 9/10 | Paper 2: 在线版本; Paper 3: 概念偏移扩展; Paper 4: 领域应用 |
| Application Grounding | 7/10 | 部署 ML、临床、金融中的偏移处理 |
| Execution Uniqueness | 7/10 | 需要 OT + CP 双重理论能力 |
| Iteration Readiness | 8/10 | 合成数据 + frozen features，迭代快 |

---

### Rank 3: IDEA-04 — When Do Conformal Scores Suffice for Shift-Aware Abstention? — CAUTION

#### Module A: Novelty
- **Score**: 7.5/10
- **Key differentiator**: 不是提出新 gate，而是证明何时 score threshold 足够、何时从原理上不够。Iff 定理 + 反例族。
- **Closest prior work**: SCRC (2025), NP conformal selection (2025) — delta: 充分性/不可能性定理 vs 新方法
- **建议定位**: diagnostic/negative-result paper

#### Module B: Venue Simulation (ICML)
- R1: **Weak Reject** — 不直接给更好算法，部署收益间接
- R2: **Weak Reject** — 需要合成+真实双证据证明 score-only gate 确实输给 richer gate
- R3: **Weak Accept** — sufficiency/necessity 结构清楚，理论 insight 重要
- **Meta-review**: **Weak Reject** — "高智商低安全边际"。需要完美执行 iff 定理才能翻到 Weak Accept。
- **Top risk**: iff 定理的严格形式化可能比预期更难

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础性刻画，永不过时 |
| Roadmap Viability | 7/10 | Paper 2: 当得分不够时的高效替代 |
| Application Grounding | 6/10 | 诊断性，指导实践者 |
| Execution Uniqueness | 8/10 | 需要强理论能力 |
| Iteration Readiness | 7/10 | 反例快，完整证明不确定 |

---

### Rank 4: IDEA-03 — Phase Transition Between Shift Magnitude and Necessary Rejection — CAUTION

#### Module A: Novelty
- **Score**: 8.0/10
- **Key differentiator**: 必要拒判率下界——不是算法，而是任何算法都逃不掉的信息论限制。
- **Closest prior work**: Barber et al. AoS 2023, Yang et al. 2024 — delta: 必要拒判定律 vs 覆盖偏差界
- **建议定位**: 基础 lower-bound paper，最好配 matching upper bound

#### Module B: Venue Simulation (ICML)
- R1: **Reject** — 无直接算法，常数难用
- R2: **Weak Reject** — 若只有 lower bound 无 matching construction 显得悬空
- R3: **Weak Accept** — 若有 phase transition 是 clean insight
- **Meta-review**: **Weak Reject** — 理论审稿人拉高，应用/实验审稿人拉低。需要 tight upper bound 才能过。
- **Top risk**: 证明负担极高；需避免被 Yang 2024 全局不可能性吃掉

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 10/10 | 不可能性定理永久有效 |
| Roadmap Viability | 7/10 | Paper 2: tight construction; Paper 3: 其他偏移类型 |
| Application Grounding | 5/10 | 诊断性，非直接方法 |
| Execution Uniqueness | 8/10 | 需要强 minimax theory 能力 |
| Iteration Readiness | 7/10 | 合成验证快，但证明完成时间不可预测 |

---

### Rank 5: IDEA-08 — Risk-Coverage Curves Under Shift Are Quantile-Transport Warps — CAUTION

#### Module A: Novelty
- **Score**: 6.5/10
- **Key differentiator**: RC 曲线级别的 transport 分解，而非 coverage bound。
- **Closest prior work**: WR-CP (ICLR 2025), OT-CP (NeurIPS 2025) — delta: 诊断分解 vs 方法
- **建议定位**: diagnostic/evaluation paper

#### Module B: Venue Simulation (ICML)
- R1: **Weak Reject** — 若 residual 大则工具失效，不给决策 rule
- R2: **Weak Reject** — 需要置信带和失败案例
- R3: **Weak Reject** — transport decomposition 整洁但理论偏 algebraic
- **Meta-review**: **Weak Reject** — "有趣的 diagnostic theorem"，不像 ICML 主会强 paper。
- **Top risk**: 容易被看成 quantile mapping 的再包装

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | risk-coverage 是基础概念 |
| Roadmap Viability | 6/10 | 有限扩展空间 |
| Application Grounding | 6/10 | 监控工具 |
| Execution Uniqueness | 6/10 | OT + selective prediction 知识 |
| Iteration Readiness | 9/10 | 纯计算，极快 |

---

### Rank 6: IDEA-01 — Per-Instance N_eff Gating — CAUTION

#### Module A: Novelty
- **Score**: 5.0/10 ⚠️
- **关键风险**: RLCP (Hore & Barber, JRSSB 2025) 和 Localized CP (Guan, Biometrika 2023) 已经在用局部加权和 ESS 相关概念。"ESS governs local validity" 这条叙事已明显被占。
- **Closest prior work**: RLCP (2025), Localized CP (2023) — delta: ESS 作为 accept/reject gate vs 带宽选择量
- **建议定位**: 做 IDEA-03 的 upper-bound half 而非独立论文

#### Module B: Venue Simulation (ICML)
- R1: **Weak Reject** — 新意不足，ESS 估计不稳
- R2: **Reject** — 必须正面对比 RLCP，否则是"重命名已有现象"
- R3: **Weak Reject** — 理论深度大概率不够，更像 corollary
- **Meta-review**: **Weak Reject** — 6 个里最容易被说成 incremental
- **Top risk**: 与 RLCP/Localized CP 区分度不足

#### Module C: Strategic Fit
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | ESS 是持久概念 |
| Roadmap Viability | 5/10 | 有限扩展 |
| Application Grounding | 8/10 | 即刻可部署 |
| Execution Uniqueness | 4/10 | 与 RLCP 重叠风险高 |
| Iteration Readiness | 9/10 | 极快实验 |

---

## 组合策略建议（更新）

基于筛选结果，**最佳策略已从 Phase 2 的建议调整**：

### 策略 A：稳健发表路线（推荐）
**IDEA-02 (Clipping=Abstention) + IDEA-09 (Trimming Repair) 合为一篇**
- IDEA-02 作为 warm-up theorem（简洁、可记忆、实践者友好）
- IDEA-09 作为主要贡献（范式级理论 + 算法）
- IDEA-08 (RC Curve) 的 transport 分解作为分析工具嵌入
- **优势**: 两个 PROCEED 级 idea 互补，从简单到复杂的叙事弧

### 策略 B：理论王牌路线（高风险高回报）
**IDEA-03 (Phase Transition) + IDEA-09 (Trimming) + IDEA-01 (N_eff, 作为 upper bound)**
- IDEA-03 证不可能性 → IDEA-09 给最优公式化 → IDEA-01 给可计算近似
- **风险**: IDEA-03 的 minimax 证明可能耗时过长
- **需要**: IDEA-01 必须显著超越 RLCP 才能成立

### 策略 C：快速发表路线
**IDEA-02 单独作为短论文或 workshop paper**
- 1-2 周完成，Weak Accept 概率高
- 为后续更大论文占位

## Next Steps

### For PROCEED ideas (IDEA-02, IDEA-09):
- 运行 `/idea-refine` 进行详细发展
- IDEA-02: 需要 coverage-variance-rejection frontier + 与 CLISF 正面比较
- IDEA-09: 需要等价定理 + 4 种 shift 类型实验 + witness 误估鲁棒性

### For CAUTION ideas (IDEA-03, IDEA-04, IDEA-08, IDEA-01):
- IDEA-03/04: 理论潜力极高但 ICML 接受概率不确定。建议先做 proof sketch 验证可行性。
- IDEA-08: 适合作为论文中的辅助定理，不建议独立投稿。
- IDEA-01: 降级为 IDEA-03 的 companion result，不建议独立投稿。
