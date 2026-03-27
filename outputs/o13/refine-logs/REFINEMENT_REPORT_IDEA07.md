# Refinement Report: IDEA-07 — Do Shared Rationales Rot?

**问题**: 多 agent 辩论中共享推理产物类型对集体准确率的因果效应
**日期**: 2026-03-18
**轮次**: 2 / 3
**最终评分**: 7.9 / 10
**最终裁决**: READY

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8                | 6                  | 7                    | 6                 | 7           | 7                | 6               | 6.7     | REVISE  |
| 2     | 9                | 7                  | 8                    | 8                 | 8           | 9                | 7               | 7.9     | READY   |

## Method Evolution Highlights
1. 从 4 arms 收敛为 3 arms（删除 SUMMARY-RATIONALE）
2. 从"CoT"重新定义为"verbalized argument traces"
3. 引入 sharing controller 分离生成与共享（所有 agent 私下产出相同结构化输出）
4. 用 IPAR 替代 ERR——测量跨 agent 错误采纳而非自重复
5. 删除 MMLU transfer（缺乏 passage grounding）

## Remaining Weaknesses
1. Claim 匹配依赖 NLI 分类器——需小规模人工审计
2. Provenance arm 是"不同视图"而非"过滤后的相同视图"——需谨慎措辞
3. 5 轮辩论可能不够长以观察显著退化——可能需调整
