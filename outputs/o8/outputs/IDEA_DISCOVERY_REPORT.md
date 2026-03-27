# Idea Discovery Report

**方向**: 长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）
**日期**: 2026-03-18
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次 idea discovery pipeline 针对"长上下文中的证据位置偏置与引用失真建模"方向，从 23 篇文献的系统性调研出发，经 GPT-5.4 头脑风暴生成 10 个 ideas，通过 He 四维筛选保留 9 个，经 ICML 三审稿人模拟+新颖性深度验证+战略评估进行多维筛选，最终精炼 top 2 ideas。

**推荐第一优先**: **IDEA-08 — Compositional Position Bias in Multi-Hop Long-Context Reasoning**（综合评分 7.1，精炼评分 7.9/10，裁决 READY）。该工作发现位置偏置在多跳推理中通过修剪可达证据图而超线性复合，并提出逐跳注意力校准（HAR）作为最小充分干预。三位 ICML 模拟审稿人中两位给 Accept。

**推荐备选**: **IDEA-01 — Position-Mediated Citation Distortion: A Causal Audit Protocol**（综合评分 6.7，精炼评分 7.0/10，裁决 REVISE）。该工作建立因果审计协议分解位置偏置对引用忠实性的直接/间接效应。新颖性最高(8.0/10)但 ICML 审稿人对因果识别严谨性要求更高。

## Literature Landscape

基于 23 篇论文的系统性调研，识别出 5 大主题和 8 个研究空白：

**核心主题**:
1. 位置偏置的发现与实证表征（6篇, mature）— U-shaped 性能曲线已充分确立
2. 位置偏置的理论分析与机制理解（4篇, active）— 图论框架、PE 解构
3. 忠实性退化与输出端位置偏置（4篇, active）— 摘要 U-shaped 忠实性、末尾幻觉
4. 去偏方法与实用方案（3篇, active）— 注意力校准、双向注意力、单通道缩放
5. RAG 系统中的证据聚合与位置偏置（6篇, active）— 多 agent 辩论、重排序

**关键 Gaps**: G1(引用失真建模框架缺失), G4(多证据聚合基准缺失), G8(去偏方法在多跳中未验证)

详细景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | 可行性 | 状态 |
|---|-------|----------|--------|------|
| IDEA-01 | Counterfactual Mediation Framework | 16/20 | FEASIBLE | 精炼(Rank 2) |
| IDEA-02 | Debate Does Not Debias | 15/20 | FEASIBLE | 筛选通过(Rank 5) |
| IDEA-03 | Bias Echoes | 14/20 | FEASIBLE | 筛选通过(Rank 6) |
| IDEA-04 | CiteArena Benchmark | 17/20 | FEASIBLE | 筛选通过(Rank 4) |
| IDEA-05 | Plan-Then-Cite | 15/20 | FEASIBLE | 筛选通过(Rank 3) |
| IDEA-06 | Scaling Laws of Citation Distortion | 13/20 | FEASIBLE | 筛选通过(Rank 8) |
| IDEA-07 | PaTH/HoPE Evaluation | 11/20 | FEASIBLE | He筛选淘汰 |
| IDEA-08 | Compositional Position Bias in Multi-Hop | 16/20 | FEASIBLE | **精炼(Rank 1) — RECOMMENDED** |
| IDEA-09 | Impossibility Theorem | 16/20 | FEASIBLE WITH CAVEATS | 筛选淘汰(ABANDON) |
| IDEA-10 | Set-Then-Say | 16/20 | FEASIBLE | 筛选通过(Rank 7) |

## Screening Results (venue: ICML)

| 排名 | Idea | 新颖性 | 会议评分 | 战略评分 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|----------|--------|--------|------|
| 1 | IDEA-08: Multi-Hop Compositional Bias | 7.5 | 6.7 | 7.6 | 7.0 | **7.1** | PROCEED |
| 2 | IDEA-01: Causal Mediation Framework | 8.0 | 4.3 | 7.0 | 9.0 | **6.7** | CAUTION |
| 3 | IDEA-05: Plan-Then-Cite | 7.0 | 5.0 | 6.5 | 8.0 | **6.4** | CAUTION |
| 4 | IDEA-04: CiteArena | 6.5 | 4.3 | 6.8 | 8.0 | **6.1** | CAUTION |
| 5 | IDEA-02: Debate Does Not Debias | 7.5 | 4.3 | 6.6 | 6.0 | **5.9** | CAUTION |
| 6 | IDEA-03: Bias Echoes | 7.0 | 4.5 | 6.0 | 6.0 | **5.7** | CAUTION |
| 7 | IDEA-10: Set-Then-Say | 6.5 | 4.3 | 6.4 | 5.0 | **5.4** | CAUTION |
| 8 | IDEA-06: Scaling Laws | 6.0 | 4.0 | 5.5 | 7.0 | **5.4** | CAUTION |
| 9 | IDEA-09: Impossibility | 4.0 | 2.7 | 5.8 | 4.0 | **3.9** | ABANDON |

## Refined Proposals

### Idea 1: Compositional Position Bias in Multi-Hop Long-Context Reasoning — RECOMMENDED

- **综合评分**: 7.1/10（筛选）→ 7.9/10（精炼后）
- **精炼裁决**: READY（2轮/3轮）
- **Method thesis**: 位置偏置在多跳推理中通过修剪可达证据图而超线性复合；逐跳注意力校准（HAR）通过在每个推理节点重新平衡位置先验来打破复合链
- **关键强项**: 
  - 三组反事实识别实验（独立/联合/桥接救援）提供严格因果支撑
  - HAR算法合约完全可实现（pre-softmax logit校准，无训练）
  - 范围精简到2-hop + 一个合成套件 + HotpotQA + 两个模型规模
- **关键风险**: 超线性假设在更强模型上可能不成立（但负结果同样可发表）
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Position-Mediated Citation Distortion: A Causal Audit Protocol — BACKUP

- **综合评分**: 6.7/10（筛选）→ 7.0/10（精炼后）
- **精炼裁决**: REVISE（2轮/3轮）
- **Method thesis**: 引用失真可通过两阶段硬干预分解为位置偏置的 Controlled Direct Effect（引用格式偏好）和 Interventional Indirect Effect（通过证据选择）
- **关键强项**: 新颖性最高(8.0/10)；问题定义清晰；单一聚焦贡献
- **关键风险**: 因果估量命名需更严谨；ICML理论审稿人可能质疑识别条件
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA01.md`

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-07: PaTH/HoPE Evaluation | Phase 2 (He筛选) | 评分 11/20 — 持久性 3, 独特性 2（评估研究老化快，大实验室更有优势） |
| IDEA-09: Impossibility Theorem | Phase 3 (ABANDON) | 综合分 3.9 — 与 Inverse Permutation Learning (2025) 高度重叠，核心声明被该工作部分反驳 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-08 精炼提案（推荐）
- `refine-logs/FINAL_PROPOSAL_IDEA01.md` — IDEA-01 精炼提案（备选）
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-08 精炼过程
- `refine-logs/skeleton.md` — IDEA-08 逻辑骨架
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
