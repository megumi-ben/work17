# Output Contract

Write exactly one final file:
- `<target-folder>/work.md`

Use academic Chinese.

The document must contain these top-level sections:

1. `课题主题/方向`
2. `课题背景和动机`
3. `方法实现（工作原理和过程）`
4. `核心创新和解决的难题`
5. `理论公式支撑`
6. `实验方案设置`

## Section Expectations

### `课题主题/方向`

State:
- the chosen idea
- one-sentence paper thesis
- proceed status if it is not fully clean
- the intended paper type or venue fit

### `课题背景和动机`

State:
- why the problem matters
- what gap exists
- why prior work is insufficient
- why this direction is timely

### `方法实现（工作原理和过程）`

Explain:
- the method pipeline
- the algorithmic steps
- what is calibrated, estimated, optimized, or monitored
- how the method differs from obvious baselines

### `核心创新和解决的难题`

Include:
- innovation decomposition
- which bottlenecks are actually solved
- which reviewer attacks remain and how serious they are
- any major unresolved risk if the proceed status is not clean

### `理论公式支撑`

This must be one of the two longest sections.

Recommended subsections:
- formal setup
- notation and assumptions
- theorem inventory
- core derivation or proofs
- interpretation
- open proof obligations or limits

Formatting rule:
- prefer one-line formulas
- avoid multi-line math blocks when the same derivation can be written as consecutive one-line equations
- optimize for Markdown stability over visual elegance

### `实验方案设置`

This must be one of the two longest sections.

Recommended subsections:
- claim table
- datasets and protocols
- baselines and metrics
- main experiments
- diagnostic or small experiments
- ablations
- stress tests
- MVP and dependency order
- resource budget
- expected tables and figures

## Final Quality Bar

Everything in `work.md` must help later theory completion, implementation planning, experiment execution, or paper drafting.

Do not include filler, generic textbook exposition, or multi-idea digressions.
