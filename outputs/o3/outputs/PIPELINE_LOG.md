# Pipeline Log: Calibration-aware TTA under Shift

**方向**: 面向分布漂移的可校准 Test-Time Adaptation
**会议**: ICML
**启动时间**: 2026-03-19T18:00:00Z

---

## [2026-03-19T18:15:00Z] Phase 1 完成: 文献调研
- 分析了 25 篇论文，识别出 10 个研究空白
- 主要主题: (1) 熵最小化 TTA 及其稳定性 (2) BN 统计量校准 (3) 校准感知 TTA
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），使用所有已识别的 10 个 gaps

## [2026-03-19T18:35:00Z] Phase 2 完成: Idea 生成
- 通过 gpt-5.4 (xhigh reasoning) 生成 10 个 ideas，经过可行性/新颖性/影响力/何炳生4维筛选后存活 6 个
- 排名 Top Ideas:
  1. IDEA-05: From BN Shift to Temperature (He 17/20)
  2. IDEA-04: Adapt or Abstain (He 16/20)
  3. IDEA-03: CalibReplay (He 15/20)
  4. IDEA-02: When Entropy Min Must Miscalibrate (He 15/20)
  5. IDEA-08: Bucket-EM (He 14/20)
  6. IDEA-09: Input-Space TTA Calibration (He 13/20)
- **自动决策**: 对全部 6 个存活 ideas 在 Phase 3 进行深度筛选

## [2026-03-19T19:05:00Z] Phase 3 完成: 多维筛选
- 对 6 个 ideas 进行 ICML 审稿人模拟（gpt-5.4 xhigh）+ 新颖性深度验证 + 战略评估
- 排名（按复合分数）:
  1. IDEA-02: When Entropy Min Must Miscalibrate — 6.9 — **PROCEED**
  2. IDEA-04: Adapt or Abstain — 6.9 — **PROCEED**
  3. IDEA-05: BN Shift to Temperature — 6.7 — CAUTION
  4. IDEA-08: Bucket-EM — 6.4 — CAUTION
  5. IDEA-03: CalibReplay — 5.7 — CAUTION
  6. IDEA-09: Input-Space TTA Calibration — 5.5 — ABANDON
- 推荐: PROCEED 2 个, CAUTION 3 个, ABANDON 1 个
- **自动决策**: 对 Top 2 ideas (IDEA-02, IDEA-04) 进行 Phase 4 深度精炼 (REFINE_TOP_N=2)

## [2026-03-19T19:45:00Z] Phase 4 完成: Idea 精炼

### IDEA-02: When Entropy Minimization Must Miscalibrate
- **轮次**: 3/3 (MAX_ROUNDS)
- **最终分数**: 7.4/10
- **最终裁决**: REVISE
- **锚点状态**: preserved
- **聚焦状态**: tight — 一个定理 + 一个 lemma + 一个 corollary
- **现代性状态**: appropriately frontier-aware (ViT-B/16 frozen features)
- **关键方法升级**: (1) Logit-space 径向/切向分解 (2) Binary temperature phase boundary theorem (3) 从 BN-specific 升级为 logit-level
- **剩余关注**: entropy gradient → temperature bridge 是经验观察而非证明
- ⚠️ 达到 MAX_ROUNDS 但未达 score threshold 9/10。使用最高分版本。

### IDEA-04: Adapt or Abstain
- **轮次**: 3/3 (MAX_ROUNDS)
- **最终分数**: 6.8/10
- **最终裁决**: REVISE
- **锚点状态**: preserved (revised from Round 1)
- **聚焦状态**: tight — Counterfactual Update Score + myopic decision rule
- **关键方法升级**: (1) 从 bandit → shadow-copy myopic scorer (2) CUS = Δmargin (3) 明确 per-step excess-risk bound
- **剩余关注**: myopic controller 在 stateful stream 中的效果需经验验证
- ⚠️ 达到 MAX_ROUNDS 但未达 score threshold 9/10。使用最高分版本。

- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-19T19:55:00Z] Phase 5 完成: 最终报告
- 生成 IDEA_DISCOVERY_REPORT.md 汇总全流程
- **推荐 IDEA-02** (When Entropy Min Must Miscalibrate) 作为首选，精炼分数 7.4/10
- **备选 IDEA-04** (Adapt or Abstain) 作为第二选择，精炼分数 6.8/10
- Pipeline 完成。所有输出已保存。

