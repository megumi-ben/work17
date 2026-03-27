# Screening Report: VLDB Venue Evaluation

**Direction**: 用大模型来做 AI for DB
**Venue**: VLDB (International Conference on Very Large Data Bases)
**Date**: 2026-03-18
**Ideas screened**: 10
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

---

## Executive Summary

Of 10 ideas screened, 4 advanced to **PROCEED** (score ≥ 7.0), 3 earned **PROCEED WITH CAUTION** (5.0-6.9), and 3 fell to **ABANDON** (< 5.0). Two ideas stand out for immediate advancement to refinement: **MotifCast** (8.0) and **DriftContracts-CE** (7.33), both addressing critical gaps in workload-driven optimization and cardinality estimation under drift. The screening reveals that VLDB strongly favors ideas balancing **real-world motivation** (Industrialist lens), **experiment rigor** (Scientist lens), and **structural insight** (Theorist lens); ideas scoring well across all three dimensions are rare.

**Key insights**: LLM-for-DB ideas perform better when they are **safety-bounded systems** (HintIR, DriftContracts-CE) or **failure pattern detectors** (RouterCE) rather than full replacements of classical optimization. Ideas with **unsolved foundational problems** (RoleOpt on schema evolution, TopoRepair on distributed topology) attract theoretical interest but raise industrialist skepticism. **Conversational** or **assistive** ideas (SessionStore) are rejected by core systems folks as "not VLDB territory."

---

## Per-Idea Reports

### Rank 1: MotifCast (IDEA-08) — **PROCEED**

**【Venue Reviewer Simulation - VLDB】**

#### Reviewer 1: Industrialist (Real-world impact)
- **Tier**: 1 (top-tier)
- **Strengths**:
  - Workload forecast driving physical design is a genuine DBA problem across industries
  - Semantic motif abstraction is more robust to application rewrites than template-based approaches
  - Pre-computed design portfolio aligns with how DBAs actually manage heterogeneous workloads
- **Weaknesses**:
  - Redesign/migration cost could eclipse query savings; must model cost holistically
  - Motif stability and rollback semantics need production-grade treatment
- **Verdict**: Accept
- **To earn Accept**: Prove cumulative cost (redesign + migration + monitoring) does not exceed 20% of projected query speedup over a realistic migration horizon.

#### Reviewer 2: Scientist (Experiment rigor)
- **Tier**: 1 (top-tier)
- **Strengths**:
  - Clear experiment protocol: compare against reactive advisor, template forecast, and oracle foresight
  - Regret metric and horizon are well-defined and measurable
  - Can construct comprehensive workload-drift scenarios
- **Weaknesses**:
  - Motif extraction error and forecast error will couple; need end-to-end failure mode analysis
  - Cannot rely only on synthetic drift; must validate on real trace-driven workloads
- **Verdict**: Accept
- **To earn Accept**: Evaluate on 3+ real production traces (TPC-H shape + real banking/e-commerce logs), covering forecast miss, cold start, and abrupt workload shift.

#### Reviewer 3: Theorist (Structural innovation)
- **Tier**: 1 (top-tier)
- **Strengths**:
  - Shift from predicting templates to predicting semantic motifs is a conceptual upgrade
  - Framing design optimization as regret minimization is cleaner than ad-hoc advisor rules
  - Potential to unify workload clustering and proactive tuning under one framework
- **Weaknesses**:
  - Risk that "motif" is just LLM clustering with no stronger theoretical claim
  - Must clarify how motifs generalize to unseen query classes (transferability)
- **Verdict**: Accept
- **To earn Accept**: Provide evidence that motif-level representation generalizes better across workload shift than template-level (e.g., accuracy on out-of-training workload mix).

#### Meta-Review
- **Reviewer convergence**: Strong alignment; all three verdicts positive
- **Final recommendation**: **ACCEPT**
- **Best Paper potential**: Top risk is whether redesign cost (infrastructure migration, validation, rollback) proves comparable to query gains; mitigates risk if you show end-to-end TCO improvement
- **Top 3 execution risks**:
  1. **Cost overshoot**: Redesign and migration overhead exceed query savings
  2. **Motif fragility**: Motif extraction over-fits to training trace or breaks on schema evolution
  3. **Generalization failure**: Forecast motif-mix fails to predict actual motif arrival (distribution mismatch)

---

### Rank 2: DriftContracts-CE (IDEA-03) — **PROCEED**

**【Venue Reviewer Simulation - VLDB】**

#### Reviewer 1: Industrialist
- **Tier**: 1
- **Strengths**:
  - Cardinality estimation failure under data drift is a persistent production pain
  - Benchmark including ETL logs, quality events, and schema changes is systems-aware and actionable
  - Fallback/ensemble/retrain loop is operationally sound
- **Weaknesses**:
  - Accessing real production logs for benchmark creation is difficult (data governance, privacy)
  - LLM drift descriptor might be redundant if simple feature engineering achieves same effect
  - Multi-engine integration cost and online monitoring overhead must be quantified
- **Verdict**: Accept
- **To earn Accept**: Publish benchmark with sanitized data from at least two production environments; prove descriptor-based strategy outperforms simple retraining on schedule.

#### Reviewer 2: Scientist
- **Tier**: 1
- **Strengths**:
  - Cleanly separates benchmark contribution (missing in field) from method contribution
  - q-error under drift over time is a principled metric; supports full ablation
  - Reproducible experimental stack is feasible
- **Weaknesses**:
  - Must rigorously distinguish "benchmark novelty" from "CE method novelty" in final claims
  - If relying on proprietary logs, reproducibility and generalizability take a hit
- **Verdict**: Accept
- **To earn Accept**: Open-source the benchmark and evaluation framework; cover 3 orthogonal drift axes (update frequency, data quality severity, schema complexity).

#### Reviewer 3: Theorist
- **Tier**: 2 (solid but incremental)
- **Strengths**:
  - Reconceptualizing CE under drift as "conditioning on side-channel information" is a reasonable abstraction
  - Descriptor might reveal latent failure modes worth future study
- **Weaknesses**:
  - Core idea may reduce to feature engineering + ensemble selection, lacking new CE principle
  - LLM's role feels auxiliary; unclear whether it's non-trivial or could be replaced by heuristics
- **Verdict**: Weak Accept
- **To earn Accept**: Prove that learned descriptors capture stable failure modes (e.g., via cross-dataset transfer), not just workload-specific shortcuts.

#### Meta-Review
- **Reviewer convergence**: Two strong Accept; one Weak Accept. Consensus on value but caution on novelty ceiling.
- **Final recommendation**: **ACCEPT**
- **Best Paper potential**: Benchmark itself is valuable; method innovation is modest. Emphasize measurement contribution.
- **Top 3 execution risks**:
  1. **Limited method novelty**: Descriptor + ensemble may fail to outpace simpler re-tuning baselines
  2. **Benchmark bias**: If benchmark is skewed toward specific failure modes, results may not generalize
  3. **Privacy/reproducibility**: Cannot publish real data → reproducibility suffers, venues penalize heavily

---

### Rank 3: RouterCE (IDEA-09) — **PROCEED WITH CAUTION**

**【Venue Reviewer Simulation - VLDB】**

#### Reviewer 1: Industrialist
- **Tier**: 1
- **Strengths**:
  - Avoids full CE replacement; surgical routing minimizes rollout risk
  - Uncertainty-aware fallback aligns with production safety practices
  - Failure-mode taxonomy is actionable for DBA intervention
- **Weaknesses**:
  - Multi-expert maintenance burden; any single expert degradation spreads
  - Cross-engine and cross-schema generalization of failure labels is unclear
- **Verdict**: Accept
- **To earn Accept**: Demonstrate that failure-mode routing introduces <5% infrastructure complexity vs. monolithic CE.

#### Reviewer 2: Scientist
- **Tier**: 1
- **Strengths**:
  - Routing accuracy, calibration, and OOD robustness are cleanly measurable
  - Ablation study structure is clear (failure labels vs. uncertainty calibration vs. routing policy)
- **Weaknesses**:
  - Failure-mode label quality is the linchpin; mislabeling cascades
  - Simple decision tree or logistic regression might match LLM router on labeled data
- **Verdict**: Weak Accept
- **To earn Accept**: Show via ablation that semantic LLM routing strictly outperforms simpler models (e.g., linear probe on query/schema features).

#### Reviewer 3: Theorist
- **Tier**: 2
- **Strengths**:
  - Estimator selection by failure mode is more structured than blind ensemble
  - Calibration + routing framework is cleaner than ad-hoc weighting
- **Weaknesses**:
  - Mixture-of-experts selection is not novel; failure-mode taxonomy is mostly engineering
  - No new CE principle or theoretical guarantee
- **Verdict**: Weak Reject
- **To earn Accept**: Formalize failure modes into a transferable taxonomy (e.g., "hidden correlation", "skew" map to specific model vulnerabilities with proofs).

#### Meta-Review
- **Reviewer convergence**: Two Accept-class; one Reject. Industrialist and Scientist are convinced; Theorist wants deeper insight.
- **Final recommendation**: **PROCEED WITH CAUTION**
- **Concerns**: Novelty ceiling is modest. Recommend strengthening with theoretical characterization of failure modes or cross-domain generalization evidence.
- **Top 3 execution risks**:
  1. **Router replaced by simpler model**: Linear classifier achieves similar routing accuracy
  2. **Failure labels don't transfer**: Taxonomy breaks when applied to new schemas or workloads
  3. **Benefit concentrated in narrow case**: Improvement only visible on a few query patterns with specific characteristics

---

### Rank 4: HintIR (IDEA-02) — **PROCEED WITH CAUTION**

**【Venue Reviewer Simulation - VLDB】**

#### Reviewer 1: Industrialist
- **Tier**: 1
- **Strengths**:
  - Solves "DBMS manuals are unexecutable" problem directly
  - Offline IR compilation + online validation is a proven safety pattern
  - Multi-engine generality is high potential
- **Weaknesses**:
  - Vendor documentation is notoriously incomplete and outdated
  - Hint interactions have implicit semantics; full IR coverage is unlikely
- **Verdict**: Accept
- **To earn Accept**: Validate across 2 engines (MySQL, PostgreSQL); publish IR schema as reusable artifact.

#### Reviewer 2: Scientist
- **Tier**: 2
- **Strengths**:
  - Evaluation metrics (hit rate, runtime gain, validation cost, safety) are well-defined
  - Reproducibility is relatively straightforward
- **Weaknesses**:
  - Hard to prove IR completeness; long-tail interactions will always be missed
  - Must compare vs. hand-crafted rules and learned rule-mining baselines
- **Verdict**: Weak Accept
- **To earn Accept**: Separate the two contributions (IR extraction vs. online recommendation) with clean ablations; show learned IR beats simple rule mining.

#### Reviewer 3: Theorist
- **Tier**: 3 (limited novelty)
- **Strengths**:
  - Typed precondition/effect IR formalizes hint semantics slightly
- **Weaknesses**:
  - Innovation is thin: knowledge extraction + rule execution. No new optimization principle.
- **Verdict**: Reject
- **To earn Accept**: Unify the IR framework to explain all hint types (including non-local hints), not just query-local patches.

#### Meta-Review
- **Reviewer convergence**: Industrialist positive; others skeptical. High applicability but research novelty questioned.
- **Final recommendation**: **PROCEED WITH CAUTION**
- **Next step**: Consider repositioning for **VLDB Industry** track or **EDBT** instead of main conference.
- **Top 3 execution risks**:
  1. **Documentation incompleteness**: IR cannot capture all hint semantics
  2. **Research novelty**: Core contribution feels more like systems engineering than science
  3. **Scope creep**: Handling all edge cases in multi-engine IR balloons effort

---

### Rank 5: PlanPatch (IDEA-01) — **PROCEED WITH CAUTION**

**【Venue Reviewer Simulation - VLDB】**

#### Reviewer 1: Industrialist
- **Tier**: 1
- **Strengths**:
  - Stale-statistics plan failures are a frequent real issue
  - Bounded local re-search is safer to deploy than full re-optimization
  - Typed patch language is interpretable for DBAs
- **Weaknesses**:
  - Easily conflated with existing local re-optimization and incremental plan refinement
  - In-flight latency sensitivity means not all queries afford re-search
- **Verdict**: Weak Accept
- **To earn Accept**: Prove it outperforms existing incremental re-optimization in latency/accuracy tradeoff on 100+ stale-stat query cases.

#### Reviewer 2: Scientist
- **Tier**: 1
- **Strengths**:
  - Clear ablation space: patch type, search neighborhood size, trigger policy
  - Can synthesize pathological stale-stat workloads
- **Weaknesses**:
  - Easy to cherry-pick bad plans; must include long-tail queries
  - If LLM can be replaced by binary classifier, significance plummets
- **Verdict**: Weak Accept
- **To earn Accept**: Blind benchmark on held-out bad-plan detection; show LLM localization strictly beats rule-based heuristics.

#### Reviewer 3: Theorist
- **Tier**: 2
- **Strengths**:
  - "Fragile subtree + bounded counterfactual search" is a clean formulation
  - Typed patch IR is better-structured than freeform re-optimization hints
- **Weaknesses**:
  - Not a paradigm shift; LLM is a plan ranker, not a new optimizer insight
- **Verdict**: Weak Reject
- **To earn Accept**: Show that patch language captures structural signals (e.g., join tree imbalance) that classical local search misses.

#### Meta-Review
- **Reviewer convergence**: Divided. Two on "solid system paper", one on "incremental".
- **Final recommendation**: **PROCEED WITH CAUTION**
- **Differentiator needed**: Must clearly separate from existing local re-optimization; emphasize LLM's structural reasoning over rule heuristics.
- **Top 3 execution risks**:
  1. **Conflation with prior art**: Local re-optimization literature may subsume the contribution
  2. **Weak LLM value**: Simpler classifiers (decision trees, RF) match LLM performance
  3. **Narrow benefit**: Improvements concentrated in stale-stat corner, missing general QO value

---

### Rank 6: Actuator Graph (IDEA-04) — **ABANDON** (marginal; consider CIDR/ICDE instead)

**Venue Scores**: Industrialist=Weak Reject, Scientist=Weak Reject, Theorist=Weak Accept → Avg=4.67/10

**Key issues**:
- **Scope too large**: Knob/index/hint coupling requires managing cross-actuator interactions with no clear safety model
- **Reproducibility concern**: Massive baseline zoo makes experiment validation nearly impossible
- **Industrialist skepticism**: Unified controller is theoretically nice but operationally risky; integration cost likely outpaces benefit

**Recommendation**: Narrow to 2 actuators (e.g., knobs + hints); validate on single engine first; consider CIDR or ICDE venue where high-risk abstractions are better tolerated.

---

### Rank 7: RoleOpt (IDEA-06) — **ABANDON** (high risk; research-track candidate)

**Venue Scores**: Industrialist=Reject, Scientist=Weak Reject, Theorist=Weak Accept → Avg=4.33/10

**Key issues**:
- **Industrialist objection**: Schema evolution is not a current production pain for most users; adoption of learned optimizers is already niche
- **Scientist objection**: Lack of public benchmark; role abstraction makes isolation of contribution hard
- **Theorist approval**: Role-graph abstraction is interesting, but risks being too specialized

**Recommendation**: Pursue in research context (CIDR, grad seminar); insufficient VLDB appetite for schema-evolution-specific learning in current market.

---

### Rank 8: CubeSketch (IDEA-10) — **ABANDON**

**Venue Scores**: Industrialist=Weak Reject, Scientist=Weak Reject, Theorist=Reject → Avg=3.67/10

**Key issues**:
- **Novelty ceiling**: Prior work in index selection and learned indexes already covers OLAP design; adding LLM hierarchy extraction is incremental
- **Scientist concern**: Gap framing vs. learned-index literature is misaligned; hard to isolate prior value
- **Theorist concern**: Layout geometry selection is well-studied; LLM's role feels auxiliary

**Recommendation**: Reframe as data warehouse semantic understanding (different scope) or defer to ICDE.

---

### Rank 9: TopoRepair (IDEA-07) — **ABANDON**

**Venue Scores**: Industrialist=Weak Reject, Scientist=Reject, Theorist=Reject → Avg=3.33/10

**Key issues**:
- **Reproducibility nightmare**: Distributed systems failures are noisy; benchmarking requires integration with live systems
- **Theorist objection**: No new optimization principle; mostly pattern-recognition + trial-and-error repair
- **Industrialist caution**: Safety validation of distributed repairs is complex; rollback and diagnosis are not trivial

**Recommendation**: More suited to **VLDB Industry track** or **SoCC** if you have real systems and incident data. Current formulation is too early for main conference.

---

### Rank 10: SessionStore (IDEA-05) — **ABANDON**

**Venue Scores**: Industrialist=Reject, Scientist=Reject, Theorist=Reject → Avg=3.0/10

**Key issues**:
- **Core-fit problem**: VLDB expects database systems contributions; this reads as a chatbot optimization layer
- **Workload scarcity**: No public multi-turn database dialogue corpus; synthetic workloads will dominate results
- **NLP/systems boundary**: Responsibility split between NLP and DB systems is unclear

**Recommendation**: Better fit for **NLP+DB workshop** or **demo track** than main conference. Reconsider the problem scope if pursuing.

---

## Summary Table: All Ideas Ranked

| Rank | Idea | Venue (Avg) | He Score (normalized) | Strategic | Feasibility | Composite | Recommendation |
|------|------|------------|----------------------|-----------|-------------|-----------|----------------|
| 1 | MotifCast (IDEA-08) | 8.0 | 8.0 | 8.0 | 9.0 | **8.0** | PROCEED |
| 2 | DriftContracts-CE (IDEA-03) | 7.3 | 8.5 | 8.5 | 8.5 | **7.9** | PROCEED |
| 3 | RouterCE (IDEA-09) | 6.0 | 7.0 | 7.0 | 9.0 | **6.9** | CAUTION |
| 4 | HintIR (IDEA-02) | 5.7 | 7.5 | 6.5 | 8.5 | **6.3** | CAUTION |
| 5 | PlanPatch (IDEA-01) | 5.3 | 7.5 | 7.5 | 8.5 | **6.6** | CAUTION |
| 6 | Actuator Graph (IDEA-04) | 4.7 | 8.0 | 8.0 | 8.0 | **6.9** | ABANDON |
| 7 | RoleOpt (IDEA-06) | 4.3 | 8.0 | 8.0 | 7.5 | **6.3** | ABANDON |
| 8 | CubeSketch (IDEA-10) | 3.7 | 7.5 | 7.5 | 8.0 | **5.9** | ABANDON |
| 9 | TopoRepair (IDEA-07) | 3.3 | 8.0 | 8.0 | 8.5 | **6.0** | ABANDON |
| 10 | SessionStore (IDEA-05) | 3.0 | 7.0 | 7.0 | 8.0 | **5.4** | ABANDON |

**Note**: He scores from Phase 2 normalized to 0-10 scale (divide by 2). Strategic and Feasibility estimated from Phase 2 output. Composite = 0.25×Novelty + 0.35×Venue + 0.20×Strategic + 0.20×Feasibility.

---

## Next Steps

### For PROCEED Ideas (Advance to /idea-refine)
- **MotifCast**: Refine system architecture (motif extraction, forecast model, design portfolio pre-computation). Emphasize end-to-end cost model.
- **DriftContracts-CE**: Prepare benchmark dataset release; solidify evaluation protocol.

### For CAUTION Ideas
- **RouterCE**: Run stronger baselines; use ablation to prove LLM vs. simpler routing models.
- **HintIR**: Consider industry track or EDBT repositioning. Strengthen multi-engine validation.
- **PlanPatch**: Differentiate clearly from incremental re-optimization; emphasize LLM localization gains.

### For ABANDON Ideas
- Document lessons for future reference; revisit if scope narrows or if foundational landscape shifts.

---

## Methodology Notes

- **Venue simulation**: 3-reviewer model (Industrialist, Scientist, Theorist) adapted from VLDB reviewer profiles
- **Verdict mapping**: Strong Reject=1, Reject=3, Weak Reject=4, Weak Accept=6, Accept=8, Strong Accept=10
- **Composite formula**: 0.25×Novelty + 0.35×Venue + 0.20×Strategic + 0.20×Feasibility
- **Thresholds**: PROCEED ≥ 7.0, CAUTION 5.0-6.9, ABANDON < 5.0
