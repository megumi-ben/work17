# Review Summary

**问题**: 为什么长上下文LLM与RAG在60%+查询上行为一致？
**初始方法**: 受控预训练+因果补丁探测内部检索几何
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终分数**: 8.2 / 10
**最终裁决**: REVISE (达MAX_ROUNDS，使用最佳版本)

## Problem Anchor
LC LLM与RAG在60%+查询上答案一致，缺乏机制解释。

## Skeleton
State A: "重叠只因查询简单" → State B: "LC中间层存在因果性检索式证据选择子空间"
Path: 现象锚定→机制假说→受控验证→检索锚定→泛化桥接

## Round-by-Round Resolution Log

| Round | Main Concerns | Simplified/Modernized | Top-2 Issues | Solved? | Remaining |
|-------|---------------|----------------------|--------------|---------|-----------|
| 1 | Method太松散, 3个贡献稀释 | 移除预测器, 定义exact protocol, 5控制条件 | 方法可执行性 + 贡献聚焦 | Yes | 训练配方模糊 |
| 2 | 训练配方不明, 需检索锚定 | 加入retrieval anchor, 缩减为1+1模型, B2移至附录 | 训练recipe + 检索anchor | Yes | GPT-2非RoPE-native |
| 3 | GPT-2+RoPE不可行 | 改为Pythia-410M(RoPE-native) | 模型选择可行性 | Yes (在最终版本中) | 无blocking issue |

## Overall Evolution
- 方法从"3个Phase+RGI指标"精简为"解码+因果补丁+检索锚定"的精确协议
- 贡献从3个平行贡献聚焦为单一机制发现
- 检索锚定实验将"retrieval-like"从metaphor变为quantitative claim
- 模型从GPT-2 Medium修正为Pythia-410M (RoPE-native), 消除架构不一致

## Final Status
- Anchor: preserved
- Focus: tight (单一机制贡献)
- Modernity: appropriately frontier-aware
- Skeleton: all steps covered
- 最强部分: 因果补丁实验设计 + 检索锚定的functional match
- 剩余弱点: Feasibility (6/10) — 受控长上下文训练仍有执行风险
