# Idea Discovery Report

**方向**: 检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害
**日期**: 2026-03-18
**会议**: ICML
**流水线**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本流水线从"检索-推理干扰效应"方向出发，经过文献调研（25 篇论文，8 个 Gap）、Idea 生成（10 个 → 6 个推荐）、ICML 三维筛选（6 个 → 2 个 PROCEED）和深度精炼（3 轮迭代评审），最终产出两个 venue-ready 的研究提案：

**推荐 #1: Interference Phase Diagrams**（综合 7.2 → 精炼 8.3/10, READY）— 首次将检索-推理干扰统一到 (V, D, O) 低维可预测相空间，并证明边界因推理类型而异。3-4 人周，~200 GPU-hours。

**推荐 #2（备选）: Propagation Coefficients**（综合 7.1 → 精炼 8.1/10, near READY）— 首次用状态转移模型定量刻画检索干扰在推理链中的逐步传播、衰减与自修正。4-5 人周，~300 GPU-hours。

两个 idea 高度互补：相图描述干扰的**静态结构**，传播系数描述干扰的**动态过程**。建议先执行 IDEA-01（更快、更低风险），再用其结果指导 IDEA-04 的实验设计。

## Literature Landscape

基于 25 篇论文的系统调研识别了 7 个研究主题和 8 个研究空白。核心发现：**推理瓶颈已超越检索瓶颈**——Graph-RAG 检索覆盖 77-91% 但准确率仅 35-78%，73-84% 错误为推理失败 (Zarinkia et al., 2026)。

详细景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | 可行性 | 状态 |
|---|-------|----------|--------|------|
| IDEA-01 | Phase Diagrams of Retrieval-Reasoning Interference | 16/20 | FEASIBLE | ✅ PROCEED → READY (8.3/10) |
| IDEA-02 | Reasoning Elasticity Across Types | 14/20 | FEASIBLE | 未推荐（可合并入 IDEA-01） |
| IDEA-03 | Value-of-Information Controller | 15/20 | FEASIBLE WITH CAVEATS | ⚠️ CAUTION (5.6) |
| IDEA-04 | Propagation Coefficients | 16/20 | FEASIBLE | ✅ PROCEED → near READY (8.1/10) |
| IDEA-05 | Answer-Invariant Shortcut Tests | 17/20 | FEASIBLE | ⚠️ CAUTION (5.9, 不适合 ICML) |
| IDEA-06 | Quarantine Before Integration | 15/20 | FEASIBLE WITH CAVEATS | ❌ ABANDON (4.8) |
| IDEA-07 | Text vs Graph Interference | 13/20 | FEASIBLE | 未推荐 |
| IDEA-08 | Scaling Laws of Interference | 12/20 | FEASIBLE WITH CAVEATS | 未推荐 |
| IDEA-09 | Evidence Bitrate as Control Knob | 17/20 | FEASIBLE | ⚠️ CAUTION (5.6, 需补理论) |
| IDEA-10 | Causal Mediation of Retrieved Tokens | 14/20 | FEASIBLE WITH CAVEATS | 未推荐 |

## Screening Results (venue: ICML)

| 排名 | Idea | 新颖性 | 会议分 | 战略分 | 可行性 | 综合分 | 建议 |
|------|------|--------|--------|--------|--------|--------|------|
| 1 | IDEA-01: Phase Diagrams | 8.0 | 6.0 | 7.4 | 8.0 | **7.2** | PROCEED |
| 2 | IDEA-04: Propagation Coefficients | 8.5 | 6.0 | 7.4 | 7.0 | **7.1** | PROCEED |
| 3 | IDEA-05: Shortcut Tests | 5.5 | 4.0 | 6.8 | 9.0 | **5.9** | CAUTION |
| 4 | IDEA-09: Evidence Bitrate | 6.0 | 4.3 | 7.0 | 6.0 | **5.6** | CAUTION |
| 5 | IDEA-03: VoI Controller | 5.5 | 4.3 | 6.4 | 7.0 | **5.6** | CAUTION |
| 6 | IDEA-06: Quarantine | 5.0 | 3.3 | 6.0 | 6.0 | **4.8** | ABANDON |

## Refined Proposals

### Idea 1: Interference Phase Diagrams — RECOMMENDED
- **综合筛选分**: 7.2/10
- **精炼裁决**: READY (8.3/10, 3 轮)
- **Method Thesis**: Conditional on evidence availability, retrieval-induced context interference can be predicted from (V, D, O) with reasoning-type interaction terms
- **关键强项**: 最高 Problem Fidelity (9/10)；将散落单轴观察统一为可预测框架；迁移验证设计
- **关键风险**: 线性-二次模型可能过简；相图隐喻可能被认为过度包装
- **提案**: `refine-logs/FINAL_PROPOSAL.md`
- **规模**: 3-4 人周, ~200 GPU-hours + ~$800 API

### Idea 2: Propagation Coefficients — BACKUP
- **综合筛选分**: 7.1/10
- **精炼裁决**: near READY (8.1/10, 3 轮)
- **Method Thesis**: End-to-end retrieval interference follows a state-transition model where per-hop transitions P(State_{k+1}|State_k, type, R_{k+1}) capture cascade dynamics
- **关键强项**: 最高新颖性 (8.5/10)；唯一获得 ICML Tier 1 评价；动力系统视角
- **关键风险**: Hop 标注噪声；注入扰动与自然级联的 gap；70B 模型计算需求
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA04.md`
- **规模**: 4-5 人周, ~300 GPU-hours

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-02: Reasoning Elasticity | Phase 2 (未推荐) | He 分 14/20; 可合并入 IDEA-01 |
| IDEA-07: Text vs Graph | Phase 2 (未推荐) | He 分 13/20; 范围窄，可作为 IDEA-01 子实验 |
| IDEA-08: Scaling Laws | Phase 2 (未推荐) | He 分 12/20; 独特性低 (2/5)，大实验室优势明显 |
| IDEA-10: Causal Mediation | Phase 2 (未推荐) | He 分 14/20; 需特定模型激活访问，arXiv 2410.00857 已部分覆盖 |
| IDEA-05: Shortcut Tests | Phase 3 (CAUTION) | ICML 不适合 (审稿人: benchmark ≠ ICML 贡献); 建议改投 EMNLP/ACL |
| IDEA-09: Evidence Bitrate | Phase 3 (CAUTION) | ICML Theoretician 评 Reject ("bitrate 是隐喻非理论"); 需补信息论框架 |
| IDEA-03: VoI Controller | Phase 3 (CAUTION) | 赛道拥挤 (Stop-RAG/FLARE/Self-RAG/DRAGIN); 差异化困难 |
| IDEA-06: Quarantine | Phase 3 (ABANDON) | 综合 4.8; 缺理论锚点; 审稿人一致认为像 prompt design |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成 idea（10 个）
- `outputs/IDEAS_FILTERED.md` — 过滤后 idea（6 个推荐 + 4 个存活）
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-01 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA04.md` — IDEA-04 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-01 精炼过程
- `refine-logs/skeleton.md` — IDEA-01 逻辑骨架
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — 流水线状态（可恢复）
