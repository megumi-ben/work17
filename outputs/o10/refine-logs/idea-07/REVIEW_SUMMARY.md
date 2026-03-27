# Review Summary — IDEA-07 Locality-Editability Frontier

**Problem**: 区分"知识拓扑内在约束"与"编辑算法局限性"引起的涟漢效应
**Initial Approach**: 拟合 Pareto 曲线（ROME + MEMIT），KG 中心度预测涟漢密度
**Date**: 2026-03-18
**Rounds**: 3 / 3（MAX_ROUNDS 达到，Claude 自评模式，阈值 8/10）
**Final Score**: 7.9 / 10
**Final Verdict**: REVISE（MAX_ROUNDS 限制，使用此版本）

Warning: Reached MAX_ROUNDS (3) without achieving score threshold (8/10). Best score: 7.9/10 from Round 3. Using that version as final proposal.

---

## Problem Anchor

模型编辑领域默认"局部性差 = 编辑器算法差"，从未区分"算法局限性"与"知识拓扑内在约束"引起的涟漢。如果后者存在，则局部性存在内在 Pareto 下界。

---

## Skeleton（最终版）

- **State A → B**: 涟漢 = 编辑器算法弱 → 高中心度事实跨三架构一致地产生高涟漢，且控制关系类型后仍成立；这是知识拓扑约束的可分离证据
- **Skeleton Path**: 内在边界密度 + 知识电路机理 → Pareto 形式化 → 三编辑器自然实验 + 预登记矩阵 → 偏相关分析 → 软不可能性讨论

---

## Round-by-Round Resolution Log

| Round | 主要关切 | 本轮改动 | Top-2 目标 | 已解决？ | 残余风险 |
|-------|---------|---------|-----------|---------|---------|
| 1 (6.1→) | ROME+MEMIT 架构同质（混淆）；关系类型混淆变量 | 添加 SERAC 架构对照；添加偏相关控制；修复 Editability 定义 | Issue1: 架构同质性；Issue2: 关系类型混淆 | 已解决 | SERAC 训练协议、样本量 |
| 2 (7.4→) | SERAC 训练协议未指定；样本量功效不足；知识电路连接弱 | SERAC 预登记解释矩阵；5 个关系类型 × N≥100；连续中心度；知识电路机理 | Issue1: SERAC 协议+解释；Issue2: 样本量 | 已解决 | SERAC 负样本设计轻微泄漏风险 |
| 3 (7.9→) | SERAC 路由负样本设计泄漏风险（涟漢查询作为负样本）| 改为无关编辑事实的随机查询作为负样本（防止路由器被训练为排除涟漢查询）| 唯一 MINOR 问题 | 已在最终提案修复 | 剩余：Method Specificity 7/10（混合效应模型仍为"可选"而非"主要"）|

---

## Overall Evolution

- **方法具体化**：从"两编辑器 Pareto"演变为"三架构自然实验 + 预登记解释矩阵 + 偏相关控制"
- **贡献聚焦**：从"首条 Pareto 曲线"到"首个混淆分离下的软不可能性检验"
- **模型适当**：知识电路密度提供机理支撑；SERAC 的架构差异使假说可分离
- **漂移控制**：全程零漂移

---

## Final Status

- **Anchor status**: Preserved ✓
- **Focus status**: Tight（一个主导贡献：混淆分离的软不可能性检验）
- **Modernity status**: FM-era aware（知识电路 + SERAC 路由架构）
- **Skeleton completeness**: 5 个步骤全覆盖 ✓
- **Strongest parts**: 预登记解释矩阵（防 HARKing）；SERAC 自然实验；关系类型偏相关控制
- **Remaining weaknesses**: HIGH 风险研究，若骨架实验 r < 0.1 需提前止损；Method Specificity 仍有一定不确定性（SERAC 路由器在新编辑事实上的泛化存在不确定性）
