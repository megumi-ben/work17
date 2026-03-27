# 筛选报告

**方向**: 小模型偏好学习中的主动数据选择（Active Preference Learning for Small-scale Alignment）
**会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对 6 个来自 Phase 2 的存活 idea 进行了三维筛选（新颖性评估 + ICML 审稿人模拟 + 战略契合度评估）。

**2 个 idea 达到 PROCEED 标准（综合分 ≥ 7.0）**：
- **IDEA-07 (Policy-Leverage Active RM)**: 综合分 7.2，重新定义主动 RM 采样的优化目标，将目标从"RM 精度"转向"策略改进"。ICML 审稿人 meta review 为 Accept。
- **IDEA-05 (Distribution-Shift Diagnostic)**: 综合分 7.2，诊断主动偏好学习对小模型的覆盖偏移伤害并提供校正方案。LOW 风险，极快迭代（2-4 人周）。

**4 个 idea 为 PROCEED WITH CAUTION（5.0-6.9）**：其中 IDEA-06（理论下界，6.7）如果团队有理论能力值得追求，IDEA-09（span 查询，6.6）独特性最高但可行性受限。

**无 ABANDON idea**：所有 idea 均高于 5.0 阈值，体现了 Phase 2 筛选的有效性。

**惊喜发现**：IDEA-05 虽然在 Phase 2 排名第 3（He 评分 15/20），但因其极高的可行性（9/10）和实验设计清晰度，在综合评分中与 IDEA-07 并列第 1。这提示"LOW 风险 + 快速验证"在 ICML 场景下是被低估的优势。

## 逐 Idea 完整报告

### IDEA-07: Policy-Leverage Active Reward Modeling for 1-3B RLHF — PROCEED

#### Module A: 新颖性评估
- **评分**: 8.0/10
- **建议**: PROCEED
- **核心 Claims**:
  1. "策略杠杆评分优于 RM 不确定性评分用于标签选择" — 新颖性: HIGH — 最接近: Active Reward Modeling (ICML 2025)
  2. "RM 精度与策略改进在小模型上显著分歧" — 新颖性: HIGH — 最接近: 无直接验证
  3. "联合优化 RM 采样和策略学习" — 新颖性: MEDIUM — 最接近: bilevel 优化文献（概念有先例）
- **最接近先前工作**:

| 论文 | 年份 | 会议 | 重叠 | 关键差异 |
|------|------|------|------|----------|
| Active Reward Modeling | 2025 | ICML | Fisher 信息选择策略 | 目标是 RM 精度，非策略改进 |
| Policy Likelihood-Based Query | 2026 | ICLR | 用策略似然选查询 | 不是为 RM 训练优化 |
| PILAF | 2025 | ICML | 策略插值采样 | 优化 RM 采样而非联合目标 |

- **核心差异**: 将主动采样的优化目标从 "reward model estimation accuracy" 重新定义为 "downstream policy improvement"——这是一个目标层面的创新而非方法层面的微调
- **定位建议**: 强调"为什么 RM 精度 ≠ 策略质量"在小模型上更突出，用理论分析+实证证据双管齐下

#### Module B: ICML 审稿人模拟

**Reviewer 1 | The Applied Researcher**: **Accept**
- 校准层级: Tier 1 — 目标函数对准 deployment metric
- Strengths: (1) 直接对准部署指标而非代理指标 (2) 1-3B 小模型场景标注效率需求真实
- Weaknesses: (1) policy-leverage 估计可能很贵 (2) 可能过度偏向当前 policy 最易推动的样本 (3) 实现上可能只是 ARM uncertainty 的昂贵近似
- "怎样让我给 Accept": 在相同 annotation budget + FLOPs 下系统性赢过 ARM/random/ActiveDPO

**Reviewer 2 | The Empiricist**: **Weak Reject**
- 校准层级: Tier 2 — 高耦合 loop 默认不信
- Strengths: (1) 命题可证伪，适合 budget-quality curve (2) leverage/uncertainty/hybrid 有干净 ablation
- Weaknesses: (1) seed 敏感性大概率严重 (2) 容易 benchmark 过拟合 (3) leverage 偏好人类也难判的样本
- "怎样让我给 Accept": 5+ seeds、误差条、equal-compute 对照、OOD prompt family

**Reviewer 3 | The Theoretician**: **Accept**
- 校准层级: Tier 1 — 目标定义更第一性原理
- Strengths: (1) 自然理论锚点(value-of-information) (2) one-step leverage 与 policy gain 关系可做理论贡献
- Weaknesses: (1) one-step leverage 未必对应最终 fixed-point 质量 (2) 理论可能需过强假设
- "怎样让我给 Accept": 证明 leverage proxy 在合理 DPO 简化模型下与 policy improvement 单调相关

**Meta Review**: **Accept**
- 核心争议: 真正重新定义目标 vs uncertainty sampling 的昂贵近似
- 冲击 Best Paper 需: 理论证明 + compute-matched 实验 + 小模型独特收益
- Top 3 执行风险: (1) leverage 估计噪声 (2) 额外计算成本 (3) 覆盖坍缩

#### Module C: 战略契合度评估
- **战略评分**: 7.2/10

| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 8/10 | RM-策略脱节是 RLHF 管线的架构级问题，5 年内持续相关 |
| 路线图 | 8/10 | Paper 1(方法) → Paper 2(理论保证) → Paper 3(多目标/安全扩展) |
| 应用 | 8/10 | 直接减少标注成本，工业部署有即时价值 |
| 执行独特性 | 5/10 | 任何有 RM+DPO 设置的团队可做，需尽快执行 |
| 迭代速度 | 7/10 | 1-3B 模型快速迭代，但需双循环 |

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 8.0/10 | 0.25 | 2.00 |
| 会议评分 | 6.7/10 | 0.35 | 2.35 |
| 战略 | 7.2/10 | 0.20 | 1.44 |
| 可行性 | 7.0/10 | 0.20 | 1.40 |
| **综合** | | | **7.2** |

**建议**: PROCEED → 进入 `/idea-refine`

---

### IDEA-05: Active RLHF Can Hurt Small Models — PROCEED

#### Module A: 新颖性评估
- **评分**: 7.5/10
- **建议**: PROCEED
- **核心 Claims**:
  1. "主动偏好学习在小模型上引入覆盖偏移" — 新颖性: HIGH — 无系统性诊断
  2. "密度比校正可恢复泛化能力" — 新颖性: MEDIUM — covariate shift 校正是成熟技术
  3. "小模型比大模型更脆弱于此效应" — 新颖性: HIGH — 未被验证

- **最接近先前工作**:

| 论文 | 年份 | 会议 | 重叠 | 关键差异 |
|------|------|------|------|----------|
| ADPO | 2024 | ICML | 主动查询 DPO | 关注分布内效率非分布外退化 |
| Covariate shift 文献 | — | 经典 | 密度比校正 | 非偏好学习场景 |
| RLHF shift 论文 | 2025 | — | 分布偏移 | 非主动采样导致的偏移 |

- **核心差异**: 系统性诊断主动偏好学习特有的覆盖偏移，而非一般性 RLHF 分布偏移
- **定位建议**: 强调这是"主动学习的隐藏代价"，用多域多模型复现使负结果不可忽视

#### Module B: ICML 审稿人模拟

**Reviewer 1 | Applied**: **Weak Accept** — 对部署重要，但 novelty 天花板有限
**Reviewer 2 | Empiricist**: **Accept** — 命题清晰、可控因素多、实验叙事强
**Reviewer 3 | Theoretician**: **Weak Reject** — 经典 covariate shift 换皮风险

**Meta Review**: **Weak Accept** — 需把负结果做成不可回避的现象

#### Module C: 战略契合度
- **战略评分**: 7.0/10 — 长期性 7, 路线图 6, 应用 8, 独特性 5, 迭代 9

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 7.5/10 | 0.25 | 1.88 |
| 会议评分 | 6.0/10 | 0.35 | 2.10 |
| 战略 | 7.0/10 | 0.20 | 1.40 |
| 可行性 | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **7.2** |

**建议**: PROCEED → 进入 `/idea-refine`

---

### IDEA-06: Capacity Misspecification Lower Bounds — PROCEED WITH CAUTION

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 8.5/10 | 0.25 | 2.13 |
| 会议评分 | 6.7/10 | 0.35 | 2.35 |
| 战略 | 6.0/10 | 0.20 | 1.20 |
| 可行性 | 5.0/10 | 0.20 | 1.00 |
| **综合** | | | **6.7** |

**建议**: PROCEED WITH CAUTION — 理论天花板最高但执行风险大，适合有理论专长的团队

---

### IDEA-09: Token-Leverage Active Preference Queries — PROCEED WITH CAUTION

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 7.5/10 | 0.25 | 1.88 |
| 会议评分 | 6.7/10 | 0.35 | 2.35 |
| 战略 | 7.0/10 | 0.20 | 1.40 |
| 可行性 | 5.0/10 | 0.20 | 1.00 |
| **综合** | | | **6.6** |

**建议**: PROCEED WITH CAUTION — 独特性最强但需人类标注研究，可行性受限

---

### IDEA-01: Capacity-Calibrated Active Sampling — PROCEED WITH CAUTION

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 7.0/10 | 0.25 | 1.75 |
| 会议评分 | 5.3/10 | 0.35 | 1.86 |
| 战略 | 6.8/10 | 0.20 | 1.36 |
| 可行性 | 7.5/10 | 0.20 | 1.50 |
| **综合** | | | **6.5** |

**建议**: PROCEED WITH CAUTION — 可作为 IDEA-07 的简化组件或 ablation

---

### IDEA-08: Capacity-Saturation Stopping — PROCEED WITH CAUTION

#### 综合评分

| 组件 | 评分 | 权重 | 加权分 |
|------|------|------|--------|
| 新颖性 | 6.0/10 | 0.25 | 1.50 |
| 会议评分 | 4.3/10 | 0.35 | 1.51 |
| 战略 | 6.6/10 | 0.20 | 1.32 |
| 可行性 | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **6.1** |

**建议**: PROCEED WITH CAUTION — ICML 审稿人认为更适合 AISTATS/COLM；可合并为其他 paper 的附加贡献
