# Research Proposal: Do Shared Rationales Rot? Causal Evidence from Multi-Agent Debate

## Problem Anchor
- **根本问题**: 在多 agent 辩论中，共享 verbalized argument traces 是否在多轮后恶化集体准确率？领域默认"更多透明度 = 更好"。
- **必须解决的瓶颈**: 无因果实验将"共享的推理产物类型"作为独立变量操纵。
- **非目标**: 不构建新辩论框架；不做通用透明度理论；不构建记忆系统。
- **约束**: 公开 LLM API；3-4 周；ICML。
- **成功条件**: 共享 argument traces 显著提高 Incorrect Peer-Claim Adoption Rate；provenance-filtered sharing 缓解此效应。

## Method Thesis
我们证明在多 agent 辩论中，共享 verbalized argument traces 比仅共享最终答案更加速错误的跨 agent 传播，通过操纵 peer 可见的推理产物类型并测量 Incorrect Peer-Claim Adoption Rate (IPAR)。

## Contribution Focus
- **主要贡献**: 因果实验证据——共享 argument traces 增加跨 agent 错误采纳率
- **辅助**: IPAR 指标的操作化定义
- **非贡献**: 不声称构建辩论框架或 filtering 系统

## 3-Arm 因果实验设计

所有 agent 每轮产出相同的 private structured output：
```json
{
  "answer": "...",
  "confidence": 3,
  "argument_trace": "Step 1: ... Step 2: ...",
  "claims": [
    {"text": "X happened in Y", "passage_id": "P3", "span": "chars 45-67"},
    {"text": "Z implies W", "passage_id": null, "span": null}
  ]
}
```

Sharing controller 向 peers 展示不同视图：

| 条件 | Peers 看到什么 |
|------|---------------|
| ANSWER-ONLY | answer + confidence |
| RATIONALE | answer + confidence + full argument_trace + 所有 claims |
| PROVENANCE-FILTERED | answer + confidence + 仅有 valid passage_id/span 的 claims |

**控制**: Token budget 匹配（截断，不填充）；3 agents；5 轮辩论；冻结 GPT-4o, 固定 temperature, 相同 prompts。

## Task: HotpotQA（passage-grounded）
- 多跳 QA，提供支撑段落，ground truth 可验证
- Passage IDs 支持真实 provenance 验证
- 200 questions × 3 agent-assignment seeds

## Measurement
- **Primary: Incorrect Peer-Claim Adoption Rate (IPAR)**
  = Agent i 在 round t+1 的 claims 中，(a) 与 agent j≠i 在 round t 的 claim 匹配（NLI entailment）且 (b) 事实错误（对照 ground truth passages）的比例
- **Secondary: Late-Round Accuracy** = rounds 3-5 vs rounds 1-2 的多数答案准确率差
- **Exploratory: Reasoning Novelty** = round t+1 中不被 round t 任何 claim entail 的比例

**Claim 匹配**: 冻结的 off-the-shelf NLI 分类器 + 固定阈值；小规模人工审计验证匹配质量。Claims 限制为原子事实声明。

## Predictions
- RATIONALE: 最高 IPAR，最差 late-round accuracy
- ANSWER-ONLY: 最低 IPAR，最好的 accuracy 保持
- PROVENANCE-FILTERED: IPAR 居中，accuracy 接近 ANSWER-ONLY

## Failure Modes（均可发表）
1. RATIONALE 全程最优 → "透明度即使长期也有益"
2. ANSWER-ONLY 最优 → "Less is more"
3. 所有条件相同退化 → "退化源于多轮本身，非内容依赖"
4. PROVENANCE-FILTERED 无改善 → "authority by inclusion" 假说不成立

## Resource Estimate
- **Scale**: 3-4 person-weeks
- **Compute**: $400-600 API costs
- **Data**: HotpotQA (public)
