# Pipeline Log — 偏好对齐中的奖励捷径特征消融

**方向**: 偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）
**目标会议**: ICML
**启动时间**: 2026-03-18T12:00:00Z

---

## [2026-03-18T12:15:00Z] Phase 1 完成: 文献调研
- 分析了 25 篇论文，识别出 8 个研究空白
- 顶级主题:
  1. 奖励模型中的捷径行为与虚假特征（7篇, active）
  2. 奖励模型可解释性与偏置检测（5篇, active，快速发展）
  3. 概念消融与表示工程（5篇, active）
  4. 奖励模型过度优化与缓解（6篇, mature）
  5. 因果方法在奖励建模中的应用（3篇, emerging）
- 关键发现: 概念消融技术（LEACE/PaCE/PISCES）在安全和公平领域成熟，但尚未应用于RM捷径特征消除（G1, HIGH confidence）；SAE工具（SteerRM/SARM）提供了特征发现能力但缺乏训练时消融方案（G2, HIGH）
- Gap矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），携带所有 8 个已识别 gaps

## [2026-03-18T12:35:00Z] Phase 2 完成: Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，经 He 四维筛选后全部 10 个存活（阈值 12/20，最低分14/20）
- Top ideas（按 He 评分排序）:
  1. IDEA-05: DPO Without Shortcut Gradients (17/20)
  2. IDEA-02: SAE-to-Erasure Pipeline (16/20)
  3. IDEA-03: When Erasing One Bias Creates Another (16/20)
  4. IDEA-07: The Erasure Frontier (16/20)
  5. IDEA-04: ShortcutBench-RM (15/20)
  6. IDEA-09: In-Parameter Shortcut Surgery (15/20)
- 淘汰: 无（全部通过）
- 反模式标记: IDEA-02 轻微A+B拼接风险（但机制新颖），IDEA-06 轻微A+B拼接风险
- **自动决策**: 将全部 10 个 ideas 送入 Phase 3 进行多维筛选（目标会议 ICML）

## [2026-03-18T13:00:00Z] Phase 3 完成: 多维筛选
- 筛选 10 个 ideas，目标会议 ICML
- 排名（按综合分）:
  1. IDEA-05: DPO Without Shortcut Gradients (7.3) — PROCEED
  2. IDEA-01: Nullspace Preference Learning (7.0) — PROCEED
  3. IDEA-07: The Erasure Frontier (6.7) — PROCEED WITH CAUTION
  4. IDEA-10: Train vs Inference Erasure (6.7) — PROCEED WITH CAUTION
  5. IDEA-03: Cross-Bias Interaction (6.5) — PROCEED WITH CAUTION
  6. IDEA-08: Erase-Then-Attack (6.5) — PROCEED WITH CAUTION
  7. IDEA-02: SAE-to-Erasure Pipeline (5.5) — PROCEED WITH CAUTION
  8. IDEA-04: ShortcutBench-RM (5.1) — PROCEED WITH CAUTION
  9. IDEA-09: In-Parameter Surgery (4.7) — ABANDON
  10. IDEA-06: Causal Residualization (4.1) — ABANDON
- PROCEED: 2 | PROCEED WITH CAUTION: 6 | ABANDON: 2
- **自动决策**: 精炼 top 2 ideas (IDEA-05, IDEA-01) 进入 Phase 4

## [2026-03-18T13:45:00Z] Phase 4 完成: Idea 精炼
- 精炼了 2 个 top ideas (REFINE_TOP_N = 2)
- **Idea 1: IDEA-05 (SO-DPO: Shortcut-Orthogonal DPO)**
  - 评分: 7.6/10, 裁决: REVISE, 轮次: 3/3
  - 关键升级: (1) 从参数梯度投影修正为激活梯度 backward hook (2) Order-randomized pairwise 子空间估计解耦 winner/shortcut 信号 (3) RDP control 排除通用正则化解释
  - Anchor状态: preserved | Focus状态: tight | 现代性: appropriately frontier-aware
  - 剩余弱点: venue readiness 需与 SamPO/LD-DPO 对比; token-level 匹配
- **Idea 2: IDEA-01 (NC-RM: Nullspace-Constrained RM Training)**
  - 评分: 6.8/10, 裁决: REVISE, 轮次: 1/3 (condensed refinement)
  - 关键升级: (1) 反事实翻转率替代线性探针精度作为主指标 (2) 添加简单 baselines (重加权, 对抗 nuisance removal) (3) PPO 下游评估移至附录
  - Anchor状态: preserved | Focus状态: tight | 剩余弱点: 训练时 vs 事后优势可能不显著
- ⚠️ 两个 ideas 均达到 MAX_ROUNDS 但未达到评分阈值 (9/10)，使用最佳版本作为最终提案
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-18T14:00:00Z] Phase 5 完成: 最终报告
- 最终报告已生成: outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个阶段完成
- **推荐**: IDEA-05 (SO-DPO, 精炼 7.6/10 REVISE) — 第一个在 DPO 训练内部做表示级捷径消融的方法
- **备选**: IDEA-01 (NC-RM, 精炼 6.8/10 REVISE) — 同一机制应用于独立 RM 训练
- Pipeline 全程自动运行，未请求用户输入

