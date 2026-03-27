# Data files

These CSV files are the single source of truth for the paper figures and LaTeX tables.

To replace the current prefilled results with real experiment outputs:

1. overwrite the CSV values
2. run `python generate_figures.py`
3. recompile `main.tex`

The script regenerates both figure assets and table snippets.

New in this revision:

- `online_cost.csv` drives the runtime-transparency table for adaptive stopping.
- `naturalistic_eval.csv` drives the automatic-chunk transfer table.
- `component_ablation.csv` drives the end-to-end weighting-term ablation table and figure.
- `active_baselines.csv` drives constrained comparisons to FLARE, Self-RAG, UAR, and Tok-RAG.
- `interactive_control.csv` drives the interactive-retriever table.
- `significance_contrasts.csv` drives the bootstrap significance summary table.
- `support_transfer.csv` drives the support-head transfer and robustness table.
