# Stage 1: Idea Audit

## Goal

Do not merely summarize the folder. Stress-test the strongest idea and create the information contract needed by the theory and experiment stages.

This stage should maximize information density for downstream planning. A good Stage 1 output should help another AI or human immediately understand what the paper is, why it matters, what must be proved, and where reviewers will attack it.

## Read Order

1. `outputs/IDEA_DISCOVERY_REPORT.md`
2. `refine-logs/FINAL_PROPOSAL.md`
3. Matching `refine-logs/FINAL_PROPOSAL_IDEAxx.md` for the chosen idea, if present
4. `outputs/IDEAS_FILTERED.md`
5. `outputs/IDEAS_RAW.md`

## Required Audit Outputs

Produce the following internal contract before moving to Stage 2:

1. **Chosen Idea**
   - selected idea ID and title
   - why it beats the alternatives
   - why rejected ideas are weaker or merely complementary

2. **One-Sentence Paper Thesis**
   - a single sentence that states the main claim of the paper
   - if this sentence is vague, the idea is not ready

3. **Paper Type and Venue Fit**
   - identify the paper shape: theory-heavy method, empirical method, evaluation methodology, benchmark, or systems paper
   - explain why the idea is or is not aligned with ML top-tier expectations such as novelty concentration, formal claims, and clean validation

4. **Problem Definition**
   - the scientific question
   - the deployment question
   - the gap in prior work
   - why this gap matters now

5. **Closest-Work Delta**
   - list the 3-5 closest prior directions or proposal fragments from the folder materials
   - for each, state the overlap and the true delta
   - identify whether the novelty is problem-definition novelty, method novelty, theory novelty, or evaluation novelty

6. **Claims Inventory**
   - significance claim: why the problem matters
   - method claim: what the method does better or differently
   - theory claim: what can be formally proved
   - empirical claim: what the experiments must show

7. **Theory Object Registry**
   - observables
   - latent variables
   - target quantity
   - decision rule
   - risk function
   - assumptions already supported by the files
   - assumptions that are still fragile

8. **Experiment Object Registry**
   - candidate datasets and why they fit
   - judges, humans, or oracle signals
   - calibration data needs
   - baselines implied by the story
   - metrics implied by the claims
   - cost model or budget variables

9. **Reviewer Attack List**
   - likely novelty attack
   - likely assumption attack
   - likely theory-to-practice disconnect
   - likely benchmark or evaluation attack
   - likely effect-size or practical-value attack

10. **Proceed Status**
   - `PROCEED`
   - `PROCEED WITH MAJOR RISK`
   - `NO-GO`

## Audit Rules

Attack the idea before defending it.

Prefer a brutally honest, well-scoped contract over an overconfident summary.

If the best idea only works under a narrower version than the original wording, narrow it now.

Do not let polished prose in `FINAL_PROPOSAL.md` hide weaknesses in novelty, proofability, or validation path.

If the idea is only strong as part of a two-part story, state that explicitly, but still choose one primary idea for the rest of the pipeline.

## What Stage 1 Should Collect for Later Stages

The theory stage needs:
- exact objects to formalize
- theorem-worthy claims
- assumption pressure points
- failure modes that may require impossibility or lower-bound arguments

The experiment stage needs:
- claims that require empirical support
- datasets and label sources
- practical bottlenecks to test
- baseline family and metric family
- resource-sensitive variables such as calibration size, model count, or human annotation budget

## Failure Conditions

If you cannot state the one-sentence thesis, the idea is not ready.

If you cannot explain the closest-work delta without hand-waving, the novelty is not ready.

If you cannot derive a concrete claims inventory, Stage 2 and Stage 3 will drift. Stop and repair Stage 1 first.
