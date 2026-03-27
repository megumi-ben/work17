# Refinement Report — IDEA-07 Locality-Editability Frontier

**Problem**: 区分知识拓扑内在约束与编辑算法局限性引起的涟漢
**Date**: 2026-03-18
**Review Mode**: Claude 自评（Codex MCP 超出配额，评分阈值 8/10）
**Rounds**: 3 / 3（MAX_ROUNDS 达到）
**Final Score**: 7.9 / 10
**Final Verdict**: REVISE（MAX_ROUNDS 限制，使用最高分版本）

Warning: Reached MAX_ROUNDS (3) without achieving score threshold (8/10). Best score: 7.9/10 from Round 3. Using that version as FINAL_PROPOSAL.md.

---

## Problem Anchor

模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性"与"知识拓扑内在约束"引起的涟漢。本研究通过架构多样性 + 关系类型控制提供可分离的因果证据。

---

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict | 模式 |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|------|
| 1     | 7                | 5                  | 5                    | 7                 | 8           | 6                | 7               | 6.1     | REVISE  | Claude 自评 |
| 2     | 9                | 7                  | 7                    | 7                 | 7           | 8                | 8               | 7.4     | REVISE  | Claude 自评 |
| 3     | 9                | 7                  | 8                    | 8                 | 8           | 8                | 8               | 7.9     | REVISE  | Claude 自评 |

---

## Output Files

- Review summary: `refine-logs/idea-07/REVIEW_SUMMARY.md`
- Final proposal: `refine-logs/idea-07/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/idea-07/skeleton.md`

---

## Final Proposal Snapshot

最终提案核心 5 点：
1. **研究设计**：三编辑器自然实验（ROME 权重注入 + MEMIT 批量注入 + SERAC 路由缓存）+ 关系类型偏相关控制
2. **预登记解释矩阵**：4 种场景（A=内在约束 / B=权重纠缠 / C=关系类型主导 / D=异常），防 HARKing
3. **核心假说**：Wikidata 入度在控制关系类型后独立预测涟漢密度（偏相关 r > 0.3）
4. **数据**：600 条编辑事实 × 5 关系类型，各 ≥ 100 条，SERAC 使用无关编辑负样本训练
5. **软不可能性**：若场景 A 成立，提供首个"知识拓扑 Pareto 约束"的可分离经验证据

---

## Method Evolution Highlights

1. **最重要的方法添加**：引入 SERAC 作为架构对照——唯一能分离"权重修改机制"与"内在约束"的设计选择
2. **最重要的统计改进**：预登记解释矩阵将结果解读固化在实验前，使论文不可被"事后解读"攻击
3. **最重要的简化**：取消分位回归（太复杂），改用分组均值 + 混合效应模型（既简单又统计上更严格）

---

## Remaining Weaknesses

1. **HIGH RISK 研究**：若骨架实验（ROME only）显示 r < 0.1，需在 1 周内止损，避免全量研究无果
2. **SERAC 泛化不确定性**：SERAC 路由分类器在新编辑事实（测试集关系类型）上的泛化能力未知；若泛化差，SERAC 结果不可解释
3. **自评局限性**：本研究所有三轮评审均为 Claude 自评（Codex MCP 配额耗尽），客观性低于外部模型评审；建议未来在 Codex 配额恢复后重新外部评审

---

## Next Steps

- **建议**：在全量实验前运行 1 周骨架实验：仅用 ROME × 200 条编辑 × P19（出生地）关系，验证 r > 0.1
- 若骨架 r > 0.2：继续全量实验（5-7 周）
- 若骨架 r < 0.1：考虑假说修改（可能是关系语义密度而非中心度是真正预测变量，重新定位为场景 C 的验证研究）
