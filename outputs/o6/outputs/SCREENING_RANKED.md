# Screening Results: Ranked Ideas

**Direction**: 机器遗忘中的"低成本遗忘质量评估"（Cheap Diagnostics for Machine Unlearning）
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Rankings

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-09: Minimax Proxy Certificates | 7.0 | 8.0 | 7.0 | 6.0 | 7.2 | PROCEED |
| 2 | IDEA-06: The Metric Jury | 7.0 | 6.7 | 7.4 | 8.0 | 7.2 | PROCEED |
| 3 | IDEA-01: Residual Dependency Graphs | 6.0 | 4.3 | 6.4 | 7.0 | 5.7 | PROCEED WITH CAUTION |
| 4 | IDEA-07: Stage-Resolved Diagnostics | 6.0 | 4.0 | 6.6 | 5.0 | 5.2 | PROCEED WITH CAUTION |
| 5 | IDEA-08: Fisher Residuals | 4.0 | 3.3 | 6.4 | 8.0 | 5.0 | PROCEED WITH CAUTION |
| 6 | IDEA-04: Counterfactual Basin Stability | 2.0 | 2.7 | 6.0 | 8.0 | 4.2 | ABANDON |

## Detailed Per-Idea Reports

### Rank 1: IDEA-09 Minimax Proxy Certificates — PROCEED

#### Module A: Novelty (7/10)
- **Key differentiator**: 信息论下界 + 白盒最小证书的组合是全新的
- **Closest prior work**: Zhang et al. 2024 "Verification is Fragile" — 经验脆弱性 vs 本工作理论下界
- 核心 claim 无直接重叠；overlap 约 60-70%（都关注验证脆弱性，但方法论完全不同）

#### Module B: Venue Simulation (ICML) — Score: 8.0/10
- Reviewer 1 (Applied): **Accept** — 直接挑战评估范式，白盒证书有落地潜力
- Reviewer 2 (Empiricist): **Weak Accept** — 需实证"现有 proxy 真的系统性失败"
- Reviewer 3 (Theoretician): **Strong Accept** — 唯一接近 Tier 1 的 idea
- Meta-review: **Accept** — 争议在理论是否贴近实践，但理论突破被一致认可
- Top risk: 定理假设过强导致被视为"理论摆设"

#### Module C: Strategic Fit (7.0/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础理论贡献，5年内仍是核心参考 |
| Roadmap | 8/10 | 理论 → 构造算法 → 实用工具，自然三篇论文 |
| Application | 6/10 | 理论性较强，但直接指导评测工具设计 |
| Execution Uniqueness | 7/10 | 需要强理论能力，非一般团队可做 |
| Iteration Readiness | 5/10 | 理论证明迭代慢，但一旦突破影响大 |

---

### Rank 2: IDEA-06 The Metric Jury — PROCEED

#### Module A: Novelty (7/10)
- **Key differentiator**: Oracle-free 指标排名，通过单调性/不变性公理而非重训练 oracle
- **Closest prior work**: OpenUnlearning (2025) — 依赖 oracle 的元评估 vs 本工作无需 oracle
- SaTML 2025 (CMU) 指出 benchmark 弱点但未提出排名方案

#### Module B: Venue Simulation (ICML) — Score: 6.7/10
- Reviewer 1 (Applied): **Weak Accept** — 社区基础设施缺口，价值高
- Reviewer 2 (Empiricist): **Accept** — 实验主线清晰，最 empirically ICML 的 idea
- Reviewer 3 (Theoretician): **Weak Accept** — 需要形式化公理结构
- Meta-review: **Weak Accept** — 争议在于是深刻新 formulation 还是精良 benchmark protocol
- Top risk: 干预设计不纯导致单调性假设站不住

#### Module C: Strategic Fit (7.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 元评估是永恒需求 |
| Roadmap | 8/10 | 可扩展到其他 ML 评估领域（model editing, alignment） |
| Application | 7/10 | 直接帮助研究者选择可靠指标 |
| Execution Uniqueness | 5/10 | 中等优势，需要精心设计干预 |
| Iteration Readiness | 8/10 | 快速指标计算，迭代周期短 |

---

### Rank 3: IDEA-01 Residual Dependency Graphs — PROCEED WITH CAUTION

#### Module A: Novelty (6/10)
- **Key differentiator**: 从独立 dashboard 到依赖图，针对 CMU 指出的 dependency 盲区
- **Closest prior work**: OpenUnlearning (independent dashboards); CMU 已指出盲区但未给解决方案
- Witness discovery 机制在 unlearning 评估中未见先例

#### Module B: Venue Simulation (ICML) — Score: 4.3/10
- Reviewer 1 (Applied): **Weak Accept** — 命中评测盲区，有自动化价值
- Reviewer 2 (Empiricist): **Weak Reject** — 需 ground truth dependency 验证
- Reviewer 3 (Theoretician): **Reject** — 过于启发式，缺形式化
- Meta-review: **Weak Reject** — 争议在 witness graph 是真诊断对象还是相似度幻觉
- Top risk: witness discovery 被简单 kNN/influence baseline 击穿

#### Module C: Strategic Fit (6.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 依赖感知评估是基础问题 |
| Roadmap | 6/10 | 可扩展到其他 ML 评估 |
| Application | 7/10 | 直接有用 |
| Execution Uniqueness | 5/10 | 中等 |
| Iteration Readiness | 7/10 | 可快速原型 |

**关键弱点需先解决**: 构造带 ground truth dependency 的合成实验；证明 witness 优于简单 kNN/influence

---

### Rank 4: IDEA-07 Stage-Resolved Diagnostics — PROCEED WITH CAUTION

#### Module A: Novelty (6/10)
- **Key differentiator**: 将 retrain equivalence impossibility 转化为可操作的 stage-aware 诊断
- **Closest prior work**: Yu et al. 2025 证明不可能性；layered unlearning (2025) 有部分交叉
- Stage-resolved 诊断在 unlearning 中未见先例

#### Module B: Venue Simulation (ICML) — Score: 4.0/10
- Reviewer 1 (Applied): **Weak Reject** — 需 intervention validation 证明诊断可指导修复
- Reviewer 2 (Empiricist): **Weak Reject** — 需 synthetic ground truth + 真实 case study
- Reviewer 3 (Theoretician): **Weak Reject** — 需 formal identifiability
- Meta-review: **Weak Reject** — 一致认为问题有趣但阶段归因可识别性不足
- Top risk: 阶段子空间定义任意，被质疑科学性

#### Module C: Strategic Fit (6.6/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 多阶段训练是未来标准 |
| Roadmap | 7/10 | 打开 stage-aware unlearning 方法论 |
| Application | 8/10 | 直接帮助 LLM 从业者定位问题 |
| Execution Uniqueness | 6/10 | 需要 stage checkpoints 访问 |
| Iteration Readiness | 4/10 | 大模型迭代慢 |

**关键弱点需先解决**: 构造 synthetic staged training ground truth；证明 stage attribution 能指导有效干预

---

### Rank 5: IDEA-08 Fisher Residuals — PROCEED WITH CAUTION

#### Module A: Novelty (4/10)
- **Key differentiator**: Fisher 从"用于 unlearning"转为"用于评估 unlearning"
- **Closest prior work**: Hannun et al. UAI 2021 (Fisher info for data leakage); Jeon et al. AAAI 2026 (info-theoretic unlearning metric); SSD (Fisher for parameter selection)
- Fisher/info-geometry 用于隐私度量已有 60-75% 重叠

#### Module B: Venue Simulation (ICML) — Score: 3.3/10
- Reviewer 1 (Applied): **Reject** — 像"再发明一个 leak score"
- Reviewer 2 (Empiricist): **Weak Reject** — 需极强实验覆盖
- Reviewer 3 (Theoretician): **Reject** — Fisher 残差与泄露的因果链路弱
- Meta-review: **Reject** — 新意和机制解释不够
- Top risk: 被视为 Fisher 工具箱的直接迁移

#### Module C: Strategic Fit (6.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 几何诊断有长期价值 |
| Roadmap | 5/10 | 一篇主论文 + 有限扩展 |
| Application | 7/10 | 实用 leak 检测工具 |
| Execution Uniqueness | 4/10 | Fisher 计算是标准工具 |
| Iteration Readiness | 9/10 | 快速计算，清晰指标 |

**建议**: 作为独立 ICML 投稿新颖性不足；可作为 IDEA-06 或 IDEA-09 的实验 component 整合

---

### Rank 6: IDEA-04 Counterfactual Basin Stability — ABANDON

#### Module A: Novelty (2/10)
- **致命问题**: 与 benign relearning attacks 重叠 80-90%
- Hu et al. ICLR 2025 "Unlearning or Obfuscating?"; Fan et al. ICML 2025 "Towards LLM Unlearning Resilient to Relearning Attacks"; Yoon et al. ICLR 2026 "Rethinking Benign Relearning"
- 核心 protocol（微小 finetune → 遗忘行为反弹）已被充分研究

#### Module B: Venue Simulation (ICML) — Score: 2.7/10
- 三位审稿人一致认为新颖性不足（Tier 3）
- Meta-review: **Reject** — 与 relearning attack 文献重叠过高

#### 建议: 不再投入。如确有兴趣，可考虑将 stress test 协议整合到其他 idea 中作为实验工具。

---

## Next Steps

### For PROCEED ideas (IDEA-09, IDEA-06):
- 运行 `/idea-refine` 进行迭代精炼
- IDEA-09: 重点解决定理尖锐性和白盒证书可计算性
- IDEA-06: 重点设计干预公理体系和跨模型稳健性验证

### For PROCEED WITH CAUTION ideas (IDEA-01, IDEA-07, IDEA-08):
- IDEA-01: 先做 dependency ground truth 合成实验
- IDEA-07: 先做 synthetic staged training 验证
- IDEA-08: 建议整合到 IDEA-06/09 中而非独立投稿

### For ABANDON ideas (IDEA-04):
- 记录备查。核心 insight（rebound ratio）可作为其他 idea 的实验工具。
