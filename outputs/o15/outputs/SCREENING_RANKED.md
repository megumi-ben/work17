# 筛选结果：Idea 排名

**方向**: 检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害
**会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6

## 排名总表

| 排名 | Idea | 新颖性 | 会议分 | 战略分 | 可行性 | 综合分 | 建议 |
|------|------|--------|--------|--------|--------|--------|------|
| 1 | IDEA-01: Phase Diagrams of Retrieval-Reasoning Interference | 8.0 | 6.0 | 7.4 | 8.0 | **7.2** | PROCEED |
| 2 | IDEA-04: Propagation Coefficients of Retrieval Noise | 8.5 | 6.0 | 7.4 | 7.0 | **7.1** | PROCEED |
| 3 | IDEA-05: Answer-Invariant Tests for Shortcut Use | 5.5 | 4.0 | 6.8 | 9.0 | **5.9** | CAUTION |
| 4 | IDEA-09: Evidence Bitrate as Control Knob | 6.0 | 4.3 | 7.0 | 6.0 | **5.6** | CAUTION |
| 5 | IDEA-03: Value-of-Information Controller | 5.5 | 4.3 | 6.4 | 7.0 | **5.6** | CAUTION |
| 6 | IDEA-06: Quarantine Before Integration | 5.0 | 3.3 | 6.0 | 6.0 | **4.8** | ABANDON |

## 逐 Idea 详细报告

### 排名 1: IDEA-01 — Phase Diagrams of Retrieval-Reasoning Interference — PROCEED

#### Module A: 新颖性
- 分数: 8.0/10
- 关键差异化: 将散落的单轴观察统一为低维可预测的相空间
- 最近似工作: Du et al. (EMNLP 2025) — Delta: 单轴→四轴联合预测图

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 四轴可操作化，但需产出 policy 才不止是可视化
- Reviewer 2 (Empiricist): **Weak Reject** — 轴间耦合风险，扰动伪迹，需跨任务外推
- Reviewer 3 (Theoretician): **Accept** — 有相变/分岔分析潜力，最有 ICML 味道
- Meta-review: **Weak Accept** — 争议在于"规律 vs 地图"
- Top 风险: 四轴不足以压缩真实干扰

#### Module C: 战略匹配
- 持久性: 9/10 — 基础问题，5 年内核心
- 路线图可行性: 8/10 — 自然产出 3+ 篇论文
- 应用落地: 7/10 — 指导 RAG 系统设计
- 执行独特性: 5/10 — 框架独特但可复制
- 迭代速度: 8/10 — 现有 benchmark 快速迭代

---

### 排名 2: IDEA-04 — Propagation Coefficients of Retrieval Noise — PROCEED

#### Module A: 新颖性
- 分数: 8.5/10（六个中最高）
- 关键差异化: per-hop perturbation-response + coefficient estimation + error budget forecasting
- 最近似工作: Zarinkia et al. (2026) — Delta: 粗粒度归因→定量逐步传播系数

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 干预设计干净，系数可指导策略
- Reviewer 2 (Empiricist): **Weak Reject** — hop annotation 不稳定，需多轨迹采样
- Reviewer 3 (Theoretician): **Accept** (Tier 1!) — 六个中唯一 Tier 1，动力系统视角
- Meta-review: **Accept** — 争议在于"机制量 vs trace artifact"
- Top 风险: hop 标注噪声污染系数估计

#### Module C: 战略匹配
- 持久性: 9/10 — 多步推理错误传播是基本问题
- 路线图可行性: 8/10 — 系数→错误预算→传播感知训练
- 应用落地: 7/10 — 多跳系统容错设计
- 执行独特性: 6/10 — 特定扰动注入方法论
- 迭代速度: 7/10 — 合成 QA 快，trace 对齐慢

---

### 排名 3: IDEA-05 — Answer-Invariant Tests for Shortcut Use — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 5.5/10
- 关键差异化: RAG-specific paired causal test + step-faithfulness metric
- 最近似工作: RGB (AAAI 2024) — Delta: 用配对隔离 RAG 短路

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Reject** — 诊断工具非方法
- Reviewer 2 (Empiricist): **Weak Accept** — 可作为强 benchmark 贡献
- Reviewer 3 (Theoretician): **Reject** — 理论锚点弱
- Meta-review: **Reject** — 更适合 ACL/EMNLP
- Top 风险: 配对构造伪迹

#### Module C: 战略匹配
- 持久性: 8/10 | 路线图: 6/10 | 应用: 6/10 | 独特性: 5/10 | 迭代: 9/10

**⚠️ 建议改投 EMNLP/ACL 主会或 NeurIPS Datasets & Benchmarks Track**

---

### 排名 4: IDEA-09 — Evidence Bitrate as Control Knob — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 6.0/10
- 关键差异化: 比特率作为连续控制变量 + reasoning-type-conditioned optimum
- 最近似工作: BRIEF (NAACL 2025) — Delta: 效率压缩→干扰控制变量

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 有效率故事
- Reviewer 2 (Empiricist): **Weak Reject** — 需强基线和预算对齐
- Reviewer 3 (Theoretician): **Reject** — bitrate 是隐喻非理论
- Meta-review: **Weak Reject** — 更适合 EMNLP/NAACL
- Top 风险: 压缩器质量与 bitrate 混淆

#### Module C: 战略匹配
- 持久性: 8/10 | 路线图: 7/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 7/10

**⚠️ 若补充 rate-distortion 理论框架可冲 ICML；否则投 EMNLP**

---

### 排名 5: IDEA-03 — Value-of-Information Controller — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 5.5/10
- 关键差异化: gain-cost decomposition + 可解释 model-agnostic estimators
- 最近似工作: Stop-RAG (NeurIPS 2025 Workshop) — Delta: RL-MDP→信息价值 vs 干扰成本

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** | Reviewer 2 (Empiricist): **Weak Reject** | Reviewer 3 (Theoretician): **Reject**
- Meta-review: **Weak Reject** — 更适合 EMNLP/AAAI/TMLR
- Top 风险: proxy 与真实信息价值脱节

#### Module C: 战略匹配
- 持久性: 7/10 | 路线图: 6/10 | 应用: 8/10 | 独特性: 4/10 | 迭代: 7/10

**⚠️ 赛道拥挤（Stop-RAG/FLARE/Self-RAG/DRAGIN/Probing-RAG），差异化困难**

---

### 排名 6: IDEA-06 — Quarantine Before Integration — ABANDON

#### Module A: 新颖性
- 分数: 5.0/10
- 关键差异化: transactional retrieval interface + commit semantics
- 最近似工作: FAIR-RAG — Delta: 增加 commit-then-revise 接口

#### Module B: ICML 审稿人模拟
- Reviewer 1: **Weak Reject** | Reviewer 2: **Reject** | Reviewer 3: **Reject**
- Meta-review: **Reject** — 缺理论锚点，像 prompt design
- Top 风险: 强基线后收益消失

#### Module C: 战略匹配
- 持久性: 7/10 | 路线图: 5/10 | 应用: 7/10 | 独特性: 5/10 | 迭代: 6/10

**不推荐对 ICML。可考虑 EMNLP Findings 或 industry track。**

---

## 后续步骤

### PROCEED idea（IDEA-01、IDEA-04）:
- 运行 `/idea-refine` 制定详细研究计划、实验设计和论文大纲
- IDEA-01 和 IDEA-04 可探索合并：传播系数可作为相图的动态维度

### PROCEED WITH CAUTION idea（IDEA-05、IDEA-09、IDEA-03）:
- **IDEA-05**: 改投 EMNLP/ACL 主会或 NeurIPS Datasets & Benchmarks Track，无需大改
- **IDEA-09**: 若能补出 rate-distortion 理论框架，可冲 ICML；否则投 EMNLP
- **IDEA-03**: 需大幅强化理论，或改投 AAAI/EMNLP

### ABANDON idea（IDEA-06）:
- 记录备用。核心洞察（推理保护）可融入 IDEA-01 或 IDEA-04 的后续工作。
