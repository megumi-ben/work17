# Screening Results: Ranked Ideas for VLDB

**Direction**: 用大模型来做 AI for DB
**Venue**: VLDB (International Conference on Very Large Data Bases)
**Date**: 2026-03-18
**Ideas screened**: 10
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

---

## Rankings

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | **Composite** | Recommendation |
|------|------|---------|-------|-----------|-------------|----------|--|
| 1 | MotifCast | 8.0 | 8.0 | 8.0 | 9.0 | **8.0** | **PROCEED** |
| 2 | DriftContracts-CE | 8.5 | 7.3 | 8.5 | 8.5 | **7.9** | **PROCEED** |
| 3 | PlanPatch | 7.5 | 5.3 | 7.5 | 8.5 | **6.6** | **CAUTION** |
| 4 | RouterCE | 7.0 | 6.0 | 7.0 | 9.0 | **6.9** | **CAUTION** |
| 5 | HintIR | 7.5 | 5.7 | 6.5 | 8.5 | **6.3** | **CAUTION** |
| 6 | Actuator Graph | 8.0 | 4.7 | 8.0 | 8.0 | **6.9** | **ABANDON** |
| 7 | RoleOpt | 8.0 | 4.3 | 8.0 | 7.5 | **6.3** | **ABANDON** |
| 8 | TopoRepair | 8.0 | 3.3 | 8.0 | 8.5 | **6.0** | **ABANDON** |
| 9 | CubeSketch | 7.5 | 3.7 | 7.5 | 8.0 | **5.9** | **ABANDON** |
| 10 | SessionStore | 7.0 | 3.0 | 7.0 | 8.0 | **5.4** | **ABANDON** |

---

## Detailed Per-Idea Summaries

### 🟢 RANK 1: MotifCast (IDEA-08) — PROCEED

**Thesis**: Forecast semantic query motifs rather than templates; pre-compute design portfolio optimized for forecast distribution

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Accept — Workload forecast driving design is real DBA problem; motif > template; portfolio pre-comp aligns with practice
- **Reviewer 2** (Scientist): Accept — Clear baseline, regret metric, can do complete ablation
- **Reviewer 3** (Theorist): Accept — Motif abstraction provides conceptual upgrade; regret-aware action selection is cleaner than ad-hoc

**Module C - Strategic Fit** (He: 16/20):
- Longevity: 5/10 (workload forecasting is fundamental)
- Roadmap Viability: 4/10 (can extend to multi-instance, cross-domain forecasting)
- Application Grounding: 4/10 (direct industry use for database design)
- Execution Uniqueness: 4/10 (requires workload domain understanding)
- Iteration Readiness: 4/10 (can prototype on production traces)

**Top Risk**: Redesign cost (infrastructure migration, validation) exceeds query gains; mitigated if you show end-to-end TCO.

**Action**: Move directly to `/idea-refine` for deep development.

---

### 🟢 RANK 2: DriftContracts-CE (IDEA-03) — PROCEED

**Thesis**: CE under drift stabilized by conditioning on update semantics, ETL events, and data quality signals as first-class entities

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Accept — CE failure under drift is real pain; benchmark with ETL/quality/schema is systems-aware; fallback loop is sound
- **Reviewer 2** (Scientist): Accept — Cleanly separates benchmark and method; q-error under drift is principled; ablation-friendly
- **Reviewer 3** (Theorist): Weak Accept — "Conditioning on side-channels" is reasonable; descriptor might reveal failure modes; but may just be feature engineering

**Module C - Strategic Fit** (He: 17/20):
- Longevity: 5/10 (distribution shift is persistent)
- Roadmap Viability: 4/10 (can extend to multi-engine, online adaptation)
- Application Grounding: 4/10 (production cardinality is critical)
- Execution Uniqueness: 5/10 (access to realistic drift data is competitive advantage)
- Iteration Readiness: 3/10 (requires benchmark construction & validation time)

**Top Risk**: If method innovation weak vs. benchmark novelty, reframe as benchmark contribution (still publishable but different positioning).

**Action**: `/idea-refine` with emphasis on benchmark release and open-source evaluation stack.

---

### 🟡 RANK 3: PlanPatch (IDEA-01) — PROCEED WITH CAUTION

**Thesis**: LLM localizes fragile query plan subtrees; triggers bounded counterfactual re-search in local plan neighborhood

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Weak Accept — Stale-stat failures are real; bounded local search is safe; but conflated with existing re-opt?
- **Reviewer 2** (Scientist): Weak Accept — Clear ablation; can synthesize bad-plan scenarios; risk: cherry-pick or LLM replaced by simpler classifier
- **Reviewer 3** (Theorist): Weak Reject — "Fragile tree + counterfactual" is clean but not paradigm shift; LLM is mostly a ranker

**Module C - Strategic Fit** (He: 15/20):
- Longevity: 4/10 (stale statistics is fundamental but often addressed by refresh)
- Roadmap Viability: 3/10 (hard to extend without full reoptimizer rethink)
- Application Grounding: 4/10 (addresses real DBA pain but narrow scope)
- Execution Uniqueness: 4/10 (LLM reasoning ability is somewhat unique)
- Iteration Readiness: 4/10 (requires query benchmark + optimizer integration)

**Key Requirement**: Prove it beats incremental re-optimization; show LLM strictly outperforms rule heuristics.

**Action**: Before refining, strengthen via new baseline comparisons (vs. existing local re-opt, vs. binary classifier).

---

### 🟡 RANK 4: RouterCE (IDEA-09) — PROCEED WITH CAUTION

**Thesis**: Route/ensemble CE methods by predicting estimator failure modes from query structure; calibrate with uncertainty

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Accept — Surgical routing avoids risky full replacement; uncertainty fallback is production-safe
- **Reviewer 2** (Scientist): Weak Accept — Routing accuracy/calibration/OOD robustness all measurable; but simpler models might match LLM
- **Reviewer 3** (Theorist): Weak Reject — Mixture-of-experts selection is not novel; failure-mode taxonomy is engineering, not principle

**Module C - Strategic Fit** (He: 14/20):
- Longevity: 4/10 (CE failures are endemic)
- Roadmap Viability: 4/10 (can extend to hint recommendation, knob tuning)
- Application Grounding: 4/10 (cardinality is critical path)
- Execution Uniqueness: 3/10 (routing logic is general; LLM is one option)
- Iteration Readiness: 4/10 (need labeled failure data)

**Key Requirement**: Ablation must show LLM router >> simpler models; formalize failure-mode taxonomy as transferable.

**Action**: `/idea-refine` with strong baseline comparisons; consider fallback positioning for ICDE/EDBT if VLDB score remains marginal.

---

### 🟡 RANK 5: HintIR (IDEA-02) — PROCEED WITH CAUTION

**Thesis**: Compile engine manuals into typed precondition/effect IR; recommend hints online with execution-time validation

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Accept — Solves "unexecutable manual" problem directly; IR + validation is proven safe pattern
- **Reviewer 2** (Scientist): Weak Accept — Metrics (hit rate, gain, safety) well-defined; IR completeness is hard to prove; need vs. rule-mining baseline
- **Reviewer 3** (Theorist): Reject — Thin innovation: knowledge extraction + rule execution; no new optimization principle

**Module C - Strategic Fit** (He: 15/20):
- Longevity: 4/10 (hints are forever)
- Roadmap Viability: 3/10 (hard to extend without rethinking hint semantics)
- Application Grounding: 4/10 (direct DBA tool; useful but narrow)
- Execution Uniqueness: 4/10 (IR is reusable; LLM extraction is one path)
- Iteration Readiness: 5/10 (fast prototyping; documentation is available)

**Alternative Venue**: VLDB Industry track or EDBT (lower novelty threshold, higher applicability threshold).

**Action**: Before refining, clarify whether to pursue main conference (strengthen novelty) or industry track (lead with applicability).

---

### 🔴 RANK 6: Actuator Graph (IDEA-04) — ABANDON (marginal; consider CIDR/ICDE)

**Thesis**: Model knobs, indexes, hints as typed actuator graph; explore with budget-aware structured bandits; transfer effect estimates across action types

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Weak Reject — Unified controller is theoretically nice but operationally risky; scope too large; safety model unclear
- **Reviewer 2** (Scientist): Weak Reject — Massive baseline zoo; reproducibility nightmare; experiment validation nearly impossible
- **Reviewer 3** (Theorist): Weak Accept — Typed graph + structured bandit is relatively novel; but graph may just be search space encoding

**Composite**: 6.9/10 ⟹ Marginal (below PROCEED threshold)

**Feedback**: Narrow scope (2 actuators instead of 3); validate on single engine first; risk/reward unclear for VLDB's industrial attendees.

**Action**: **Do not refine for VLDB main.** Consider CIDR, research-oriented workshop, or internal technical report.

---

### 🔴 RANK 7: RoleOpt (IDEA-06) — ABANDON

**Thesis**: Learned optimizers survive schema evolution via LLM-inferred role abstraction (fact, dimension, bridge) and join-motif retrieval

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Reject — Schema evolution is niche problem; learned optimizer adoption is already weak
- **Reviewer 2** (Scientist): Weak Reject — No public benchmark; role abstraction makes isolating contribution hard
- **Reviewer 3** (Theorist): Weak Accept — Role-graph abstraction is interesting; but may be warehouse-specific

**Composite**: 6.3/10 ⟹ Below threshold

**Feedback**: High risk; low production motivation. Better suited for research-focused venue (CIDR).

**Action**: **Do not refine for VLDB main.** Pursue in academic research context or defer.

---

### 🔴 RANK 8: TopoRepair (IDEA-07) — ABANDON

**Thesis**: LLM diagnoses distributed plan topology anti-patterns; proposes verified exchange/repartition repairs

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Weak Reject — Safety validation of distributed repairs is complex; needs real-system maturity
- **Reviewer 2** (Scientist): Reject — Reproducibility nightmare; failures are noisy; needs live system integration for credible benchmarking
- **Reviewer 3** (Theorist): Reject — No new optimization principle; mostly pattern-recognition + trial execution

**Composite**: 6.0/10 ⟹ Below threshold

**Feedback**: Requires production-grade systems and incident corpus. Better for VLDB Industry track or SoCC.

**Action**: **Do not refine for VLDB main.** Pursue only if you have access to real distributed DB system + incident data.

---

### 🔴 RANK 9: CubeSketch (IDEA-10) — ABANDON

**Thesis**: Infer latent business hierarchies from SQL/schema; seed multi-dimensional layout search with semantic priors

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Weak Reject — OLAP design is niche; learned index adoption is spotty; hierarchy inference overhead vs. gain unclear
- **Reviewer 2** (Scientist): Weak Reject — Gap framing vs. learned-index literature misaligned; hard to isolate prior contribution
- **Reviewer 3** (Theorist): Reject — Layout geometry is well-studied; LLM role is auxiliary

**Composite**: 5.9/10 ⟹ Below threshold

**Feedback**: Novelty is incremental; market for learned OLAP indexes remains small.

**Action**: **Do not refine for VLDB main.** Consider ICDE or defer until OLAP ML becomes mainstream.

---

### 🔴 RANK 10: SessionStore (IDEA-05) — ABANDON

**Thesis**: Dialog-resident transient physical structures (ephemeral indexes, temp tables, MVs) predicted from conversation intent

**Venue Simulation - VLDB**:
- **Reviewer 1** (Industrialist): Reject — Not a database systems problem; more like chatbot optimization layer
- **Reviewer 2** (Scientist): Reject — No real multi-turn database corpus; synthetic workloads will dominate results
- **Reviewer 3** (Theorist): Reject — Not core systems contribution; NLP/DB responsibility split is unclear

**Composite**: 5.4/10 ⟹ Below threshold

**Feedback**: Poor core-fit for VLDB. Better for NLP+DB workshop or demo track.

**Action**: **Do not refine for VLDB main.** Consider repositioning or venue shift.

---

## Summary Decisions

### 🟢 Definite Proceed (2 ideas)
- **MotifCast**: High marks across all dimensions; clear research narrative; strong engineering path.
- **DriftContracts-CE**: Strong benchmark + method combo; clear gaps in field; one reviewer minor concern (theory depth).

### 🟡 Conditional Proceed (3 ideas)
- **PlanPatch**: Industrialist + Scientist support; Theorist skepticism; needs differentiation from prior local re-opt.
- **RouterCE**: Industrialist + Scientist support; Theorist wants deeper principle; doable if you nail ablation and taxonomy.
- **HintIR**: Industrialist + Scientist support; Theorist wants novelty; strong applicability but thin research innovation.

### 🔴 Do Not Pursue for VLDB Main (5 ideas)
- **Actuator Graph**, **RoleOpt**, **TopoRepair**, **CubeSketch**, **SessionStore**: All below comfort threshold for VLDB acceptance. More suited to workshops, industry track, or alternative venues (CIDR, ICDE, SoCC).

---

## Recommended Next Action

**For refinement**: Select MotifCast and DriftContracts-CE for Phase 4 (`/idea-refine`).

**For contingency**: If refinement reveals blocker for either, consider fast-tracking PlanPatch or RouterCE as backups (require additional baseline strengthening).

**For deprioritization**: Archive other 5 ideas with notes for future landscape shifts; revisit only if new motivations emerge (e.g., real production adoption of learned DB systems).
