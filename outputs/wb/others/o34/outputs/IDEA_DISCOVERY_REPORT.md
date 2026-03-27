# Idea Discovery Report

**方向**: 对抗性元数据下的真实技能路由：canonicalization 与随机 shortlist 能否抑制 skill hijacking？
**日期**: 2026-03-20
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

**推荐主线论文: ToolShield — Orthogonal Defense Decomposition for Adversarial Tool Selection Hijacking**（IDEA-04，综合得分 7.0/10，精炼后 8.4/10，Verdict: READY）。该论文提出将工具选择劫持的攻击空间分解为内容维度（name/description/schema）和结构维度（order/position），通过结构化 canonicalization 消除内容维度攻击、randomized shortlisting 消除结构维度攻击，实现超加性正交防御。核心贡献是 Orthogonality Index (OI) 的形式化定义及其实验验证。建议立即进入 pilot 实验阶段（1 周内可出首批结果）。

备选理论论文: CertRoute — 通过随机 Shortlisting 实现离散工具选择的认证鲁棒性（IDEA-02，综合得分 6.1/10，精炼后 7.3/10，Verdict: REVISE）。需进一步完善 Clean Selection 假设的验证。

## 文献景观

基于 23 篇论文的系统性调研，识别了 6 个主题和 9 个研究空白。

**核心发现**:
- 工具元数据攻击已形成完整谱系（ToolHijacker 97% AHR, AMA 81-95% ASR, ToolFlood 95% ASR），攻击涵盖 name/description/schema/order 四个维度
- 防御严重滞后：paraphrasing/perplexity filtering 被自适应攻击打破，MindGuard DDG 只是被动检测，MCP 签名/OAuth 是重量级协议层方案
- **关键空白**: 无工作研究元数据 canonicalization 作为主动防御（G1），无工作将 randomized smoothing 应用于工具选择（G2），无统一的四维扰动 benchmark（G3）

详细景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | ToolCanon: 结构化 Canonicalization | 17/20 | FEASIBLE | → 融入 IDEA-04 作为核心组件 |
| IDEA-02 | CertRoute: 认证鲁棒随机 Shortlisting | 17/20 | FEASIBLE WITH CAVEATS | → 精炼为备选理论论文 |
| IDEA-03 | ToolRouteBench: 多维扰动基准 | 14/20 | FEASIBLE | → 淘汰（IDEA-04 已包含） |
| IDEA-04 | ToolShield: 正交防御栈系统性对比 | 17/20 | FEASIBLE | → **推荐主线论文** |
| IDEA-05 | 位置偏差作为攻击放大器 | 13/20 | FEASIBLE | → 淘汰（He Filter, 范围过窄） |
| IDEA-06 | BiasBusters 对抗压力测试 | 14/20 | FEASIBLE | → 融入 IDEA-04 作为动机实验 |
| IDEA-07 | 语义不变性作为 Canonicalization 诊断 | 12/20 | FEASIBLE | → 淘汰（A+B stitching） |
| IDEA-08 | 随机 Shortlisting Regret 紧致界 | 16/20 | FEASIBLE WITH CAVEATS | → 融入 IDEA-02 作为理论组件 |
| IDEA-09 | IB Canonicalization | 15/20 | FEASIBLE WITH CAVEATS | → 淘汰（备选方案） |
| IDEA-10 | Schema 指纹与参数 Canonicalization | 13/20 | FEASIBLE | → 淘汰（He Filter, 范围过窄） |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-04: ToolShield | 8.0 | 5.9 | 7.8 | 7.0 | **7.0** | **PROCEED** |
| 2 | IDEA-06: BiasBusters 压力测试 | 8.0 | 4.8 | 6.2 | 9.0 | 6.7 | CAUTION |
| 3 | IDEA-01: ToolCanon | 8.0 | 4.3 | 7.2 | 7.0 | 6.3 | CAUTION |
| 4 | IDEA-02: CertRoute | 7.0 | 4.8 | 7.2 | 6.0 | 6.1 | CAUTION |
| 5 | IDEA-09: IB Canon | 7.0 | 4.8 | 6.2 | 6.0 | 5.9 | CAUTION |
| 6 | IDEA-08: Regret 界 | 8.0 | 4.0 | 6.2 | 5.0 | 5.6 | CAUTION |

⚠️ Venue 得分施加 0.8× 惩罚（Codex MCP 不可用，自评模式）。

## Refined Proposals

### Idea 1: ToolShield — Orthogonal Defense Decomposition — **推荐**
- **综合得分**: 7.0/10（筛选）→ 8.4/10（精炼后）
- **精炼 Verdict**: READY（2 轮精炼）
- **Method thesis**: 工具选择劫持的攻击空间可分解为内容维度和结构维度，canonicalization（四元组提取+模板重生成）消除内容维度攻击，randomized shortlisting 消除结构维度攻击，组合防御实现超加性效果（通过 Orthogonality Index 量化验证）。
- **Key strength**: 正交性假说将"组合两个防御"提升为"揭示攻击空间的可分解结构"——可被否证的科学假说
- **Key risk**: 攻击代码复现忠实度；canonicalization 可能损失合法工具差异化信息
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: CertRoute — Certified Robustness via Randomized Shortlisting — **备选**
- **综合得分**: 6.1/10（筛选）→ 7.3/10（精炼后）
- **精炼 Verdict**: REVISE（1 轮精炼）
- **Method thesis**: 在 n 个工具中至多 c 个被对抗性污染时，随机采样 k 个工具+多数投票提供认证鲁棒性，认证条件 k < n·p/(1+p)。
- **Key strength**: 首个离散工具选择的认证鲁棒性框架，与 ToolCert 互补
- **Key risk**: Clean Selection 假设（p > 0.5）可能过强；认证界可能过松
- **Proposal**: `refine-logs/round-0-idea02-proposal.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-03: ToolRouteBench | Phase 2 (He Filter) | He Score 14/20，Uniqueness 3（任何团队可做），IDEA-04 已包含基准评估 |
| IDEA-05: 位置偏差放大器 | Phase 2 (He Filter) | He Score 13/20，Longevity 3 + Uniqueness 3，范围过窄 |
| IDEA-07: 语义不变性诊断 | Phase 2 (He Filter + Anti-pattern) | He Score 12/20，A+B stitching flag |
| IDEA-09: IB Canonicalization | Phase 3 (Below recommendation) | Composite 5.9/10，IBProtector 的应用迁移创新度有限 |
| IDEA-10: Schema 指纹 | Phase 2 (He Filter) | He Score 13/20，范围过窄。建议作为 IDEA-04 的 ablation |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成的 ideas（10 个）
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas（6 个）
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后的提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 评审摘要
- `refine-logs/skeleton.md` — 论文骨架
- `refine-logs/score-history.md` — 得分演变
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
