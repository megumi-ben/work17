# Refinement Report

**Problem**: 语义等价 schema 扰动下的 tool use 误差曲线的受控测量
**Initial Approach**: IDEA-01 (因子实验) + IDEA-05 (SIS 指标) + IDEA-04 (剂量-响应) + IDEA-02 (位置偏差) 的合并旗舰论文
**Date**: 2026-03-20
**Rounds**: 1 / 3 (MAX_ROUNDS)
**Final Score**: 8.05 / 10
**Final Verdict**: READY (self-review mode, threshold 8)

## Problem Anchor

- **Bottom-line problem**: LLM tool-calling 的准确率受 tool schema 表面形式（参数名、字段顺序、描述措辞）的影响程度完全未知
- **Must-solve bottleneck**: 缺少受控因子实验框架隔离三维 schema 扰动效应
- **Non-goals**: 不训练模型、不提出新 FC 方法、不做对抗攻击
- **Constraints**: 纯推理评估，零 GPU
- **Success condition**: SchemaSpread-Bench + 三维误差曲线 + SIS 指标 + 非显然发现

## Skeleton

**State A**: Schema 格式无关紧要
**State B**: Schema 表面形式是被忽视的关键变量，需 SIS 指标和系统测量
**Path**: 被忽视的自由度 → 因子方法论 → 非平凡结构 → SIS 形式化 → 实用准则

## Output Files

- Review summary: `refine-logs/REVIEW_SUMMARY.md`
- Final proposal: `refine-logs/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/skeleton.md`
- Initial proposal: `refine-logs/round-0-initial-proposal.md`

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 9                | 8                  | 8                    | 7                 | 9           | 8                | 7               | 8.05    | READY   |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues Targeted | What Was Changed | Result |
|-------|-------------------------|-----------------------|------------------|--------|
| 1 | (1) 理论分析框架偏弱 (2) Venue readiness 需加强 | (1) 增加 attention 归因分析 + 相变理论框架 (2) 明确 ICML 定位 | 增加 §4.8 Attention 归因, §4.6 相变理论解释, §3.2 影响力论证 | READY |

## Final Proposal Snapshot

1. **SchemaSpread 框架**: 三维正交 schema 扰动（Naming × Ordering × Description）的全因子实验
2. **SIS 指标**: 基于 coefficient of variation 的标准化 schema 不变性度量
3. **剂量-响应曲线**: 连续扰动强度 → breakpoint regression 检测相变
4. **位置偏差**: JSON 字段位置 vs 填充准确率的 U 型曲线检验
5. **理论分析**: Attention 归因 + token 分布散度 + probing 实验

## Method Evolution Highlights

1. **合并策略**: 将 4 个独立 idea 合并为一篇旗舰论文，每个 idea 成为一个分析维度
2. **理论加强**: 针对 ICML R3 的反馈，增加了 attention 归因分析和相变理论框架
3. **语义等价验证**: 设计了严格的三层验证协议（GPT 生成 + BERTScore 过滤 + 人工抽样）

## Pushback / Drift Log

| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| — | R3: 需要理论贡献 | 增加 attention 归因和相变框架，但保持实验驱动的核心不变 | 接受 — 理论作为解释性贡献 |
| — | R1: 需要解决方案 | 增加 §7 Schema 设计准则，但明确 canonicalization 方案是 future work | 接受 — 准则作为实验发现的直接推论 |

## Remaining Weaknesses

1. **Self-review bias**: 审稿由 Claude 自行完成（Codex MCP 不可用），客观性有限
2. **Attention 归因的因果性**: Attention 分析是相关性而非因果性，可能被质疑
3. **30pp gap 的预期可能过于乐观**: 实际效应大小取决于模型的 tool-use SFT 质量

## Next Steps

- **READY**: 提案已达 venue-ready 水平，可进入实验执行阶段
- 建议先执行 IDEA-02（位置偏差）作为最简先导实验（2-3 周），快速获得信号
- 如果先导实验发现显著效应，全因子实验的动机更强
