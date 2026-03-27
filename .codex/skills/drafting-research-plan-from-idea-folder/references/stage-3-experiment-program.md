# Stage 3: Experiment Program

## Goal

Build a claim-driven experimental program that can be executed under realistic resource limits and later reused directly in the paper's experimental section.

Do not produce a benchmark shopping list. Produce a program.

## Inputs from Earlier Stages

Carry forward:
- chosen idea and thesis
- proceed status
- claims inventory
- theorem inventory or proof obligation matrix
- experiment object registry
- reviewer attack list

## Phase A: Extract Empirical Claims

List the claims that require experimental support. For each claim, mark:
- type: modeling assumption, practical value, theory consequence, robustness, or generalization
- strength: mandatory, strong support, or optional
- whether it is `empirical` or `by construction`

Anything that is purely structural or algebraic should not consume model calls if it can be shown analytically.

## Phase B: Design Experiments Claim by Claim

Use one primary experiment per claim whenever possible.

For each experiment, specify:
- claim being tested
- why this experiment is the right test
- independent variables
- dependent variables
- controlled variables
- data source
- model or judge configuration
- baseline set
- metric set
- expected result if the claim is true
- interpretation if the result is weak or negative

Include:
- main headline experiments
- diagnostic or mechanism experiments
- ablations
- sensitivity analyses
- stress tests
- negative or boundary-case validations

## Phase C: Dependency Graph and MVP

Order experiments by dependency:
- foundation checks first
- headline experiments second
- mechanism validation third
- extra robustness last

Identify the MVP set: the smallest self-consistent set of experiments needed for the paper to stand.

If the full plan is too expensive, keep the MVP and defer the rest explicitly.

## Phase D: Resource Budget

Treat resource limits as hard constraints unless the user explicitly overrides them.

### Default Hard Limits

| Resource | Default Limit | Notes |
|---|---:|---|
| Total prompts per run | `<= 100K` | Split into batches if needed |
| Wall-clock per run | `<= 1 hour` | Avoid monopolizing shared compute |
| GPU count | `<= 1` | Assume shared server by default |
| Model size | smallest sufficient | Do not jump to larger models without justification |
| Max output tokens per eval prompt | `<= 128` | Raise only if the task truly requires longer generations |
| Human or expert labels | explicit budget required | If omitted, estimate a conservative minimum |
| Calibration labels | explicit count required | Needed for any calibration or risk-control claim |

### Required Budgeting Outputs

For the full program and for the MVP, estimate:
- total prompts
- total model calls
- approximate wall-clock
- GPU requirement
- annotation requirement
- API or token cost if relevant

### Scale-Reduction Rules

If the plan exceeds budget, reduce in this order:
1. reduce input count while preserving statistical usefulness
2. remove the most expensive non-core settings
3. cut ablation variants before cutting headline experiments
4. defer robustness extras after an MVP is defined
5. split the run into batches only if the research logic still remains clear

## Special Planning Rules

Each main experiment should map to one headline claim.

Each theorem or proof-sensitive claim should have an empirical counterpart where appropriate.

Include at least one test that could falsify the central narrative, not just confirm it.

Explicitly separate:
- experiments that validate assumptions
- experiments that validate mechanism
- experiments that validate final practical gain

## Expected Deliverables Inside `实验方案设置`

At minimum, include:
- claim table
- experiment table
- MVP set
- dependency order
- budget table
- expected figures and tables for the paper

The section should be detailed enough that later implementation can be scheduled without rethinking the entire design.
