# Idea Discovery Report

**方向**: 多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）
**日期**: 2026-03-18
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次全流程 idea 发现聚焦于"多智能体共享记忆中的会话漂移与记忆退化"方向。通过系统文献调研（25篇论文、11个研究空白）、GPT-5.4 头脑风暴（12个 ideas）、四层过滤（可行性/新颖性/影响力/He 4维）、ICML 多维筛选（新颖性深查 + 3审稿人模拟 + 战略评估）和迭代精炼，最终产出两个 venue-ready 提案：

1. **IDEA-02: Read Freshness vs Collective Lock-In** — 精炼评分 8.1/10, READY。首个因果实验证据：在版本化共享记忆中，read freshness 与集体锁定之间存在非单调关系（U-shape）。3-4周可完成。
2. **IDEA-07: Do Shared Rationales Rot?** — 精炼评分 7.9/10, READY。因果实验证明共享 argument traces 比仅共享答案更加速跨 agent 错误传播。3-4周可完成。

**推荐**: 两个 idea 可并行推进，共享部分实验基础设施。IDEA-02 为最稳路径（最短时间、最反直觉发现），IDEA-07 挑战领域核心假设（透明度总是好的）。备选 IDEA-01（Contamination Thresholds, 综合分 7.1）为更高风险/回报的理论方向。

## Literature Landscape

基于 25 篇论文（2024-2026）的系统综述，识别了 5 个主题和 11 个研究空白：

**主要主题**:
1. 多Agent行为漂移的度量与形式化（emerging, 5篇）
2. 多Agent共享记忆架构（active, 10篇）
3. 单Agent记忆管理与遗忘（active, 4篇）
4. 多Agent辩论中的性能退化（active, 5篇）
5. Agent记忆综述与基准（mature, 4篇）

**最关键空白**: G1（漂移-退化因果闭环未建模, HIGH）、G2（记忆一致性模型缺失, HIGH）、G3（共享记忆退化基准不存在, HIGH）

详细景观图: `outputs/LANDSCAPE.md` | 结构化数据: `outputs/LANDSCAPE.json`

## Ideas Generated and Filtered

| # | 标题 | He Score | 可行性 | 状态 |
|---|------|----------|--------|------|
| IDEA-01 | Contamination Thresholds in Shared Conversational Memory | 17/20 | FEASIBLE | → Screening → PROCEED (7.1) |
| IDEA-02 | Stale but Stable (Read Freshness vs Lock-In) | 16/20 | FEASIBLE | → Screening → PROCEED (7.4) → **REFINED: 8.1/10 READY** |
| IDEA-04 | Forgetting Together: Dependency-Aware Pruning | 15/20 | FEASIBLE | → Screening → PROCEED WITH CAUTION (6.9) |
| IDEA-07 | Do Shared Rationales Rot? | 17/20 | FEASIBLE | → Screening → PROCEED (7.2) → **REFINED: 7.9/10 READY** |
| IDEA-09 | Drift as Equilibrium Below Threshold | 16/20 | FEASIBLE | → Screening → PROCEED WITH CAUTION (6.4) |
| IDEA-12 | No Free Merge: Impossibility Results | 16/20 | FEASIBLE | → Screening → PROCEED WITH CAUTION (5.8) |
| IDEA-03 | MemDrift-Bench | 14/20 | FEASIBLE | 淘汰 (He Filter, MEMTRACK overlap) |
| IDEA-05 | Type-Aware Consistency | 15/20 | FEASIBLE | 淘汰 (与 IDEA-02 重叠) |
| IDEA-06 | MemoryScope | 15/20 | FEASIBLE | 淘汰 (From Spark to Fire overlap) |
| IDEA-08 | CausalGuard | 14/20 | FEASIBLE | 淘汰 (A+B stitching) |
| IDEA-10 | One Bad Write | 14/20 | FEASIBLE | 淘汰 (From Spark to Fire overlap) |
| IDEA-11 | Checkpoint on Dissent | 15/20 | FEASIBLE | 淘汰 (dissent mapping risk) |

## Screening Results (venue: ICML)

| 排名 | Idea | 新颖性 | 会议评分 | 战略 | 综合分 | 推荐 |
|------|------|--------|----------|------|--------|------|
| 1 | IDEA-02: Stale but Stable | 8.0 | 6.0 | 7.6 | **7.4** | PROCEED |
| 2 | IDEA-07: Shared Rationales Rot | 7.5 | 6.0 | 7.2 | **7.2** | PROCEED |
| 3 | IDEA-01: Contamination Thresholds | 8.5 | 6.0 | 7.6 | **7.1** | PROCEED |
| 4 | IDEA-04: Forgetting Together | 7.5 | 6.0 | 6.8 | **6.9** | CAUTION |
| 5 | IDEA-09: Drift as Equilibrium | 8.0 | 5.0 | 7.2 | **6.4** | CAUTION |
| 6 | IDEA-12: No Free Merge | 7.0 | 5.0 | 6.6 | **5.8** | CAUTION |

## Refined Proposals

### Idea 1: Read Freshness vs Collective Lock-In (IDEA-02) — RECOMMENDED

- **综合筛选分**: 7.4/10
- **精炼裁决**: READY (评分: 8.1/10, 3 轮)
- **Method thesis**: 在版本化共享记忆中，通过操纵 Read-Lag Policy L(τ) 提供首个因果证据：read freshness 与集体锁定之间非单调（U-shape）。τ=0（最新）在存在错误时最大化锁定，适度 lag 保留"正确少数派"实现自纠错。
- **Key strength**: 反直觉发现 + 精确因果操纵 + 3-4周快速出结果
- **Key risk**: U-shape 可能不显著或被 random masking 解释（均为可发表负结果）
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Do Shared Rationales Rot? (IDEA-07) — BACKUP

- **综合筛选分**: 7.2/10
- **精炼裁决**: READY (评分: 7.9/10, 2 轮)
- **Method thesis**: 在 HotpotQA 多 agent 辩论中，通过 sharing controller 操纵 peers 可见的推理产物类型（ANSWER-ONLY / RATIONALE / PROVENANCE-FILTERED），测量 Incorrect Peer-Claim Adoption Rate (IPAR)。共享 argument traces 比仅共享答案更加速错误跨 agent 传播。
- **Key strength**: 挑战"透明度总是好的"核心假设 + passage-grounded 实验设计
- **Key risk**: Claim 匹配依赖 NLI 分类器质量；5 轮可能不够长
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA07.md`

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-03 MemDrift-Bench | Phase 2 (He Filter) | MEMTRACK (2025) 已覆盖邻近空间；benchmark 赛道拥挤 |
| IDEA-05 Type-Aware Consistency | Phase 2 (He Filter) | 与 IDEA-02 主题重叠 |
| IDEA-06 MemoryScope | Phase 2 (He Filter) | From Spark to Fire (2026) 已提供类似早期预警 |
| IDEA-08 CausalGuard | Phase 2 (He Filter) | A+B stitching 倾向 |
| IDEA-10 One Bad Write | Phase 2 (He Filter) | From Spark to Fire 已建模错误级联 |
| IDEA-11 Checkpoint on Dissent | Phase 2 (He Filter) | dissent-to-memory 映射稳定性风险 |
| IDEA-04 Forgetting Together | Phase 3 (Screening) | PROCEED WITH CAUTION — 缺 formal utility 分析 |
| IDEA-09 Drift as Equilibrium | Phase 3 (Screening) | PROCEED WITH CAUTION — 执行风险高，实验审稿人保留 |
| IDEA-12 No Free Merge | Phase 3 (Screening) | PROCEED WITH CAUTION — Context Lake overlap + ICML audience fit |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 12 个生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 过滤后的 6 个 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-02 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA07.md` — IDEA-07 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-02 精炼过程
- `refine-logs/REFINEMENT_REPORT_IDEA07.md` — IDEA-07 精炼过程
- `refine-logs/skeleton.md` — IDEA-02 逻辑骨架
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
