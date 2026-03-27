# 精炼报告

**问题**: 模型知识编辑的涟漪效应预编辑预测
**初始方案**: Conformal Prediction of Ripple Cones Before Editing
**日期**: 2026-03-19
**轮次**: 3 / 3
**最终评分**: 8.1 / 10
**最终裁决**: READY

## Problem Anchor
- 底线问题: 知识编辑无法在编辑前预测涟漪效应影响范围
- 必须解决的瓶颈: 无编辑前安全检查（GIE/SIR 只能事后量化）
- 成功条件: 在固定候选池上以统计保证的低 FNR 预测涟漪

## Skeleton
- State A: 涟漪效应只能事后评估
- State B: 可通过方向性 logit 敏感性 + CRC 事前预测
- Path: 低秩提取 → JVP spillover → CRC 校准 → 实验验证

## 输出文件
- 精炼最终提案: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md
- 初始提案: refine-logs/round-0-initial-proposal.md

## 评分演进

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1    | 8                | 6                  | 7                    | 7                 | 6           | 6                | 6               | 6.7     | REVISE  |
| 2    | 7                | 7                  | 8                    | 8                 | 7           | 8                | 6               | 7.4     | REVISE  |
| 3    | 9                | 8                  | 8                    | 8                 | 8           | 8                | 7               | 8.1     | READY   |

## 逐轮审稿记录

| 轮次 | 主要审稿意见 | Top-2 问题 | 修改内容 | 结果 |
|------|-------------|-----------|---------|------|
| 1 | g(q)未定义；conformal claim overclaim；scope过大 | (1) 方法具体性：精确定义 score/label/interface (2) 统计 claim：vanilla CP 不直接给 recall 保证 | 精确定义 spillover score 为 ℓ(q)=-log p(a*|q) 的梯度投影；切换到 CRC；缩窄到 one model + one editor | 解决了 CP 问题但引入 a*(q) oracle 依赖 |
| 2 | a*(q) oracle 依赖；τ 可能 benchmark-fit；runtime claim 需证据 | (1) Oracle 依赖：score 需要知道正确答案 (2) Venue readiness：overclaim "safety check" | 改为 answer-agnostic logit shift score；删除 τ 直接用基准标签；添加 wall-clock timing；MEMIT 移至附录 | 解决了 oracle 问题 |
| 3 | logit L2 是粗糙代理；CRC 采样单元需精确；multi-token 需说明 | N/A (READY) | 保持当前版本 | READY |

## 方法演进亮点
1. **最重要的简化**: 从依赖 a*(q) 的 answer-aware score 改为 answer-agnostic logit shift — 消除了 oracle 依赖
2. **最重要的机制升级**: 从 vanilla conformal prediction 切换到 conformal risk control — 直接控制 FNR 而非 coverage
3. **最重要的范围缩窄**: 从 3 editors × 2 models 缩到 ROME + LLaMA-3-8B 主实验 — 聚焦可行性

## Pushback / Drift 记录
| 轮次 | 审稿人说 | 作者回应 | 结果 |
|------|---------|---------|------|
| 1 | "删除 no-neural-networks 修辞" | 接受——不是贡献 | 删除 |
| 2 | "缩窄 claim 到 fixed annotated pool" | 接受——更诚实 | 显式声明范围限定 |
| 3 | "||δz||₂ 是粗糙代理" | 接受为局限——诊断分析会刻画失败模式 | 保持但标注为未来改进方向 |

## 剩余弱点
1. Logit L2 范数作为 ripple 代理可能不够精细——大的无关 logit 变化不等于事实涟漪
2. Multi-token 答案的处理需在实现时明确（首 token vs 聚合）
3. 边际 FNR 保证 vs 逐编辑条件保证的差距——用户可能期望后者
4. 分布偏移下需要重校准——部署时的编辑分布可能与校准集不同

## 下一步
- READY：提案已达到 venue-ready 状态。下一步是实验实现。
- 建议先做 skeleton experiment（~1 周）：在 RippleEdits 的 500 条子集上测试 spillover score 与实际涟漪的 rank correlation。
