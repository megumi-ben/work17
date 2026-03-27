# Literature Landscape: LLM for AI4DB (大模型 × 数据库系统)

**Date**: 2026-03-18
**Papers analyzed**: 28
**Sources**: web (arXiv, VLDB, SIGMOD, CIDR, NeurIPS — live web search)
**Venue target**: VLDB

---

## Executive Summary

The intersection of Large Language Models (LLMs) and database systems (AI4DB) has undergone a dramatic transformation since 2023. What began as isolated experiments in text-to-SQL has expanded into a multi-front research program: LLMs are now being applied to query optimization, knob tuning, anomaly diagnosis, data preparation, query rewriting, and even full "database copilot" systems. The Tsinghua group (Guoliang Li, Xuanhe Zhou), MIT DSAIL (Tim Kraska, Ryan Marcus), CMU database group, and Google/Alibaba industry teams have staked out leading positions.

Three structural shifts define the current moment. First, **LLMs are displacing task-specific learned models** across almost every AI4DB subtask — not because they are always better, but because they generalize without per-database training data. Second, the flow of influence is now **bidirectional**: databases are also being redesigned to serve LLM workloads (efficient KV-cache reuse, LLM invocation in SQL). Third, the **"foundation database model"** vision — a pre-trained model fine-tunable to any DB task and dataset — has emerged as a unifying research agenda but remains largely unrealized.

Key open problems include: (1) robust multi-task benchmarks that evaluate LLM4DB across tasks simultaneously, (2) generalization of LLM-based optimizers across unseen schemas and workloads without expensive fine-tuning, (3) reliable SQL generation (hallucination detection and repair), (4) privacy-preserving deployment of LLMs on enterprise databases, and (5) the almost entirely unexplored territory of LLMs for cardinality estimation, transaction management, and concurrency control.

---

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | The Unreasonable Effectiveness of LLMs for Query Optimization | Akioyamen, Yi, Marcus | 2024 | NeurIPS ML4Sys | LLM embeddings + binary classifier for plan selection | Outperforms heuristic QO with few labeled examples | LLM-based QO | web |
| P02 | Can Large Language Models Be Query Optimizer for Relational Databases? (LLM-QO) | Tan, Zhao, Li, Yu et al. | 2025 | arXiv preprint | QIT + QDPO two-stage fine-tuning; autoregressive plan generation | Outperforms traditional and learned optimizers on 3 workloads | LLM-as-optimizer | web |
| P03 | Training-Free Query Optimization via LLM-Based Plan Similarity (LLM-PM) | Akillioglu et al. | 2025 | arXiv preprint | LLM-embed + k-NN plan mapping + hintset voting | 21% avg latency reduction on JOB-CEB (OpenGauss) | Training-free LLM QO | web |
| P04 | A Query Optimization Method Utilizing Large Language Models (LLMOpt) | [anonymous] | 2025 | arXiv preprint | LLM replaces candidate search component in QO pipeline | Two variants tested (G: LLM-guided search) | LLM-hybrid QO | web |
| P05 | PilotScope: Steering Databases with Machine Learning Drivers | Alibaba AI4DB team | 2024 | VLDB | Middleware bridging AI and DB; one-click ML deployment | Generalizable AI4DB middleware across multiple DB backends | ML4DB infrastructure | web |
| P06 | D-Bot: Database Diagnosis System using Large Language Models | Zhou, Li et al. (Tsinghua) | 2024 | VLDB | Multi-LLM collaborative diagnosis with tree-of-thought | Diagnoses 4 major DB anomaly types including slow queries | LLM DB diagnosis | web |
| P07 | GPTuner: A Manual-Reading Database Tuning System via GPT-Guided BO | Lao, Wang, Li et al. | 2024 | VLDB | LLM reads DBMS manuals to constrain BO search space | Better configs with fewer iterations; incorporates manual knowledge | LLM knob tuning | web |
| P08 | LLMTune: Accelerate Database Knob Tuning with Large Language Models | Huang, Li, Zhou, Zhang | 2024 | arXiv preprint | LLM generates tuning suggestions, warm-starts Bayesian optimization | 15.6x speedup in finding best TPC-H config | LLM-warm BO tuning | web |
| P09 | lambda-Tune: Harnessing LLMs for Automated Database System Tuning | Giannakouris, Trummer | 2025 | SIGMOD | LLM generates CREATE INDEX + ALTER SYSTEM commands; lazy index creation | Holistic index+knob tuning; competitive with specialist tools | LLM joint tuning | web |
| P10 | Text-to-SQL Empowered by LLMs: A Benchmark Evaluation (DAIL-SQL) | Gao, Wang, Li et al. | 2024 | VLDB | Systematic evaluation of prompt engineering for Text-to-SQL | DAIL-SQL: 86.6% exec accuracy on Spider with GPT-4 | NL2SQL benchmark | web |
| P11 | Natural Language to SQL: State of the Art and Open Problems | Luo, Li et al. (Tsinghua) | 2025 | VLDB | Survey of LLM-based NL2SQL: prompt, fine-tune, agent paradigms | Identifies open problems: complex queries, DB-specific knowledge, efficiency | NL2SQL survey | web |
| P12 | MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL | Wang, Bider, Bing, Lei | 2024 | arXiv preprint | Multi-agent (selector, decomposer, refiner) with GPT-4 | SOTA on BIRD benchmark | Multi-agent NL2SQL | web |
| P13 | Hallucination Detection for LLM-based Text-to-SQL via Two-Stage Metamorphic Testing | [authors] | 2024 | arXiv preprint | Metamorphic testing for schema-linking + logical hallucinations | No ground truth required; detects both hallucination types | NL2SQL reliability | web |
| P14 | R-Bot: An LLM-based Query Rewrite System | Sun, Zhou, Li (Tsinghua) | 2025 | VLDB | Extract rewrite evidence (Q&A + rules); LLM-guided SQL rewrite | Addresses hallucination in query rewriting via grounding | LLM query rewrite | web |
| P15 | GaussMaster: An LLM-based Database Copilot System | Zhou, Sun et al. | 2025 | arXiv preprint | End-to-end LLM copilot for GaussDB DBA lifecycle tasks | 95%+ tool selection accuracy; 99%+ parameter fill accuracy | DB copilot system | web |
| P16 | AutoPrep: Natural Language Question-Aware Data Preparation | Tsinghua group | 2025 | VLDB | Multi-agent LLM; separates logical vs physical data prep ops | Automated NL-driven ETL for QA-ready datasets | LLM data prep | web |
| P17 | RetClean: Retrieval-Based Data Cleaning Using LLMs and Data Lakes | Eltabakh et al. | 2024 | VLDB | RAG over data lakes to suggest corrections for dirty cells | Retrieval-enhanced LLM cleaning; integrates with local data lakes | LLM data cleaning | web |
| P18 | A Survey of LLM x DATA | Zhou, He, Zhou et al. (Tsinghua+Alibaba) | 2025 | arXiv preprint | Comprehensive survey: DATA4LLM and LLM4DATA | Taxonomy of bidirectional LLM-data interactions | Survey/taxonomy | web |
| P19 | Towards Foundation Database Models | Wehrstein, Binnig (Google+TU Darmstadt) | 2025 | CIDR | Mixture of pre-trained experts (data, logical plan, physical plan) | Cross-task and cross-dataset generalization without per-task training | Foundation DB model | web |
| P20 | Towards Foundation Models for Relational Databases (Vision) | [authors] | 2023 | arXiv preprint | Vision paper: pre-train on DB tasks, fine-tune for new tasks | Early formulation of the foundation DB model problem | Foundation vision | web |
| P21 | Research Challenges in Relational DBMS for LLM Queries | Akillioglu, Chakraborty, Ozsu et al. | 2025 | arXiv preprint | Evaluate 2 open-source + 1 enterprise for LLM invocation in SQL | 3 key issues: structured output, resource utilization, query planning | DB4LLM infrastructure | web |
| P22 | SQLStorm: Taking Database Benchmarking into the LLM Era | Schmidt et al. | 2025 | VLDB | LLM-based workload synthesis with real statistics | Generates 18K+ queries for 1/12/220 GB benchmarks | LLM benchmark gen | web |
| P23 | CatDB: Data-catalog-guided, LLM-based Generation of Data-centric ML Pipelines | PolyU group | 2025 | VLDB | Data catalog metadata guides LLM to auto-generate ML pipelines | End-to-end automated ML pipeline generation from catalog | LLM for ML automation | web |
| P24 | CrackSQL: An LLM-based SQL Dialect Translation System | Zhou et al. (Tsinghua) | 2025 | SIGMOD | Hybrid validation for cross-dialect SQL translation | Resolves ROLLUP/FULL OUTER JOIN errors; GPT-4o baseline 29.63% error | SQL dialect migration | web |
| P25 | Optimizing LLM Queries in Relational Data Analytics Workloads | [authors] | 2024 | arXiv preprint | Row/field reordering to maximize KV-cache reuse in LLM-over-table | Reduces LLM invocation cost in relational analytics | DB optimization for LLMs | web |
| P26 | Data+AI: LLM4Data and Data4LLM | Li, Wang, Zhang (Tsinghua) | 2025 | SIGMOD Tutorial | Tutorial synthesizing LLM4Data and Data4LLM research landscape | Covers query, cleaning, tuning, optimization | Survey/tutorial | web |
| P27 | Still Asking: How Good Are Query Optimizers, Really? | Leis | 2025 | VLDB | Benchmark revisiting QO quality | Traditional optimizers still competitive on standard benchmarks | QO baseline | web |
| P28 | LLM for Data Management | Li (Tsinghua) | 2024 | VLDB | Vision/tutorial on applying LLMs across data management tasks | Covers NL2SQL, diagnosis, tuning; sets future agenda | Broad LLM4DM vision | web |

---

## Thematic Analysis

### Theme 1: LLM-Based Text-to-SQL / NL2DB
**Status**: mature (active refinement)
**Dominant approach**: LLM prompting (in-context learning, chain-of-thought, multi-agent) with fine-tuning for specialized models
**Papers**: P10, P11, P12, P13, P14, P24

LLMs have effectively solved the "easy" text-to-SQL problem: on Spider (clean benchmark), GPT-4 with prompt engineering (DAIL-SQL) achieves 86.6%+ execution accuracy. BIRD (harder, dirty data) reveals a larger gap (~54%). The frontier has moved to: (1) multi-agent frameworks (MAC-SQL) decomposing complex queries, (2) hallucination detection and repair (P13, R-Bot), (3) dialect translation (CrackSQL), and (4) workload-aware specialization. The key open problem per the VLDB 2025 survey (P11) is handling complex queries with nested structures, external knowledge, and enterprise-specific schemas at low latency.

### Theme 2: LLM for Query Optimization
**Status**: emerging (rapidly growing since 2024)
**Dominant approach**: Two camps — (a) LLM embeddings as features for plan-selection classifiers (P01, P03), (b) LLM fine-tuned to directly generate query plans (P02, P04)
**Papers**: P01, P02, P03, P04, P27

LLMs for query optimization is an emerging frontier. The key insight (P01) is that SQL text embeddings carry semantic information useful for plan selection, bypassing cardinality estimation entirely. P02 (LLM-QO) uses autoregressive plan generation with fine-tuning on plan preference data. Both challenge traditional cost-model-based QO. Key open issues: (a) generalization to unseen schemas/workloads without retraining, (b) handling large join spaces, (c) integration with existing DBMS frameworks.

### Theme 3: LLM for Database Tuning (Knob + Index)
**Status**: active
**Dominant approach**: LLM-guided Bayesian optimization (P07, P08) and LLM-as-configurator (P09)
**Papers**: P07, P08, P09

Using LLMs for knob tuning and index selection has moved from RL/BO-only approaches toward LLM-hybrid methods. GPTuner (P07, VLDB 2024) reads database manuals to constrain BO search space. lambda-Tune (P09, SIGMOD 2025) goes further — it generates CREATE INDEX and ALTER SYSTEM SET commands directly, jointly optimizing index and knob settings.

### Theme 4: LLM for Database Diagnosis and Maintenance (DB Copilot)
**Status**: active
**Dominant approach**: Multi-LLM agent with tool use (D-Bot, GaussMaster)
**Papers**: P06, P15, P28

D-Bot (P06, VLDB 2024) demonstrated that LLMs can diagnose database anomalies using tree-of-thought reasoning and collaborative multi-agent design. GaussMaster (P15, 2025) extends this to full DBA lifecycle support, achieving high tool-selection accuracy in enterprise settings. These systems represent a shift toward LLMs as general-purpose DBA assistants.

### Theme 5: LLM for Data Preparation and Cleaning
**Status**: active
**Dominant approach**: RAG-enhanced LLMs for error correction; multi-agent pipelines for NL-driven ETL
**Papers**: P16, P17, P18, P23

AutoPrep (P16) and RetClean (P17) show that LLMs can substantially automate data cleaning and preparation. The multi-agent decomposition (logical to physical operations) in AutoPrep mirrors modern DBMS query planning. CatDB (P23) applies this to ML pipeline generation. The open challenge is handling complex, domain-specific data quality rules.

### Theme 6: Foundation Models for Databases
**Status**: emerging (vision-stage)
**Dominant approach**: Multi-expert pre-training on heterogeneous DB tasks (data + plan representations)
**Papers**: P19, P20, P05

The "Towards Foundation Database Models" vision (P19, CIDR 2025) proposes a pre-trained mixture-of-experts covering data representation, logical plans, and physical plans. PilotScope (P05) provides the infrastructure layer. The core challenge is defining a pre-training objective generalizing across DB systems (PostgreSQL, MySQL, Spark) and tasks.

### Theme 7: Database Systems for LLM Workloads (DB4LLM)
**Status**: emerging
**Dominant approach**: KV-cache-aware query scheduling; LLM invocation as first-class SQL operator
**Papers**: P21, P25, P22

Adapting databases to efficiently serve LLM workloads is a new frontier. P25 optimizes relational analytics via row/field reordering for KV-cache reuse. P21 identifies three open problems: enforced structured outputs, resource utilization, and query planning for LLM-in-SQL calls. Commercial systems (Redshift, Snowflake Cortex, Databricks) already support this, but open-source lags.

---

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | No unified multi-task LLM4DB benchmark evaluating QO + tuning + diagnosis simultaneously; each subtask has isolated benchmarks | P10, P11, P22, P27 | missing diagnostic | HIGH |
| G2 | LLM-based query optimizers do not generalize across unseen schemas and workloads without expensive per-DB fine-tuning | P01, P02, P03, P04 | scaling frontier | HIGH |
| G3 | LLMs for cardinality estimation is almost entirely unexplored — the entire learned CE literature is non-LLM | P01, P27 | cross-domain transfer | HIGH |
| G4 | Semantic-level hallucination in LLM-generated SQL (query returns wrong results but is syntactically valid) remains largely unsolved | P13, P11, P14 | untested assumption | HIGH |
| G5 | LLMs applied to database tuning do not adapt online to workload drift — all current methods are offline/static | P07, P08, P09 | scaling frontier | MEDIUM |
| G6 | Privacy-preserving LLM4DB: no principled approach for LLMs on enterprise schemas without schema/data leakage to LLM API | P06, P15, P28 | untested assumption | MEDIUM |
| G7 | Cross-task transfer within LLM4DB: model trained for NL2SQL should improve query optimization (shared SQL semantics) — unstudied | P01, P02, P11 | cross-domain transfer | MEDIUM |
| G8 | LLMs for transaction management, concurrency control, crash recovery — entirely unexplored | P18, P28 | cross-domain transfer | MEDIUM |
| G9 | DB4LLM lacks a formal cost model and query optimizer for LLM-bearing SQL; current work is empirical | P21, P25 | overlooked formulation | MEDIUM |
| G10 | No pre-training objective that jointly covers QO, cardinality estimation, and configuration tuning across multiple DB engines | P19, P20, P05 | overlooked formulation | MEDIUM |
| G11 | LLM-based workload synthesis used only for benchmarking (P22), not for adaptive self-tuning and proactive pre-optimization | P22, P09 | cross-domain transfer | LOW |
| G12 | LLM optimization decisions are made without access to real-time table statistics, leading to plan quality degradation on updated data | P02, P03, P04 | untested assumption | MEDIUM |

---

## Trajectory Analysis

**Top Research Groups**:
1. **Tsinghua DB Group (Guoliang Li, Xuanhe Zhou)**: Most prolific in LLM4DB. Moving from task-specific tools toward DB copilot platforms (PilotScope, D-Bot, R-Bot, AutoPrep, CrackSQL).
2. **MIT DSAIL / Brown (Ryan Marcus, Tim Kraska)**: Focus on learned QO and LLM embeddings for plan selection. Moving away from RL-based learned optimizers.
3. **TU Darmstadt / Google (Binnig, Wehrstein)**: Foundation database model vision; pre-training across DB tasks and schemas.

**Convergence signals**: Groups 1 and 2 are converging on "LLM as universal DB optimizer + advisor." The gap between industry deployments and academic research is narrowing. VLDB 2025 workshop on AIDB signals community recognition of LLM4DB as a major theme.

**Key trajectory**: The field is moving from "LLMs as wrappers around existing DB components" toward "LLMs as core reasoning engines replacing intermediate representations (cost models, cardinality estimators) with end-to-end outputs." The next 2 years will likely feature foundation DB models and privacy-preserving LLM4DB as major themes.

---

## References

- P01: Akioyamen et al. (2024). *The Unreasonable Effectiveness of LLMs for Query Optimization.* NeurIPS ML4Sys. https://arxiv.org/abs/2411.02862
- P02: Tan et al. (2025). *Can LLMs Be Query Optimizer for Relational Databases?* arXiv. https://arxiv.org/abs/2502.05562
- P03: Akillioglu et al. (2025). *Training-Free QO via LLM-Based Plan Similarity.* arXiv. https://arxiv.org/abs/2506.05853
- P04: (2025). *A Query Optimization Method Utilizing LLMs.* arXiv. https://arxiv.org/abs/2503.06902
- P05: (2024). *PilotScope.* VLDB 2024.
- P06: Zhou et al. (2024). *D-Bot.* VLDB 2024. https://www.vldb.org/pvldb/vol17/p2514-li.pdf
- P07: Lao et al. (2024). *GPTuner.* VLDB 2024.
- P08: Huang et al. (2024). *LLMTune.* arXiv. https://arxiv.org/abs/2404.11581
- P09: Giannakouris, Trummer (2025). *lambda-Tune.* SIGMOD 2025.
- P10: Gao et al. (2024). *DAIL-SQL.* VLDB 2024.
- P11: Luo, Li et al. (2025). *NL2SQL Survey.* VLDB 2025.
- P12: Wang et al. (2024). *MAC-SQL.* arXiv.
- P13: (2024). *Hallucination Detection for Text-to-SQL.* arXiv. https://arxiv.org/abs/2512.22250
- P14: Sun et al. (2025). *R-Bot.* VLDB 2025.
- P15: Zhou et al. (2025). *GaussMaster.* arXiv. https://arxiv.org/abs/2506.23322
- P16: (2025). *AutoPrep.* VLDB 2025.
- P17: Eltabakh et al. (2024). *RetClean.* VLDB 2024.
- P18: Zhou et al. (2025). *LLM x DATA Survey.* arXiv. https://arxiv.org/abs/2505.18458
- P19: Wehrstein, Binnig (2025). *Foundation Database Models.* CIDR 2025.
- P20: (2023). *Foundation Models for Relational Databases.* arXiv. https://arxiv.org/abs/2305.15321
- P21: Akillioglu et al. (2025). *RDBMS Challenges for LLM Queries.* arXiv. https://arxiv.org/abs/2508.20912
- P22: Schmidt et al. (2025). *SQLStorm.* VLDB 2025.
- P23: (2025). *CatDB.* VLDB 2025.
- P24: Zhou et al. (2025). *CrackSQL.* SIGMOD 2025.
- P25: (2024). *Optimizing LLM Queries in Relational Workloads.* arXiv. https://arxiv.org/abs/2403.05821
- P26: Li et al. (2025). *Data+AI Tutorial.* SIGMOD 2025.
- P27: Leis (2025). *How Good Are Query Optimizers?* VLDB 2025.
- P28: Li (2024). *LLM for Data Management.* VLDB 2024.
