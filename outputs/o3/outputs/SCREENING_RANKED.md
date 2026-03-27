# 筛选结果：排名

**方向**: 面向分布漂移的可校准 Test-Time Adaptation
**会议**: ICML
**日期**: 2026-03-19
**筛选 Ideas 数**: 6

## 排名

| 排名 | Idea | 新颖性 | 会议分 | 战略分 | 可行性 | 复合分 | 推荐 |
|------|------|--------|--------|--------|--------|--------|------|
| 1 | IDEA-02: When Entropy Min Must Miscalibrate | 8.5 | 6.0 | 7.6 | 6.0 | 6.9 | PROCEED |
| 2 | IDEA-04: Adapt or Abstain | 7.5 | 6.0 | 7.8 | 7.0 | 6.9 | PROCEED |
| 3 | IDEA-05: BN Shift to Temperature | 6.5 | 5.3 | 7.0 | 9.0 | 6.7 | CAUTION |
| 4 | IDEA-08: Bucket-EM | 6.5 | 5.3 | 6.4 | 8.0 | 6.4 | CAUTION |
| 5 | IDEA-03: CalibReplay | 5.5 | 4.3 | 6.2 | 8.0 | 5.7 | CAUTION |
| 6 | IDEA-09: Input-Space TTA Calibration | 4.5 | 4.3 | 5.4 | 9.0 | 5.5 | ABANDON |

## 逐 Idea 详细报告

### Rank 1: IDEA-02 — When Entropy Minimization Must Miscalibrate — PROCEED

#### Module A: 新颖性
- 分数: 8.5/10
- 关键区分: 首个证明熵最小化与校准根本不兼容的理论结果
- 最近邻: Entropy Enigma (ICML 2024) — 差异: 分析 accuracy 而非 calibration impossibility

#### Module B: ICML 审稿人模拟
- Reviewer 1 (应用): **Weak Accept** — 解释常见 failure mode，可指导 stop rule
- Reviewer 2 (实验): **Weak Reject** — 需大量 seeds/architectures 验证
- Reviewer 3 (理论): **Accept** — 第一性原理级贡献
- Meta-review: **Accept** — 重要性无争议，争议在假设广度
- Top 风险: 定理假设太 toy

#### Module C: 战略
- 持久性: 9/10 — 校准-适应张力是基础问题
- 路线图: 8/10 — 自然延伸到 safe TTA loss 设计和 continual setting
- 应用: 6/10 — 理论需转化
- 独特性: 8/10 — 需理论+TTA 实验的稀有组合
- 迭代就绪: 7/10 — synthetic 验证快

---

### Rank 2: IDEA-04 — Adapt or Abstain — PROCEED

#### Module A: 新颖性
- 分数: 7.5/10
- 关键区分: 首次将 TTA 从"如何适应"重新定义为"是否适应"
- 最近邻: EATA-C (TPAMI 2025) — 差异: 显式三动作策略含弃权

#### Module B: ICML 审稿人模拟
- Reviewer 1 (应用): **Accept** — 部署导向强
- Reviewer 2 (实验): **Weak Reject** — 需防 coverage gaming
- Reviewer 3 (理论): **Weak Accept** — framing 好但 proxy 可辨识性存疑
- Meta-review: **Weak Accept**
- Top 风险: proxy reward 与真实错误率错位

#### Module C: 战略
- 持久性: 9/10 — "何时适应"是部署根本问题
- 路线图: 8/10 — 自然延伸到 safety guarantee 和 multi-task
- 应用: 9/10 — 安全关键场景直接需要
- 独特性: 6/10 — 需 bandit/RL 经验
- 迭代就绪: 7/10 — 原型实验几天内完成

---

### Rank 3: IDEA-05 — From BN Shift to Temperature — CAUTION

#### Module A: 新颖性
- 分数: 6.5/10
- 关键区分: BN shift → confidence correction 的解析桥梁
- 最近邻: α-BN (NeurIPS 2022) + UTS (2019)

#### Module B: ICML 审稿人模拟
- Reviewer 1 (应用): **Weak Accept** — 零额外开销
- Reviewer 2 (实验): **Weak Reject** — 需拆分 accuracy vs calibration gain
- Reviewer 3 (理论): **Weak Accept** — 推导漂亮有味道
- Meta-review: **Weak Accept**
- Top 风险: 被认为是 TTN+TS 重参数化

#### Module C: 战略
- 持久性: 7/10 | 路线图: 6/10 | 应用: 8/10 | 独特性: 7/10 | 迭代: 9/10

---

### Rank 4: IDEA-08 — Bucket-EM — CAUTION

#### Module A: 新颖性
- 分数: 6.5/10
- 最近邻: LaSCal (NeurIPS 2024) + Ma et al. (MICCAI 2022)

#### Module B: ICML 审稿人模拟
- Meta-review: **Weak Accept** — "principled" vs "EM + histogram engineering"
- Top 风险: mixed shifts 下模型错设

#### Module C: 战略
- 持久性: 7/10 | 路线图: 5/10 | 应用: 7/10 | 独特性: 5/10 | 迭代: 8/10

---

### Rank 5: IDEA-03 — CalibReplay — CAUTION

#### Module A: 新颖性
- 分数: 5.5/10 — 设计空间与 RoTTA/MemBN/RDumb 过近

#### Module B: ICML 审稿人模拟
- Meta-review: **Weak Reject** — 不确定"校准专用 memory"是否算新贡献
- Top 风险: 简单 baselines 追平

#### Module C: 战略
- 持久性: 7/10 | 路线图: 5/10 | 应用: 7/10 | 独特性: 4/10 | 迭代: 8/10

---

### Rank 6: IDEA-09 — Do Input-Space TTA Methods Preserve Calibration? — ABANDON

#### Module A: 新颖性
- 分数: 4.5/10 — 单独投稿不够硬

#### Module B: ICML 审稿人模拟
- Meta-review: **Weak Reject** — 建议并入其他论文
- Top 风险: 没有 actionable takeaway

#### Module C: 战略
- 持久性: 6/10 | 路线图: 3/10 | 应用: 7/10 | 独特性: 4/10 | 迭代: 9/10

---

## 下一步

### PROCEED ideas:
- **IDEA-02** 和 **IDEA-04**: 运行 `/idea-refine` 进行详细研究计划、实验设计和论文大纲开发

### PROCEED WITH CAUTION ideas:
- **IDEA-05**: 需确保与 TTN+UTS 基线的明确区分，补充近似误差界
- **IDEA-08**: 需强化 bucket sufficiency 理论证明
- **IDEA-03**: 需在 recurrence 假设下给出检索最优性保证

### ABANDON ideas:
- **IDEA-09**: 建议并入 IDEA-02 或 IDEA-05 作为诊断实验章节
