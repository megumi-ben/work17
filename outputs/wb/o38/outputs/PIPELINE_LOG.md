# Pipeline Log

**方向**: Final-Layer-Only Test-Time Calibration
**会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Phase 1 完成: 文献调研
- 分析 24 篇论文，识别 9 个研究空白
- 主要主题：(1) Temperature Scaling 方法族（从全局到实例自适应）；(2) 域偏移下的 Post-hoc 校准；(3) 贝叶斯最后一层方法
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- 关键发现：**"只动最后层 + 无标注 + 测试时"的校准统一框架是 HIGH 置信度空白**
- **自动决策**: 进入 Phase 2（Idea 生成），携带全部 9 个已识别空白

## [2026-03-20] Phase 2 完成: Idea 生成
- 通过 GPT-5.4 (xhigh) 生成 11 个 idea，经 He 四维过滤后存活 6 个（阈值 12/20）
- Top ideas:
  1. IDEA-04 Convex Prior Tracking for Streaming Calibration — He 20/20
  2. IDEA-08 Distributionally Robust Final-Layer Calibration — He 19/20
  3. IDEA-02 Impossibility Theorem for Unlabeled Calibration — He 18/20
  4. IDEA-05 Posterior Precision = Instance-Adaptive Temperature — He 18/20
  5. IDEA-03 Expressivity Hierarchy of Head Updates — He 17/20
  6. IDEA-09 Spectral Fast Weights for Calibration — He 16/20
- 淘汰: IDEA-01 (Alexandari 2020 已覆盖), IDEA-06/07 (超出 top 6), IDEA-10 (已有近似工作), IDEA-11 (理论密度不足)
- **自动决策**: 对全部 6 个存活 idea 进入 Phase 3 筛选

## [2026-03-20] Phase 3 完成: Idea 筛选
- 筛选 6 个 idea for ICML，使用新颖性评估 + 审稿模拟 + 战略评估
- **关键发现**: IDEA-04 (原 Rank 1) 因与 online label shift 文献严重重叠被降级为 ABANDON (Novelty 2/10)
- 排名:
  1. IDEA-08 DRO Final-Layer Calibration — Composite 7.5/10, PROCEED
  2. IDEA-02 Impossibility Theorem — Composite 7.5/10, PROCEED
  3. IDEA-03 Expressivity Hierarchy — Composite 7.4/10, PROCEED
  4. IDEA-09 Spectral Fast Weights — Composite 6.7/10, CAUTION
  5. IDEA-05 Posterior Precision = Adaptive T — Composite 5.8/10, CAUTION
  6. IDEA-04 Convex Prior Tracking — Composite 4.4/10, ABANDON (Dai et al. CVPR 2025 已覆盖)
- 建议: PROCEED 3 个 (IDEA-08, IDEA-02, IDEA-03), CAUTION 2 个, ABANDON 1 个
- **自动决策**: 对 top 2 idea (IDEA-08, IDEA-02) 进入 Phase 4 精炼

## [2026-03-20] Phase 4 完成: Idea 精炼
- 精炼 2 个 idea:
  - IDEA-08 DRO Bias Recalibration — 最终分数 7.0/10, Verdict: REVISE, 3 轮
    - 关键升级: (1) full (W,b) → bias-only (2) 删除虚假凸性定理 (3) 证书-优化解耦
    - 剩余问题: ambiguity set 形式化需最终检查
  - IDEA-02 Impossibility Theorem — 最终分数 7.5/10, Verdict: REVISE, 2 轮
    - 关键升级: (1) 4 定理 → 2 定理 (2) ECE → Brier regret (3) 特征空间 → logit 空间
    - 剩余问题: Theorem 1 需更锋利的形式编码
- **自动决策**: 进入 Phase 5 生成最终报告

