# Research Proposal: MotifCast — Proactive DB Optimization via Semantic Workload Forecasting

## Problem Anchor

**Bottom-line problem**: Database workloads change over time, but physical design optimization is reactive, not proactive. When workload shifts, queries run slow first, then the system redesigns at high cost. This cumulative regret (slow period + redesign) is unacceptable.

**Must-solve bottleneck**: Workload forecasting today predicts query template counts, not resource patterns. Template predictions are brittle under application rewrites and data distribution changes. System cannot proactively prepare for the upcoming workload; it only reacts after degradation.

**Non-goals**: Not replacing reactive optimization; not predicting per-query arrival times; not handling adversarial shifts.

**Constraints**: Standard database engines (no kernel modification); no manual workload spec; redesign cost < 20% of query speedup.

**Success condition**: On real production traces, MotifCast cuts cumulative query cost (slow period + redesign + post-design queries) by 30-50% vs. reactive tuning.

---

## Skeleton

**State A → State B**:
- A: Template-based forecasting; reactive tuning.
- B: Semantic motif forecasting; proactive design portfolio staging.

**Skeleton Path** (5 steps, non-skippable):
1. Show why template forecasting fails under drift
2. Formalize semantic motif as stable abstraction
3. Show how to cluster & forecast motifs
4. Design portfolio selection from forecasted motif mix
5. Empirical validation on production traces

---

## Technical Gap

### Current Failure Point

Existing workload-aware database advisors (e.g., UPD, COMET) use query templates or operator histograms for forecasting:

```
Past workload (SQL logs) → Extract templates → Forecast template counts → Recommend indexes based on template frequency
```

This breaks when:
- **Application rewrites** change the SQL text without changing the underlying intent (e.g., `SELECT * FROM t WHERE x > 5` → `SELECT * FROM t WHERE x > ? ` with different parameter values)
- **Data distribution drift** changes which queries are expensive (e.g., same template, but date predicate now filters 1% instead of 50%)
- **Semantic invariants are lost** (e.g., "this workload is OLAP-heavy" becomes "this workload is OLTP-heavy" without template changes)

### Why Naive Fixes Don't Work

1. **Bigger history**: Longer look-back windows don't help if the fundamental pattern is semantic, not syntactic.
2. **More models**: Stacking more time-series models on template sequences still misses the motif-level abstraction.
3. **Parameter sensitivity**: Forecasting query parameter ranges (e.g., date predicates) is exponentially complex for large parameter spaces.

### Smallest Adequate Intervention

Replace template-level forecasting with **semantic motif** forecasting:

1. **Define motif** = high-level query signature invariant to syntactic rewrites and parameter values. Example: "SELECT * FROM t JOIN u ON t.id = u.t_id WHERE t.date > ?" has motif `[binary_join, selectivity_low, full_scan]` regardless of the actual date value.
2. **Cluster historical queries** into motifs using their structural features (table count, join graph, predicate selectivity, aggregations).
3. **Forecast motif *distribution*** (what proportion of next window's queries will be scans vs. joins vs. aggregations) instead of template counts.
4. **Stage a small design portfolio** optimized for the forecasted motif mix (e.g., if OLAP scans dominate, build column indexes and materialized aggregates; if OLTP small-key-lookups dominate, build point-access indexes).

**Why this is the smallest intervention**: We don't replace the entire query optimizer or rewrite the database kernel. We insert a forecasting layer that predicts the aggregate workload *shape*, then pre-stage 2-3 candidate physical designs. The database switches between designs as workload transitions, without per-query replanning.

### Why This Route Is Timely

Foundation-model era enables:
- **LLM as motif classifier**: Instead of hand-crafted feature extraction, use an LLM fine-tuned on query → motif labels. The model learns semantic invariants automatically.
- **Semantic clustering**: LLM embeddings of SQL can capture "this query is OLAP-like" more robustly than syntactic classifiers.
- **Zero-shot generalization**: A model trained on one database may transfer to schemas it has never seen (LLM's broad SQL understanding).

However, we keep the core mechanism small: the LLM only provides *classification*, not planning. Forecasting and design selection remain classical time-series and optimization.

---

## Method Thesis

**One-sentence thesis**: By forecasting the semantic distribution of query motifs (not templates) and pre-computing a small portfolio of physical designs for each forecasted motif distribution, the system can switch designs proactively when the workload changes, reducing cumulative cost compared to reactive tuning.

**Why this is the smallest adequate intervention**: The bottleneck is not in per-query optimization (that works fine) or in the optimizer (that's stable). The bottleneck is in *predicting when to redesign*. By moving prediction to the motif level (which is semantic and stable), we unblock proactive design switching.

**Why this route is timely**: LLM classification makes motif extraction robust across schema and application changes. Classical forecasting and design selection do the rest. We avoid full AI/DB system overhaul and instead insert a lightweight proactive layer.

---

## Contribution Focus

**Dominant contribution**: Semantic motif abstraction + regret-optimized design portfolio selection.
- Novel angle: Nobody today forecasts at motif granularity and pre-stages designs based on forecast. (Closest work: COMET forecasts templates reactively; no proactive staging.)
- Mechanism level: Not just a system engineering paper; the core insight is that motif-level forecasting enables proactivity.

**Optional supporting contribution**: LLM-based motif classification.
- Justification: Enables robustness to schema/query rewrites. Necessary for the main contribution to be practical.
- Scope: Small — LLM is a classifier, not a planner. Fine-tuning on ~1000 labeled (query, motif) pairs is sufficient.

**Explicit non-contributions**:
- We do not replace the query optimizer or cardinality estimator.
- We do not predict individual query performance or latency.
- We do not handle adversarial workload shifts or online learning.
- We do not propose a new forecasting algorithm (we reuse standard ARIMA/Transformers).

---

## Proposed Method

### Complexity Budget

| Component | Status | Details |
|-----------|--------|---------|
| Query → Motif classification | New trainable | LLM fine-tuned on label data (~1000 examples) |
| Motif distribution forecasting | Reused | Standard time-series (ARIMA or Transformer-based forecaster from TFTime) |
| Design portfolio selection | New (algorithm) | Enumerate candidate designs; score under forecasted motif distribution; pick top-2 |
| Design staging / switching | New (system) | Lightweight controller that monitors current workload, switches designs when motif distribution drifts beyond threshold |
| Baseline (reactive advisor) | Reused | Existing system (e.g., COMET, PostgreSQL hint-based tuning) |

**Intentionally excluded**: Per-query replanning, online RL for design selection, continuous index rebuild (use existing incremental index mechanisms).

### System Overview

```
Historical workload logs
    ↓
[LLM Query→Motif Classifier] (fine-tuned on labeled data)
    ↓
Workload clustered into motif counts over time
    ↓
[Motif Distribution Forecaster] (standard time-series)
    ↓
Forecasted motif distribution for next window
    ↓
[Design Portfolio Selector] (optimization)
    ↓
Candidate designs: {D1, D2, D3}
    ↓
[Design Staging Layer] (creates indexes, materialized views)
    ↓
At runtime: Monitor actual motif distribution, switch to best-fit design when threshold exceeded
```

### Core Mechanism 1: Query → Motif Classification

**Definition**: A motif is a structural query signature capturing join topology, selectivity, aggregation, and scan type. Example motifs:

- `motif_pointlookup`: SELECT with indexed column in WHERE; expected selectivity > 95%
- `motif_scan_filter`: SELECT with full table scan + filter; selectivity 50-90%
- `motif_scan_agg`: SELECT with aggregation (GROUP BY, COUNT, SUM) over scanned rows
- `motif_join_2way`: Two-table join; join selectivity moderately low (<50%)
- `motif_join_multi`: 3+ table join with complex predicates
- `motif_olap`: Join tree with multiple aggregations; mix of scans and joins

**Classification approach**:

1. Extract structural features from SQL (rewrite-invariant):
   - Number of tables, joins, aggregations
   - Join graph topology (star, chain, tree)
   - Selectivity class (from table statistics or query cardinality estimates)
   - Presence of GROUP BY, ORDER BY, LIMIT

2. Use LLM fine-tuned on labeled (query, motif) pairs:
   - Training data: ~1000 annotated queries from TPC-H, YCSB, real workload samples
   - Loss: cross-entropy on motif label
   - Fine-tune a small model (e.g., T5-base or CodeBERT) on SQL → motif tokens
   - Inference: Query SQL → LLM → motif class (deterministic, no sampling)

3. Why LLM: Captures high-level semantic patterns (e.g., "this is an OLAP query") without hand-tuned feature extraction. Robust to query rewriting and parameter changes.

### Core Mechanism 2: Motif Distribution Forecasting

**Input**: Time series of motif counts (e.g., window w contains 40% motif_scan_filter, 20% motif_join_2way, ...).

**Method**: Standard time-series forecasting:
- ARIMA(1,1,1) on each motif count separately
- Or: Transformer-based forecaster (e.g., Informer) on the full motif distribution vector
- Horizon: next 1 week (or configurable)

**Output**: Forecasted motif distribution for the next window.

**Why not novel**: Forecasting is standard. The novelty is in *what we forecast* (motifs, not templates) and *how we use it* (to pre-stage designs).

### Supporting Mechanism: Design Portfolio Selection

**Input**: Forecasted motif distribution D_forecast.

**Process**:

1. Enumerate candidate designs (3-5 options):
   - Design A: Indexes optimized for motif_pointlookup (covering indexes on ID columns)
   - Design B: Indexes optimized for motif_scan_agg (column indexes on GROUP BY fields)
   - Design C: Materialized views for common aggregations (motif_scan_agg)
   - Design D: Hybrid (A + B)

2. Score each design by expected cost under D_forecast:
   - For each query in the motif distribution, estimate query cost under design
   - Aggregate: expected cost = Σ (prob_motif_i × avg_cost_design_under_motif_i)

3. Select top-2 designs to stage:
   - Design_primary = best overall cost
   - Design_fallback = second-best (in case forecast misses)

**Why algorithm (not learning)**: Design selection is a one-time planning problem per forecast. Greedy optimization over candidate designs is sufficient and interpretable.

### Integration: Proactive Design Switching

**At runtime**:
1. Monitor actual queries; classify each into a motif.
2. Compute running motif distribution (sliding window).
3. If actual motif distribution diverges from forecasted distribution by >threshold, switch design:
   - If actual is closer to Design_primary, keep it.
   - If actual is closer to Design_fallback, switch indexes and MVs.
4. Log the switch for future re-forecasting.

**Failure modes & diagnostics**:
- **Forecast miss**: Actual motif distribution far from forecast. Diagnostic: compare forecasted vs. actual distribution; if gap is large, retrain motif classifier or re-forecast.
- **Design staging delay**: Cannot quickly build all indexes/MVs. Fallback: use reactive tuning for the slow period (graceful degradation).
- **Misclassification**: LLM classifier labels a query with wrong motif. Diagnostic: end-to-end query cost; if much higher than expected, check classification.

---

## Novelty & Elegance Argument

**Closest work**:
- **COMET** (Trummer et al., 2021): Forecasts template frequency using time-series; recommends indexes reactively. → Delta: MotifCast forecasts *motif distribution* and *stages designs proactively*.
- **Learned Index Selection** (Kipf et al., 2019): Uses RL to select indexes. → Delta: MotifCast pre-stages designs based on workload forecast, not learned scoring function.
- **Workload Forecasting** (Ma et al., VLDB 2023): Predicts query arrival rates. → Delta: MotifCast predicts *semantic* query patterns (motifs), not just arrival rates.

**Why focused**: One sharp mechanism (motif-level proactive design) + one supporting mechanism (LLM classification). Not a system that replaces the optimizer or retrains on every workload change.

**Why elegant**: Motif abstraction is minimal yet powerful. It's coarse enough to be stable, fine enough to be actionable.

---

## Evaluation Sketch

**How would this idea be validated**:

1. Prepare public traces with known workload drift:
   - TPC-H power test (Q1-22 repeated, then query distribution shifted to OLAP-heavy)
   - Real database traces (if available) with labeled workload phases

2. Compare:
   - **Reactive baseline**: Current advisor (COMET or pg_hint_plan); index rebuild triggered when performance degrades
   - **Template-level forecast**: Forecast template counts; recommend indexes; stage reactively
   - **MotifCast**: Forecast motif distribution; pre-stage designs; switch proactively

3. Metrics:
   - Cumulative query cost = slow_period_cost + redesign_cost + post_design_query_cost
   - Regret = cumulative_cost vs. oracle (optimal design known in advance)

**Key metric**: Regret reduction vs. reactive baseline (target: 30-50%).

**What success looks like**: MotifCast cumulative cost < 0.7 × reactive baseline cost.

**What failure looks like**: MotifCast cumulative cost > reactive baseline or barely matches it; motif forecasting is no better than template-level.

---

## Resource Estimate

**Scale**: MEDIUM (2-4 person-weeks)
- Week 1: Collect workload data, label 1000 queries with motifs, fine-tune LLM classifier
- Week 2: Implement motif forecaster, design portfolio selector, staging layer
- Week 3: Run experiments on TPC-H and real traces
- Week 4 (optional): Extend to multi-database, handle edge cases

**Compute**: MEDIUM (single GPU for LLM fine-tuning; CPU for forecasting/optimization)
- LLM fine-tuning: 8 hours on 1 GPU
- Forecasting: negligible
- Design selection: <1 second per forecast

**Data**: Available (TPC-H; public workload traces; can use synthetic drifts)
- Would benefit from real production traces, but experiments can be done on public data

---

## Strengths of This Proposal

1. **Anchored to real problem**: Reactive tuning cumulative cost is a known pain point.
2. **Motif abstraction is elegant**: Coarse enough to be stable, fine enough to drive decisions.
3. **Small mechanism**: Doesn't require reimplementing the query optimizer; integrates with existing advisors.
4. **Frontier leverage is natural**: LLM as classifier fits the bottleneck; doesn't feel forced.
5. **Skeleton path is clear**: Each step is necessary, and evaluation directly validates it.

---

## Known Weaknesses (To Be Addressed in Review)

1. **Motif taxonomy**: How to define comprehensive motif taxonomy? How fine/coarse should it be?
2. **Generalization**: Do motifs trained on one workload transfer to another?
3. **Redesign cost**: Staging cost could dominate; must prove it's < 20% of speedup.
4. **Forecast accuracy**: Time-series forecasting is standard but has limits; what if workload shift is sudden?
