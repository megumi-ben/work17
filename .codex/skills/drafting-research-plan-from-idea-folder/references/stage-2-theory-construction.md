# Stage 2: Theory Construction

## Goal

Convert the Stage 1 contract into a theory section with the maturity expected of a serious ML conference paper.

Do not write decorative math. Every symbol, assumption, and theorem must serve the paper thesis and survive scrutiny.

## Inputs from Stage 1

Carry forward:
- chosen idea and one-sentence thesis
- claims inventory
- theory object registry
- closest-work delta
- reviewer attack list
- proceed status

## Required Theory Workflow

1. **Formal Problem Setup**
   - define the sample space, variables, observations, latent quantities, and decisions
   - define the target quantity or optimization goal
   - define the evaluation criterion or risk

2. **Notation and Assumptions**
   - define all notation before using it
   - separate structural assumptions from technical assumptions
   - indicate which assumptions are directly grounded in the folder materials and which are careful extrapolations

3. **Theorem Inventory**
   - list only the results that are needed for the paper story
   - map each theorem to a Stage 1 claim
   - classify each intended result as one of:
     - main theorem
     - supporting lemma
     - corollary
     - impossibility result
     - lower bound
     - proof obligation still open

4. **Proof Obligation Matrix**
   - for each intended theorem, state:
     - claim
     - assumptions
     - proof ingredients
     - current status: `proved`, `proof sketch`, or `open`
     - matching empirical check

5. **Detailed Derivation**
   - derive the objective, estimator, guarantee, bound, or stopping rule step by step
   - state how the final result follows from the assumptions
   - if the method relies on tools such as exchangeability, conditional independence, calibration, adaptive submodularity, concentration inequalities, martingales, or conformal validity, explain exactly where the tool enters the derivation

6. **Interpretation and Limits**
   - explain what the theorem does and does not guarantee
   - identify sharpness issues, hidden constants, or approximation gaps
   - explain where the proof may fail if assumptions break

## Formula Formatting Rule

Prefer single-line formulas whenever possible.

Avoid multi-line equation blocks, `align`-style layouts, and long stacked derivations that are likely to render badly in Markdown.

If a derivation has many steps, write it as a sequence of short one-line equations or equation-plus-explanation sentences instead of one large multi-line block.

## Hard Honesty Rules

Do not label a result as a theorem if you only have intuition.

Do not hide missing steps behind phrases like "it follows immediately" unless it actually does.

If a full proof is not available, downgrade the claim to a proposition, proof sketch, or open obligation.

It is better to present one complete theorem and one explicit open problem than to present three fake theorems.

## What a Strong Theory Section Usually Contains

Where appropriate, include:
- finite-sample guarantee
- risk-control statement
- conditional or subgroup guarantee
- optimality statement, approximation factor, or lower bound
- impossibility or failure result showing why weaker baselines are insufficient

Only include what the chosen idea can actually support.

## Review-Oriented Checks

Before leaving Stage 2, verify:
- the theory matches the paper thesis rather than a different paper
- the assumptions are visible and not buried
- the main theorem is not trivial relative to the baseline
- the proof obligations are realistic for later completion
- the experiment stage can actually test the nontrivial parts of the theory
