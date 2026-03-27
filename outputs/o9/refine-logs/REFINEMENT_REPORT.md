# Refinement Report

**问题**: 为什么长上下文LLM与RAG在60%+查询上行为一致？
**初始方法**: 受控预训练+因果补丁探测内部检索几何
**日期**: 2026-03-18
**轮次**: 3 / 3
**最终分数**: 8.2 / 10
**最终裁决**: REVISE (达MAX_ROUNDS, 使用Round 3最佳版本)

## Problem Anchor
LC LLM与RAG在60%+查询上答案一致，缺乏机制解释——纯LC LLM为何在未被训练做检索的情况下产生与RAG相同答案。

## Skeleton
现象锚定→机制假说→受控验证(解码+因果)→检索锚定→泛化桥接

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1 | 8 | 5 | 6 | 7 | 5 | 6 | 6 | 6.1 | REVISE |
| 2 | 8 | 6 | 8 | 8 | 6 | 8 | 7 | 7.3 | REVISE |
| 3 | 9 | 8 | 9 | 8 | 6 | 9 | 8 | 8.2 | REVISE |

## Round-by-Round Review Record

| Round | Main Concerns | Top-2 Issues | Changes | Result |
|-------|---------------|--------------|---------|--------|
| 1 | RGI未定义; 3贡献稀释 | 方法可执行性 + 贡献聚焦 | 定义exact assay; 移除预测器 | resolved |
| 2 | 训练recipe模糊; 需retrieval anchor | 训练recipe + 检索证据 | 锁定recipe; 加B_anchor | resolved |
| 3 | GPT-2非RoPE-native | 模型选择可行性 | 改Pythia-410M | resolved (最终版本) |

## Final Proposal Snapshot
- 在受控Pythia-410M (RoPE, 8K context)上训练Fact-ID合成世界(5000虚构事实)
- 逐层线性探针探测事实解码性(subject token位置, residual stream)
- 因果activation patching翻转冲突证据接受(5个控制条件)
- 检索锚定实验: LC patching效果 vs 显式RAG inject效果的Pearson r
- Llama-3-8B-Base上的观察一致性验证

## Method Evolution Highlights
1. 最重要精简: 移除Phase C(LC/RAG预测器), 从3贡献聚焦为1
2. 最重要机制升级: 加入检索锚定实验, 将"retrieval-like"从metaphor变为quantitative claim
3. 最重要可行性修正: GPT-2 → Pythia-410M (RoPE-native), 消除架构不一致

## Pushback / Drift Log
| Round | Reviewer Said | Response | Outcome |
|-------|---------------|----------|---------|
| 1 | 加更多downstream评测 | 拒绝——核心是机制发现非routing | rejected, anchor preserved |
| 2 | 加path patching | 接受移至附录 | accepted, appendix only |
| 3 | 改措辞"functionally matched" | 接受——避免overclaim | accepted |

## Remaining Weaknesses
1. Feasibility (6/10): 受控长上下文训练仍有执行风险，~1M tokens可能不足以让模型完全掌握8K上下文
2. 开源泛化仅观察性，非因果——这是有意的约束但降低了bridge的证据强度
3. 5000事实的合成世界可能不够复杂以捕获真实LLM的记忆结构

## Next Steps
- REVISE: 最佳版本已保存至FINAL_PROPOSAL.md。剩余弱点已记录。后续可针对Feasibility做更细的训练实验规划。
