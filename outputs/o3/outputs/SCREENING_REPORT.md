# 筛选报告

**方向**: 面向分布漂移的可校准 Test-Time Adaptation
**会议**: ICML
**日期**: 2026-03-19
**筛选 Ideas 数**: 6
**复合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 概要综述

6 个 ideas 经过三模块筛选（新颖性 + ICML 审稿人模拟 + 战略评估），**2 个获得 PROCEED 推荐，3 个 PROCEED WITH CAUTION，1 个 ABANDON**。

最强候选是 **IDEA-02 (When Entropy Minimization Must Miscalibrate)** — 理论 ceiling 最高，ICML 理论审稿人直接给 Accept，但执行风险也最高。**IDEA-04 (Adapt or Abstain)** 紧随其后，问题建模全新且部署价值强。**IDEA-05 (BN→Temperature)** 工作量最低且实用性高，但被审稿人质疑可能是 TTN+TS 的重参数化。

值得注意的发现：IDEA-09 (Input-Space TTA Calibration) 被建议并入其他论文作为诊断章节而非单独投稿；IDEA-03 (CalibReplay) 设计空间与现有记忆方法 (RoTTA/MemBN/RDumb) 过于接近。

## 逐 Idea 详细报告

---

### IDEA-02: When Entropy Minimization Must Miscalibrate — PROCEED

#### Module A: 新颖性评估
- **分数**: 8.5/10
- **推荐**: PROCEED
- **核心声明**:
  1. 熵梯度可分解为准确率提升项+置信度膨胀项 — 新颖性: HIGH — 最接近: Entropy Enigma (ICML 2024) 分析 accuracy/embedding dynamics，非 calibration
  2. 存在相变边界：单调熵下降必然恶化 reliability — 新颖性: HIGH — 最接近: CETA (KDD 2024) 启发式修补，无 impossibility
  3. 在 proper scoring rule 下形式化结论 — 新颖性: HIGH — 最接近: 信息论 impossibility (arXiv 2509.14386) 针对 binary supervision，非 entropy min

| 近邻论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|---------|------|------|--------|---------|
| Entropy Enigma | 2024 | ICML | 中等 | 分析 accuracy 动态而非 calibration phase boundary |
| CETA | 2024 | KDD | 低 | 启发式修改熵目标，非 impossibility theorem |
| EATA-C | 2025 | TPAMI | 低 | 实用方法，非理论 |

- **关键区分**: 理论 impossibility theorem 在 TTA-calibration 交叉领域前所未有
- **定位建议**: 强调"第一个证明熵最小化与校准根本不兼容的理论结果"，附实验验证 phase boundary

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (应用)**: Tier 2 | **Weak Accept** — 优点：解释了常见 failure mode，可指导 stop rule；弱点：若无算法 corollary 应用面弱，toy model 风险
- **Reviewer 2 (实验)**: Tier 2 | **Weak Reject** — 优点：controlled synthetic 可强验证，phase boundary 可证伪；弱点：需大量 seeds/architectures，边界对 optimizer 敏感
- **Reviewer 3 (理论)**: Tier 1 | **Accept** — 优点：若真能分解熵梯度，这是第一性原理级贡献；弱点：假设若停在 binary linear 会降级，需 tightness
- **Meta Review**: 核心争议不在重要性而在假设广度。最终裁决: **Accept**。Top 3 风险: (1) 定理假设太 toy (2) 经验边界与理论边界对不上 (3) 没有可操作 corollary

#### Module C: 战略评估
- **战略分数**: 7.6/10

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 校准与适应的根本张力是长期基础问题 |
| 路线图可行性 | 8/10 | Paper 2: 基于定理设计 calibration-safe TTA loss; Paper 3: 扩展到 continual setting |
| 应用落地 | 6/10 | 理论结果需要转化，但对安全关键系统有直接指导价值 |
| 执行独特性 | 8/10 | 需要理论功底+TTA 实验能力的组合，非纯工程团队可做 |
| 迭代就绪度 | 7/10 | synthetic 验证快（小时级），real data 验证需数天 |

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.5/10 | 0.25 | 2.125 |
| 会议 | 6.0/10 | 0.35 | 2.100 |
| 战略 | 7.6/10 | 0.20 | 1.520 |
| 可行性 | 6.0/10 | 0.20 | 1.200 |
| **复合** | | | **6.9** |

**推荐**: PROCEED WITH CAUTION → 上调为 **PROCEED**（理论 ceiling 极高，负面结果也可发表，综合风险收益比优）

---

### IDEA-04: Adapt or Abstain — PROCEED

#### Module A: 新颖性评估
- **分数**: 7.5/10
- **推荐**: PROCEED
- **核心声明**:
  1. 将 TTA 重新定义为 {适应, 预测, 弃权} 三动作决策 — 新颖性: HIGH — 无 TTA 工作做过
  2. Contextual bandit 以无标签可靠性代理为反馈 — 新颖性: MEDIUM — bandit 在 test-time compute 中有近邻，但非 TTA
  3. 预测"适应的价值"而非仅正确性 — 新颖性: HIGH — 全新视角

| 近邻论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|---------|------|------|--------|---------|
| EATA-C | 2025 | TPAMI | 中等 | 在 loss 中保留不确定性，无显式动作选择 |
| SelectLLM | 2025 | TMLR | 低 | LLM 选择性预测，非 TTA 场景 |
| Strategic TTC Scaling | 2025 | arXiv | 低 | Bandit 分配 compute，非 adapt/abstain 决策 |

- **关键区分**: 首次将 TTA 从"如何适应"重新定义为"是否适应"的决策问题
- **定位建议**: 强调 decision-theoretic framing 和安全关键部署场景

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (应用)**: Tier 1/2 | **Accept** — 部署导向强，"不预测比乱适应更安全"审稿人容易买
- **Reviewer 2 (实验)**: Tier 2/3 | **Weak Reject** — 需防 coverage gaming，与 always-adapt/never-adapt/entropy-threshold 做公平比较
- **Reviewer 3 (理论)**: Tier 2 | **Weak Accept** — Decision-theoretic framing 好，但无标签 reward proxy 可辨识性存疑
- **Meta Review**: 核心争议："真实部署问题" vs "学习信号不够硬"。最终裁决: **Weak Accept**。Top 3 风险: (1) proxy reward 与真实错误率错位 (2) 简单 abstention baseline 太强 (3) bandit 在 drift 下不稳定

#### Module C: 战略评估
- **战略分数**: 7.8/10

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | "何时适应"是部署 TTA 的根本问题 |
| 路线图可行性 | 8/10 | Paper 2: 形式化 safety guarantee; Paper 3: 扩展到 continual/multi-task |
| 应用落地 | 9/10 | 自动驾驶、医疗诊断等安全关键场景直接需要 |
| 执行独特性 | 6/10 | 需要 bandit/RL 经验，但不是绝对壁垒 |
| 迭代就绪度 | 7/10 | ImageNet-C 上原型实验可在几天内完成 |

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.5/10 | 0.25 | 1.875 |
| 会议 | 6.0/10 | 0.35 | 2.100 |
| 战略 | 7.8/10 | 0.20 | 1.560 |
| 可行性 | 7.0/10 | 0.20 | 1.400 |
| **复合** | | | **6.9** |

**推荐**: **PROCEED**

---

### IDEA-05: From BN Shift to Temperature — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 6.5/10
- **推荐**: PROCEED WITH CAUTION
- **核心声明**:
  1. BN 统计量位移可解析转换为 logit 温度 — 新颖性: MEDIUM — α-BN/TTN 做特征对齐，UTS 做无监督温度，但解析桥梁是新的
  2. 线性化分类器推导 margin 扭曲 — 新颖性: MEDIUM — 技术不新但在此 context 中未被使用
  3. 无需优化的闭式校正 — 新颖性: MEDIUM — 区分于需要反向传播的方法

- **关键区分**: 从 BN shift 到 confidence correction 的解析桥梁
- **定位建议**: 强调理论优雅性和零额外计算开销

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Tier 2 | **Weak Accept** — 零额外开销好；但只适用于 BN backbone
- **Reviewer 2**: Tier 3 | **Weak Reject** — 需拆分 accuracy gain vs calibration gain；seeds/error bars 必须
- **Reviewer 3**: Tier 2 | **Weak Accept** — 若推导漂亮有理论味道；但线性化可能太脆弱
- **Meta Review**: 核心争议："优雅闭式理论" vs "伪装的 TTN+TS"。最终裁决: **Weak Accept**。

#### Module C: 战略评估
- **战略分数**: 7.0/10

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | BN 在新架构中式微，但 normalization 问题长存 |
| 路线图可行性 | 6/10 | 单论文贡献，后续扩展需转向 LN/GN |
| 应用落地 | 8/10 | 零额外开销，直接可部署 |
| 执行独特性 | 7/10 | 理论推导是壁垒 |
| 迭代就绪度 | 9/10 | 闭式解，实验极快 |

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.5/10 | 0.25 | 1.625 |
| 会议 | 5.3/10 | 0.35 | 1.855 |
| 战略 | 7.0/10 | 0.20 | 1.400 |
| 可行性 | 9.0/10 | 0.20 | 1.800 |
| **复合** | | | **6.7** |

**推荐**: **PROCEED WITH CAUTION** — 需确保与 TTN+UTS 基线的明确区分

---

### IDEA-08: Bucket-EM — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 6.5/10
- **推荐**: PROCEED WITH CAUTION

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Tier 2 | **Weak Accept** — 轻量后处理，适合无法更新权重的部署
- **Reviewer 2**: Tier 3 | **Weak Reject** — 必须和 plain EM+calibration 极公平对比
- **Reviewer 3**: Tier 2 | **Weak Accept** — bucket sufficiency 若能证明有理论骨架
- **Meta Review**: "principled joint inference" vs "EM + histogram engineering"。最终裁决: **Weak Accept**。

#### Module C: 战略评估
- **战略分数**: 6.4/10

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 标签漂移是持久问题 |
| 路线图可行性 | 5/10 | 单点贡献，后续扩展有限 |
| 应用落地 | 7/10 | 医疗、金融等标签分布变化场景 |
| 执行独特性 | 5/10 | EM 方法论成熟，竞争者多 |
| 迭代就绪度 | 8/10 | 控制实验易做 |

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.5/10 | 0.25 | 1.625 |
| 会议 | 5.3/10 | 0.35 | 1.855 |
| 战略 | 6.4/10 | 0.20 | 1.280 |
| 可行性 | 8.0/10 | 0.20 | 1.600 |
| **复合** | | | **6.4** |

**推荐**: **PROCEED WITH CAUTION** — 需强化理论贡献（bucket sufficiency 证明）以区分于 LaSCal+EM

---

### IDEA-03: CalibReplay — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 5.5/10
- **推荐**: PROCEED WITH CAUTION — 设计空间与 RoTTA/MemBN/RDumb 过近

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Tier 2 | **Weak Accept**
- **Reviewer 2**: Tier 3 | **Weak Reject**
- **Reviewer 3**: Tier 3 | **Reject** — 数学深度偏弱
- **Meta Review**: "针对 calibration 的专用 memory"到底算不算新贡献。最终裁决: **Weak Reject**。

#### Module C: 战略评估
- **战略分数**: 6.2/10

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 持续 TTA 是长期问题 |
| 路线图可行性 | 5/10 | 后续仅有 retrieval 改进 |
| 应用落地 | 7/10 | 自动驾驶等持续部署场景 |
| 执行独特性 | 4/10 | 与 MemBN/RDumb 太近 |
| 迭代就绪度 | 8/10 | benchmark 成熟 |

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 5.5/10 | 0.25 | 1.375 |
| 会议 | 4.3/10 | 0.35 | 1.505 |
| 战略 | 6.2/10 | 0.20 | 1.240 |
| 可行性 | 8.0/10 | 0.20 | 1.600 |
| **复合** | | | **5.7** |

**推荐**: **PROCEED WITH CAUTION** — 需要在 recurrence 假设下给出检索最优性理论保证

---

### IDEA-09: Do Input-Space TTA Methods Preserve Calibration? — ABANDON

#### Module A: 新颖性评估
- **分数**: 4.5/10
- **推荐**: ABANDON — 作为 standalone empirical diagnosis 不够硬

#### Module B: ICML 审稿人模拟
- **Reviewer 1**: Tier 3 | **Weak Reject** — 没有新方法
- **Reviewer 2**: Tier 2 | **Weak Accept** — 若 protocol 极干净有价值
- **Reviewer 3**: Tier 3 | **Reject** — 只有叙事没有机制
- **Meta Review**: 最终裁决: **Weak Reject**。建议并入其他方法论文作为诊断章节。

#### Module C: 战略评估
- **战略分数**: 5.4/10

#### 复合分数

| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 4.5/10 | 0.25 | 1.125 |
| 会议 | 4.3/10 | 0.35 | 1.505 |
| 战略 | 5.4/10 | 0.20 | 1.080 |
| 可行性 | 9.0/10 | 0.20 | 1.800 |
| **复合** | | | **5.5** |

**推荐**: **ABANDON** 作为独立投稿 → 建议并入 IDEA-02 或 IDEA-05 作为诊断实验
