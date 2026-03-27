# Idea Discovery Report

**方向**: 长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制，证据冲突感知的 RAG 推理（Conflict-Aware Retrieval-Augmented Reasoning）
**日期**: 2026-03-18
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

**推荐 Idea: IDEA-01 — Internal Evidence-Selection Geometry in Long-Context Language Models**

长上下文 LLM 与 RAG 在 60%+ 查询上答案一致，但无人解释为什么。本提案通过受控预训练实验（Pythia-410M + Fact-ID 合成世界）+ 因果 activation patching，首次在 LC LLM 内部定位因果性的"证据选择子空间"，并通过与显式 BM25 检索系统的 quantitative match（Pearson r > 0.7）证明 "retrieval-like" 不是 metaphor。经 3 轮 GPT-5.4 迭代评审，最终分数 **8.2/10**（ICML 模拟审稿 R3 给出 Strong Accept）。建议作为 ICML 2026 投稿的首选方向。

**备选 Idea: IDEA-12 — The Credibility-Gap Law**，形式化了 log-odds 空间的可信度阈值法则，预测检索证据何时能覆写参数记忆。战略评分最高（7.6/10），可行性最强（仅需推理，~50 GPU-hours），但需强化理论深度避免沦为 heuristic。

## 文献景观

从 29 篇论文（2024-2026）中识别了 6 个主题和 10 个研究空白。核心发现：

- **冲突检测正从粗粒度走向细粒度**：文档级 → 句子级（CLEAR）→ fact 级（FaithfulRAG）
- **长上下文与 RAG 的 60%+ 功能重叠**仍缺乏机制解释（G1, HIGH）
- **参数化先验的"排斥效应"**开始被理论化但仍是二元建模（G2, HIGH）

详见: `outputs/LANDSCAPE.md`

## Ideas 生成与筛选

| # | 标题 | He 评分 | 可行性 | 最终命运 |
|---|------|---------|--------|----------|
| IDEA-01 | Internal Retrieval Geometry | 16/20 | FEASIBLE | ★ RECOMMENDED — 综合 7.0, 精炼后 8.2/10 |
| IDEA-12 | Credibility-Gap Law | 16/20 | FEASIBLE | ★ BACKUP — 综合 6.7, 精炼后 ~7.0/10 |
| IDEA-04 | Reasoning Commitments as Conflict Amplifiers | 17/20 | FEASIBLE | Phase 3 综合 6.6, CAUTION |
| IDEA-02 | Repulsion Fields | 16/20 | FEASIBLE | Phase 3 综合 5.8, CAUTION (新颖性被压缩) |
| IDEA-08 | Task-Conditioned Arbitration | 16/20 | FEASIBLE | Phase 3 综合 5.2, CAUTION (理论不足) |
| IDEA-03 | Cascade States | 14/20 | FEASIBLE | He 过滤后存活, 未进入 Phase 3 Top 6 |
| IDEA-06 | Contradiction Memory Formation | 14/20 | FEASIBLE W/CAVEATS | He 过滤后存活, 未进入 Phase 3 Top 6 |
| IDEA-11 | Premise Quarantine | 14/20 | FEASIBLE | He 过滤后存活, 未进入 Phase 3 Top 6 |
| IDEA-07 | Latency-Accuracy Frontier | 13/20 | FEASIBLE | He 过滤后存活, 未进入 Phase 3 Top 6 |
| IDEA-09 | ConflictBench | 13/20 | FEASIBLE | He 过滤后存活, 未进入 Phase 3 Top 6 |
| IDEA-10 | Temporary Prior Surgery | 16/20 | FEASIBLE W/CAVEATS | Phase 3 综合 4.5, ABANDON (新颖性 3.5) |
| IDEA-05 | Position × Parametric Preference | 11/20 | FEASIBLE | He 过滤淘汰 (< 12/20) |

## 筛选结果 (会议: ICML)

| 排名 | Idea | 新颖性 | 会议评分 | 战略 | 综合 | 建议 |
|------|------|--------|----------|------|------|------|
| 1 | IDEA-01: Internal Retrieval Geometry | 7.0 | 8.0 | 7.2 | **7.0** | PROCEED |
| 2 | IDEA-12: Credibility-Gap Law | 6.0 | 6.0 | 7.6 | **6.7** | CAUTION |
| 3 | IDEA-04: Reasoning Commitments | 6.5 | 6.0 | 7.2 | **6.6** | CAUTION |
| 4 | IDEA-02: Repulsion Fields | 5.0 | 4.3 | 6.2 | **5.8** | CAUTION |
| 5 | IDEA-08: Task-Conditioned Arbitration | 4.0 | 4.3 | 6.4 | **5.2** | CAUTION |
| 6 | IDEA-10: Temporary Prior Surgery | 3.5 | 4.3 | 5.6 | **4.5** | ABANDON |

## 精炼提案

### Idea 1: Internal Evidence-Selection Geometry — RECOMMENDED
- **综合分**: 7.0/10 (screening) → 8.2/10 (refinement)
- **精炼裁决**: REVISE（达 MAX_ROUNDS, 8.2/10, 使用最佳版本）
- **Method thesis**: LC LLM 在中间层 subject token 位置维护因果性的证据选择子空间，activation patching 可翻转冲突证据接受，且与显式检索系统 functionally matched
- **关键实验**: Fact-ID 受控预训练 (Pythia-410M) + 因果 patching + BM25 检索锚定
- **核心优势**: ICML 模拟 R3 Strong Accept；回答领域最根本的"为什么"问题
- **核心风险**: 受控训练可行性 (Feasibility 6/10)；合成→真实泛化
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: The Credibility-Gap Law — BACKUP
- **综合分**: 6.7/10 (screening) → ~7.0/10 (self-review refinement)
- **精炼裁决**: REVISE（Codex 不可用，Claude self-review）
- **Method thesis**: 存在模型特定的可信度阈值法则——R_evidence - C_prior > τ_model 时模型翻转答案
- **关键实验**: 3模型 × 3域的 flip_rate sigmoid 验证 + held-out 预测
- **核心优势**: 可行性最强 (仅推理); 战略评分最高 (7.6)
- **核心风险**: 理论可能过于同义反复；τ 可能不稳定
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA12.md`

## 淘汰 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-05: Position × Parametric Preference | Phase 2 (He 过滤器) | He 11/20 — 持久性 3, 独特性 2 |
| IDEA-10: Temporary Prior Surgery | Phase 3 (综合筛选) | 新颖性 3.5/10, 与 activation steering 边界太薄 |
| IDEA-08: Task-Conditioned Arbitration | Phase 3 (不推荐ICML) | 理论锚点不足, R3 Reject; 更适合 TMLR |
| IDEA-02: Repulsion Fields | Phase 3 (不推荐ICML) | 纯诊断工具, R1 Reject; 需加因果干预才能冲主会 |

## 全部输出文件

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas
- `outputs/SCREENING_REPORT.md` — 筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-01 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA12.md` — IDEA-12 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-01 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — IDEA-01 评审总结
- `refine-logs/skeleton.md` — IDEA-01 逻辑骨架
- `refine-logs/score-history.md` — IDEA-01 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
