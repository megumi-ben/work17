---
name: academic-figure-prompt
description: Generate high-quality text-to-image prompts for academic paper framework diagrams and system architecture figures. Use this skill whenever the user asks to create a figure, diagram, framework overview, system architecture, or pipeline illustration for an academic paper (e.g., SIGMOD, VLDB, NeurIPS, ICML, ACL). Also trigger when the user says "draw", "画图", "框图", "prompt for figure", "illustration for my paper", or asks to visualize a system design from a research paper. This skill covers the full workflow: reading the paper, analyzing structure, and producing a ready-to-use prompt for downstream text-to-image tools (e.g., Banana, Midjourney, DALL-E).
---

# Academic Figure Prompt Generator

This skill helps researchers create effective text-to-image prompts for academic paper figures — specifically system architecture diagrams, framework overviews, and pipeline illustrations.

## When to Use

- User wants a framework/architecture figure for a conference paper
- User asks you to "draw" or design a system overview diagram
- User has a paper draft and needs a visual summary of their approach
- User wants to prompt a text-to-image tool (Banana, Midjourney, DALL-E, etc.) for an academic figure

## Core Workflow

### Step 1: Read and Analyze the Paper

Before writing any prompt, thoroughly understand the paper's structure:

1. **Identify the system name** — the branded name of the framework (e.g., GenTop, LINK)
2. **Identify the phase structure** — most systems split into offline/online, training/inference, or similar two-phase designs
3. **Identify the pipeline stages** — the sequential steps within each phase (typically 2-4 per phase)
4. **Identify the key data flows** — what goes in, what comes out, what connects phases
5. **Identify the motivation markers** — if the paper defines gaps/observations (O1, O2, O3) or insights (I1, I2, I3), map each to the component that resolves it
6. **Identify the core contrast** — what makes this system different from baselines (e.g., O(N) → O(M), full scan → cached inference)

### Step 2: Design the Layout

Choose a layout based on the system's structure:

| System Structure | Recommended Layout |
|---|---|
| Two phases with equal complexity | Left (Phase A) / Right (Phase B) side by side |
| Two phases where one has a long pipeline | Top (compact phase) / Bottom (pipeline phase) |
| Single pipeline with stages | Horizontal left-to-right flow |
| Hierarchical with sub-components | Top-down tree-like structure |

**Key layout principles:**
- The dominant information flow should read left-to-right or top-to-bottom
- The phase with more visual stages gets more space
- Data sources appear at entry points (left or top)
- Final outputs appear at exit points (right or bottom)

### Step 3: Assign Visual Metaphors

Each major component should have a distinctive visual metaphor. This is what makes diagrams vivid rather than just "boxes and arrows."

**Common metaphor mappings for academic systems:**

| Component Type | Metaphor Options |
|---|---|
| Frozen/cached model or weights | Snowflake overlay, ice-crystal styling, lock icon |
| Training/alignment process | Furnace/forge, kiln, gradient flame |
| Filtering/verification | Sieve/mesh, prism, checkpoint gate |
| Generation/proposal | Card spray, spotlight beam, burst of candidates |
| Ranking/selection | Podium, balance scale, leaderboard |
| Black-box function | Dark cube with glowing I/O ports |
| Cache/memory | Memory chip, golden bars, storage icon |
| Feedback loop | Curved arrow looping back |
| Data source | Table icon, document scroll, database cylinder |
| Calibration | Dashboard gauges, dial meters |
| Size/ratio contrast | Puzzle pieces of different sizes, proportional bars |

**Rules:**
- Each component gets ONE primary metaphor — don't overload
- Metaphors should be self-explanatory even without labels
- Prefer metaphors that encode meaning (frozen = cached, forge = training) over decorative ones

### Step 4: Assign Colors

Use a consistent, semantic color palette. Assign colors by **role**, not randomly:

| Role | Suggested Color |
|---|---|
| Phase A (offline/training) | Steel blue, soft blue |
| Phase B (online/inference) | Soft green, warm orange-gold |
| Semantic/language signal | Soft purple |
| Statistical/sample signal | Soft teal |
| Core output model/artifact | Orange-gold with glow |
| Final result | Gold, green-gold |
| Error/rejection | Red accent |
| Background panels | Light gradient fill of phase color |

**Rules:**
- Maximum 5-6 colors total
- Each color maps to exactly one semantic role
- Use the same color for the same concept across phases (e.g., if the model is orange in offline, it stays orange in online)

### Step 5: Write the Prompt

Structure the prompt in this exact order:

```
1. Global description (1-2 sentences: what this is, style, background)
2. Overall layout description (phase structure, panel arrangement)
3. Phase A contents (top-to-bottom or left-to-right within phase)
4. Phase B contents (same)
5. Connecting elements (feedback arrows, badges, callouts)
6. Style specification (colors, fonts, effects, aesthetic reference)
```

**Prompt writing rules:**

#### DO:
- **Specify spatial layout explicitly** — "left half", "top region", "horizontal pipeline flowing left to right"
- **Name every icon and label** — the model can't infer what you want
- **Describe proportions** — "≈97% width", "visually much smaller", "3-4 small cards"
- **State what each element represents** — "snowflake overlay indicating frozen weights"
- **Give style anchors** — "Notion-style infographic", "SIGMOD paper figure", "premium tech blog"
- **Specify what NOT to do** — "no photorealistic elements", "no 3D effects"

#### DON'T:
- Don't describe more than 8-10 major visual elements total
- Don't include mathematical formulas in the prompt (text-to-image models can't render them)
- Don't specify more than 2-3 text labels per component (suggest adding labels manually in post-processing)
- Don't use ambiguous spatial terms ("near", "around") — use "above", "to the right of", "below"

### Step 6: Calibrate Complexity

This is critical. Match prompt complexity to what the text-to-image tool can handle:

**Level 1 — Minimal (best for current tools):**
- 6-8 major elements
- Simple spatial layout (two panels, one pipeline)
- 1 metaphor per component
- ~300-400 words

**Level 2 — Moderate:**
- 8-12 major elements
- Nested layout (phases with sub-stages)
- Rich metaphors
- ~500-700 words

**Level 3 — Detailed (may need manual post-processing):**
- 12+ elements
- Complex nested layout
- Multiple metaphors, badges, callouts
- ~700-1000 words
- **Recommend: generate without text labels, add manually**

**Default to Level 1-2.** If the user's system has many components, prioritize the main pipeline and simplify secondary elements.

### Step 7: Post-Processing Advice

Always advise the user on post-processing:

- If the figure has more than 5 text labels → suggest generating without text, overlaying in Figma/PPT/Keynote
- If precise mathematical notation is needed → suggest TikZ as a backup
- If exact spatial alignment matters → suggest using the generated image as a layout reference, then recreating in a vector tool

## Complexity Reduction Checklist

When a prompt has too many elements, cut in this priority order (cut low-priority first):

1. **Cut first:** Feedback/update arrows, version drift handling
2. **Cut second:** Badges/tags (O1✓, I2✓), regime tables, boundary cases
3. **Cut third:** Fallback/secondary paths, edge case branches  
4. **Cut fourth:** Calibration/parameter details — compress to one compact box
5. **Keep always:** Main data sources, core pipeline stages, final output, phase separation

## Example: Prompt Structure Template

```
A clean, visually engaging academic system architecture diagram for 
[SYSTEM NAME]. Vector illustration style with icons, visual metaphors, 
and subtle gradients. White background. [TARGET VENUE] paper figure aesthetic.

**Overall layout:** [LAYOUT DESCRIPTION — two panels, pipeline direction]

**[PHASE A NAME]** ([COLOR] panel):
[SOURCE ELEMENTS — data inputs with icons and colors]
[PROCESSING STAGES — each with one metaphor and one label]
[KEY OUTPUTS — what flows to Phase B]

**[PHASE B NAME]** ([COLOR] panel):
[PIPELINE STAGES — Station 1/2/3 with metaphors]
[FINAL OUTPUT — highlighted result]

**Style:** Flat vector with slight gradients. Colors: [LIST]. 
Smooth curved arrows. Sans-serif font. No photorealistic elements.
```

## Common Pitfalls

1. **Too many elements** — The #1 mistake. If you need more than 10 major visual elements, you're probably including implementation details that belong in the text, not the figure.

2. **Mismatched O/I badges** — Always re-read the paper's motivation section carefully. Map each gap to the component that *resolves* it, not the one that *introduces* it.

3. **No visual hierarchy** — The core pipeline should be the largest, most prominent element. Side branches (calibration, fallback) should be visually smaller and lighter.

4. **Symmetric layout for asymmetric content** — If one phase has 1 step and the other has 4, don't give them equal space. Let the complex phase dominate.

5. **Forgetting the contrast** — Every good system figure should make the key improvement visually obvious (e.g., O(N) crossed out → O(M) highlighted, full scan → small candidate set).
