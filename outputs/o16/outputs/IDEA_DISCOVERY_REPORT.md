# Idea Discovery Report

**方向**: 模型知识编辑的涟漪效应：单点修改对关联知识的级联影响
**日期**: 2026-03-19
**会议**: ICML
**管线**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的四阶段管线（文献调研 20 篇论文 → 生成 10 个 idea → 筛选至 6 个 → 深度多维评估 → 精炼 top 2），**EditShadow: Pre-Edit Ripple Prediction via Directional Logit Sensitivity and Conformal Risk Control** 脱颖而出，成为最推荐的 ICML 投稿候选（综合评分 7.8/10，精炼后 8.1/10，裁决 READY）。该方法通过将编辑器近似为低秩虚拟更新、利用 JVP 计算方向性 logit 偏移、再用 conformal risk control 校准为有 FNR 保证的预测集合，首次实现了知识编辑的**事前涟漪预测**——将"编辑-检查"范式转变为"预测-决策-编辑"范式。建议下一步在 RippleEdits 500 条子集上做 skeleton experiment（约 1 周），验证 spillover score 与实际涟漪的 rank correlation。

## 文献景观

分析了 20 篇核心论文，覆盖 5 个主题方向：
1. **涟漪效应评估基准**（6 篇，active）— RippleEdits, MQuAKE, ReCoE, RelEdit, RippleBench, Mirage
2. **涟漪传播方法**（5 篇，active）— ChainEdit, RippleCOT, GIE/SIR, MAKE, EVEDIT
3. **编辑副作用保护**（4 篇，active）— AlphaEdit (ICLR 2025 杰出), WISE, RECT, Pitfalls
4. **机制理解**（4 篇，emerging）— Rethinking KE, KnowledgeSmith, LAND, Why Messy
5. **综述工具**（2 篇，mature）— KE Survey, Mirage

识别了 10 个研究 Gap，其中 4 个 HIGH 置信度：
- G1: 缺乏涟漪效应理论预测模型（**EditShadow 直接填补**）
- G2: 隐式关联知识检测缺失
- G3: 推理时代模型涟漪行为未知
- G4: 序列编辑涟漪叠加规律未明

详见 `outputs/LANDSCAPE.md` | `outputs/LANDSCAPE.json`

## 生成与筛选的 Idea

| # | 标题 | He 评分 | 可行性 | 状态 |
|---|------|---------|--------|------|
| IDEA-01 | EditShadow: Conformal Prediction of Ripple Cones | 17/20 | FEASIBLE | ✅ Phase 4 精炼 → READY |
| IDEA-02 | Latent Ripple Graphs: Infinitesimal Steering | 15/20 | FEASIBLE | ✅ Phase 4 精炼 → REVISE |
| IDEA-03 | Deliberation Amplifies Edits (Reasoning Models) | 15/20 | FEASIBLE W/ CAVEATS | ❌ Phase 3 淘汰 (novelty 3/10) |
| IDEA-04 | Commutator Theory of Ripple Superposition | 17/20 | FEASIBLE | ⚠️ Phase 3 CAUTION (novelty 5/10) |
| IDEA-05 | Cross-Lingual Bridge-Token Mediation | 12/20 | FEASIBLE | ❌ Phase 2 淘汰 (已有 XME 竞争) |
| IDEA-06 | Scaling Law via Anisotropy | 13/20 | FEASIBLE W/ CAVEATS | ❌ Phase 2 淘汰 (He 13/20) |
| IDEA-07 | Budgeted Ripple Editing | 16/20 | FEASIBLE | ❌ Phase 3 淘汰 (novelty 4/10) |
| IDEA-08 | Multimodal Ripple Paths | 14/20 | FEASIBLE W/ CAVEATS | ❌ Phase 2 淘汰 (He 14/20) |
| IDEA-09 | From Ripple to Drift (Causal Mediation) | 17/20 | FEASIBLE | ⚠️ Phase 3 CAUTION (venue 4.3/10) |
| IDEA-10 | Edit Signal Tracing (Path Patching) | 13/20 | FEASIBLE | ❌ Phase 2 淘汰 (He 13/20) |

## 筛选结果 (venue: ICML)

| 排名 | Idea | 新颖性 | 会议评分 | 战略评分 | 可行性 | 综合分 | 建议 |
|------|------|--------|---------|---------|--------|--------|------|
| 1 | EditShadow | 7.0 | 8.0 | 8.0 | 8.0 | **7.8** | PROCEED |
| 2 | Latent Ripple Graphs | 6.0 | 6.0 | 7.4 | 7.0 | **6.5** | CAUTION |
| 3 | Commutator Theory | 5.0 | 6.0 | 7.6 | 8.0 | **6.5** | CAUTION |
| 4 | Causal Mediation | 6.0 | 4.3 | 7.2 | 7.0 | **5.9** | CAUTION |
| 5 | Budgeted Ripple | 4.0 | 3.3 | 6.2 | 6.0 | **4.6** | ABANDON |
| 6 | Deliberation Amplifies | 3.0 | 2.7 | 5.6 | 5.0 | **3.8** | ABANDON |

## 精炼提案

### Idea 1: EditShadow — RECOMMENDED

- **综合评分**: 7.8/10（筛选）→ 8.1/10（精炼后）
- **精炼裁决**: READY（3 轮精炼）
- **方法论点**: 通过将编辑器近似为低秩虚拟更新，用 JVP 计算方向性 logit 偏移（answer-agnostic），再用 conformal risk control 校准为 FNR 有统计保证的预测集合，实现编辑前涟漪锥预测。
- **核心优势**: 
  - 填补 G1 HIGH gap（事前预测）
  - 无需训练——纯线性代数 + 统计校准
  - 低风险（LOW），4 周可出 skeleton
  - 3 位 ICML 审稿人：Accept / Weak Accept / Strong Accept
- **核心风险**: 
  - 一阶近似对大编辑不准
  - Logit L2 范数作为 ripple 代理可能过粗
  - 边际 vs 条件保证的差距
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Latent Ripple Graphs — BACKUP

- **综合评分**: 6.5/10（筛选）→ 7.1/10（精炼后）
- **精炼裁决**: REVISE（3 轮精炼，未达阈值）
- **方法论点**: 用 editor-aligned first-order influence score + paraphrase consistency probing 揭示 LLM 内部隐式知识关联结构，分析模型关联与 KG 的偏离。
- **核心优势**: 
  - 定位为诊断/分析论文
  - 方法数学已 sound（editor-aligned linearization）
  - 发现"模型关联 ≠ KG 关联"的实证证据
- **核心风险**: 
  - 贡献需聚焦（当前分析轴过多）
  - 需验证 influence score 作为测量工具的有效性
  - ICML 分析论文需 1-2 个尖锐发现
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA2.md`

## 淘汰的 Idea

| Idea | 阶段 | 原因 |
|------|------|------|
| Cross-Lingual Bridge-Token (IDEA-05) | Phase 2 (He filter) | He 12/20；已有 XME 范式和多种方法（MEMAT/MPN/MEMLA），独特性 2/5 |
| Scaling Law Anisotropy (IDEA-06) | Phase 2 (He filter) | He 13/20；应用价值 3/5，需大量模型规模实验 |
| Multimodal Ripple (IDEA-08) | Phase 2 (He filter) | He 14/20；工具链不成熟，独特性 3/5 |
| Edit Signal Tracing (IDEA-10) | Phase 2 (He filter) | He 13/20；activation patching 增量有限 |
| Deliberation Amplifies (IDEA-03) | Phase 3 (novelty) | 新颖性 3/10；RippleCOT, EditCoT, CaKE, DeCoT 已覆盖核心现象 |
| Budgeted Ripple (IDEA-07) | Phase 3 (novelty) | 新颖性 4/10；RuleEdit, REACT, AlphaEdit 重叠严重 |
| Commutator Theory (IDEA-04) | Phase 3 (caution) | 综合 6.5，CAUTION；PRUNE, O-Edit 相关，可能被简单 baseline 取代 |
| Causal Mediation (IDEA-09) | Phase 3 (caution) | 综合 5.9，CAUTION；因果识别不可靠，ICML 理论审稿人可能拒绝 |

## 所有输出文件
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成的 idea（10 个）
- `outputs/IDEAS_FILTERED.md` — 筛选后的 idea（6 个）
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — EditShadow 精炼提案（READY）
- `refine-logs/FINAL_PROPOSAL_IDEA2.md` — Latent Ripple Graphs 精炼提案（REVISE）
- `refine-logs/REFINEMENT_REPORT.md` — EditShadow 精炼过程记录
- `refine-logs/skeleton.md` — EditShadow 逻辑骨架
- `refine-logs/score-history.md` — 评分演进
- `refine-logs/REVIEW_SUMMARY.md` — 审稿总结
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — 管线状态（可恢复）
