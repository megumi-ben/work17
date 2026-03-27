# Filtered Research Ideas

**Direction**: Shift-Aware Selective Conformal Prediction
**Date**: 2026-03-20
**Pipeline**: Generated 10 ideas -> Feasibility filter (10 pass) -> Novelty quick-check (10 pass, 0 ALREADY DONE) -> Impact filter (10 pass) -> Prof. He 4-dimension filter (threshold 12/20, 10 pass) -> Top 6 selected
**Landscape source**: LANDSCAPE.md (full /lit-survey)
**Codex thread ID**: 019d0957-fc84-76b3-af7b-47f964a1be8e

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: Exchangeability by Trimming: Abstention as Distribution Repair (IDEA-09)
- **Thesis**: 最大有效选择性 conformal 规则可以公式化为最大保留目标子集，其协变量分布可被修剪到与校准近似可交换。
- **Gap addressed**: G5 (TDS→conformal 桥梁), G1 (逐实例最优拒判)
- **Core mechanism**: 求解 max Q(A) s.t. IPM(P_X, Q_X|A) ≤ ε，对偶性将优化器转化为 MMD/OT witness 函数上的阈值，给出具体拒判得分 + O(ε) 覆盖松弛。
- **Non-obvious because**: CP 有效性首先是关于采样方案的声明——修复分布就是修复推断。
- **Contribution type**: new formulation + theoretical result
- **Risk**: MEDIUM — 修复目标需仔细松弛
- **Effort**: 3-5 person-weeks
- **Closest work**: Wasserstein-regularized CP (ICLR 2025) — delta: 选择性修剪目标而非全局膨胀
- **He Score**: Longevity 5 + Passion 5 + Application 4 + Uniqueness 5 = **19/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 搜索未发现将 exchangeability repair 通过 trimming 与 conformal 拒判联系的工作
- **Why this ranks #1**: 范式级创新——将选择性预测重新理解为"分布修复"，理论深刻（IPM 对偶性给出具体算法），公式密集，适合 ICML 理论 track。既有美丽的数学（OT 对偶 → 拒判得分），又有明确的实验方案（MMD witness + k-NN）。

---

### Rank 2: A Phase Transition Between Shift Magnitude and Necessary Rejection (IDEA-03)
- **Thesis**: 任何有限样本有效的选择性 conformal 预测器必须拒绝至少密度比尾部使得 conformal 分位数统计不可识别的区域。
- **Gap addressed**: G2 (覆盖缺口→最优拒判率)
- **Core mechanism**: 将 accepted-set 覆盖归约为加权分位数检验。N_eff(A) 低于临界阈值时构造 indistinguishable 对，给出拒判率下界。
- **Non-obvious because**: 领域认为更好的不确定性得分能拯救覆盖——该定理说障碍是信息论的。
- **Contribution type**: theoretical result / negative result
- **Risk**: HIGH — 需要尖锐 minimax 下界
- **Effort**: 4-6 person-weeks
- **Closest work**: Barber et al. AoS 2023 — delta: 必要拒判定律
- **He Score**: Longevity 5 + Passion 5 + Application 3 + Uniqueness 5 = **18/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无现有偏移下 conformal 必要拒判率的 minimax 下界
- **Why this ranks #2**: 不可能性定理是最高级别的理论贡献。若成功，将永久改变领域对"偏移下能保证什么"的理解。负结果本身即可发表。风险高但回报极大。

---

### Rank 3: When Do Conformal Scores Suffice for Shift-Aware Abstention? (IDEA-04)
- **Thesis**: 仅基于 conformal 得分的拒判当且仅当似然比在局部覆盖缺口上满足单调似然比关系时才最优，否则任意次优。
- **Gap addressed**: G3 (conformal 得分作为偏移检测器)
- **Core mechanism**: 最优 gate = Neyman-Pearson 检验 on Δ(x)。得分拒判最优 ⟺ s(x) 是该检验充分统计量 ⟺ 单调似然比。反例：匹配得分直方图但有害区域不同。
- **Non-obvious because**: 常见信念"大 conformal 得分 = 检测到偏移"在安全/不安全点共享得分直方图时失败。
- **Contribution type**: theoretical result / diagnostic / negative result
- **Risk**: HIGH — 精确刻画要求严格
- **Effort**: 4-5 person-weeks
- **Closest work**: SCRC (2025) — delta: 偏移下得分拒判的充分性/不可能性定理
- **He Score**: Longevity 5 + Passion 5 + Application 3 + Uniqueness 5 = **18/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无现有 conformal 得分用于偏移拒判的充分性刻画
- **Why this ranks #3**: 与 Rank 2 并列的深度理论贡献。直接挑战"得分越大越应拒判"的常见假设。反例部分极具教学价值，正面刻画指导实践。

---

### Rank 4: Per-Instance Effective Sample Size Governs Shift-Aware Selective Conformal Prediction (IDEA-01)
- **Thesis**: 逐实例有效校准样本量 N_eff(x) 决定了是否应预测，coverage gap ≤ c·√(log(1/δ)/N_eff(x)) + nuisance。
- **Gap addressed**: G1 (逐实例拒判), G4 (权重误差)
- **Core mechanism**: 局部加权 + N_eff 阈值 gate。偏移下主要失败是局部校准质量不足，非模型熵。
- **Non-obvious because**: 直觉说"用预测不确定性"，但根因是局部校准样本不够。
- **Contribution type**: new method + theoretical result
- **Risk**: LOW — 加权集中不等式 + 简单 gate
- **Effort**: 2-3 person-weeks
- **Closest work**: Tibshirani et al. Weighted CP — delta: 逐实例 gate + 非渐近局部最优性
- **He Score**: Longevity 5 + Passion 4 + Application 4 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #4**: LOW risk solid contribution。数学清晰（集中不等式 → gate），实验快速（frozen features + 2D Gaussian），适合与 Rank 2 或 3 组合成一篇论文的"constructive 部分"。

---

### Rank 5: Weight Clipping Becomes Valid When It Is an Abstain Policy (IDEA-02)
- **Thesis**: 重要性权重裁剪从有偏启发式变成有效选择性 CP 规则——在权重本应被裁剪的点上拒判即可恢复有效性。
- **Gap addressed**: G1 (逐实例拒判), G4 (权重误差)
- **Core mechanism**: A_τ(x) = 1{ŵ(x) ≤ τ}。在 accepted 点上运行加权 CP → 精确选择性覆盖。方差-拒判前沿在 τ 中显式。
- **Non-obvious because**: 裁剪区域 = 拒判集是一个重新概念化，非简单组合。
- **Contribution type**: new method / diagnostic
- **Risk**: LOW — 干净的重新解释
- **Effort**: 1-2 person-weeks
- **Closest work**: CLISF weight clipping (2025) — delta: 裁剪是决策规则而非近似工具
- **He Score**: Longevity 4 + Passion 4 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: ⚠️ 轻度 "A+B stitching" 嫌疑——但实质是概念重构而非简单组合，裁剪区域=拒判集是新洞察
- **Quick novelty**: NEEDS DEEPER CHECK — CLISF 论文存在，但角度不同（方差 reduction vs 拒判规则）
- **Why this ranks #5**: 极高的性价比——1-2 周即可完成，证明简洁，实践者立即可用。适合作为论文的 warm-up result 或独立 workshop paper。

---

### Rank 6: Risk-Coverage Curves Under Shift Are Quantile-Transport Warps (IDEA-08)
- **Thesis**: 目标 risk-coverage 曲线 = 源曲线 ∘ 分位数 transport map + 条件误差漂移残差。
- **Gap addressed**: G8 (偏移下 RC 曲线理论)
- **Core mechanism**: gate A_t(x) = 1{u(x) ≤ t} → R_Q(c) = R_P(T(c)) + residual, T = F_P ∘ F_Q⁻¹。无标签数据可识别 T。
- **Non-obvious because**: RC 曲线退化大部分只是一维分位数传输，可在看到标签前预测。
- **Contribution type**: theoretical result / diagnostic
- **Risk**: MEDIUM — 主要是分解，非新预测器
- **Effort**: 2-3 person-weeks
- **Closest work**: Ortiz 2026 VQA abstention — delta: 形式化 transport 定理 + 可测失败项
- **He Score**: Longevity 4 + Passion 5 + Application 3 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #6**: 优雅的理论诊断工具。虽然不直接给出新算法，但分解本身高度可引用，且实验只需 frozen features + 1D transport。适合作为论文的理论贡献之一。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-05 | Localized Exchangeability Testing | He Filter (15/20 → 保留但未进入 Top 6) | Uniqueness 3 — 分区选择较 ad hoc，容易被复制；相比 IDEA-09 (同类但更优雅) 缺乏范式级创新 |
| IDEA-06 | Orthogonal Selective CP | He Filter (15/20 → 保留但未进入 Top 6) | Uniqueness 3 — 是 Yang et al. DR calibration 的自然扩展，增量性强 |
| IDEA-07 | E-Process Gating | He Filter (15/20 → 保留但未进入 Top 6) | Application 3 — 在线设置虽然重要但对 ICML 审稿人略显小众 |
| IDEA-10 | 2D Abstention Frontier | He Filter (12/20 → 临界) | Uniqueness 2, Longevity 3 — 较直接的 LTT 扩展，方法论新颖度不够 |

**注**: IDEA-05/06/07 分数尚可(15/20)，作为备选方案仍有价值。IDEA-05 可与 IDEA-09 结合（局部检验→修复），IDEA-06 可增强 IDEA-01 的权重鲁棒性。

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-03 (Phase Transition), IDEA-04 (Score Sufficiency) |
| MEDIUM | 2 | IDEA-09 (Trimming Repair), IDEA-08 (RC Curve Transport) |
| LOW | 2 | IDEA-01 (N_eff Gating), IDEA-02 (Clipping = Abstention) |

---

## 建议的组合策略

**最佳单篇论文**: 将 IDEA-09 (范式) + IDEA-03 (下界) + IDEA-01 (constructive 算法) 组合：
1. 先证不可能性定理 (IDEA-03)：偏移下必须拒判多少
2. 给出 trimming formulation (IDEA-09)：最优拒判 = 分布修复
3. 实用算法 (IDEA-01)：N_eff gate 作为可计算的近似
4. 诊断工具 (IDEA-08)：RC 曲线 transport 分解作为分析工具

这样一篇论文有"不可能性 + 最优公式化 + 可计算方法 + 诊断"的完整故事，极适合 ICML。

**备选策略**: IDEA-02 (Clipping = Abstention) 作为 workshop paper 或独立短文快速发表。

---

## Suggested Next Steps
1. 运行 `/idea-screen` 对 top 6 ideas 进行深度多维筛选
2. 运行 `/idea-refine` 对 #1 ranked idea 进行迭代精炼
3. 考虑组合策略，将互补的 ideas 整合为一篇完整论文

---

## Methodology Notes
- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility -> Novelty quick-check (6 WebSearch rounds) -> Impact -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- Novelty checks are quick (2-3 searches per idea); run `/idea-screen` for deep novelty verification
- Prof. He 评分中 Passion 默认 4-5 (用户明确要求理论密集，故理论重的 ideas 获得更高 Passion 分)
