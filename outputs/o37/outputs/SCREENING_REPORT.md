# 筛选报告

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**会议**: ICML
**日期**: 2026-03-20
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 概要

本次筛选对 6 个候选研究 idea 进行了三维评估：新颖性验证（通过 GPT-5.4 交叉检验）、ICML 审稿委员会模拟（3 位审稿人 + Meta Review）、以及战略适配度评估（5 维度）。

**核心发现**: 2 个 idea 达到 PROCEED 标准（综合分 ≥ 7.0），4 个达到 PROCEED WITH CAUTION（5.0-6.9），无 ABANDON。排名前两位的 IDEA-02（理论旗舰）和 IDEA-03（经验诊断）形成互补：IDEA-03 提供快速可发表的经验基础，IDEA-02 提供长期理论支柱。

**意外发现**: IDEA-07（受控对比 benchmark）虽然在 idea-gen 阶段排名第四（He Score 16/20），但在 ICML 审稿模拟中被降级为 Reject——因为"有用"不等于"有足够的新意上主会"。建议将其作为其他论文的实验基础设施。

**最佳策略**: IDEA-03（投影误差诊断）作为 first paper 快速产出（3-5 周），同时启动 IDEA-02（理论）的推导工作。两者共享同一套公开 response matrix 数据和 MIRT 拟合管线。

## 每个 Idea 详细报告

### IDEA-02: Instance-Dependent Sample Complexity for Adaptive Top-k under M2PL — PROCEED

#### Module A: 新颖性评估
- **分数**: 9/10
- **建议**: PROCEED
- **核心声明**:
  1. MIRT 下自适应 top-k 恢复的理论界 — 新颖性: HIGH — 最近: Top-k ranking under BTL (AoS 2022)
  2. Adaptive 严格优于 non-adaptive 的 gap-dependent 证明 — 新颖性: HIGH — 最近: 无直接前驱
  3. 有效维度项与 discrimination 矩阵几何相关 — 新颖性: HIGH — 最近: Optimal design in MCAT (Segall, 2009)
- **最近前驱工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键区别 |
|------|------|------|--------|----------|
| Partial Recovery for Top-k Ranking | 2022 | AoS | 中等 | BTL 配对对决 vs MIRT item response |
| Active Top-K Rank Aggregation | 2017 | ICML | 低 | 比较模型，非 item response |
| Optimal Design in MCAT | 2009 | Psychometrika | 低 | 能力估计最优，非排名恢复 |

- **关键区分**: 首个连接 MIRT 几何与自适应 top-k 样本复杂度的理论
- **定位建议**: "From BTL active ranking to psychometric top-k recovery"

#### Module B: ICML 审稿模拟
**R1 (Applied Researcher)**: Tier 2. Strengths: 若做成将成为 adaptive evaluation 的理论脊梁。Weaknesses: M2PL 假设过于干净，线性化可能抹掉真正困难的非线性。**Verdict: Weak Accept**。"需要可运行算法 + 理论预测的 regime 在真实数据上出现。"

**R2 (Empiricist)**: Tier 2. Strengths: instance-dependent law 可被模拟和 replay 验证。Weaknesses: 不能只给 asymptotic / oracle item params。**Verdict: Weak Accept**。"做 scaling experiment + gap ablation + item parameter estimation error 实验。"

**R3 (Theoretician)**: Tier 1. Strengths: ceiling 最高；硬贡献，非装饰性理论。Weaknesses: 可能靠过强 regularity 假设撑住。**Verdict: Strong Accept**。"给出 near-matching lower bound 或清晰 impossibility frontier。"

**Meta Review**: 核心争议在"理论之美"与"现实可用性"的张力。**最终裁决: Accept**。Top 3 风险: (1) 假设过强导致外部价值下降 (2) 界太松不匹配 (3) 已知 item params 才成立。

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 10/10 | 基础理论贡献，不随技术趋势过时 |
| 路线图 | 9/10 | 理论 → 算法设计 → 系统集成 → 扩展到其他 IRT 变体 |
| 应用基础 | 6/10 | 理论间接但深远：指导所有后续 CAT 系统设计 |
| 执行独特性 | 7/10 | IRT + 排名理论 + 最优设计的罕见交叉专长 |
| 迭代速度 | 6/10 | 证明慢但模拟验证快 |

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 9.0/10 | 0.25 | 2.25 |
| 会议 | 7.3/10 | 0.35 | 2.56 |
| 战略 | 7.6/10 | 0.20 | 1.52 |
| 可行性 | 6.0/10 | 0.20 | 1.20 |
| **综合** | | | **7.5** |

**建议**: PROCEED

---

### IDEA-03: Leaderboard Projection Error: Why 1D IRT Mis-Ranks Spiky Foundation Models — PROCEED

#### Module A: 新颖性评估
- **分数**: 8/10
- **建议**: PROCEED
- **核心声明**:
  1. 联合跨 benchmark MIRT 拟合 — 新颖性: HIGH — 最近: MedIRT (逐主题独立 1D IRT)
  2. 排名变化分解为投影误差 vs 噪声 — 新颖性: HIGH — 最近: 无直接前驱
  3. 投影误差解释 "benchmark iceberg" 现象 — 新颖性: MEDIUM — 最近: Benchmark Iceberg (P03)
- **关键区分**: 不是只展示不稳定，而是归因到多维→一维投影的信息损失
- **定位建议**: "A measurement-theoretic explanation for leaderboard instability"

#### Module B: ICML 审稿模拟
**R1 (Applied)**: Tier 1. **Accept**。"不是在修 leaderboard，而是指出标量化本身误导模型选择。"

**R2 (Empiricist)**: Tier 2. **Weak Accept**。"分解可检验，但需跨 benchmark 复现、维度敏感性分析和严格 CI。"

**R3 (Theoretician)**: Tier 2. **Weak Reject**。"命题有深度，但需可识别性条件。如果维度是 testlet artifact 呢？"

**Meta Review**: **Accept**。争议："根本性批判" vs "一维丢信息的 latent-variable 包装"。Top 3 风险: (1) latent dimensions 不稳定 (2) 与局部依赖混淆 (3) 仅在少数 benchmark 出现。

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 9/10 | leaderboard 不稳定性是根本问题 |
| 路线图 | 7/10 | 诊断 → MIRT-CAT 解决方案 → benchmark 设计指导 |
| 应用基础 | 8/10 | 直接影响模型选择和 benchmark 设计 |
| 执行独特性 | 6/10 | 需要心理测量学背景 |
| 迭代速度 | 9/10 | 公开数据，小时级反馈 |

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.0/10 | 0.25 | 2.00 |
| 会议 | 6.0/10 | 0.35 | 2.10 |
| 战略 | 7.8/10 | 0.20 | 1.56 |
| 可行性 | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **7.5** |

**建议**: PROCEED

---

### IDEA-01: Margin-Aware MIRT-CAT for Top-k Leaderboard Recovery — PROCEED WITH CAUTION

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.0/10 | 0.25 | 1.75 |
| 会议 | 4.7/10 | 0.35 | 1.65 |
| 战略 | 7.6/10 | 0.20 | 1.52 |
| 可行性 | 8.0/10 | 0.20 | 1.60 |
| **综合** | | | **6.5** |

**建议**: PROCEED WITH CAUTION — 需补充理论锚点；考虑与 IDEA-02 合并为理论+算法论文

---

### IDEA-09: A-Optimal Benchmark Expansion — PROCEED WITH CAUTION

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.0/10 | 0.25 | 1.50 |
| 会议 | 6.0/10 | 0.35 | 2.10 |
| 战略 | 7.0/10 | 0.20 | 1.40 |
| 可行性 | 6.0/10 | 0.20 | 1.20 |
| **综合** | | | **6.2** |

**建议**: PROCEED WITH CAUTION — 卖问题而非方法；需端到端"新题 > 旧题"验证

---

### IDEA-04: Residual Dependency Graphs — PROCEED WITH CAUTION

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 5.0/10 | 0.25 | 1.25 |
| 会议 | 4.3/10 | 0.35 | 1.51 |
| 战略 | 6.4/10 | 0.20 | 1.28 |
| 可行性 | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **5.8** |

**建议**: PROCEED WITH CAUTION — 建议合并入 IDEA-03 作为 analysis section

---

### IDEA-07: Controlled Replay Benchmark — PROCEED WITH CAUTION

#### 综合得分
| 组分 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 4.0/10 | 0.25 | 1.00 |
| 会议 | 4.3/10 | 0.35 | 1.51 |
| 战略 | 6.2/10 | 0.20 | 1.24 |
| 可行性 | 10.0/10 | 0.20 | 2.00 |
| **综合** | | | **5.7** |

**建议**: PROCEED WITH CAUTION — 作为其他论文的实验框架，不独立投稿 ICML
