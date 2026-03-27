# Screening Results: Ranked Ideas

**Direction**: 语义等价 schema 扰动下的 tool use 误差曲线
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6

## Rankings

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-01: SchemaSpread 因子诊断 | 8.0 | 4.8 | 7.8 | 9.0 | **7.04** | PROCEED |
| 2 | IDEA-04: 剂量-响应曲线 | 7.5 | 5.3 | 6.8 | 8.0 | **6.69** | CAUTION |
| 3 | IDEA-02: 字段排序位置偏差 | 7.5 | 4.0 | 6.0 | 10.0 | **6.48** | CAUTION |
| 4 | IDEA-05: Schema Invariance Score | 7.5 | 4.3 | 7.2 | 8.0 | **6.42** | CAUTION |
| 5 | IDEA-07: 多步超线性脆弱性 | 7.0 | 4.8 | 7.2 | 7.0 | **6.27** | CAUTION |
| 6 | IDEA-10: Adversarial Schema Search | 7.0 | 3.7 | 6.0 | 6.0 | **5.45** | CAUTION |

## 关键战略建议

### 最佳路径：旗舰论文合并

将 Rank 1-4 (IDEA-01 + IDEA-05 + IDEA-04 + IDEA-02) 合并为一篇旗舰论文：

**"SchemaSpread: How Semantically Equivalent Schema Perturbations Break LLM Tool Calling"**

合并后的论文包含：
1. **因子实验** (IDEA-01): 三维正交扰动的主效应和交互效应
2. **SIS 指标** (IDEA-05): 标准化的 schema 不变性度量
3. **剂量-响应曲线** (IDEA-04): 连续扰动强度 → 误差的函数关系 + 相变检测
4. **位置偏差分析** (IDEA-02): 字段排序的 "Lost in the Middle" 效应

这个合并方案解决了 ICML 审稿人的主要顾虑：
- ✅ R1 (Applied): 全面的诊断 + 可操作的指南
- ✅ R2 (Empiricist): 因子实验 + 连续曲线 + ablation 自然丰富
- ✅ R3 (Theoretician): SIS 形式化 + 相变假说 + 位置偏差机制分析

**合并后的预估 composite**: ~7.5-8.0 (显著高于任何单独 idea)

### 独立 Follow-up Paper

IDEA-07（多步超线性脆弱性）适合作为独立的 follow-up，目标 NeurIPS 或 EMNLP。

---

## Detailed Per-Idea Reports

### Rank 1: IDEA-01 SchemaSpread 因子诊断 — PROCEED

#### Module A: Novelty
- Score: 8.0/10
- Key differentiator: 首个在 tool calling 领域隔离三种语义等价 schema 扰动维度的因子实验
- Closest prior work: SGD-X (AAAI 2022) — 对话系统，非 tool calling，不隔离维度

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — 直接部署价值，低计算成本
- Reviewer 2 (Empiricist): Accept — 因子设计 + BFCL 基础设施
- Reviewer 3 (Theoretician): Weak Reject — 缺少理论框架
- Meta-review: Weak Accept — novelty 支撑 Tier 2，需理论加强
- Top risk: 结果可能不够 dramatic（模型可能已对 schema 鲁棒）

#### Module C: Strategic Fit
- Longevity: 8/10 — tool calling 是基础能力
- Roadmap Viability: 8/10 — 4 篇论文的自然路线图
- Application Grounding: 9/10 — 影响所有 tool 用户
- Execution Uniqueness: 5/10 — 需 first-mover
- Iteration Readiness: 9/10 — 小时级反馈

---

### Rank 2: IDEA-04 剂量-响应曲线 — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.5/10
- Key differentiator: 首次建立 schema 扰动强度的连续误差曲线
- Closest prior work: FormatSpread (ICLR 2024) — NL prompt，非连续强度测量

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — "safe range" 实用指南
- Reviewer 2 (Empiricist): Accept — breakpoint regression 方法论强
- Reviewer 3 (Theoretician): Weak Accept — 相变假说有理论趣味
- Meta-review: Weak Accept — R3 的支持是关键区别
- Top risk: 相变可能不存在

#### Module C: Strategic Fit
- Longevity: 7/10 — Roadmap Viability: 6/10 — Application: 8/10 — Uniqueness: 5/10 — Iteration: 8/10

---

### Rank 3: IDEA-02 字段排序位置偏差 — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.5/10
- Key differentiator: 首次在 JSON schema 字段排序上量化位置效应
- Closest prior work: "Lost in the Middle" (Liu et al., 2024) — 检索文档，非 JSON schema

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — 可操作
- Reviewer 2 (Empiricist): Weak Accept — 清晰但薄
- Reviewer 3 (Theoretician): Reject — 概念迁移不够 novel
- Meta-review: Weak Reject — 单独对 ICML 偏薄
- Top risk: R3 的 novelty 质疑

#### Module C: Strategic Fit
- Longevity: 6/10 — Roadmap Viability: 4/10 — Application: 8/10 — Uniqueness: 3/10 — Iteration: 9/10

---

### Rank 4: IDEA-05 Schema Invariance Score — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.5/10
- Key differentiator: 首个 tool schema 不变性标准化指标
- Closest prior work: SGD-X schema sensitivity metric — 对话系统，非标准化

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — 长期 benchmark 价值
- Reviewer 2 (Empiricist): Weak Accept — 需证明统计性质
- Reviewer 3 (Theoretician): Weak Reject — 公式简单
- Meta-review: Weak Accept — 与 IDEA-01 合并显著加强
- Top risk: 指标可能无法有效区分模型

#### Module C: Strategic Fit
- Longevity: 8/10 — Roadmap Viability: 7/10 — Application: 8/10 — Uniqueness: 5/10 — Iteration: 8/10

---

### Rank 5: IDEA-07 多步超线性脆弱性 — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.0/10
- Key differentiator: 首次量化 schema 扰动 × 任务复杂度交互
- Closest prior work: FuncBenchGen (ICLR 2026) — 不控制 schema 扰动

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Accept — multi-step 是部署重点
- Reviewer 2 (Empiricist): Weak Accept — confound 较多
- Reviewer 3 (Theoretician): Weak Reject — 误差放大是 expected
- Meta-review: Weak Accept — R1 的强支持
- Top risk: 可能只发现线性增长

#### Module C: Strategic Fit
- Longevity: 8/10 — Roadmap Viability: 7/10 — Application: 9/10 — Uniqueness: 5/10 — Iteration: 7/10

---

### Rank 6: IDEA-10 Adversarial Schema Search — PROCEED WITH CAUTION

#### Module A: Novelty
- Score: 7.0/10
- Key differentiator: 定向搜索 vs 随机扰动，量化最坏情况
- Closest prior work: Faghih et al. (EMNLP 2025) — 手动编辑，非系统搜索

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): Weak Accept — worst-case analysis 有价值
- Reviewer 2 (Empiricist): Weak Reject — brute-force
- Reviewer 3 (Theoretician): Weak Reject — 无最优性保证
- Meta-review: Weak Reject — 方法论偏弱
- Top risk: 搜索效率和 API 成本

#### Module C: Strategic Fit
- Longevity: 7/10 — Roadmap Viability: 5/10 — Application: 7/10 — Uniqueness: 6/10 — Iteration: 5/10

---

## Next Steps

### For PROCEED ideas (IDEA-01):
- Run `/idea-refine` 以旗舰论文形式（合并 IDEA-01+05+04+02）进行详细精炼

### For PROCEED WITH CAUTION ideas:
- IDEA-04, IDEA-05, IDEA-02: 纳入旗舰论文作为子章节
- IDEA-07: 独立发展，目标 NeurIPS 2026 或 EMNLP 2026
- IDEA-10: 降低优先级，可作为旗舰论文的补充实验
