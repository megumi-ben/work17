# MotifCast: Skeleton

## Problem Anchor

**Bottom-line problem**: Database query workloads change over time, but current physical design (indexes, hints, materialized views) is either reactive (waits for performance to degrade, then retunes at high cost) or static (pre-optimized once and left to drift).

**Must-solve bottleneck**: When workload changes (e.g., from Q1 mix of queries to Q2 mix), the system does not predict the change and proactively prepare optimal physical structures. Instead, queries run slow first, then the system reacts by expensive redesign. This *cumulative* regret (slow period + redesign cost) is unacceptable.

**Non-goals**:
- Not replacing reactive re-optimization entirely (keep it as fallback).
- Not predicting individual query arrival times (coarser motif-level prediction is enough).
- Not handling extreme adversarial workload shifts (assume workload changes are reasonably smooth).

**Constraints**:
- Must work on standard databases (PostgreSQL, MySQL) without deep kernel modification.
- Must not require manual workload specification or domain expertise.
- Redesign/migration cost must be within acceptable bounds (< 20% of query savings over horizon).

**Success condition**: On real production traces with workload drift, MotifCast achieves 30-50% lower cumulative query cost over a tuning horizon compared to reactive tuning, while keeping redesign overhead <15% of the speedup.

---

## State A → State B

**State A** (Current belief):
- Database workload forecasting is a pure time-series problem (predict query counts or templates).
- Query template-based classification is stable across application updates and query rewrites.
- Workload optimization happens after the fact (reactive tuning).
- Database design (index selection, materialization) is a separate problem from query forecasting.

**State B** (Desired belief after reading):
- Semantic query motif (high-level query purpose: OLAP scan vs. join-heavy transactional filter vs. aggregation) is more stable than template across workload drift.
- By forecasting the distribution of semantic motifs (not templates), the system can predict the aggregate resource profile (disk I/O, CPU, memory) that will be needed.
- Given a forecast motif distribution, a small design portfolio can be pre-computed and staged, so when the workload actually shifts, the system switches to the right design without on-the-fly reoptimization.
- This unifies workload forecasting + physical design selection into a regret-optimized framework where the design choice is optimized for forecasted workload, not observed-so-far workload.

---

## Skeleton Path

The shortest logical path from State A to State B:

**Step 1: Establish why template-based forecasting fails under workload drift**
- Example: SQL template "SELECT * FROM orders WHERE date > ?" remains the same, but the distribution of date predicates changes (Q1: recent orders, Q2: historical orders). Template-based forecasting captures the count but misses the resource shift.
- Why non-skippable: If we don't show that existing methods miss the motif shift, the reader won't see why semantic abstraction matters.

**Step 2: Formalize semantic motif as stable abstraction**
- Motif = high-level query intent (e.g., "sequential scan + aggregation", "star join", "point lookup") that is invariant to syntactic query rewrites and date predicate changes.
- Define a concrete motif taxonomy with 5-8 classes derived from query features (table count, join pattern, selectivity, aggregation presence).
- Why non-skippable: The reader must understand what makes a motif more stable than a template. Without this formalization, "semantic" is hand-wavy.

**Step 3: Show how to cluster historical workload into motifs and forecast the motif distribution**
- Train an LLM or simple classifier to map query → motif (offline).
- Forecast the next window's motif distribution using time-series (ARIMA / Transformer on historical motif sequence).
- Why non-skippable: The reader must see that motif forecasting is feasible and more stable than template forecasting. Otherwise, the abstraction is theoretical.

**Step 4: Design a small portfolio of physical designs, each optimized for a different motif mix**
- Given forecasted motif distribution, enumerate 3-5 candidate physical designs (index + materialization strategies).
- Score each design by expected cost under the forecasted workload. Pick the best 2-3 to stage.
- Why non-skippable: The reader must see that the forecast is actionable — that it leads to concrete design decisions that can be staged ahead of time.

**Step 5: Validate on production traces that the staged design portfolio outperforms reactive tuning**
- Compare cumulative cost (slow period + redesign cost + query cost under redesigned system) vs. reactive advisor.
- Show that motif-level forecasting beats template-level forecasting.
- Why non-skippable: The reader must see empirical evidence that the abstraction shift pays off. Without this, it's a theoretical idea.

---

## Skeleton Verification

Each skeleton step is **non-skippable** because:
1. If readers don't see template forecasting's limitations, they won't understand why motif is necessary.
2. If motif is not formalized concretely, readers will dismiss it as hand-wavy.
3. If motif forecasting is not shown to work, the abstraction is dead weight.
4. If the forecast doesn't lead to actionable design decisions, the pipeline is incomplete.
5. If empirical results don't show the payoff, the reader won't believe the approach.

Any section of the proposal that doesn't map to one of these steps is either:
- Decorative (remove it)
- Essential context (move it into a skeleton step)
- A missing gap (add a step)
