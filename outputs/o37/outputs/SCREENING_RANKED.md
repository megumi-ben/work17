# 筛选结果: Ideas 排名

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**会议**: ICML
**日期**: 2026-03-20
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总览

| 排名 | Idea | 新颖性 | 会议评分 | 战略 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|------|--------|--------|------|
| 1 | IDEA-02: Sample Complexity Theory | 9.0 | 7.3 | 7.6 | 6.0 | **7.5** | PROCEED |
| 2 | IDEA-03: Projection Error | 8.0 | 6.0 | 7.8 | 9.0 | **7.5** | PROCEED |
| 3 | IDEA-01: MIRT-CAT Top-k | 7.0 | 4.7 | 7.6 | 8.0 | **6.5** | PROCEED WITH CAUTION |
| 4 | IDEA-09: A-Optimal Expansion | 6.0 | 6.0 | 7.0 | 6.0 | **6.2** | PROCEED WITH CAUTION |
| 5 | IDEA-04: Residual Dependencies | 5.0 | 4.3 | 6.4 | 9.0 | **5.8** | PROCEED WITH CAUTION |
| 6 | IDEA-07: Controlled Replay | 4.0 | 4.3 | 6.2 | 10.0 | **5.7** | PROCEED WITH CAUTION |

## 详细报告

### Rank 1: IDEA-02 — Instance-Dependent Sample Complexity for Adaptive Top-k under M2PL — PROCEED

#### Module A: 新颖性
- **分数**: 9/10
- **关键区分**: 首个连接 MIRT 几何（discrimination 矩阵）与自适应 top-k 恢复样本复杂度的理论工作
- **最近前驱**: Top-k ranking under BTL (Chen et al., AoS 2022) — delta: 从配对对决转向多维 IRT item response
- **定位建议**: "From BTL active ranking to psychometric top-k recovery"，配合模拟和至少一个真实 LLM response matrix 实验

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — 若做成将成为 adaptive evaluation 的理论脊梁，但 M2PL 假设可能过于干净
- R2 (Empiricist): **Weak Accept** — instance-dependent law 可被模拟验证，但不能只给 asymptotic / oracle item params
- R3 (Theoretician): **Strong Accept** — 6 个 idea 中 ceiling 最高；硬贡献，非装饰性理论
- Meta-review: **Accept** — 核心争议在"理论之美"与"现实可用性"的张力
- Top 风险: 假设过强 / 界太松 / 已知 item params 才成立

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 10/10 | 基础理论，永不过时 |
| 路线图 | 9/10 | 理论 → 算法 → 系统 → 扩展到其他 IRT 模型 |
| 应用基础 | 6/10 | 理论间接应用，但指导所有后续 CAT 工作 |
| 执行独特性 | 7/10 | 需要 IRT + 排名理论 + 最优设计的罕见交叉专长 |
| 迭代速度 | 6/10 | 理论证明慢，但模拟验证可以快 |

---

### Rank 2: IDEA-03 — Leaderboard Projection Error — PROCEED

#### Module A: 新颖性
- **分数**: 8/10
- **关键区分**: 不是只展示排名不稳定，而是归因到将多维能力坍缩到一维的投影误差
- **最近前驱**: MedIRT (2025) — delta: 联合跨 benchmark MIRT + 定量分解排名不稳定性
- **定位建议**: "A measurement-theoretic explanation for leaderboard instability"

#### Module B: ICML 审稿模拟
- R1 (Applied): **Accept** — 不是在修 leaderboard，而是指出标量化本身误导模型选择
- R2 (Empiricist): **Weak Accept** — 分解可检验，适合大规模受控实验，但需充分不确定性报告
- R3 (Theoretician): **Weak Reject** — 命题有深度，但需可识别性条件证明结论不依赖特定 parameterization
- Meta-review: **Accept** — 核心争议："根本性批判" vs "一维丢信息的 latent-variable 包装"
- Top 风险: latent dimensions 不稳定 / 与局部依赖混淆 / 仅在少数 benchmark 出现

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 9/10 | leaderboard 不稳定性是根本问题 |
| 路线图 | 7/10 | 诊断 → MIRT-CAT 解决方案 → benchmark 设计指导 |
| 应用基础 | 8/10 | 直接影响模型选择和 benchmark 设计决策 |
| 执行独特性 | 6/10 | 需要心理测量学背景，有一定独特性 |
| 迭代速度 | 9/10 | 公开数据，小时级反馈循环 |

---

### Rank 3: IDEA-01 — Margin-Aware MIRT-CAT for Top-k — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 7/10
- **关键区分**: top-k 边界几何驱动的采集函数，而非全局能力估计
- **最近前驱**: ATLAS (2025) + Deep CAT with RL (2025)
- **定位建议**: "Decision-focused adaptive benchmarking for top-k leaderboard recovery"；强调 Fisher-optimal items 可能对 top-k 无用

#### Module B: ICML 审稿模拟
- R1 (Applied): **Weak Accept** — R2 (Empiricist): **Weak Reject** — R3 (Theoretician): **Weak Reject**
- Meta-review: **Weak Accept** — 争议：真实推进 vs 采样 heuristic
- Top 风险: 后验近似失真 / item bank 无边界信息 / 对强 baseline 增益消失

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 8/10 | 模型排名和 top-k 识别是持久需求 |
| 路线图 | 8/10 | 方法 → 理论界 → 系统集成 |
| 应用基础 | 8/10 | 直接降低 leaderboard 评测成本 |
| 执行独特性 | 5/10 | 需要交叉专长但其他组也能做 |
| 迭代速度 | 9/10 | off-policy replay，即时反馈 |

**改进建议**: 补充理论锚点（一致性或局部最优性证明），可与 IDEA-02 联合投稿。

---

### Rank 4: IDEA-09 — A-Optimal Benchmark Expansion — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 6/10
- **关键区分**: 从"选更少的题"转向"设计更好的题"；Fisher 谱诊断 + 盲区修补
- **最近前驱**: Benchmark² (2026), Optimal Calibration Designs for CAT (psychometrics)
- **定位建议**: "Benchmark repair under latent blind spots"，卖问题而非 A-optimal criterion

#### Module B: ICML 审稿模拟
- R1: **Accept** — R2: **Weak Reject** — R3: **Weak Accept**
- Meta-review: **Weak Accept** — 争议：新范式 vs 数学包装
- Top 风险: 新题质量/污染 / Fisher 改进不转化为 ranking gain / 不泛化

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 8/10 | benchmark 设计是持久问题 |
| 路线图 | 7/10 | 谱分析 → 自动生成 → 系统化 |
| 应用基础 | 7/10 | benchmark builder 关心 |
| 执行独特性 | 7/10 | 新视角，有一定独特性 |
| 迭代速度 | 6/10 | 谱分析快，item 设计和验证慢 |

---

### Rank 5: IDEA-04 — Residual Dependency Graphs — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 5/10
- **关键区分**: 首次在 LLM benchmark 上证明 prompt 克隆可能制造虚假维度
- **最近前驱**: PSN-IRT (2025), Fused Latent and Graphical IRT Model (psychometrics)
- **定位建议**: "Benchmark validity under local dependence"，不要卖 testlet IRT 方法本身

#### Module B: ICML 审稿模拟
- R1: **Weak Reject** — R2: **Weak Accept** — R3: **Reject**
- Meta-review: **Weak Reject** — 争议：必要诊断 vs 主会新意不足
- Top 风险: 残差估计不稳 / 仅在局部 benchmark / 下游影响太小

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 7/10 | 假设检验是持久需求 |
| 路线图 | 5/10 | 诊断工具，后续有限 |
| 应用基础 | 6/10 | 影响 MIRT 应用正确性 |
| 执行独特性 | 5/10 | 心理测量学工具迁移 |
| 迭代速度 | 9/10 | 公开数据，快速实验 |

**改进建议**: 与 IDEA-03 合并为一篇论文的 analysis section，或降级到 AAAI/Workshop。

---

### Rank 6: IDEA-07 — Controlled Replay Benchmark — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 4/10
- **关键区分**: 统一匹配预算下加入 CAT/MIRT 的公平对比
- **最近前驱**: "How Benchmark Prediction Misses the Mark" (2025)
- **定位建议**: 作为其他论文的实验框架，而非独立投稿

#### Module B: ICML 审稿模拟
- R1: **Weak Reject** — R2: **Weak Accept** — R3: **Reject**
- Meta-review: **Reject** — "有用"不等于"值得 ICML 主会"
- Top 风险: replay 不忠实反映在线自适应 / benchmark-specific / 只有审计无机制

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 长期性 | 7/10 | 方法对比总是需要的 |
| 路线图 | 4/10 | 一次性贡献 |
| 应用基础 | 7/10 | 直接指导方法选择 |
| 执行独特性 | 3/10 | 任何人都能做 |
| 迭代速度 | 10/10 | 纯 replay，即时反馈 |

**改进建议**: 合并为 IDEA-01 或 IDEA-03 的实验基础设施（Section 5: Controlled Comparison），不独立投稿。

---

## 后续步骤

### PROCEED ideas (综合分 ≥ 7.0):
- **IDEA-02** 和 **IDEA-03**: 进入 `/idea-refine` 进行深度精炼
- **推荐策略**: IDEA-03 作为第一篇（低风险、快速、经验基础），IDEA-02 作为理论旗舰

### PROCEED WITH CAUTION ideas (5.0 - 6.9):
- **IDEA-01**: 补充理论锚点后可升级；考虑与 IDEA-02 联合
- **IDEA-09**: 卖问题而非方法；需端到端验证
- **IDEA-04**: 建议合并入 IDEA-03
- **IDEA-07**: 建议作为其他论文的实验框架

### 整体研究议程建议:
1. **Paper 1** (快速): IDEA-03 (Projection Error) — 3-5 周出初稿，含 IDEA-07 的受控对比作为 ablation
2. **Paper 2** (旗舰): IDEA-02 (Theory) + IDEA-01 (Method) — 理论界 + 算法 + 实验验证
3. **Paper 3** (后续): IDEA-09 (Benchmark Expansion) — 基于 Paper 1-2 的发现
