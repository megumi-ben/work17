# First-Principles Paper Review Skill

## Overview

A systematic, interactive methodology for critically reviewing and revising academic paper sections. The reviewer (AI) and author (human) collaborate through iterative cycles of diagnosis and repair, working from structural issues down to polish-level refinements.

---

## Phase 1: Skeleton Extraction (One-Time Setup)

Before examining any details, answer the root question:

> "This section's mission is to move the reader from State A to State B. What are A and B?"

### Steps:
1. **State A**: What does the reader already know entering this section? What don't they know?
2. **State B**: What must the reader have gained after reading? (What beliefs, what tools, what conclusions?)
3. **Skeleton Path**: Identify 3-6 logical steps that form the shortest path from A to B. Each step is a non-skippable logical node.

This skeleton is the **sole yardstick** for all subsequent review.

### Output Format:
```
State A → State B
Skeleton: Step 1 → Step 2 → ... → Step N
```

---

## Phase 2: Skeleton Judgment (One-Time Audit)

Use the skeleton to judge every paragraph:

| Paragraph | Corresponds to which step? | Completion assessment | Problem diagnosis | Action suggestion |
|-----------|---------------------------|----------------------|-------------------|-------------------|

For each paragraph:
- **If it maps to a step**: How well does it complete that step? What's missing?
- **If it doesn't map**: What is it doing? Is it necessary? Should the skeleton be revised, or should the paragraph be removed/relocated?

---

## Phase 3: Gap Identification (One-Time)

For each skeleton step, check: is there a paragraph carrying it? If not, that's a **logical gap**.

For each gap:
- What's missing
- What happens if not filled (where will the reader be confused, where will reviewer attacks come from)
- Direction and suggested length for filling

---

## Phase 4: Interactive Repair (Iterative Cycles)

This is the core workflow. Each cycle follows a strict protocol:

### 4.1 Diagnose: Identify the Top 2 Issues

After each round of edits, re-read the section and identify the **two largest remaining problems**. Not three, not five — exactly two. This forces prioritization.

For each issue, answer from first principles:
1. **What would the reader experience?** Trace the reader's sentence-by-sentence journey. Where does confusion arise? Where does skepticism trigger?
2. **What would a hostile reviewer write?** Formulate the specific criticism or question.
3. **Why is this a problem at the structural level?** Don't just say "this sentence is weak" — explain the logical gap it creates in the skeleton.

### 4.2 Propose: Draft the Fix Direction

For each issue, propose:
- **What to change** (which paragraphs/sentences)
- **Why this change addresses the root cause** (not just the symptom)
- **What the change should NOT do** (avoid over-engineering, avoid introducing new problems)

### 4.3 Align: Get Author Confirmation

Present the diagnosis and proposal to the author. Wait for their judgment:
- They may agree → proceed to edit
- They may refine → adjust the proposal
- They may reject → rethink from first principles, the author knows the paper better than you

**Critical rule**: Never assume the author's intent. When they push back, it means your analysis missed something. Ask yourself what you missed, don't defend your position.

### 4.4 Execute: Make Precise Edits

- Edit in-place on the original file (no separate "oracle" files)
- Each edit should be minimal and surgical
- After editing, re-read the affected region to check for:
  - Terminology inconsistencies introduced by the edit
  - Broken narrative flow with surrounding paragraphs
  - Residual fragments from old text (e.g., "these descriptions" after renaming to "summaries")

### 4.5 Repeat

Return to 4.1. Re-read the full section, identify the next two issues. Continue until issues become polish-level rather than structural.

---

## Principles

### The First-Principles Reviewer Mindset

1. **Trace the reader's journey, not the author's intent.** The question is never "what did the author mean?" but "what will the reader understand?"

2. **Every claim needs a reason the reader already has.** If a sentence asserts X, the reader must already have the basis to accept X from what they've read so far. If not, the assertion is floating.

3. **Concepts before terms.** Don't introduce a technical term (e.g., "two estimators," "fusion weights") before the reader has the conceptual framework to understand it. Match the abstraction level to where the reader is in the narrative.

4. **One concept, one name.** If the same thing is called "description," "summary," and "metadata" in the same section, the reader has to figure out they're the same thing. Pick one, use it everywhere.

5. **Don't defend, state.** Academic papers should not use defensive language ("this is not speculative," "it is worth noting that"). State facts. Let citations carry authority.

6. **Precision scales with commitment.** If the analysis is approximate, don't say "exactly." If the function is deterministic only before decoding, say so. Over-promising invites reviewer attacks on credibility.

7. **Venue awareness.** A paper submitted to TKDE should speak to database researchers in the first paragraph. A paper submitted to ACL should speak to NLP researchers. The audience determines the framing, not the content.

### Common Failure Modes to Watch For

| Failure Mode | Symptom | Fix |
|---|---|---|
| **Floating assertion** | "LLMs are well positioned for X" without evidence | Provide first-principles reasoning or cite prior art |
| **Redundant obstacle** | Two obstacles say the same thing in different words | Separate by input channel / mechanism / dimension |
| **Abstraction mismatch** | Introduction uses concepts from Section 3 | Reframe using only concepts the reader has at this point |
| **Title-body disconnect** | Title promises "zero-shot" but Introduction never explains why | Add explicit connection to the title's key claims |
| **Missing qualifier** | "4-10x better than full-data methods" without "under equivalent space" | Add the qualifier; extraordinary claims need precise scoping |
| **Terminology drift** | Same concept has 3 names in one section | Unify to one term, matching the formal definition in the body |
| **Defensive tone** | "This is not speculative" | Delete. State the fact and let citations speak |

---

## Workflow Summary

```
[Phase 1] Extract skeleton (once)
    ↓
[Phase 2] Judge every paragraph against skeleton (once)
    ↓
[Phase 3] Identify logical gaps (once)
    ↓
[Phase 4] Interactive repair cycles:
    ┌─→ [4.1] Diagnose top 2 issues
    │   [4.2] Propose fix direction
    │   [4.3] Align with author
    │   [4.4] Execute precise edits
    └── [4.5] Repeat until polish-level
```

Expected progression:
- **Rounds 1-2**: Structural issues (missing logical steps, credibility gaps, obstacle overlap)
- **Rounds 3-4**: Framing issues (audience mismatch, abstraction level, narrative flow)
- **Rounds 5-6**: Precision issues (over-promising, terminology, qualifier)
- **Round 7+**: Polish (sentence readability, figure placement, formatting)

---

## Usage Instructions

To invoke this skill on a paper section:

1. Provide the section file path
2. Optionally provide context files (abstract, adjacent sections) for State A calibration
3. The reviewer will execute Phases 1-3 in the first response, then enter Phase 4 interactive cycles
4. Each cycle: reviewer diagnoses 2 issues → author confirms/refines → reviewer edits → next cycle

### Example Invocation

```
Review /path/to/sections/01-Introduction.tex using first-principles methodology.
Context: this is a TKDE submission about [topic]. Adjacent sections are [list].
```
