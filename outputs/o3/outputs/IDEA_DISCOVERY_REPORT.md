# Idea Discovery Report

**方向**: 面向分布漂移的可校准 Test-Time Adaptation（Calibration-aware TTA under Shift）
**日期**: 2026-03-19
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

**最佳候选: IDEA-02 "When Entropy Minimization Must Miscalibrate"** — 首次从理论上证明 entropy minimization 在数据固有模糊区域必然恶化校准（Brier Score），给出精确的 temperature phase boundary。经过 3 轮外部 LLM (GPT-5.4) 迭代评审，最终分数 7.4/10，裁决 REVISE（接近 ICML 水平但定理需完全 airtight）。ICML 理论审稿人在模拟中直接给出 Accept。

**备选: IDEA-04 "Adapt or Abstain"** — 首次将 TTA 从"如何适应"重新定义为"是否适应"的决策问题，设计 Counterfactual Update Score (CUS) 指导 adapt/skip/abstain。最终分数 6.8/10，问题建模全新且部署价值高。

**建议下一步**: 优先执行 IDEA-02 的 binary theorem 证明 + synthetic 验证（预计 2-3 周），确认理论可行后扩展到 K-class。IDEA-04 可作为并行探索或后续工作。

## 文献景观

分析了 25 篇论文，覆盖 6 个主题：熵最小化 TTA、BN 统计量校准、校准感知 TTA（emerging）、持续 TTA、后处理校准、新范式 TTA。识别出 10 个研究空白，其中 4 个 HIGH 置信度。核心发现：校准驱动的 TTA 处于早期阶段，EATA-C (TPAMI 2025) 和 CETA (KDD 2024) 是仅有的直接相关工作，均为启发式方法，无理论基础。

详见: `outputs/LANDSCAPE.md`

## Ideas 生成与筛选

| # | 标题 | He 分数 | 可行性 | 命运 |
|---|------|---------|--------|------|
| IDEA-01 | Hysteresis Reveals Miscalibration | 12/20 | FEASIBLE | He 筛选淘汰（独特性低） |
| IDEA-02 | When Entropy Min Must Miscalibrate | 15/20 | FEASIBLE | ✅ PROCEED → 精炼 |
| IDEA-03 | CalibReplay | 15/20 | FEASIBLE | Phase 3 CAUTION |
| IDEA-04 | Adapt or Abstain | 16/20 | FEASIBLE | ✅ PROCEED → 精炼 |
| IDEA-05 | BN Shift to Temperature | 17/20 | FEASIBLE | Phase 3 CAUTION |
| IDEA-06 | BiCal-BN 双层优化 | - | FEASIBLE | 反模式淘汰（A+B stitching） |
| IDEA-07 | Scaling Study | - | FEASIBLE | 影响力淘汰（无新方法） |
| IDEA-08 | Bucket-EM | 14/20 | FEASIBLE | Phase 3 CAUTION |
| IDEA-09 | Input-Space TTA Calibration | 13/20 | FEASIBLE | Phase 3 ABANDON |
| IDEA-10 | State-Conditioned Conformal | 13/20 | FEASIBLE | He 筛选淘汰（超高风险+工作量） |

## 筛选结果 (venue: ICML)

| 排名 | Idea | 新颖性 | 会议分 | 战略分 | 可行性 | 复合分 | 推荐 |
|------|------|--------|--------|--------|--------|--------|------|
| 1 | IDEA-02: Entropy Min Must Miscalibrate | 8.5 | 6.0 | 7.6 | 6.0 | 6.9 | PROCEED |
| 2 | IDEA-04: Adapt or Abstain | 7.5 | 6.0 | 7.8 | 7.0 | 6.9 | PROCEED |
| 3 | IDEA-05: BN Shift to Temperature | 6.5 | 5.3 | 7.0 | 9.0 | 6.7 | CAUTION |
| 4 | IDEA-08: Bucket-EM | 6.5 | 5.3 | 6.4 | 8.0 | 6.4 | CAUTION |
| 5 | IDEA-03: CalibReplay | 5.5 | 4.3 | 6.2 | 8.0 | 5.7 | CAUTION |
| 6 | IDEA-09: Input-Space TTA Calibration | 4.5 | 4.3 | 5.4 | 9.0 | 5.5 | ABANDON |

## 精炼后的提案

### Idea 1: When Entropy Minimization Must Miscalibrate — RECOMMENDED
- **复合分数**: 6.9/10 (screening) → 精炼后 7.4/10
- **精炼裁决**: REVISE (7.4/10, 3 轮)
- **方法论点**: 对 softmax 分类器，降低 logit temperature T 低于 Bayes-compatible temperature T*(x) 必然增加 E[BS|x]
- **关键优势**: 理论 ceiling 最高——ICML 理论审稿人直接给 Accept；首个 entropy-calibration impossibility theorem
- **关键风险**: entropy gradient → temperature bridge 仅为经验观察；定理假设广度
- **提案**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Adapt or Abstain — BACKUP
- **复合分数**: 6.9/10 (screening) → 精炼后 6.8/10
- **精炼裁决**: REVISE (6.8/10, 3 轮)
- **方法论点**: Counterfactual Update Score (CUS) = Δmargin，shadow-probe 估计适应价值，指导 adapt/skip/abstain
- **关键优势**: 问题建模全新；部署价值高（安全关键场景）
- **关键风险**: myopic controller 在 stateful stream 中的效果；proxy 与真实风险的对齐
- **提案**: `refine-logs/FINAL_PROPOSAL_IDEA04.md`

## 淘汰的 Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-01 Hysteresis | Phase 2 (He 筛选) | 独特性低 (2/5)，shadow adaptation 计算代价高 |
| IDEA-06 BiCal-BN | Phase 2 (反模式) | A+B stitching: TTN + 温度缩放的堆叠 |
| IDEA-07 Scaling Study | Phase 2 (影响力) | 无新方法，纯诊断工作 ICML 不适合 |
| IDEA-10 Conformal | Phase 2 (He 筛选) | 超高风险 + 6-8 人周，适合理论导向长期研究 |
| IDEA-09 Input Calibration | Phase 3 (ABANDON) | 单独投稿不够硬，建议并入 IDEA-02 作为诊断章节 |
| IDEA-03 CalibReplay | Phase 3 (CAUTION) | 设计空间与 RoTTA/MemBN/RDumb 过近 |
| IDEA-05 BN→Temperature | Phase 3 (CAUTION) | 新颖性争议：可能被视为 TTN+UTS 重参数化 |
| IDEA-08 Bucket-EM | Phase 3 (CAUTION) | 与 LaSCal+EM 区分度不足 |

## 所有输出文件
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-02 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA04.md` — IDEA-04 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 分数演进
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
