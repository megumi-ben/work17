# Generated Research Ideas (Raw)

**Direction**: 用大模型来做 AI for DB
**Date**: 2026-03-18
**Model**: gpt-5.4 (xhigh reasoning)
**Landscape source**: outputs/LANDSCAPE.md
**Ideas generated**: 10
**Codex thread ID**: 019cfd03-e666-7181-85e5-c1e511ab5b84

---

## IDEA-01: PlanPatch: Counterfactual LLM Plan Critic

- **Thesis**: We show that stale-stat plan failures can be reduced by using an LLM to localize fragile plan subtrees and trigger bounded counterfactual re-search rather than end-to-end plan generation.
- **Gap addressed**: G1 — LLMs not used for query plan optimization
- **Core mechanism**: Prompt on chosen plan, rejected candidates, predicates, schema comments, and tuple samples; LLM emits typed patches like `swap join order`, `delay bridge join`, `seek covering index`; optimizer enumerates only local neighborhood; evaluate plan regret and p95 runtime on JOB/TPC-DS under injected stat staleness.
- **Non-obvious because**: Skeptic's objection: LLMs are bad at combinatorial search. Rebuttal: This avoids global search entirely and uses LLM only for failure diagnosis.
- **Contribution type**: System + empirical evaluation
- **Risk**: MEDIUM — requires integration with query planner but mechanism is clear
- **Effort**: 16 person-weeks
- **Closest work**: Bao/Lero/LEON rerank existing candidates; **delta**: uses LLMs to generate local repairs in regions optimizer never searched

---

## IDEA-02: HintIR: Typed Documentation-to-Hint Compilation

- **Thesis**: We show that engine manuals can be turned into a safe per-query hint recommender by compiling prose docs into a typed precondition/effect IR and validating suggestions online.
- **Gap addressed**: G13 (extends to G1) — GPTuner reads docs for knob tuning, but paradigm not applied to query-local hints
- **Core mechanism**: Use LLM offline to compile hint documentation into structured rules; match current plans and telemetry to those rules at runtime; issue top-k hints and keep only hints passing canary execution; evaluate invalid-hint rate, runtime gain, canary cost on MySQL/PostgreSQL with `pg_hint_plan`.
- **Non-obvious because**: Skeptic's objection: Vendor docs are vague and inconsistent. Rebuttal: LLM only used to propose guards; execution-time validation decides what survives.
- **Contribution type**: System + artifact (IR schema)
- **Risk**: LOW — docstring compilation is well-scoped and safe guards are standard
- **Effort**: 8 person-weeks
- **Closest work**: GPTuner reads DBMS manuals for global knob tuning; **delta**: compiles docs into query-local physical advice with explicit safety guards and canary validation

---

## IDEA-03: DriftContracts-CE: Continual CE with Update and Quality Side-Information

- **Thesis**: We show that CE under distribution shift can be stabilized by conditioning on update semantics and data-quality events, not just current tuples or past queries.
- **Gap addressed**: G2 (extends to G9) — No benchmark for CE under updates/drift; no systematic study of how data quality affects CE
- **Core mechanism**: Build benchmark with time-indexed snapshots, update SQL, ETL logs, schema changes, and controlled quality faults; LLM encodes side channels into drift descriptors that gate retraining, fallback, or ensembling; evaluate q-error and plan-ranking inversion over time.
- **Non-obvious because**: Skeptic's objection: CE should depend on tuples, not text logs. Rebuttal: Source of shift often appears in updates and pipeline events before enough new labels exist.
- **Contribution type**: Benchmark + baseline method
- **Risk**: LOW — benchmark is the contribution; even negative method results are publishable
- **Effort**: 10 person-weeks
- **Closest work**: Existing CE benchmarks are mostly static (CardBench, etc.); **delta**: adds temporal drift, quality faults, update semantics, side-information as first-class entities

---

## IDEA-04: Actuator Graph: One Controller for Knobs, Indexes, and Hints

- **Thesis**: We show that end-to-end DB tuning becomes tractable by modeling knobs, indexes, and hints as a typed actuator graph and exploring it with budget-aware structured bandits.
- **Gap addressed**: G3 (extends to G11) — Knob tuning, index selection, and query optimization studied independently; different RL formulations for knob vs index not unified
- **Core mechanism**: LLM maps actions from docs and workload context into nodes with compatibility, rollback cost, expected scope; learner explores sparse subgraphs rather than full mixed action space; transfers effect estimates across action types; evaluate throughput gain per intervention budget.
- **Non-obvious because**: Skeptic's objection: Continuous knobs and discrete indexes are too different for one controller. Rebuttal: Shared object is not parameterization but intervention effect on workload behavior.
- **Contribution type**: Unified system
- **Risk**: HIGH — requires significant coordination logic and complex state space
- **Effort**: 24 person-weeks
- **Closest work**: OtterTune/CDBTune/LLMTune and index selectors each optimize one actuator family; **delta**: single structured controller with cross-actuator transfer and effect estimation sharing

---

## IDEA-05: SessionStore: Dialog-Resident Physical Design for Multi-turn Text-to-SQL

- **Thesis**: We show that conversational DB assistants can cut cumulative session latency by materializing short-lived structures predicted from dialogue intent rather than optimizing each turn independently.
- **Gap addressed**: G4 — Text-to-SQL benchmarks test single-turn; multi-turn conversational DB interaction unexplored
- **Core mechanism**: Maintain LLM-built intent graph over session; predict likely follow-up slices and aggregations; selectively create ephemeral indexes, temp tables, or materialized views with uncertainty-aware garbage collection; evaluate cumulative session latency and build/drop overhead on dialogue workloads derived from Spider/BIRD.
- **Non-obvious because**: Skeptic's objection: Conversation history helps semantics, not systems. Rebuttal: Multi-turn sessions expose reuse patterns that single-turn benchmarks erase.
- **Contribution type**: System + benchmark protocol
- **Risk**: MEDIUM — requires new benchmark but system design is straightforward
- **Effort**: 14 person-weeks
- **Closest work**: Text-to-SQL work optimizes one-shot SQL generation (DINSQL, DTS-SQL, MAC-SQL); **delta**: optimizes cumulative session cost via transient physical design

---

## IDEA-06: RoleOpt: Schema-Invariant Learned Optimization via Semantic Role Abstraction

- **Thesis**: We show that learned optimizers can survive schema evolution by planning over LLM-inferred table and attribute roles plus join motifs rather than brittle table identities.
- **Gap addressed**: G5 — Learned optimizers assume fixed schema; none tested under schema evolution
- **Core mechanism**: Map schema elements to coarse roles like fact, dimension, bridge, history, lookup; learn optimization policies over role graphs; retrieve analogous motifs after schema edits; evaluate zero-shot and low-shot post-migration plan regret on migration stress tests.
- **Non-obvious because**: Skeptic's objection: Role labels are noisy and subjective. Rebuttal: Abstraction only needs to be more stable than raw IDs; negative result directly quantifies how badly current learned optimizers break under evolution.
- **Contribution type**: Method + stress benchmark
- **Risk**: HIGH — role inference may be imprecise; post-migration transfer may be weak
- **Effort**: 20 person-weeks
- **Closest work**: Bao/Lero/LEON assume fixed schemas; **delta**: explicitly targets invariance to schema edits and introduces role abstraction

---

## IDEA-07: TopoRepair: LLM-Guided Distributed Plan Repair

- **Thesis**: We show that distributed query failures can be reduced by using LLMs to diagnose topology-level anti-patterns and propose verifier-checked exchange and repartition repairs.
- **Gap addressed**: G6 — LLM-based DB approaches work only on single-instance; distributed DBs untested
- **Core mechanism**: Prompt on distributed physical plan, partitioning metadata, network telemetry, skew counters; LLM emits structured repair script; deterministic checker enforces legality before trial execution; evaluate p99 latency, network bytes, skew on Trino/Spark SQL/Cockroach-style deployments.
- **Non-obvious because**: Skeptic's objection: Distributed performance is too numerical for language models. Rebuttal: Many catastrophic failures are structural data-movement mistakes, which are pattern-recognition problems.
- **Contribution type**: System
- **Risk**: HIGH — distributed systems are complex; repair validation is non-trivial
- **Effort**: 22 person-weeks
- **Closest work**: LLM-based DB agents are mostly single-node admins (DB-GPT, D-Bot); **delta**: targets distributed physical reasoning with topology-aware validation

---

## IDEA-08: MotifCast: Forecast-Conditioned Optimization over Semantic Workload States

- **Thesis**: We show that proactive optimization works better by forecasting semantic query motifs rather than raw templates, then precomputing a small design portfolio optimized for forecast regret.
- **Gap addressed**: G7 — Workload forecasting and learned optimization are separate; no proactive re-planning based on forecasts
- **Core mechanism**: Use LLM to cluster SQL logs into semantic motifs robust to template drift; forecast next-window motif mix; pre-build best index/hint/materialization portfolio for forecast distribution rather than point estimate; evaluate regret versus reactive tuning and oracle foresight.
- **Non-obvious because**: Skeptic's objection: Operator histograms should already be enough. Rebuttal: Semantic motifs remain stable across application rewrites and literal churn where template-based forecasting fails.
- **Contribution type**: Method + system
- **Risk**: MEDIUM — forecasting can be noisy but semantic clustering is the key novelty
- **Effort**: 15 person-weeks
- **Closest work**: Workload forecasting (P24) and optimization are usually separate; **delta**: closes the loop with semantic state and regret-aware action selection

---

## IDEA-09: RouterCE: Failure-Mode Routing between Query-Driven and Data-Driven CE

- **Thesis**: We show that hybrid CE beats either family alone by using LLMs to predict estimator failure modes from query structure and schema semantics, then route or ensemble with calibrated uncertainty.
- **Gap addressed**: G8 — Query-driven and data-driven CE have complementary strengths not exploited
- **Core mechanism**: Predict labels like hidden correlation, many-to-many explosion, UDF opacity, or update staleness from SQL, constraints, sample stats; choose CE expert or weighted ensemble with fallback to classical estimators when uncertainty spikes; evaluate routing accuracy, q-error, calibration under drift.
- **Non-obvious because**: Skeptic's objection: CE is numeric regression; add better regressors, not an LLM. Rebuttal: Hard part is deciding which regressor to trust, and that decision is mostly symbolic.
- **Contribution type**: Method
- **Risk**: LOW — routing logic is well-defined; component models already exist
- **Effort**: 9 person-weeks
- **Closest work**: Query-driven and data-driven CE compared but rarely combined with explicit structure-aware routing; **delta**: uses LLMs for failure prediction, not cardinality prediction itself

---

## IDEA-10: CubeSketch: LLM-Guided Multi-Dimensional Access Path Synthesis for OLAP

- **Thesis**: We show that OLAP indexing improves by using an LLM to infer latent business hierarchies and co-filter patterns, then seeding multi-dimensional layout search with those priors.
- **Gap addressed**: G10 — Learned indexes tested on key-value/range but not complex multi-dimensional OLAP queries
- **Core mechanism**: Parse workload SQL and schema docs to extract candidate slicing hierarchies, correlated predicate groups, roll-up paths; use those as priors for composite sort orders, partitions, zone maps, or space-filling curves; evaluate scan bytes, build cost, latency on star/snowflake OLAP workloads.
- **Non-obvious because**: Skeptic's objection: LLMs cannot reason about geometric index layouts. Rebuttal: Geometry chosen by search; LLM supplies semantic prior about how analysts navigate dimensions.
- **Contribution type**: Method + prototype
- **Risk**: MEDIUM — semantic extraction is sound; layout search is standard
- **Effort**: 13 person-weeks
- **Closest work**: Learned indexes and index selection mostly target point/range; **delta**: targets multi-dimensional OLAP with semantic workload priors
