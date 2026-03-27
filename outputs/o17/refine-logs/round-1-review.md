# Round 1 Review

**Overall Score**: 5.9/10
**Verdict**: REVISE

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 6/10 |
| Method Specificity | 5/10 |
| Contribution Quality | 6/10 |
| Frontier Leverage | 7/10 |
| Feasibility | 6/10 |
| Validation Focus | 5/10 |
| Venue Readiness | 6/10 |

**Top issues**: (1) 三 proxy + 三 intervention = toolkit 而非 mechanism paper; (2) overclaim "pretraining distribution" 而实际只测量 base model disagreement; (3) benchmark 太广不聚焦幻觉

**Key fixes demanded**: PPL-S 作为唯一主 proxy; soft logit interpolation 作为唯一 mitigation; 只用 factual 任务; 明确 base model likelihood 是 operational proxy
