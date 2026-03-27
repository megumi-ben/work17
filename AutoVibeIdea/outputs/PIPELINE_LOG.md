# Pipeline Log: AI for DB with LLMs → VLDB

**Direction**: 用大模型来做 AI for DB
**Venue**: VLDB
**Started**: 2026-03-18T00:00:00Z

---

## [2026-03-18T09:30:00Z] Phase 1 Complete: Literature Survey
- Found 28 papers, identified 12 research gaps
- Top themes: (1) LLM Text-to-SQL (mature), (2) LLM Query Optimization (emerging), (3) LLM Database Tuning (active)
- Additional themes: LLM DB Diagnosis, LLM Data Preparation, Foundation Models for DBs, DB4LLM Infrastructure
- Key HIGH-confidence gaps: G1 (no unified benchmark), G2 (QO generalization), G3 (LLM for cardinality estimation), G4 (semantic hallucination)
- Gap matrix written to outputs/LANDSCAPE.md; JSON written to outputs/LANDSCAPE.json
- **Auto-decision**: Proceeding to Phase 2 (Idea Generation) with all 12 identified gaps


## [2026-03-18T09:35:00Z] Phase 2 Complete: Idea Generation
- Generated 10 ideas, all 10 survived filtering (He score >= 12/20)
- Top ideas: (1) DriftContracts-CE (17/20), (2) Actuator Graph (16/20), (3) RoleOpt (16/20)
- Risk distribution: 3 HIGH, 4 MEDIUM, 3 LOW (balanced portfolio)
- Brainstorming model: gpt-5.4 with xhigh reasoning
- **Auto-decision**: Screening ALL 10 filtered ideas in Phase 3 for venue VLDB


## [2026-03-18T09:50:00Z] Phase 3 Complete: Multi-Dimensional Screening
- Screened 10 ideas for venue VLDB (3 reviewers: Industrialist, Scientist, Theorist)
- Results: 2 PROCEED (MotifCast 8.0, DriftContracts-CE 7.9), 3 CAUTION (PlanPatch 6.6, RouterCE 6.9, HintIR 6.3), 5 ABANDON (< 6.0)
- Top two candidates: MotifCast (forecasting + semantic motifs), DriftContracts-CE (CE benchmark under drift)
- Key insight: VLDB strongly favors real-world motivation + experiment rigor + structural insight; LLM+DB ideas perform better as safety-bounded systems vs full replacements
- **Auto-decision**: Refining top 2 PROCEED ideas (MotifCast, DriftContracts-CE) in Phase 4

