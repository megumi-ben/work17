# Research Proposal: Active Preference Sampling Hurts Small Models: Coverage Shift Diagnosis and Overlap-Aware Correction

## Problem Anchor
- **底层问题**: 主动偏好学习通过选择性标注改变了训练分布，可能在未被充分覆盖的 prompt 区域导致 1-3B 小模型性能退化。
- **必须解决的瓶颈**: 现有主动偏好学习文献完全忽略了采样引入的覆盖偏移对小模型泛化的影响。
- **非目标**: 不设计新的主动采样策略；不改变 DPO 算法（重加权是训练时校正，非新算法）。
- **约束**: 1-3B 模型，4×A100，公开数据 + 开源 judge，ICML。
- **成功条件**: (1) 可复现地展示主动采样导致小模型在未覆盖 prompt 区域性能下降；(2) 后分层校正在 overlap 假设下部分恢复泛化。

## Method Thesis
主动 prompt 选择集中了 1-3B 模型 DPO 训练的支持集。基于 prompt embedding 分层的后分层重加权在 overlap 假设下部分恢复未覆盖区域的泛化能力。论文贡献严格控制的诊断 + 最小校正方案，诚实声明部分缓解。

## Contribution Focus
- **主贡献**: 严格控制的实证诊断——主动采样导致的覆盖偏移及其对 1-3B 模型未覆盖 prompt 区域的影响
- **支撑贡献**: Overlap-aware 后分层校正方案，部分缓解覆盖偏移
- **明确不做**: 不提出新采样策略；不声称完全恢复

## 方法详述

### 实验设计：控制诊断

**设置（冻结 response bank 上的一次性主动选择）**:
- Prompt pool P: 5000 prompts（UltraFeedback）
- Response bank: 每个 prompt 从 SFT 模型生成 K=4 responses（冻结，所有策略共享）。每 prompt 形成 6 个候选对。
- Judge 标签: 预标注全部 30,000 对（Llama-3-70B judge，一次性成本）。
- 主动选择模拟: 对全标注池按各策略评分，选 top-B。避免多轮复杂性，干净隔离选择效应。

**对比策略**:
1. Random（prompt 上均匀分布）
2. Uncertainty-based（DPO 隐式奖励不确定性）
3. 选择 B=1000 对

**关键设计**: 所有策略从同一预标注池+冻结 response bank 抽取。唯一变量是选了哪些 prompts/pairs。干净隔离选择导致的分布偏移。

**覆盖偏移度量**:
- 用 SFT embedding k-means 将 prompts 聚为 K=20 簇
- Cluster mass divergence = Σ_k |m_active(k) - m_pool(k)|
- 报告哪些簇被过度/不足代表

**未覆盖区域退化度量**:
- In-distribution: AlpacaEval 2
- OOD (机制性): 3 个最被低代表的簇中 held-out prompts（前瞻性定义）
- 模型: Qwen-1.5B（主）, Llama-3.2-3B（确认）
- Seeds: 5, mean ± 95% CI

**混淆变量控制**:
- Control B: 相同选中 prompts, 打乱标签 → 测试选择本身（非标签质量）是否导致退化
- Control C: 7B 模型相同主动选择 → 测试效应是否小模型特异
- Matched-support: 随机选择但匹配簇分布 → 测试偏移单独解释差距

### 核心机制：后分层 DPO

**分层定义**: K=20 prompt embedding 簇（同覆盖分析）。

**分层权重**: w_k = m_pool(k) / m_active(k)

**支持假设**: 仅对 m_active(k) > 0 的簇应用权重。零采样簇无法校正（诚实局限）。

**训练**:
L_corrected(θ) = Σ_{c ∈ D_active} w_{cluster(x_c)} · L_DPO(c; θ) / Σ_i w_{cluster(x_i)}

自归一化以维持梯度尺度。

**为何后分层而非倾向性评分**:
- 确定性 top-K 选择使倾向性得分不良定义
- 粗糙簇上的后分层可解释、可靠、无需训练

### 失效模式
1. **覆盖偏移存在但无退化**: 可发表的正面空结果——验证主动采样安全性
2. **退化存在但非偏移导致**: Matched-support 控制实验捕获
3. **校正引入高方差**: 监控每簇有效样本量；合并 < 20 样本的簇

## 实验设计
- 主实验: Qwen-1.5B, B=1000, 5 seeds
- 确认: Llama-3.2-3B, 同设置（轻量）
- 核心指标: 未覆盖 prompt 簇上的 win rate
- 成功: 主动选择导致统计显著的未覆盖区域退化 (p < 0.05)；后分层校正恢复 ≥ 40%
- 失败: 无显著退化 → 验证主动采样安全性（可发表）
- 报告: 簇级 win rate，展示主动选择在哪些区域帮助/伤害

## 资源估算
- 规模: SMALL（2-3 人周）
- 计算: LOW-MEDIUM（~80 GPU-hours）
- 数据: Available（UltraFeedback, Llama-3-70B judge）
