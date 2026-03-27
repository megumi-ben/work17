# Research Proposal (Backup): Schema 扰动 × 任务复杂度 — 多步 Tool Use 中的超线性脆弱性

## Problem Anchor

- **Bottom-line problem**: Schema 扰动在多步 tool calling 中的影响是否超线性放大，目前完全未知。
- **Must-solve bottleneck**: 现有评估仅在 single-step 场景下测量 schema 鲁棒性，忽略了 multi-step 链中的误差传播和放大效应。
- **Non-goals**: 不训练模型、不提出新的 multi-step agent 架构
- **Constraints**: 纯推理评估，利用 FuncBenchGen 和 BFCL 的 multi-step 测试集
- **Success condition**: 量化 schema 扰动在 1-step, 2-step, 3-step, nested 场景下的误差放大系数

## Method

1. 利用 BFCL 的 simple/parallel/nested 分类和 FuncBenchGen 的 DAG 结构
2. 对每个复杂度级别施加相同 schema 扰动（使用 SchemaSpread 框架的变体生成器）
3. 测量 error_k / error_1 比率（放大系数 α）
4. 检验 α > k（超线性）vs α = k（线性）vs α < k（亚线性）
5. 分析误差放大的位置：工具选择 vs 参数传递 vs 返回值解析

## 预期发现

- 假说: α > k（超线性），因为参数传递错误会在步骤间乘法累积
- 即使 α = k（线性），也是首个量化测量
- 结论: multi-step agent 的 schema 设计标准应显著高于 single-step

## Resource Estimate

- Scale: MEDIUM (3-4 person-weeks, 在 SchemaSpread 框架已建立的基础上)
- Compute: LOW
- Target venue: NeurIPS 或 EMNLP (作为 SchemaSpread 的 follow-up)

## Self-Review Score: 7.5/10 — Verdict: REVISE (未达 threshold，但作为 backup 可接受)
