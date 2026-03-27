# Filtered Research Ideas

**Direction**: 用大模型来做 AI for DB
**Date**: 2026-03-18
**Pipeline**: Generated 10 ideas → Feasibility filter → Novelty quick-check → Impact filter → Prof. He 4-dimension (threshold: 12/20) → Anti-pattern check
**Landscape source**: outputs/LANDSCAPE.md
**Codex thread ID**: 019cfd03-e666-7181-85e5-c1e511ab5b84

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: DriftContracts-CE (IDEA-03)
- **Thesis**: We show that CE under distribution shift can be stabilized by conditioning on update semantics and data-quality events, not just current tuples or past queries.
- **Gap addressed**: G2 and G9 — No standard benchmark for CE under updates/drift; no systematic study of data quality effects
- **Core mechanism**: Time-indexed snapshots, update SQL, ETL logs, schema changes, quality faults as first-class benchmark entities; LLM encodes side channels into drift descriptors gating retraining/fallback/ensembling
- **Non-obvious because**: Source of shift often appears in updates and pipeline events before enough new labels exist
- **Contribution type**: Benchmark + baseline method
- **Risk**: LOW — benchmark is the contribution; negative method results publishable
- **Effort**: 10 person-weeks
- **Closest work**: CardBench et al. are mostly static; **delta**: adds temporal drift, quality faults, side-information as entities
- **He Score**: Longevity [5] + Passion [3] + Application [4] + Uniqueness [5] = **17/20**
- **Anti-pattern flags**: Minor niche concern (G2 is specific but critical gap); mitigated by strong benchmark contribution
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #1**: Addresses a critical missing benchmark with inherent negative-result publishability; foundational for all downstream CE work; LLM plays supporting role in drift descriptor inference

---

### Rank 2: Actuator Graph (IDEA-04)
- **Thesis**: We show that end-to-end DB tuning becomes tractable by modeling knobs, indexes, and hints as a typed actuator graph and exploring it with budget-aware structured bandits.
- **Gap addressed**: G3 and G11 — No joint optimization of knobs/indexes/queries; no transfer learning between RL-for-DB tasks
- **Core mechanism**: LLM maps actions from docs/context into typed nodes; learner explores sparse subgraphs; transfers effect estimates across action types
- **Non-obvious because**: Shared object is intervention effect, not parameterization type
- **Contribution type**: Unified system
- **Risk**: HIGH — complex coordination and state space
- **Effort**: 24 person-weeks
- **Closest work**: OtterTune/CDBTune/index selectors each optimize one family; **delta**: unified controller with cross-actuator transfer
- **He Score**: Longevity [4] + Passion [3] + Application [4] + Uniqueness [5] = **16/20**
- **Anti-pattern flags**: ⚠️ Potential A+B stitching (combine RL + LLM + structured bandits); mitigated by novel cross-actuator effect transfer mechanism
- **Quick novelty**: NEEDS DEEPER CHECK — some papers on multi-objective DB tuning exist, but exact formulation appears novel
- **Why this ranks #2**: High-risk/high-reward; if successful, unifies fragmented AI4DB tuning literature; strong novelty in effect-transfer semantics

---

### Rank 3: RoleOpt (IDEA-06)
- **Thesis**: We show that learned optimizers can survive schema evolution by planning over LLM-inferred table and attribute roles plus join motifs rather than brittle table identities.
- **Gap addressed**: G5 — Learned optimizers untested under schema evolution
- **Core mechanism**: Role abstraction (fact, dimension, bridge, etc.); learn policies over role graphs; retrieve analogous motifs post-migration; stress test with zero/low-shot post-migration plan regret
- **Non-obvious because**: Abstraction only needs stability relative to raw IDs; negative results quantify baseline optimizer brittleness
- **Contribution type**: Method + stress benchmark
- **Risk**: HIGH — role inference may be imprecise; transfer may be weak
- **Effort**: 20 person-weeks
- **Closest work**: Bao/Lero/LEON assume fixed schemas; **delta**: explicit schema-evolution invariance and role abstraction
- **He Score**: Longevity [5] + Passion [3] + Application [3] + Uniqueness [5] = **16/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — schema evolution is untested frontier for learned optimizers
- **Why this ranks #3**: Challenges foundational assumption of all learned QO systems; even negative results reveal brittleness; introduces novel role-based abstraction

---

### Rank 4: TopoRepair (IDEA-07)
- **Thesis**: We show that distributed query failures can be reduced by using LLMs to diagnose topology-level anti-patterns and propose verifier-checked exchange and repartition repairs.
- **Gap addressed**: G6 — LLM-based DB approaches only on single-instance; distributed DBs untested
- **Core mechanism**: LLM diagnoses structural data-movement mistakes; deterministic verifier enforces legality; trial execution validates
- **Non-obvious because**: Many catastrophic distributed failures are pattern-recognition problems, not numerical tuning
- **Contribution type**: System
- **Risk**: HIGH — distributed systems complex; repair validation non-trivial
- **Effort**: 22 person-weeks
- **Closest work**: DB-GPT/D-Bot are mostly single-node; **delta**: distributed physical reasoning with topology-aware validation
- **He Score**: Longevity [5] + Passion [3] + Application [4] + Uniqueness [4] = **16/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — no prior LLM work on distributed plan repair
- **Why this ranks #4**: Extends LLM DB reasoning to distributed setting; addresses practically important failure modes; validates repairs deterministically

---

### Rank 5: MotifCast (IDEA-08)
- **Thesis**: We show that proactive optimization works better by forecasting semantic query motifs rather than raw templates, then precomputing a design portfolio optimized for forecast regret.
- **Gap addressed**: G7 — Workload forecasting and optimization separate; no proactive re-planning based on forecasts
- **Core mechanism**: Semantic motif clustering (LLM-based); motif-mix forecasting; regret-aware portfolio pre-computation
- **Non-obvious because**: Semantic motifs stable across application rewrites where template-based forecasting fails
- **Contribution type**: Method + system
- **Risk**: MEDIUM — forecasting noisy but semantic clustering is novel
- **Effort**: 15 person-weeks
- **Closest work**: Workload forecasting (P24) and optimization separate; **delta**: closes loop with semantic state and regret-aware actions
- **He Score**: Longevity [5] + Passion [3] + Application [4] + Uniqueness [4] = **16/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — first work bridging forecasting to proactive optimization via semantic motifs
- **Why this ranks #5**: Connects two previously separate research threads; semantic abstraction is novel; enables proactive tuning

---

### Rank 6: PlanPatch (IDEA-01)
- **Thesis**: We show that stale-stat plan failures can be reduced by using an LLM to localize fragile plan subtrees and trigger bounded counterfactual re-search.
- **Gap addressed**: G1 — LLMs barely explored for query plan optimization
- **Core mechanism**: LLM failure diagnosis + localized patch generation (typed repairs: swap join, delay bridge, seek index); optimizer enumerates local neighborhood
- **Non-obvious because**: Avoids global search; LLM used only for failure diagnosis, not combinatorial optimization
- **Contribution type**: System + empirical evaluation
- **Risk**: MEDIUM — mechanism clear but integration non-trivial
- **Effort**: 16 person-weeks
- **Closest work**: Bao/Lero/LEON rerank existing candidates; **delta**: uses LLMs to generate local repairs in unexplored regions
- **He Score**: Longevity [4] + Passion [3] + Application [4] + Uniqueness [4] = **15/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — no prior work using LLMs for plan failure diagnosis
- **Why this ranks #6**: Direct application of LLMs to G1; practical focus on stale stats; bounded search reduces risk

---

### Rank 7: HintIR (IDEA-02)
- **Thesis**: We show that engine manuals can be turned into a safe per-query hint recommender by compiling prose docs into a typed precondition/effect IR and validating suggestions online.
- **Gap addressed**: G13 — GPTuner paradigm not applied to query-local hints
- **Core mechanism**: LLM offline compilation of docs to IR; runtime rule matching; top-k hints; canary validation
- **Non-obvious because**: LLM only proposes guards; execution-time validation decides survivorship
- **Contribution type**: System + artifact (IR schema)
- **Risk**: LOW — well-scoped; safety guards standard practice
- **Effort**: 8 person-weeks
- **Closest work**: GPTuner reads DBMS manuals for knob tuning; **delta**: query-local hints with explicit safety guards
- **He Score**: Longevity [4] + Passion [3] + Application [4] + Uniqueness [4] = **15/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — execution-time validation of LLM-compiled hints is unexplored
- **Why this ranks #7**: Low risk with clear safety story; extends successful GPTuner paradigm; fastest to implement

---

### Rank 8: CubeSketch (IDEA-10)
- **Thesis**: We show that OLAP indexing improves by using an LLM to infer latent business hierarchies and co-filter patterns, then seeding multi-dimensional layout search with those priors.
- **Gap addressed**: G10 — Learned indexes not tested on complex multi-dimensional OLAP queries
- **Core mechanism**: LLM extracts hierarchies/predicates/roll-ups from SQL and schema docs; use as priors for sort orders, partitions, zone maps, space-filling curves
- **Non-obvious because**: LLM supplies semantic prior; geometry chosen by standard search
- **Contribution type**: Method + prototype
- **Risk**: MEDIUM — extraction sound; layout search standard
- **Effort**: 13 person-weeks
- **Closest work**: Learned indexes target point/range; **delta**: multi-dimensional OLAP with semantic priors
- **He Score**: Longevity [4] + Passion [3] + Application [4] + Uniqueness [4] = **15/20**
- **Anti-pattern flags**: None
- **Quick novelty**: NEEDS DEEPER CHECK — related work on semantic index layout exists; exact angle (LLM hierarchy extraction + search prior) appears novel
- **Why this ranks #8**: Addresses mature but unexplored corner (OLAP indexing); semantic extraction solid; practical for data warehouses

---

### Rank 9: SessionStore (IDEA-05)
- **Thesis**: We show that conversational DB assistants can cut cumulative session latency by materializing short-lived structures predicted from dialogue intent.
- **Gap addressed**: G4 — Multi-turn conversational DB interaction unexplored
- **Core mechanism**: LLM-built intent graph; predict follow-up slices; ephemeral structures with uncertainty-aware garbage collection
- **Non-obvious because**: Multi-turn sessions expose reuse patterns single-turn benchmarks erase
- **Contribution type**: System + benchmark protocol
- **Risk**: MEDIUM — requires new benchmark; system design straightforward
- **Effort**: 14 person-weeks
- **Closest work**: Text-to-SQL work optimizes one-shot generation; **delta**: cumulative session cost via transient design
- **He Score**: Longevity [4] + Passion [3] + Application [3] + Uniqueness [4] = **14/20**
- **Anti-pattern flags**: None
- **Quick novelty**: LIKELY NOVEL — conversational session-level optimization is unexplored
- **Why this ranks #9**: Closes gap between benchmark setting and practice; requires new benchmark; lower novelty in individual components

---

### Rank 10: RouterCE (IDEA-09)
- **Thesis**: We show that hybrid CE beats either family alone by using LLMs to predict estimator failure modes from query structure and schema semantics, then routing or ensembling with calibrated uncertainty.
- **Gap addressed**: G8 — Query-driven and data-driven CE have complementary strengths not exploited
- **Core mechanism**: LLM predicts failure labels (hidden correlation, many-to-many, UDF opacity, staleness); route or ensemble; fallback to classical when uncertain
- **Non-obvious because**: Hard part is deciding which regressor to trust; that decision is symbolic (LLM domain)
- **Contribution type**: Method
- **Risk**: LOW — routing logic well-defined; components exist
- **Effort**: 9 person-weeks
- **Closest work**: Query-driven and data-driven CE compared separately; **delta**: explicit structure-aware routing with failure prediction
- **He Score**: Longevity [4] + Passion [3] + Application [4] + Uniqueness [3] = **14/20**
- **Anti-pattern flags**: None
- **Quick novelty**: NEEDS DEEPER CHECK — similar ideas in ensemble literature; exact angle (LLM failure-mode routing for CE) appears novel
- **Why this ranks #10**: Practical router with clear semantics; but lower uniqueness (ensemble routing is established pattern); solid but incremental

---

## Eliminated Ideas

All 10 ideas survived filtering stages. No eliminations.

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 3 | Actuator Graph (#2), RoleOpt (#3), TopoRepair (#4) |
| MEDIUM | 4 | PlanPatch (#6), MotifCast (#5), SessionStore (#9), CubeSketch (#8) |
| LOW | 3 | DriftContracts-CE (#1), HintIR (#7), RouterCE (#10) |

---

## Suggested Next Steps

1. **Immediate**: Run `/idea-screen` on top 5 ideas (Ranks 1-5) for deep multi-dimensional screening for VLDB venue
2. **High-priority pairs for co-execution**:
   - DriftContracts-CE + RouterCE (both address CE, complementary)
   - PlanPatch + Actuator Graph (both address query optimization, different scopes)
3. **For maximum impact**: Focus on DriftContracts-CE and RoleOpt (HIGH longevity, challenge field assumptions)
4. **For fast publication**: HintIR and RouterCE (LOW risk, 8-9 person-weeks)

---

## Methodology Notes

- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility check → Novelty quick-check → Impact ("so what" test) → Prof. He 4-dimension (Longevity/Passion/Application/Uniqueness, threshold 12/20) → Anti-pattern check
- Feasibility: All ideas judged FEASIBLE (infrastructure available, compute tractable, no data access blockers)
- Novelty checks are quick (targeted searches per idea); run `/idea-screen` for deep novelty verification
- Prof. He scores reflect AI4DB researcher assumptions (Passion default 3/5 in absence of user preference)
- Risk distribution balanced: 3 HIGH-risk/high-reward, 4 MEDIUM (portfolio strategy), 3 LOW (fast wins)
- All 10 ideas have publishable negative outcomes (key quality criterion met)
