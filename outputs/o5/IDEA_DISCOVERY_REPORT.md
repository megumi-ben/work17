# Idea Discovery Report

**方向**: Agent/Tool-Use (代理与工具调用)：通过大语言模型内部隐状态进行零样本"反思"（Zero-shot Reflection）
**日期**: 2026-03-18
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的四阶段 idea 发现流程，从 35 篇论文的文献调研出发，生成 10 个候选 idea，经多维筛选和深度精炼，**推荐两个互补的研究方向作为 ICML 投稿**：

1. **IDEA-06: Pre-Verbal Tool-Error Recognition**（综合分 8.1，精炼后 8.2/10）— 因果表征研究，证明 LLM 隐状态在批评文本前已编码工具输出正确性。新颖性最高（8.5/10），ICML 审稿人模拟三审一致 Accept。
2. **IDEA-01: Knowing You Need Search**（综合分 8.0，精炼后 8.0/10）— 在模型失败空间内发现检索可恢复性的隐状态信号，可与不确定性分离。迭代最快，风险最低。

两者互补：IDEA-06 问"模型是否知道工具错了"（post-tool），IDEA-01 问"模型是否知道自己需要工具"（pre-tool）。可合并为一篇强论文，也可分投。

## Literature Landscape

分析了 35 篇论文，横跨 7 个主题领域，识别出 8 个研究空白（3 个 HIGH 置信度）。核心发现：
- 潜在空间推理（COCONUT）证明隐状态可承载推理，但未扩展到 Agent
- 隐状态探测在幻觉检测、正确性验证上成功，但从未应用于工具调用决策
- Agent 反思（Reflexion 系列）全部依赖文本反馈，隐状态作为反思信号从未被测试
- Huang et al. 证明无 oracle 反馈时自纠正失效，但隐状态可能是"内部 oracle"

详见: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | Knowing You Need Search Before You Search | 16/20 | HIGH | **PROCEED** (Rank 2) |
| IDEA-02 | Reflect Before You Speak: Latent Reflection at Tool Boundaries | 18/20 | MEDIUM | CAUTION (Rank 4) |
| IDEA-03 | Trust the Tool Only When the Update Is Coherent | 14/20 | MEDIUM | Eliminated (He filter rank 8) |
| IDEA-04 | Probe-Guided Agent Search | 17/20 | HIGH | **ABANDON** (novelty 3.5) |
| IDEA-05 | Reflection as a Direction: Activation Steering for Post-Tool Skepticism | 14/20 | MEDIUM | Eliminated (He filter rank 9) |
| IDEA-06 | Does the Model Know the Tool Is Wrong? | 15/20 | HIGH | **PROCEED** (Rank 1) |
| IDEA-07 | Introspection Is Not Reflection | 16/20 | HIGH | CAUTION (Rank 3) |
| IDEA-08 | Call the Tool Only if Latent Futures Disagree | 16/20 | LOW-MEDIUM | CAUTION (Rank 5) |
| IDEA-09 | A Preverbal Error Register for Agents | 14/20 | MEDIUM | Eliminated (He filter rank 10) |
| IDEA-10 | Is Reflection a General Skill or a Tool-Specific Heuristic? | 15/20 | MEDIUM | Eliminated (He filter rank 7) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | Recommendation |
|------|------|---------|-------|-----------|-----------|----------------|
| 1 | IDEA-06: Causal Benchmark | 8.5 | 8.0 | 7.8 | **8.1** | PROCEED |
| 2 | IDEA-01: Knowing You Need Search | 8.0 | 7.3 | 8.0 | **8.0** | PROCEED |
| 3 | IDEA-07: Introspection Is Not Reflection | 7.0 | 5.3 | 7.0 | **6.8** | CAUTION |
| 4 | IDEA-02: Latent Reflection | 6.5 | 5.3 | 6.6 | **6.0** | CAUTION |
| 5 | IDEA-08: Latent Futures Disagree | 6.0 | 3.7 | 5.8 | **5.0** | CAUTION |
| 6 | IDEA-04: Probe-Guided Agent Search | 3.5 | 3.3 | 6.0 | **4.6** | ABANDON |

## Refined Proposals

### IDEA-06: Pre-Verbal Tool-Error Recognition — RECOMMENDED

- **综合分**: 8.1/10 (筛选) → 8.2/10 (精炼)
- **精炼 verdict**: REVISE (8.2/10, 3 rounds, 无概念性阻碍)
- **Method thesis**: LLM 隐状态中的线性 error-handling direction 在批评文本前出现，因果地调节 accept/retry 决策，可与泛化异常检测分离。通过匹配流畅损坏在可控工具上识别。
- **Key strength**: 问题极尖锐（"说出来之前就知道了吗？"）；因果设计严格；ICML 审稿人一致认可
- **Key risk**: artifact-free benchmark 构建难度；因果 decoupling test 中 fixed-action 子集可能样本不足
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### IDEA-01: Knowing You Need Search — BACKUP / 互补

- **综合分**: 8.0/10 (筛选) → 8.0/10 (精炼)
- **精炼 verdict**: REVISE (8.0/10, 3 rounds, 无概念性阻碍)
- **Method thesis**: 在 LLM 无工具时回答错误的问题中，SEARCH/ANSWER 决策点的隐状态编码了 oracle 检索是否能挽救答案——可与不确定性和文本特征分离。
- **Key strength**: 概念最清晰（不确定性 ≠ 工具必要性）；迭代极快；低风险
- **Key risk**: semantic entropy protocol 需精确化；oracle 设定与真实搜索的差距需在论文中诚实讨论
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA01.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-03: Trust the Tool (coherent manifold) | Phase 2 (He filter, rank 8) | Uniqueness 3/5 — 几何分析方法较常规 |
| IDEA-05: Activation Steering for Post-Tool Skepticism | Phase 2 (He filter, rank 9) | Uniqueness 3/5 — ASA (2026) 已做工具调用域适配 |
| IDEA-09: Preverbal Error Register | Phase 2 (He filter, rank 10) | Application 3/5 — 偏诊断性，应用场景窄 |
| IDEA-10: Cross-Tool Transfer of Reflection | Phase 2 (He filter, rank 7) | 分数达标但排名靠后 |
| IDEA-04: Probe-Guided Agent Search | Phase 3 (novelty 3.5) | 与 ThoughtProbe / Self-Verification / LiLaVe 重叠过高 |
| IDEA-08: Latent Futures Disagree | Phase 3 (venue Weak Reject) | 与 entropy gating 差异化不足；stable-wrong-belief failure mode |
| IDEA-07: Introspection Is Not Reflection | Phase 3 (CAUTION) | 需更强 self-report baseline 和信息论形式化 |
| IDEA-02: Latent Reflection at Tool Boundaries | Phase 3 (CAUTION) | 上限高但等计算控制争议大 |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成 ideas
- `outputs/IDEAS_FILTERED.md` — 过滤后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-06 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA01.md` — IDEA-01 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-06 精炼过程
- `refine-logs/skeleton.md` — 逻辑骨架
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
