# 筛选后的研究 Idea

**方向**: Final-Layer-Only Test-Time Calibration
**日期**: 2026-03-20
**流程**: 生成 11 个 idea → 可行性过滤 → 新颖性速查 → 影响力过滤 → Prof. He 四维过滤 → 6 个存活
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**Codex thread ID**: 019d0959-2a51-7332-81de-358a1521440b

---

## 存活 Idea（按 He 综合分降序排列）

### Rank 1: Convex Prior Tracking for Streaming Calibration (IDEA-04)
- **论点**: We show that 流式校准可归约为目标类先验的在线凸估计，具有 Õ(√T(1+V_T)) dynamic regret
- **Gap**: G2/G4 — 在线温度更新缺乏收敛保证；校准从未形式化为在线凸优化
- **核心机制**: 把在线校准写成目标先验 π_t 的无标注 mixture likelihood 优化，再通过 log π_t 映射到 bias；在 prior-space 里是凸的
- **为何非显然**: 在线校准看起来是无标签、非凸、不可证的，但在 prior-space 里它是凸的
- **贡献类型**: new method + theory
- **风险**: MEDIUM — 依赖 drifting-prior 假设
- **工作量**: 1 person-week
- **最近工作**: UTS 2019 — delta: offline heuristic → streaming OCO with dynamic regret bound
- **He 分数**: Longevity 5 + Passion 5 + Application 5 + Uniqueness 5 = **20/20**
- **反模式标记**: 无
- **新颖性速查**: LIKELY NOVEL — 无 OCO + 校准交叉工作
- **为何排名第一**: 完美契合用户需求（理论密集、公式丰富、极低资源、快速实验）。将校准问题首次置于在线凸优化框架中，dynamic regret 理论是 ICML 审稿人最爱的语言。实验只需在 cached logits 上运行 streaming update，CPU 即可。正负结果均有价值——若 convexity 不成立则揭示本质非凸性。

---

### Rank 2: Distributionally Robust Final-Layer Calibration (IDEA-08)
- **论点**: We show that 在 predictor 周围的 posterior-ambiguity ball 上最小化最坏情形 proper loss 可产生凸的无标注最后层校准目标
- **Gap**: G1/G4 — 缺乏统一框架；校准从未形式化为 DRO
- **核心机制**: 对 q(y|z) 建 KL/Wasserstein ambiguity set，duality 后变成 margin regularizer + KL(head || source-head)
- **为何非显然**: 最坏情形看上去太保守，但 dual 形式反而给出可算且有证书的目标
- **贡献类型**: new formulation + theory + method
- **风险**: MEDIUM — 需要 duality 推导干净
- **工作量**: 1.5 person-weeks
- **最近工作**: UTS 2019 — delta: heuristic unsupervised loss → DRO objective with certificates
- **He 分数**: Longevity 5 + Passion 5 + Application 4 + Uniqueness 5 = **19/20**
- **反模式标记**: 无
- **新颖性速查**: LIKELY NOVEL — 无 DRO + 最后层校准交叉
- **为何排名第二**: DRO 框架赋予校准问题"鲁棒性证书"，这在 ICML 中极有吸引力。Primal-dual 推导天然产生大量公式。与 Rank 1 互补：一个是 online regret，一个是 worst-case certificate。

---

### Rank 3: Unlabeled Test-Time Calibration Is Unidentifiable without Structure (IDEA-02)
- **论点**: We show that 没有结构假设，任何仅使用无标注目标输入的最后层算法都无法保证校准改善
- **Gap**: G1/G4 — 无统一框架；校准问题的根本极限未知
- **核心机制**: 构造两个具有相同 p(z)/p(logits) 的环境但最优 head 更新方向相反；Le Cam/Fano minimax lower bound
- **为何非显然**: 许多方法默认"熵最小化总有帮助"——该定理证明无结构时这不可能
- **贡献类型**: theoretical result + diagnostic
- **风险**: HIGH — 证明要很干净；但成立则冲击力极大
- **工作量**: 1-1.5 person-weeks
- **最近工作**: UTS 2019 — delta: 显式化隐含假设为不可能性定理
- **He 分数**: Longevity 5 + Passion 5 + Application 3 + Uniqueness 5 = **18/20**
- **反模式标记**: 无
- **新颖性速查**: NEEDS DEEPER CHECK — 2025 年有信息论不可能性定理但在不同设定（binary supervision）
- **为何排名第三**: 不可能性定理是 ICML 的经典高引论文类型。即使证明不完美，negative result 本身就有极高价值。该定理为所有后续方法（包括 Rank 1、2）提供了理论背景——"为什么需要结构假设"。

---

### Rank 4: Posterior Precision Is Instance-Adaptive Temperature (IDEA-05)
- **论点**: We show that 贝叶斯最后层的 posterior predictive 等价（二阶）于实例自适应温度规则
- **Gap**: G3/G7 — 贝叶斯最后层从未连接到测试时校准；T(x) 与 p(T|x) 未形式化
- **核心机制**: 对 W ~ N(μ, Σ) 的 posterior predictive 做二阶展开，得到 T(x) 是 frozen feature 上的二次型
- **为何非显然**: 贝叶斯最后层和 adaptive TS 是两条平行线——该结果把它们合并
- **贡献类型**: new formulation + theory + method
- **风险**: HIGH — 近似和实验都要站得住
- **工作量**: 1.5-2 person-weeks
- **最近工作**: VBLL 2024 — delta: 静态 Bayesian head → test-time shift，给出与 T(x) 的明确等价
- **He 分数**: Longevity 5 + Passion 5 + Application 4 + Uniqueness 4 = **18/20**
- **反模式标记**: 无
- **新颖性速查**: LIKELY NOVEL — 无形式等价建立
- **为何排名第四**: 统一两条研究线的理论结果在 ICML 中有极高引用潜力。二阶展开产生优雅的数学。风险在于近似精度——如果二阶展开不够紧则需要更高阶。

---

### Rank 5: How Much of the Head Must Move? (IDEA-03)
- **论点**: We show that scalar T, vector T, bias shifts, rank-r head updates 构成严格表达力层级
- **Gap**: G1/G7/G8 — 缺乏对不同 head 更新族的系统理解
- **核心机制**: 将各种 head family 写成 logit geometry 的受限变换，给出严格分离例子
- **为何非显然**: 目前只有 empirical ablation，没人说明哪类 shift 从原理上修不回来
- **贡献类型**: theoretical result + diagnostic
- **风险**: LOW — 构造分离例子是可控的
- **工作量**: 1 person-week
- **最近工作**: g-Layers theory (Rahimi 2020) — delta: 从"加层能修"到"层内各更新族的必要/充分层级"
- **He 分数**: Longevity 5 + Passion 5 + Application 3 + Uniqueness 4 = **17/20**
- **反模式标记**: 无
- **新颖性速查**: LIKELY NOVEL — 无此层级刻画
- **为何排名第五**: 低风险的理论贡献，对该领域有结构性价值。可以独立发表也可作为其他 idea 的一个定理子集。实验极简（构造性反例 + 验证）。

---

### Rank 6: Rank-One Is Often Enough: Spectral Fast Weights for Calibration (IDEA-09)
- **论点**: We show that 常见偏移下校准误差在 logit 空间近似低秩，rank-r 更新即可恢复大部分收益
- **Gap**: G8 — In-Place TTT 快权重机制可重新设计为校准目标
- **核心机制**: 无标注目标流上估 source-target logit covariance mismatch，只沿 top eigendirections 更新 ΔW
- **为何非显然**: 默认 covariate shift 需要 full-head 更新，但 miscalibration 往往落在少数谱方向
- **贡献类型**: new method + theory
- **风险**: MEDIUM — 低秩假设不一定总成立
- **工作量**: 1-1.5 person-weeks
- **最近工作**: In-Place TTT 2026 — delta: calibration-specific objective + rank sufficiency theorem
- **He 分数**: Longevity 4 + Passion 4 + Application 4 + Uniqueness 4 = **16/20**
- **反模式标记**: 无
- **新颖性速查**: LIKELY NOVEL — 无谱视角的校准更新
- **为何排名第六**: 理论（谱界）+ 方法（低秩更新）兼具。可与 IDEA-03 或 IDEA-04 互相嵌套。

---

## 淘汰 Idea

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-01 | Bias Is the Right Temperature | He Filter (13/20) | Uniqueness 2 — Alexandari et al. (ICML 2020) "Maximum Likelihood with Bias-Corrected Calibration is Hard-To-Beat at Label Shift Adaptation" 已覆盖核心机制。理论 delta 可能不足以独立发表。 |
| IDEA-06 | Unlabeled Prior-Shift Conformalization | He Filter (15/20) | 排在第 7 位，超出 top 6 目标。保留为备选。PAC prediction sets under label shift (ICLR 2024) 有近似工作。 |
| IDEA-07 | Reliability Transport from Margin Histograms | He Filter (15/20) | 排在第 8 位。假设（源域 reliability curve 不变）较脆弱，限制应用范围。 |
| IDEA-10 | PAC-Bayes for Unlabeled Last-Layer Calibration | He Filter (16/20) | 排在第 7 位（与 IDEA-09 并列），但 PAC-Bayes for Recalibration (2025) 已存在近似工作，Uniqueness 降低。保留为备选。 |
| IDEA-11 | ShiftBench-LLC | He Filter (13/20) | Longevity 3 + Passion 3 — 基准型工作理论密度不足，不符合用户"理论密集容易堆公式"需求 |

---

## 存活 Idea 风险分布
| 风险等级 | 数量 | Idea |
|----------|------|------|
| HIGH | 2 | IDEA-02, IDEA-05 |
| MEDIUM | 3 | IDEA-04, IDEA-08, IDEA-09 |
| LOW | 1 | IDEA-03 |

---

## 建议下一步
1. 对 top 2 idea（IDEA-04、IDEA-08）运行 `/idea-screen` 进行深度多维筛选
2. 对 #1 ranked idea（IDEA-04）运行 `/idea-refine` 迭代精炼
3. 考虑将 IDEA-02（不可能性定理）与 IDEA-04（正结果）打包为"一个 negative + 一个 positive"的完整故事

---

## 方法学说明
- 头脑风暴模型: gpt-5.4 with xhigh reasoning effort
- 过滤流水线: 可行性 → 新颖性速查 → 影响力 → Prof. He 四维过滤 (阈值: 12/20) → 反模式检查
- 新颖性速查为快速检查（每个 idea 2-3 次搜索）；运行 `/idea-screen` 获取深度新颖性验证
- He 分数反映用户明确需求（理论密集、极低资源、ICML 目标）的加权评估
