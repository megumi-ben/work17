# Research Proposal: Online Omission Forecasting via Constraint-Aligned Hidden-State Probes

## Problem Anchor
- **底线问题**: LLM在多约束查询中遗漏用户意图。能否在生成过程中实时预测哪些约束将被最终遗漏？
- **必须解决的瓶颈**: 无方法进行实时逐约束遗漏风险预测。所有检测为后验。
- **非目标**: 不提出解码算法或缓解方法。
- **约束**: 开源LLM (7B-70B)，无微调，<20% latency overhead。
- **成功条件**: Per-constraint AUROC ≥ 0.75 at t=0.5T 预测终态遗漏。

## 贡献聚焦
- **主导**: 隐状态包含线性可访问的逐约束终态遗漏信号——可在生成过程中在线测量
- **支撑**: 信号出现时机的时间分析 + 跨约束类型分析
- **非贡献**: 不是缓解方法；不是survival analysis技术贡献

## 方法

### 预测目标
P(c_i omitted at EOS | prefix y_{1:t})。二元标签 y_i = 1[c_i ∈ U_T(I)]。

### 约束嵌入
e_i = mean-pool(LLM_embed(tokenize(c_i)))，使用同一冻结LLM的embedding层。

### 共享低秩双线性探针
score_{i,t} = σ(Σ_{r=1}^{R} (u_r^T e_i)(v_r^T h_t^{(L)}) + b)
R=16, ~130K参数。所有约束共享一个模型。

### 训练
- 在Llama-3-8B上生成2K响应，FAITHQA多约束查询
- 确定性验证器 (格式/计数/长度) + LLM judge (语义约束，3次重复判断同一响应取多数票)
- 每条轨迹采样5个前缀位置；按Prompt分割 (60/20/20)
- BCE loss, 逆频率加权；推理时每8 token评估一次

### 评估
- 主实验: Llama-3-8B, 1000 FAITHQA查询
- 指标: time-dependent AUROC/AUPRC at t/T∈{0.25,0.50,0.75}; Brier score; 中位最早正确预警 at FPR=0.1
- 7个基线: random, constraint-prior, position-only, prompt+constraint-only (无生成状态), constraint-conditioned static, attention-to-constraint, LSTM
- 核心对比: prompt+constraint-only vs prompt+constraint+hidden-state-at-t (直接测试在线状态的信息增量)
- 消融: linear vs bilinear vs MLP; 单层 vs 层混合
- 统计: prompt-clustered bootstrap CIs, permutation test

### 剩余待解决
1. 跨模型迁移需要共享表示空间或模型特定adapter
2. 语义约束标签需报告inter-judge agreement
3. 避免过度宣传"轨迹建模"——方法使用当前h_t而非显式轨迹模型

## 资源估计
- 规模: MEDIUM (3-4 人周)
- 算力: LOW-MEDIUM (单A100, <2天)
