# Round 3 Review — IDEA-07 Locality-Editability Frontier

**Overall Score**: 7.9/10
**Verdict**: REVISE
**Review Mode**: Claude 自评（自评模式，阈值 8/10）
**Status**: MAX_ROUNDS (3) 已达到，使用此版本作为最终提案（7.9/10 < 8.0 但差距 < 0.1）

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 9/10 |
| Method Specificity | 7/10 |
| Contribution Quality | 8/10 |
| Frontier Leverage | 8/10 |
| Feasibility | 8/10 |
| Validation Focus | 8/10 |
| Venue Readiness | 8/10 |
| **Overall** | **7.9/10** |

## Anchor Status: Preserved ✓

## Remaining Issues

### MINOR: SERAC 负样本设计有轻微泄漏风险

**弱点**：若将 RippleEdits 涟漢查询显式作为 SERAC 路由分类器的"不应路由"负样本，则分类器被训练为将涟漢查询路由出缓存——这会人为降低 SERAC 的 RippleDensity，创造虚假的"SERAC 突破 Pareto 前沿"假象。

**修复**：SERAC 路由分类器的负样本应使用来自**无关编辑事实**的随机查询（语义上无关的），而非来自同一编辑事实的涟漢查询。这样分类器学习的是"与编辑事实语义相关 vs. 不相关"，而非"涟漢查询 vs. 非涟漢查询"。此修复已在最终提案中体现。

### 其他已解决问题

- 预登记解释矩阵 ✓
- 关系类型偏相关控制 ✓
- 中心度作为连续变量 ✓
- 样本量功效分析 ✓
- 知识电路机理连接 ✓

## 自动收敛决定

Warning: Reached MAX_ROUNDS (3) without achieving score threshold (8/10). Best score: 7.9/10 from Round 3 (incorporating Round 2 refinement + SERAC negative sample fix). Using this version as FINAL_PROPOSAL.md.
