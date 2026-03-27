# Refinement Report

**问题**: 检索-推理干扰相图——预测 RAG 何时伤害多跳推理
**初始方案**: 四轴相图 (V, D, O, C) + APPG/PBE 模块
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终分数**: 8.3 / 10
**最终裁决**: READY

## Problem Anchor
- 底线问题: RAG 何时帮助/伤害多跳推理，缺乏可预测统一框架
- 必须解决: 干扰研究碎片化，无法联合预测
- 非目标: 不提新方法、不刷 SOTA
- 约束: 公开 benchmark, inference-only
- 成功条件: R² > 0.3, sign accuracy > 70%, δ_type p < 0.05, 迁移 > 60%

## Skeleton
State A: 审稿人只有散落单轴干扰观察
State B: 干扰可压缩到低维空间，边界可预测且因推理类型而异
Path: 碎片化 → 三轴参数化 → 高效采样 → 单一预测模型 → 推理类型调节效应

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md (未单独写出，内容在此)
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1    | 7                | 6                  | 7                    | 7                 | 5           | 6                | 6               | 6.5     | REVISE  |
| 2    | 8                | 6                  | 8                    | 8                 | 8           | 8                | 7               | 7.5     | REVISE  |
| 3    | 9                | 8                  | 8                    | 8                 | 8           | 9                | 8               | 8.3     | READY   |

## Round-by-Round Review Record

| 轮次 | 主要审稿意见 | Top-2 目标问题 | 修改内容 | 结果 |
|------|-------------|---------------|---------|------|
| 1 | 轴不可复现、网格不可行、预测目标模糊 | 轴操作化 + 扫描协议 | 精确定义三轴、Latin Hypercube N=200、单一 logistic 模型 | 解决 |
| 2 | 分析单元不一致（condition vs condition×type） | 分析单元重定义 + 验证精简 | cell=(V,D,O,type,model)、连续 gain 为主目标、5-fold CV + 1 迁移 | 解决 |
| 3 | P(RAG hurts) 正态假设过强 | — | 改用 bootstrap 预测区间；加权 OLS | 解决 |

## Method Evolution Highlights
1. **最重要的简化**: 去掉 APPG/PBE 命名模块，统一为一个诊断框架；去掉 RF baseline；减少到 2 模型 × 2 benchmark
2. **最重要的机制升级**: 从 sign prediction (分类) 升级为 continuous gain prediction (回归) + bootstrap 校准
3. **最重要的现代化**: 使用检索器产生的真实 hard negatives 作为 O 轴控制（而非合成采样）

## Pushback / Drift Log
| 轮次 | 审稿建议 | 作者回应 | 结果 |
|------|---------|---------|------|
| 1 | 加入检索覆盖率轴 | 拒绝：超出条件干扰 scope | 保持收窄 |
| 2 | 加入跨模型迁移测试 | 接受但作为可选 | 保留但非核心 |

## Remaining Weaknesses
1. 线性-二次模型可能过于简单；若残差显示系统性非线性需考虑 GAM
2. Cell 内实例数（12-15）可能不足以稳定估计 gain；可通过增加 M 或减少 reasoning type 粒度缓解
3. "Phase diagram" 隐喻可能被认为过度包装；论文应谨慎使用该语言

## Next Steps
- 此提案已达 READY 状态，可进入实验规划阶段
- 建议首先在 HotpotQA 上用 Llama-3.1-8B 做 pilot（50 conditions × 30 instances）验证技术可行性
- 若 pilot 显示 R² > 0.2，全面执行
