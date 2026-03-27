# 精炼报告

**问题**: LLM-as-a-Judge 排行榜 top-k 晋级决策缺乏统计安全保证
**初始方案**: Decision-Conformal Leaderboards — 在 decision loss 上做 conformal risk control
**日期**: 2026-03-18
**轮数**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 7.6 / 10
**最终裁决**: REVISE

## Problem Anchor
- 核心问题: LLM judge 排行榜 top-k promotion error 不受控
- 必须解决的瓶颈: Score-level conformal 在异质 judge 下无法保证决策安全
- 非目标: 不提出新 judge、不是通用 CP 理论
- 成功条件: impossibility theorem + wrong-promotion ≤ α + practical certificate width

## Skeleton
State A → State B: 审稿人从"score-level CP 足够"到"需要 decision-level certification"
Path: negative result → 问题转化 → 方法 → 理论 → 实验

## 输出文件
- 审阅摘要: refine-logs/REVIEW_SUMMARY.md
- 最终提案: refine-logs/FINAL_PROPOSAL.md
- 骨架: refine-logs/skeleton.md

## 评分演化

| 轮次 | 问题保真 | 方法具体性 | 贡献质量 | 前沿利用 | 可行性 | 验证聚焦 | 会议准备 | 综合 | 裁决 |
|------|----------|-----------|---------|---------|--------|---------|---------|------|------|
| 1 | 8 | 5 | 6 | 7 | 6 | 6 | 6 | 6.2 | REVISE |
| 2 | 9 | 6 | 8 | 8 | 6 | 8 | 7 | 7.4 | REVISE |
| 3 | 9 | 6 | 8 | 8 | 7 | 8 | 7 | 7.6 | REVISE |

## 逐轮审阅记录

| 轮次 | 主要审稿意见 | Top-2 问题 | 修改内容 | 结果 |
|------|-------------|-----------|---------|------|
| 1 | 方法不够具体、贡献发散 | (1) exchangeable unit 未定义 (2) IRT 使贡献分散 | 重写为 boundary-event calibration; IRT 降为 ablation | 大幅改进 |
| 2 | data-dependent B 泄漏、certification predicate 不精确 | (1) 三路分割 (2) 精确 certification rule | 添加三路分割; 细化 theorem 陈述 | 中等改进 |
| 3 | certification predicate 与 mean margin 不对齐、conformal vs concentration 区分 | (达到 MAX_ROUNDS) | 记录为待精炼细节 | 部分解决 |

## 最终提案快照
- 完整版本在 refine-logs/FINAL_PROPOSAL.md
- 核心论点:
  1. Score-level marginal CP 在异质 judge 下允许 Ω(1) promotion error（impossibility）
  2. Boundary-Conformal Risk Control 通过直接校准 decision margin 解决此问题
  3. 三路分割保证 validity：I_rank (排名) → I_cal (校准) → I_test (评估)
  4. 输出选择性认证：safe promotions + uncertain promotions 需额外评测
  5. Finite-sample guarantee: P(wrong promotion) ≤ α + |B|/(|I_cal|+1)

## 方法演化亮点
1. **最重要的简化**: IRT/BTL 从核心方法降为可选 ablation；全局 rank interval 从主线移除
2. **最重要的机制升级**: 从模糊的"decision loss 上做 CRC"变为精确的"boundary pair margin + 三路分割 + per-pair conformal certification"
3. **最重要的现代化**: 选择性认证作为 foundation-model 部署模式（certify when safe, abstain when uncertain）

## Pushback / Drift 日志
| 轮次 | 审稿人说 | 作者回应 | 结果 |
|------|---------|---------|------|
| 1 | IRT 使贡献发散 | 同意——降为 ablation | 采纳 |
| 1 | 需要 partial order 和 rank interval | 拒绝——这些是 extension 不是核心 | 拒绝（正确） |
| 2 | data-dependent B 泄漏 validity | 同意——添加三路分割 | 采纳 |
| 3 | conformal vs concentration 未区分 | 记录为待解决问题 | 待精炼 |

## 未解决的弱点
1. **Certification predicate 的精确形式**: 需要更严格地对齐到 mean margin 的 one-sided bound
2. **Conformal 框架的独特优势论证**: 需说明为什么 conformal 优于纯 concentration inequality
3. **δ_safe 的完整理论保证**: Safe-screening lemma 需完整证明

## 下一步
- 裁决为 REVISE: 最佳可用版本已保存为 FINAL_PROPOSAL.md
- 剩余弱点已记录，后续可通过 targeted 理论工作解决
- 建议: 先做合成实验验证 impossibility theorem，同时并行精炼 certification predicate 的理论
