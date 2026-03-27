# 筛选结果：排名 Ideas

**方向**: 偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）
**目标会议**: ICML
**日期**: 2026-03-18
**筛选 ideas 数量**: 10
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名

| 排名 | Idea | 新颖性 | 会议评分 | 战略分 | 可行性 | 综合分 | 建议 |
|------|------|--------|---------|--------|--------|--------|------|
| 1 | IDEA-05: DPO Without Shortcut Gradients | 8.0 | 6.7 | 7.6 | 7.0 | **7.3** | PROCEED |
| 2 | IDEA-01: Nullspace Preference Learning | 8.0 | 6.0 | 6.6 | 8.0 | **7.0** | PROCEED |
| 3 | IDEA-07: The Erasure Frontier | 8.0 | 6.7 | 7.0 | 5.0 | **6.7** | PROCEED WITH CAUTION |
| 4 | IDEA-10: Train vs Inference Erasure | 6.0 | 6.0 | 6.6 | 9.0 | **6.7** | PROCEED WITH CAUTION |
| 5 | IDEA-03: Cross-Bias Interaction | 5.0 | 6.0 | 6.8 | 9.0 | **6.5** | PROCEED WITH CAUTION |
| 6 | IDEA-08: Erase-Then-Attack | 7.0 | 5.7 | 6.6 | 7.0 | **6.5** | PROCEED WITH CAUTION |
| 7 | IDEA-02: SAE-to-Erasure Pipeline | 6.0 | 4.3 | 6.4 | 6.0 | **5.5** | PROCEED WITH CAUTION |
| 8 | IDEA-04: ShortcutBench-RM | 4.0 | 3.7 | 5.8 | 8.0 | **5.1** | PROCEED WITH CAUTION |
| 9 | IDEA-09: In-Parameter Surgery | 5.0 | 4.3 | 5.6 | 4.0 | **4.7** | ABANDON |
| 10 | IDEA-06: Causal Residualization | 3.0 | 3.7 | 5.4 | 5.0 | **4.1** | ABANDON |

## 逐 Idea 详细报告

### Rank 1: DPO Without Shortcut Gradients (IDEA-05) — PROCEED

#### Module A: 新颖性
- **评分**: 8/10
- **关键差异化**: 将捷径消融从奖励模型转移到策略的 DPO 训练动态中，这一角度无人尝试
- **最近相关工作**: DPO 原文; NSPO (策略零空间投影用于安全，非捷径); Circuit Breakers (激活空间非参数空间)
- **被抢先风险**: HIGH — DPO 是热点领域

#### Module B: ICML 审稿人模拟
- R1 (Applied): **Accept** — 直接打到主流 alignment pipeline，实际影响大
- R2 (Empiricist): **Weak Reject** — 需要大量 seed、attack suite 和 compute matching
- R3 (Theoretician): **Accept** — 视角新，有机会给出 DPO 几何解释
- Meta Review: **Accept** — 核心争议是否真在"策略层"解决问题
- Top 风险: (1) policy shortcut feature 定义不稳 (2) utility-robustness tradeoff (3) 改善被 KL/compute confound 解释

#### Module C: 战略评估
- 持久性: 8/10 — DPO 是基础性方法，偏好对齐问题长期存在
- 研究路线图: 8/10 — 可扩展到 IPO/KTO 等其他 DAA，理论分析可单独成文
- 应用落地: 9/10 — DPO 在工业界广泛使用，改善直接惠及部署
- 执行独特性: 6/10 — 新颖角度带来先发优势，但方法论门槛不高
- 迭代速度: 7/10 — 中等规模实验，反馈周期天级别
- **战略分**: 7.6/10

---

### Rank 2: Nullspace Preference Learning (IDEA-01) — PROCEED

#### Module A: 新颖性
- **评分**: 8/10
- **关键差异化**: 训练时在线零空间约束 vs LEACE 的事后闭式消融，提出训练动力学 vs 线性读出的可检验假设
- **最近相关工作**: LEACE (事后消融), NSPO (安全对齐非捷径消融), One Bias After Another (线性探针非零空间约束)
- **被抢先风险**: HIGH

#### Module B: ICML 审稿人模拟
- R1 (Applied): **Weak Accept** — 开销低可替换现有训练
- R2 (Empiricist): **Weak Reject** — 增益可能来自额外约束而非去捷径
- R3 (Theoretician): **Accept** — 核心假设有 first-principles 味道，可分析
- Meta Review: **Weak Accept** — 争议在于"机制性 insight"还是"更聪明的正则化"
- Top 风险: (1) shortcut direction 估计不稳 (2) 非线性捷径穿透零空间 (3) gains 被 baseline 公平性问题吃掉

#### Module C: 战略评估
- 持久性: 7/10 — RLHF 捷径问题基础性
- 研究路线图: 6/10 — 可扩展到非线性版本和理论分析
- 应用落地: 7/10 — 直接改善 RM 训练
- 执行独特性: 5/10 — 任何团队可做
- 迭代速度: 8/10 — 实验快速
- **战略分**: 6.6/10

---

### Rank 3: The Erasure Frontier (IDEA-07) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8/10
- **关键差异化**: 率失真风格理论框架分析 RM 捷径消融的不可能性边界，无人做过
- **最近相关工作**: LEACE (最优线性消融), InfoRM (信息瓶颈), KRaM (核化率失真概念消融，非 RM 领域)

#### Module B: ICML 审稿人模拟
- R1 (Applied): **Weak Accept** — frontier 可指导实际系统选 operating point
- R2 (Empiricist): **Weak Reject** — 高维 MI 估计不可靠
- R3 (Theoretician): **Strong Accept** — 少数有 oral potential 的理论题
- Meta Review: **Accept** — 理论是否"可落地"是核心争议
- Top 风险: (1) MI 估计不可靠 (2) 假设与真实数据错位 (3) 理论与算法脱节

#### Module C: 战略评估
- 持久性: 9/10 — 基础理论问题
- 研究路线图: 8/10 — 开辟不可能性/权衡研究线
- 应用落地: 6/10 — 间接应用
- 执行独特性: 7/10 — 需要理论专长
- 迭代速度: 5/10 — 理论+实验，反馈慢
- **战略分**: 7.0/10

---

### Rank 4: Train-Time vs Inference-Time Erasure (IDEA-10) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6/10
- **关键差异化**: 分布偏移形式化（已见形式 vs 重组形式）是新的，但底层方法非新
- **最近相关工作**: SteerRM (推理时), One Bias After Another (训练时)

#### Module B: ICML 审稿人模拟
- R1 (Applied): **Accept** — 直接指导方法选择
- R2 (Empiricist): **Weak Accept** — 适合做干净大规模对照
- R3 (Theoretician): **Weak Reject** — 理论深度有限
- Meta Review: **Weak Accept** — 是否"缺少核心新意的实验报告"
- Top 风险: (1) 形式化过弱 (2) baseline 不公平 (3) 没有足够 sharp 的结论反转

#### Module C: 战略评估
- 持久性: 7/10 | 路线图: 5/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 8/10
- **战略分**: 6.6/10

---

### Rank 5: Cross-Bias Interaction (IDEA-03) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 5/10
- **关键差异化**: 交叉捷径响应矩阵是新形式化，但核心现象已在 "One Bias After Another" 中观察到
- **最近相关工作**: One Bias After Another (已发现偏置持续现象)

#### Module B: ICML 审稿人模拟
- R1 (Applied): **Weak Accept** — 实用的部署前检查表
- R2 (Empiricist): **Accept** — 实验设计自然，可做扎实
- R3 (Theoretician): **Weak Reject** — 缺少机制解释
- Meta Review: **Weak Accept** — "重要 empirical law" vs "系统化整理旧现象"
- Top 风险: (1) 交叉效应弱或不稳 (2) shortcut taxonomy 重叠 (3) 缺少机制

#### Module C: 战略评估
- 持久性: 8/10 | 路线图: 6/10 | 应用: 7/10 | 独特性: 5/10 | 迭代: 8/10
- **战略分**: 6.8/10

---

### Rank 6: Erase-Then-Attack (IDEA-08) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7/10
- **关键差异化**: 消融后自适应红队恢复测试是 RM 领域的新诊断范式

#### Module B: ICML 审稿人模拟
- R1: **Accept** | R2: **Weak Accept** | R3: **Reject**
- Meta Review: **Weak Accept** — "强评测是否足以成 paper"
- Top 风险: (1) 攻击器选择主导结论 (2) 计算成本 (3) 旁路 artifact

#### Module C: 战略评估
- 持久性: 7/10 | 路线图: 6/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 7/10
- **战略分**: 6.6/10

---

### Rank 7: SAE-to-Erasure Pipeline (IDEA-02) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6/10 — 接近 SteerRM/SARM/SAEmnesia，束化训练时消融是新增量

#### Module B: ICML 审稿人模拟
- R1: **Weak Reject** | R2: **Weak Accept** | R3: **Reject**
- Meta Review: **Weak Reject** — SAE feature 稳定性和因果性存疑
- Top 风险: (1) SAE feature 漂移 (2) 评估泄漏 (3) 额外复杂度掩盖增益

#### Module C: 战略评估
- 持久性: 6/10 | 路线图: 7/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 6/10
- **战略分**: 6.4/10

---

### Rank 8: ShortcutBench-RM (IDEA-04) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 4/10 — 与 RM-Bench 相邻过近

#### Module B: ICML 审稿人模拟
- R1: **Weak Accept** | R2: **Weak Reject** | R3: **Strong Reject**
- Meta Review: **Weak Reject** — benchmark 贡献在 ICML 通常不够
- Top 风险: (1) 与已有 benchmark 区分不够 (2) 合成 shortcut 不真实 (3) 无 ranking reversal

#### Module C: 战略评估
- **战略分**: 5.8/10

---

### Rank 9: In-Parameter Shortcut Surgery (IDEA-09) — ABANDON

#### Module A: 新颖性 5/10 — 与 PISCES 和 model editing 文献高度重叠
#### Module B: Meta Review: **Weak Reject** — 另一个 model editing trick?
#### Module C: 战略分 5.6/10
#### **综合分: 4.7 — 工程复杂度高、新颖性被稀释、定位不稳定风险大**

---

### Rank 10: Causal Residualization (IDEA-06) — ABANDON

#### Module A: 新颖性 3/10 — Factored Causal Representation (2601.21350) 已占据核心叙事
#### Module B: Meta Review: **Reject** — "为什么不是已有工作的近邻重包装"
#### Module C: 战略分 5.4/10
#### **综合分: 4.1 — 新颖性不足，与已发表工作重叠严重**

---

## 后续步骤

### PROCEED ideas:
- **IDEA-05 (DPO Without Shortcut Gradients)**: 运行 `/idea-refine` 精炼方案，重点：DPO gradient decomposition、policy shortcut feature 定义
- **IDEA-01 (Nullspace Preference Learning)**: 运行 `/idea-refine` 精炼方案，重点：线性/NTK 理论分析、与 LEACE 的 ablation 对比

### PROCEED WITH CAUTION ideas:
- **IDEA-07 (Erasure Frontier)**: 高理论价值但执行难度大，适合有理论背景的团队
- **IDEA-10 / IDEA-03**: 快速启动项目，可作为支撑性工作

### ABANDON ideas:
- **IDEA-06**: 新颖性被 Factored Causal Representation 严重压缩
- **IDEA-09**: 工程复杂度与收益不匹配
