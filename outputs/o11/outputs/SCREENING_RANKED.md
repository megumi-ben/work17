# 筛选结果：排名

**方向**: 上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏
**会议**: ICML
**日期**: 2026-03-18
**筛选 Ideas 数**: 6
**⚠️ Venue分数因Codex不可用应用0.8x penalty**

## 排名

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | 综合 | 推荐 |
|------|------|---------|-------|-----------|-------------|------|------|
| 1 | IDEA-05: Nullspace Projection | 8.5 | 5.33 | 7.6 | 7.0 | **6.91** | PROCEED WITH CAUTION |
| 2 | IDEA-02: Alignment Before Separability | 7.5 | 5.33 | 6.8 | 9.0 | **6.90** | PROCEED WITH CAUTION |
| 3 | IDEA-01: Permutation Orbit PH | 9.0 | 4.80 | 7.2 | 7.0 | **6.77** | PROCEED WITH CAUTION |
| 4 | IDEA-09: RoPE Phase Re-centering | 7.0 | 4.80 | 6.2 | 8.5 | **6.37** | PROCEED WITH CAUTION |
| 5 | IDEA-08: Invariance Hurts | 7.0 | 4.27 | 6.6 | 8.0 | **6.16** | PROCEED WITH CAUTION |
| 6 | IDEA-06: Swap Holonomy | 9.5 | 4.27 | 6.4 | 5.0 | **6.15** | PROCEED WITH CAUTION |

## 逐 Idea 详细

### Rank 1: IDEA-05 Nullspace Projection — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 8.5/10
- 关键差异: 首个表示空间层面的免训练ICL排序去偏。所有先行工作要么在输出层(Batch Cal.)要么需微调(Xiang 2024)
- 最近先行: Concept Erasure (Belrose 2023) — delta: 社会偏差擦除 vs ICL排序干扰投影

#### Module B: ICML 模拟
- R1 (Applied): Weak Accept — 部署价值高但swap开销需量化
- R2 (Empiricist): Accept — 假设明确可验证，ablation丰富
- R3 (Theoretician): Weak Accept — 需简化模型下的正交性证明
- Meta: **Weak Accept** — 最大风险：nuisance可能非低秩
- Top风险: nuisance subspace低秩性假设

#### Module C: 战略
- Longevity: 8/10 — autoregressive LM存在就有位置偏差
- Roadmap: 8/10 — 跨模态扩展、理论分析、头选择优化
- Application: 8/10 — 直接改善ICL部署
- Uniqueness: 6/10 — 技术路线独特但门槛不极高
- Iteration: 8/10 — 1周骨架实验

---

### Rank 2: IDEA-02 Alignment Before Separability — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 7.5/10
- 关键差异: 首次在排列条件下分解separability vs alignment
- 最近先行: Yang et al. 2025 (NeurIPS) — delta: 排列条件阶段分解

#### Module B: ICML 模拟
- R1: Weak Accept — 指导干预设计
- R2: Accept — 实验设计清晰
- R3: Weak Accept — 需理论解释
- Meta: **Weak Accept** — 风险：被视为Yang 2025 follow-up

#### Module C: 战略
- Longevity: 7, Roadmap: 7, Application: 6, Uniqueness: 5, Iteration: 9
- **核心优势**: 极高可行性(9/10)，1-2周出结果

---

### Rank 3: IDEA-01 Permutation Orbit PH — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 9.0/10
- 关键差异: 全新分析对象(permutation orbit) + 全新工具组合(PH on ICL)
- 最近先行: Hidden Holes 2024 — delta: 推理时排列轨道 vs 训练轨迹

#### Module B: ICML 模拟
- R1: Weak Reject — 纯诊断
- R2: Weak Accept — 正/负结果均可发表
- R3: Accept — 开创性框架
- Meta: **Weak Accept** — 争议：诊断性工作的venue适配度

#### Module C: 战略
- Longevity: 9, Roadmap: 9, Application: 4, Uniqueness: 7, Iteration: 7
- **核心优势**: 开创新范式，3+后续论文

---

### Rank 4: IDEA-09 RoPE Phase Re-centering — PROCEED WITH CAUTION

#### Module A: 新颖性
- 分数: 7.0/10
- 关键差异: RoPE位置操控首次用于ICL排序去偏
- 最近先行: Position resetting in long-context — delta: ICL去偏 vs 上下文扩展

#### Module B: ICML 模拟
- R1: Accept — 零开销极实用
- R2: Weak Accept — 需跨模型验证
- R3: Weak Reject — 理论深度不足
- Meta: **Weak Accept** — 争议：实用vs理论深度

#### Module C: 战略
- Longevity: 5, Roadmap: 5, Application: 9, Uniqueness: 5, Iteration: 7

---

### Rank 5: IDEA-08 Invariance Hurts — PROCEED WITH CAUTION

#### Module A: 新颖性 7.0/10
#### Module B: Venue 4.27/10 (Meta: Weak Accept)
#### Module C: Strategic 6.6/10

---

### Rank 6: IDEA-06 Swap Holonomy — PROCEED WITH CAUTION

#### Module A: 新颖性 9.5/10 (最高！)
#### Module B: Venue 4.27/10 (Meta: Weak Reject)
#### Module C: Strategic 6.4/10
- **注意**: 新颖性最高但执行风险最大。建议与IDEA-05组合为"holonomy诊断→nullspace干预"的联合论文。

---

## 推荐策略

### 最优组合方案（推荐）
将 **IDEA-05 + IDEA-02** 组合为一篇论文：
- IDEA-02 提供诊断发现："alignment比separability更排列敏感"
- IDEA-05 基于此发现设计干预："在alignment层做nullspace projection"
- 联合故事：**"诊断→定位→干预"**，完整且compelling

### 备选方案
- **IDEA-01** 独立投稿为"分析/新formulation"类型论文（适合ICML的理论track）
- **IDEA-09** 作为快速实验（3周完成）先验证，结果可作为IDEA-05的baseline或补充

### 不推荐独立推进
- **IDEA-06**: 新颖但执行风险过高，建议融入IDEA-05
- **IDEA-08**: 发现有趣但独立成文的venue竞争力不足

## 下一步

### 对 PROCEED 级 ideas:
- 运行 `/idea-refine` 精炼 IDEA-05（或IDEA-05+IDEA-02组合方案）
- 运行 `/idea-refine` 精炼 IDEA-01

### 对 CAUTION 级 ideas:
- IDEA-09: 先花1周做骨架实验验证RoPE相位假设
- IDEA-06: 降级为IDEA-05论文中的"未来工作"或附录分析
