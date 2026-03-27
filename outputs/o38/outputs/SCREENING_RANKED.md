# 筛选结果：Idea 排名

**方向**: Final-Layer-Only Test-Time Calibration
**会议**: ICML
**日期**: 2026-03-20
**筛选数量**: 6

## 排名总览

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | 建议 |
|------|------|---------|-------|-----------|-------------|-----------|------|
| 1 | IDEA-08 DRO Final-Layer Calibration | 7.0 | 7.3 | 8.0 | 8.0 | **7.5** | PROCEED |
| 2 | IDEA-02 Impossibility Theorem | 8.0 | 6.0 | 7.8 | 9.0 | **7.5** | PROCEED |
| 3 | IDEA-03 Expressivity Hierarchy | 8.0 | 6.0 | 7.4 | 9.0 | **7.4** | PROCEED |
| 4 | IDEA-09 Spectral Fast Weights | 6.0 | 5.7 | 7.0 | 9.0 | **6.7** | CAUTION |
| 5 | IDEA-05 Posterior Precision = Adaptive T | 5.0 | 4.3 | 7.0 | 8.0 | **5.8** | CAUTION |
| 6 | IDEA-04 Convex Prior Tracking | 2.0 | 2.7 | 5.6 | 9.0 | **4.4** | ABANDON |

## 各 Idea 详细报告

### Rank 1: IDEA-08 Distributionally Robust Final-Layer Calibration — PROCEED

#### Module A: 新颖性
- **分数**: 7/10
- **关键差异化**: 后验模糊集 DRO 用于测试时 frozen backbone + final head 的无标注校准，附带显式校准证书
- **最近工作**: Zhang et al. 2021 (DRO for label shift, 但在训练时); UTS 2019 (无监督但 ad-hoc)
- **核心发现**: Strong duality 本身不新（DRO 常规），但 unlabeled final-layer calibration 的 DRO formulation + calibration certificates 确实是新的
- **定位建议**: 强调"bridging DRO and post-hoc calibration under shift"，勿过度推销 strong duality 本身

#### Module B: ICML 审稿模拟
- R1 (Applied): **Accept** — DRO 视角对部署友好，天然提供保守性和证书
- R2 (Empiricist): **Weak Reject** — 需要跨视觉/文本/长尾 shift 的广泛实证
- R3 (Theoretician): **Strong Accept** — formulation+duality+convexity+certificate 完整理论-method 论文
- **Meta Review**: **Accept** — 核心争议在于是 routine DRO transplantation 还是真正新 formulation。若理论-实验双强，有 Best Paper dark horse 潜力
- **最大风险**: strong duality 被视为 routine；robust objective 过保守；certificate 与真实风险脱钩

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 9/10 | DRO + 校准是持久框架，不依赖特定架构 |
| Roadmap Viability | 8/10 | Paper 2: 不同 ambiguity set 比较; Paper 3: 多目标 DRO (accuracy+calibration) |
| Application Grounding | 8/10 | 校准证书直接对接安全关键部署（医疗、自动驾驶） |
| Execution Uniqueness | 7/10 | 需要 DRO + 校准双重专业知识 |
| Iteration Readiness | 8/10 | 凸优化在 cached logits 上运行，快速迭代 |

---

### Rank 2: IDEA-02 Unlabeled Test-Time Calibration Is Unidentifiable without Structure — PROCEED

#### Module A: 新颖性
- **分数**: 8/10
- **关键差异化**: 针对 unlabeled test-time last-layer calibration 的不可能性定理，此前不存在
- **最近工作**: "Disproving Feasibility" 2025 (binary supervision 设定，非 unsupervised shift); Alexandari 2020 (提到 intractability 但未证明)
- **定位建议**: "Foundations paper: impossibility without structure, then tight positive results under minimal structure"

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — 问题定义锋利，但需要 practitioners 可用的判别流程
- R2 (Empiricist): **Weak Reject** — 需要多类/多架构/多 shift 的受控实验验证现实相关性
- R3 (Theoretician): **Accept** — 最有 ICML 味道，minimax lower bound + matching positive results 是很强的理论叙事
- **Meta Review**: **Weak Accept** — 核心争议在于是"真正改变社区认知的负结果"还是"定义很窄的 impossibility"
- **最大风险**: impossibility scope 过窄；positive side 不够强；经验验证不足

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 9/10 | 不可能性定理是永恒的，定义了问题的根本边界 |
| Roadmap Viability | 7/10 | Paper 2: 不同结构假设下的正结果; Paper 3: 实用诊断工具包 |
| Application Grounding | 7/10 | 直接告诉从业者何时 UTC 是徒劳的 |
| Execution Uniqueness | 7/10 | 需要强理论能力，不易被工程实验室抢先 |
| Iteration Readiness | 9/10 | 证明 + 合成验证，纯 CPU |

---

### Rank 3: IDEA-03 How Much of the Head Must Move? — PROCEED

#### Module A: 新颖性
- **分数**: 8/10
- **关键差异化**: 首次在单层内对 scalar T / vector T / bias / rank-r 更新建立严格表达力层级
- **最近工作**: g-Layers (Rahimi 2020, 证明加层有帮助但不刻画层内层级); PTS (Tomani 2021, 更丰富的温度族更好但无严格分离)
- **定位建议**: "Theory paper that organizes the calibrator design space and explains when richer head motion is actually necessary"

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — hierarchy 清楚，结论可直接转化为方法选择指导
- R2 (Empiricist): **Accept** — 消融空间天然清晰，适合做严谨受控实验
- R3 (Theoretician): **Weak Reject** — 优雅但更像 taxonomy；需超越 expressivity 给出 estimation/sample complexity
- **Meta Review**: **Accept** — 核心争议在于"清晰重要的理论刻画"vs"高质量 taxonomy"。很可能成为被广泛引用的标准参照系
- **最大风险**: 只证明表达能力不证明统计意义；separation 依赖人工例子；实验无法转成可执行规则

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | 表达力层级是基础性参考点 |
| Roadmap Viability | 7/10 | Paper 2: 层级内的 sample complexity; Paper 3: 自适应选择器 |
| Application Grounding | 7/10 | 从业者的 calibrator 选择决策图 |
| Execution Uniqueness | 6/10 | 需要强理论能力但构造可控 |
| Iteration Readiness | 9/10 | 构造性证明 + 小规模验证 |

---

### Rank 4: IDEA-09 Rank-One Is Often Enough — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 6/10
- **关键差异化**: 校准特异的低秩结构声明 + 谱截断界
- **最近工作**: In-Place TTT 2026 (accuracy 目标, 无谱分析); LoRA-style adaptation (通用，非校准)
- **定位建议**: "Calibration-specific low-rank fast weights with spectral justification"；避免看起来像 minor TTT/LoRA variant

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — 计算友好，易部署
- R2 (Empiricist): **Accept** — 假设可检验，实验设计直接
- R3 (Theoretician): **Reject** — spectral analysis 太泛，需要解释"为什么校准偏移低秩"的机制
- **Meta Review**: **Weak Accept** — 合理的高效方法 vs 理论包装下的经验低秩技巧
- **最大风险**: 低秩假设在 hard shifts 下失效；谱估计噪声大；理论太泛

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 7/10 | 谱方法是持久工具 |
| Roadmap Viability | 6/10 | Paper 2: 自适应 rank 选择；后续有限 |
| Application Grounding | 8/10 | 非常实用，高效部署 |
| Execution Uniqueness | 5/10 | 谱方法众所周知 |
| Iteration Readiness | 9/10 | SVD + 简单更新在 cached logits 上 |

---

### Rank 5: IDEA-05 Posterior Precision = Adaptive T — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 5/10
- **关键差异化**: 贝叶斯最后层 posterior predictive 与 instance-adaptive T(x) 的形式等价 + precision-only 更新
- **最近工作**: VBLL 2024 (静态，无 shift); Temperature Optimization for BDL 2024 (T 作为参数，无等价结果)
- **定位建议**: 强调"unifying theorem"而非"new method"；预期被质疑"formalizing folklore"

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — Bayesian uncertainty → cheap adaptive T(x) 有部署吸引力
- R2 (Empiricist): **Reject** — 可能是"漂亮但不必要的 reparameterization"
- R3 (Theoretician): **Weak Reject** — 数学美感有但"to 2nd order"是软肋
- **Meta Review**: **Weak Reject** — "新桥梁" vs "局部近似重述"。更适合 AISTATS/UAI
- **最大风险**: 二阶近似不稳；被批评为 folklore formalization；被更灵活的 baseline 压过

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | Bayesian-TS 统一是基础性结果 |
| Roadmap Viability | 8/10 | Paper 2: 高阶修正; Paper 3: 非高斯后验 |
| Application Grounding | 6/10 | 中等实际影响 |
| Execution Uniqueness | 6/10 | 需要 Bayesian + 校准双重专业知识 |
| Iteration Readiness | 7/10 | 推导密集但实验快 |

---

### Rank 6: IDEA-04 Convex Prior Tracking — ABANDON

#### Module A: 新颖性
- **分数**: 2/10
- **致命重叠**: Wu et al. 2021, Bai et al. 2022, Baby et al. 2023, Dai et al. CVPR 2025 "Label Shift Meets Online Learning" 已覆盖 OCO reduction + dynamic regret for online label shift
- **仅存新意**: Regret → NLL/ECE 转换界可能新，但不足以支撑独立论文

#### Module B: ICML 审稿模拟
- R1: **Reject** | R2: **Weak Reject** | R3: **Strong Reject**
- **Meta Review**: **Reject** — 与 online label shift/OCO 工作过于接近

#### Module C: 战略评估
- Strategic 5.6/10 — 几乎无独特执行优势

---

## 下一步

### PROCEED ideas (IDEA-08, IDEA-02, IDEA-03):
- 运行 `/idea-refine` 对 top 2 (IDEA-08, IDEA-02) 进行深度精炼
- IDEA-03 可作为 IDEA-02 的自然伴侣论文，或独立发展

### PROCEED WITH CAUTION ideas (IDEA-09, IDEA-05):
- IDEA-09: 若能给出"为什么校准偏移低秩"的机制性解释（而非事后观察），可升级为 PROCEED
- IDEA-05: 若能给出 remainder bound 控制二阶近似精度，可升级。否则建议投 AISTATS/UAI

### ABANDON ideas (IDEA-04):
- 核心 OCO reduction 已被 Dai et al. CVPR 2025 覆盖
- 若执意推进，需重新定位为"calibration-metric-specific guarantees beyond accuracy"，但风险极高
