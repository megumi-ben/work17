# Research Proposal: Pooled Conformal Uncertainty for LLM Judges Is Misleading — Auditing and Repairing Subgroup Undercoverage

## Problem Anchor
- **核心问题**: Pooled marginal conformal calibration 在 LLM-as-a-Judge 评测中掩盖了可预测子群上的严重欠覆盖，给出虚假的可靠性信号。
- **必须解决的瓶颈**: 没有现有工作系统性地审计或修复 LLM judge conformal 方法中的子群覆盖失败。
- **非目标**: 不提出新 CP 方法、不提出新 judge、不是偏差缓解。
- **成功条件**: (a) 在真实多 judge 数据上证明 ≥15% 的覆盖差距；(b) Mondrian 修复将 worst-group gap 降至 <5%。

## 贡献（一个连贯故事）
1. **审计**: 证明 pooled CP 在 LLM judges 上隐藏了 ≥15% 的覆盖差距——跨 judge 和 judge 内（按 item difficulty）
2. **修复**: 简单 Mondrian 重校准，使用 test-time 可观测 strata，将 worst-group gap 降至 <5%
3. **玩具示例**: 2-judge location-shift 模型的精确覆盖差距公式（支撑性，非主要 claim）

## 方法

### CP 任务定义
- 任务: Binary pairwise preference prediction
- 目标: 人类偏好标签 y ∈ {A, B}
- Judge: Llama-3-70B-Judge, Prometheus-2 (logit access), GPT-4 (5-sample frequency)
- p̂(A) = logit-based 或 frequency-based preference probability
- Nonconformity score: s = 1 - p̂(y_true)
- 分割: 按 ITEM 分割。I_cal 和 I_test 不相交。多 judge = 同一 unit 的重复测量。

### Test-Time 可观测 Strata
- Judge identity
- Response length ratio
- Topic/domain tag
- Difficulty score: 轻量分类器在 I_cal 上训练（预测 inter-judge disagreement），在 I_test 上仅从 input features 预测

### 审计协议
1. 运行 pooled CP → 验证 marginal coverage ≈ 1-α
2. 按 strata 分层 → 测量 per-stratum coverage → 识别欠覆盖 strata
3. **关键测试**: within-judge 覆盖变异——在每个 judge 内按 difficulty 分层，验证 judge 内仍有显著差距

### 修复: Mondrian 重校准
- 每个 stratum k: 计算独立校准分位数 q̂_k
- Cross-fitting: fold A 学 strata, fold B 校准
- 评估: worst-group coverage 应接近 nominal
- 报告: set size 成本 + oracle Mondrian 的恢复比例

### 玩具示例
2-judge, location-shift scores, 精确覆盖计算: worst-group gap = Δ²/(8σ²)。5 行数学，纯说明性。

## 实验
1. **Chatbot Arena** (主实验): 3 open-weight judges + GPT-4, human votes 为 ground truth
2. **Within-judge test**: per-judge Mondrian by difficulty → 仍有显著差距?
3. **Mondrian repair**: worst-group 恢复 + set size 成本 + oracle vs learned strata 对比
4. **JudgeBench** (外部验证)
- **Baselines**: pooled CP, oracle Mondrian, manual-feature Mondrian, localized CP (Gibbs-Cherian), random grouping
- **Metrics**: worst-group coverage, coverage gap, mean set size, abstention rate, 全部带 bootstrap 95% CIs
- **最小组大小**: 50

## 资源估计
- 规模: MEDIUM (5-8 person-weeks)
- 计算: LOW
- 数据: Available

## 待精炼的技术细节
1. **Clustered dependence**: 多 judge per item 的重复测量下 CP validity 的精确表述
2. **GPT-4 frequency proxy 的质量**: 需验证 5-sample 频率是否足够
3. **Within-judge effect 的强度**: 如果 judge identity 解释了大部分差距，hidden heterogeneity 故事减弱
