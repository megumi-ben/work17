# o31 paper design

## Goal

Write a submission-style LaTeX manuscript under `outputs/o31/paper` from:

- `outputs/o31/check_idea.md`
- `outputs/o31/theory.md`

The paper should present the latest narrative, not the older conservative framing. The center of gravity is:

`measurement -> diagnosis -> control`

More concretely, the manuscript should argue that LLM knowledge conflict under retrieval is a dose-response process, that `ED50` is the right diagnostic summary of flipping resistance, and that the same quantity yields a practical retrieval stopping interface.

## Non-negotiables

- Do not leave figure/table placeholders.
- Every main-paper figure must contain concrete numeric results.
- The numeric layer must be easy to replace once real experiment outputs arrive.
- The prose should read like a complete paper, not a scaffold or outline.
- Keep the theory aligned with `theory.md`: posterior log-odds, effective dose, Hill form, `ED50 = exp(m / alpha)`, and a stopping rule.

## Deliverables

Create `outputs/o31/paper/` with:

- `main.tex`
- `references.bib`
- `generate_figures.py`
- `data/*.csv`
- `tables/*.tex`
- `figures/*.pdf`
- `figures/*.png`

## Paper story

The paper should make four claims in sequence:

1. Knowledge conflict is not a binary flip/no-flip phenomenon; it follows a continuous flipping curve over effective evidence dose.
2. The curve can be compressed into interpretable parameters, especially `ED50`, which measures parametric anchoring strength.
3. Raw document count is not the right dose variable; repeated, paraphrased, and filler evidence contribute different effective doses.
4. A calibrated estimate of `ED50` supports threshold-aware retrieval stopping and therefore closes the loop from measurement to control.

## Figure plan

Main-paper figures should be:

1. A framework overview schematic.
2. A results figure for flipping curves across models plus anchoring strata.
3. A results figure for evidence structure / illusory-truth-style conditions.
4. A results figure for anchoring-vs-`ED50` plus retrieval-control tradeoff.

The figures should use publication-ready styling and read as finished artifacts, even though the numbers are prefilled summary statistics intended for later replacement.

## Table plan

Main-paper tables should cover:

- model-wise curve parameters and fit quality
- fit-comparison baselines
- retrieval-control comparison

## Data replacement strategy

The numeric values live in CSV files under `outputs/o31/paper/data/`. The figure script should regenerate both figures and LaTeX table snippets from those CSVs. Later replacement should therefore require only:

1. update CSV values
2. rerun `python generate_figures.py`
3. recompile `main.tex`

## Risks

- The paper must not drift back into the older `measurement-only` framing.
- The control story must be empirically visible, even if only in a lightweight replay-style evaluation.
- The synthetic summary statistics must be internally consistent across text, figures, and tables.
