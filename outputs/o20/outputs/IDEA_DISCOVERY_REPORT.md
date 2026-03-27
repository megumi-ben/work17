# Idea Discovery Report

**方向**: 面向意图遗漏型幻觉的约束覆盖建模
**日期**: 2026-03-19
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次 Idea Discovery Pipeline 针对"面向意图遗漏型幻觉的约束覆盖建模"方向，从 22 篇文献调研出发，经 GPT-5.4 头脑风暴生成 10 个候选 idea，经四阶段筛选（可行性→新颖性→影响力→何炳生4维→反模式→ICML审稿模拟→战略评估）最终推荐两个互补的高潜力研究方向：

**推荐 #1: IDEA-02 — Online Omission Forecasting via Constraint-Aligned Hidden-State Probes**（精炼得分 8.1/10）。这是一个低风险、高可行性的实证贡献：证明 LLM 隐状态包含线性可访问的逐约束终态遗漏信号。3-4 人周可完成，正/负结果均可发表。

**推荐 #2: IDEA-10 — The Prefix Locality Barrier**（精炼得分 7.5/10）。这是一个高风险、高回报的理论贡献：证明 prefix-local 检测器对终态遗漏预测有信息论下界。ICML 理论派审稿人给出 Strong Accept。两个 idea 互为理论与实证的支撑。

## 文献景观

分析了 22 篇论文，识别出 5 个主题和 8 个研究差距。核心发现：

- **意图幻觉**已被正式定义（FAITHQA, ACL 2025），但所有检测方法都是后验的
- **多约束指令分解**假设约束独立（DeCRIM, RECAST），忽视约束间依赖
- **约束感知解码**处于萌芽阶段，未以覆盖率为直接目标
- 最关键的3个HIGH差距: G1(覆盖率形式化缺失), G2(预测性检测缺失), G3(约束依赖未建模)

完整景观: `outputs/LANDSCAPE.md`

## 生成与筛选的 Ideas

| # | 标题 | 何炳生得分 | 可行性 | 最终状态 |
|---|------|-----------|--------|----------|
| IDEA-01 | Soft Set-Cover Decoding for Intent Coverage | 17/20 | FEASIBLE | Phase 3: CAUTION (综合6.9) |
| IDEA-02 | Constraint Hazard Functions / Online Omission Forecasting | 15/20 | FEASIBLE | **Phase 4: 精炼至8.1/10** |
| IDEA-03 | Closure-Aware Constraint Graphs | 14/20 | FEASIBLE | Phase 3: CAUTION (综合6.2) |
| IDEA-04 | The Budgeted Coverage Frontier | 15/20 | FEASIBLE w/ CAVEATS | Phase 3: PROCEED (综合7.0) |
| IDEA-05 | Residual Omission Circuits | 13/20 | FEASIBLE | Phase 2: 何炳生淘汰 |
| IDEA-06 | Counterfactual Recoverability Search | 16/20 | FEASIBLE | Phase 3: CAUTION (综合5.4) |
| IDEA-07 | Coverage Lattice for Cross-Granularity | 13/20 | FEASIBLE | Phase 2: 何炳生淘汰 |
| IDEA-08 | Shapley Coverage Rewards for RL | 14/20 | FEASIBLE | Phase 2: 未进前6 |
| IDEA-09 | Adaptive Constraint Refresh | 14/20 | FEASIBLE | Phase 2: 未进前6 |
| IDEA-10 | Prefix-Only Impossibility of Omission Detection | 15/20 | FEASIBLE w/ CAVEATS | **Phase 4: 精炼至7.5/10** |

## 筛选结果 (venue: ICML)

| 排名 | Idea | 新颖性 | 会议 | 战略 | 综合 | 建议 |
|------|------|--------|------|------|------|------|
| 1 | IDEA-10: Prefix-Only Impossibility | 9.0 | 8.0 | 6.8 | **7.4** | PROCEED |
| 2 | IDEA-02: Online Omission Forecasting | 8.5 | 5.7 | 7.2 | **7.4** | PROCEED |
| 3 | IDEA-04: Budgeted Coverage Frontier | 8.0 | 6.7 | 7.0 | **7.0** | PROCEED |
| 4 | IDEA-01: Soft Set-Cover Decoding | 7.5 | 6.0 | 7.4 | **6.9** | CAUTION |
| 5 | IDEA-03: Closure-Aware Graphs | 7.5 | 4.3 | 6.0 | **6.2** | CAUTION |
| 6 | IDEA-06: Counterfactual Recoverability | 6.5 | 4.3 | 5.4 | **5.4** | CAUTION |

## 精炼后的提案

### Idea 1: IDEA-02 — Online Omission Forecasting via Constraint-Aligned Hidden-State Probes — 推荐

- **综合得分**: 精炼后 8.1/10
- **精炼裁决**: REVISE (8.1/10, 3轮)
- **方法论点**: LLM隐状态包含线性可访问的逐约束终态遗漏信号，可通过共享低秩双线性探针在生成过程中在线提取
- **核心优势**: 风险最低(3-4人周)；正负结果均可发表；直接的部署价值（实时质量监控）
- **核心风险**: AUROC可能≈0.5（但这本身是重要的负面结果）
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA02.md`

### Idea 2: IDEA-10 — The Prefix Locality Barrier — 备选

- **综合得分**: 精炼后 7.5/10
- **精炼裁决**: REVISE (7.5/10, 3轮)
- **方法论点**: 基于Le Cam方法证明prefix-local检测器对终态遗漏预测有非平凡信息论下界
- **核心优势**: ICML理论派审稿人Strong Accept；如果成立是可引用数十年的基础结果
- **核心风险**: 定理形式化需要高精度（当前Method Specificity 6/10）
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

## 淘汰的 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-05 Residual Omission Circuits | Phase 2 (何炳生) | 得分13/20; 激活修补是成熟技术，应用独特性不足 |
| IDEA-07 Coverage Lattice | Phase 2 (何炳生) | 得分13/20; 理论性强但应用价值有限 |
| IDEA-08 Shapley Coverage Rewards | Phase 2 (排名) | 得分14/20但未进前6; SCAR已将Shapley用于RLHF |
| IDEA-09 Adaptive Constraint Refresh | Phase 2 (排名) | 得分14/20但未进前6; 持久性低，可能被架构进步取代 |
| IDEA-06 Counterfactual Recoverability | Phase 3 (CAUTION) | 综合5.4; ICML审稿Weak Reject; 计算成本vs收益不成比例 |
| IDEA-03 Closure-Aware Graphs | Phase 3 (CAUTION) | 综合6.2; 更适合ACL/EMNLP Findings |
| IDEA-01 Soft Set-Cover Decoding | Phase 3 (CAUTION) | 综合6.9; 方法潜力大但需解决latency问题 |

## 所有输出文件

- `outputs/LANDSCAPE.md` — 文献景观
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-10 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA02.md` — IDEA-02 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-10 精炼过程
- `refine-logs/skeleton.md` — IDEA-10 Skeleton
- `refine-logs/score-history.md` — 得分演变
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（支持断点续传）
