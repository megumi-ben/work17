# 筛选结果：排名

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量
**目标会议**: ICML
**日期**: 2026-03-20
**筛选 Ideas 数**: 6

## 排名总表

| 排名 | Idea | 新颖性 | Venue | 战略 | 可行性 | 综合 | 推荐 |
|------|------|--------|-------|------|--------|------|------|
| 1 | IDEA-08: Illusory Truth Effect in LLMs | 9.0 | 5.4 | 8.4 | 9.5 | **7.72** | PROCEED |
| 2 | IDEA-01: The Flipping Curve | 8.5 | 5.4 | 8.4 | 9.0 | **7.49** | PROCEED |
| 3 | IDEA-02: Anchoring Strength Definition | 8.0 | 5.4 | 7.8 | 8.0 | **7.05** | PROCEED |
| 4 | IDEA-03: Quality × Quantity Factorial | 7.5 | 4.8 | 7.2 | 8.5 | **6.69** | PROCEED |
| 5 | IDEA-05: Mechanistic Anatomy of Flipping | 7.5 | 4.8 | 7.4 | 7.0 | **6.44** | CAUTION |
| 6 | IDEA-07: Dosage-Calibrated Steering | 6.5 | 3.8 | 7.0 | 7.0 | **5.75** | CAUTION |

## 逐 Idea 详细报告

### Rank 1: IDEA-08 — The Illusory Truth Effect in LLMs — PROCEED (7.72)

#### Module A: 新颖性
- 得分: 9.0/10
- 关键差异化: 首次测试 LLM 作为"被试"是否展现 illusory truth effect
- 最近相关工作: 无直接对应。已有研究仅研究 LLM 生成内容对人类的 illusory truth effect。

#### Module B: Venue 模拟 (ICML)
- Reviewer 1 (Applied): Weak Accept — AI 安全直接相关
- Reviewer 2 (Empiricist): Accept — 实验设计完美（三组对照）
- Reviewer 3 (Theoretician): Weak Accept — 认知科学框架有理论深度
- Meta-review: Weak Accept — 如果发现 LLM 展现 illusory truth，可冲击 spotlight
- Top risk: 上下文长度混淆变量需严格控制

#### Module C: 战略适配
- Longevity: 9/10 — 认知偏差在 LLM 中的表现是持久基础问题
- Roadmap Viability: 8/10 — 可扩展到其他认知偏差的系统测量
- Application Grounding: 9/10 — AI 安全：虚假信息重复攻击防御
- Execution Uniqueness: 8/10 — 认知科学 × LLM 交叉视角独特
- Iteration Readiness: 8/10 — 骨架实验可在数小时内完成

---

### Rank 2: IDEA-01 — The Flipping Curve — PROCEED (7.49)

#### Module A: 新颖性
- 得分: 8.5/10
- 关键差异化: 首次将药理学剂量-效应框架引入 LLM 知识冲突
- 最近相关工作: "Enough Coin Flips → Bayesian" (2025) 在抽象概率领域有类似思路，但不涉及事实性知识冲突

#### Module B: Venue 模拟 (ICML)
- Reviewer 1 (Applied): Weak Accept — ED50 可指导 RAG 策略
- Reviewer 2 (Empiricist): Accept — 实验规模充足，设计清晰
- Reviewer 3 (Theoretician): Weak Accept — 需补充"为什么是 sigmoid"的理论推导
- Meta-review: Weak Accept — 补充理论可冲击 Best Paper
- Top risk: Hill 方程拟合可能因事实类型差异而不稳定

#### Module C: 战略适配
- Longevity: 9/10 — 基础测量贡献，持久影响
- Roadmap Viability: 9/10 — 自然开启 4 篇后续论文
- Application Grounding: 8/10 — RAG 证据策展、AI 安全评估
- Execution Uniqueness: 8/10 — 药理学-ML 交叉框架独特
- Iteration Readiness: 8/10 — 1 周内可完成骨架实验

---

### Rank 3: IDEA-02 — Parametric Anchoring Strength Definition — PROCEED (7.05)

#### Module A: 新颖性
- 得分: 8.0/10
- 关键差异化: 隐藏状态探针从"冲突检测"到"锚定强度度量"的功能转换
- 最近相关工作: "Rethinking LLM Parametric Knowledge as Confidence" (2025) 用置信度决定是否检索，非预测翻转阈值

#### Module B: Venue 模拟 (ICML)
- Reviewer 1: Weak Accept — 操作性定义有实际价值
- Reviewer 2: Weak Accept — 需跨模型泛化验证
- Reviewer 3: Accept — 形式化贡献有理论深度
- Meta-review: Weak Accept
- Top risk: 探针 c 与 ED50 的相关性可能不够强

#### Module C: 战略适配
- 战略得分: 7.8/10 — 为整个领域提供急需的操作性定义

---

### Rank 4: IDEA-03 — Quality × Quantity Factorial — PROCEED (6.69)

#### Module A: 新颖性
- 得分: 7.5/10
- 关键差异化: 首个质量×数量因子实验
- 最近相关工作: Xie et al. (ICLR 2024) 仅用高质量证据

#### Module B: Venue 模拟 (ICML)
- Meta-review: 介于 Weak Accept 和 Weak Reject — 实验扎实但理论深度不足
- Top risk: 可能被视为 IDEA-01 的增量扩展

#### Module C: 战略适配
- 战略得分: 7.2/10 — 扎实但独立新颖性有限

---

### Rank 5: IDEA-05 — Mechanistic Anatomy of Flipping — PROCEED WITH CAUTION (6.44)

#### Module A: 新颖性
- 得分: 7.5/10
- ⚠️ 与 JuICE (ICML 2025) 有中-高重叠度，需强调剂量递增设定的差异化

#### Module B: Venue 模拟 (ICML)
- Meta-review: 分歧大（R1 倾向拒稿，R3 倾向接收）
- Top risk: 机制分析可能不够清晰，Reviewer 1 会质疑实际应用价值

#### Module C: 战略适配
- 战略得分: 7.4/10 — 理论价值高但执行风险大

---

### Rank 6: IDEA-07 — Dosage-Calibrated Steering — PROCEED WITH CAUTION (5.75)

#### Module A: 新颖性
- 得分: 6.5/10
- ⚠️ LITO (2024) 和 CAST (ICLR 2025) 降低了新颖性

#### Module B: Venue 模拟 (ICML)
- Meta-review: 倾向 Weak Reject — 需充分对比 LITO/CAST
- Top risk: 新颖性不足以独立支撑 ICML 论文

#### Module C: 战略适配
- 战略得分: 7.0/10 — 应用价值高但独特性不足

---

## 下一步行动

### 对 PROCEED ideas:
- **核心推荐**：IDEA-01 (Flipping Curve) + IDEA-08 (Illusory Truth) + IDEA-02 (Anchoring Strength) 可组合为一篇完整的 ICML 论文：
  - IDEA-01 作为核心贡献（剂量-效应曲线测量 + Hill 方程框架）
  - IDEA-08 作为高影响力发现（illusory truth effect 测试）
  - IDEA-02 作为机制洞察（锚定强度操作性定义）
  - IDEA-03 作为扩展实验（质量×数量交互效应）
- 运行 `/idea-refine` 对 top 2 进行深度精炼

### 对 PROCEED WITH CAUTION ideas:
- IDEA-05: 可作为后续论文（Paper 2），在核心论文发表后再进行机制层面的深入研究
- IDEA-07: 可作为后续论文（Paper 3），在操作性定义建立后再开发校准干预方法。需先充分区分与 LITO/CAST

### 对组合策略:
- 建议论文标题方向："The Flipping Curve: Dose-Response Dynamics of Context-Parametric Knowledge Conflicts in Large Language Models"
- 论文结构：(1) 定义翻转曲线 + Hill 方程框架，(2) 报告 ED50 和 Hill 系数的实证测量，(3) Illusory truth 测试作为关键发现，(4) 锚定强度预测 ED50，(5) 质量×数量交互分析
