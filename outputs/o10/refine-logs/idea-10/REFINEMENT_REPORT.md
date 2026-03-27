# Refinement Report — IDEA-10 BoundaryBench

**Problem**: 模型编辑评估体系缺乏"预编辑副作用感知能力"评估维度
**Initial Approach**: 基准 + 提示编辑器输出影响概率
**Date**: 2026-03-18
**Rounds**: 3 / 3（MAX_ROUNDS 达到）
**Final Score**: 8.2 / 10
**Final Verdict**: REVISE（MAX_ROUNDS 限制，使用最高分版本作为最终提案）

---

## Problem Anchor

现有模型编辑评估体系只测量"编辑后副作用是否发生"，完全不测量"编辑器在编辑前是否能预测副作用范围"。缺乏后者，我们无法判断编辑器是否可以安全部署。

---

## Skeleton（最终）

- State A → State B: 事后测量完备 → 预编辑感知是部署决策必要条件
- Steps: 决策必要性 → 一阶原语形式化 → 基准构建+校准 → 多编辑器评估 → 失败分析

---

## Output Files

- Review summary: `refine-logs/idea-10/REVIEW_SUMMARY.md`
- Final proposal: `refine-logs/idea-10/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/idea-10/skeleton.md`
- Round files: `round-0-initial-proposal.md`, `round-1-review.md`, `round-1-refinement.md`, `round-2-review.md`, `round-2-refinement.md`, `round-3-review.md`

---

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 6                  | 6                    | 6                 | 7           | 6                | 6               | 6.1     | REVISE  |
| 2     | 8                | 6                  | 8                    | 7                 | 8           | 7                | 8               | 7.4     | REVISE  |
| 3     | 9                | 8                  | 8                    | 8                 | 8           | 8                | 8               | 8.2     | REVISE  |

---

## Round-by-Round Review Record

| Round | 主要审稿人关切 | Top-2 目标问题 | 主要改动 | 结果 |
|-------|-------------|---------------|---------|------|
| 1 | 预测接口测 LM 元推理；理论只论证"不同"未论证"必要" | 接口问题；理论必要性 | 方向转向编辑器原生信号；添加决策论框架 | 部分解决 |
| 2 | 编辑层级聚合 R̂(e) 缺失；手工分数不可比（MEND 维度无效）| 层级聚合；不可比分数 | 统一 s(e,q)=⟨Δθ,∇θ⟩原语；定义 R̂(e)、C(e)；dev-set 校准协议 | 已解决 |
| 3 | 校准器 relation type 在不相交划分不迁移；别名聚合不明确 | 特征迁移；别名定义 | 替换为粗粒度关系族（10类）；统一别名聚合规则 | 已在最终提案修复 |

---

## Final Proposal Snapshot

最终提案核心 5 点：
1. **评估目标**：首个"预编辑边界预测"基准——测量编辑器原生预编辑信号能否预测自身涟漪集合
2. **统一原语**：`s(e,q) = |⟨Δθ_e, ∇_θ log P_ent(a*|q)⟩|`（ROME/MEMIT/MEND 共用；SERAC 用路由边距）
3. **决策论框架**：选择性风险曲线 R̂(e) vs. C(e) 量化"能否用预测信号减少部署代价"
4. **数据集**：400 编辑 × ~12 RippleEdits 涟漪查询，关系不相交划分，全量人工验证
5. **核心结论**：现有 4 个编辑器 AUC 接近随机，选择性风险曲线接近对角线

---

## Method Evolution Highlights

1. **最重要的简化**：取消三类手工邻域分类法 → 直接复用 RippleEdits 涟漪查询，将邻域构建工作量从 3 周降到 2-3 天
2. **最重要的机制升级**：从"提示自报"到"统一一阶效应原语" — 使预测与编辑器原生计算直接绑定，解决了"测的是什么"的根本争议
3. **最重要的现代化**：引入选择性风险曲线（selective-risk curve）作为主要评估图 — 将"AUC 数字"转化为"能否减少部署代价"的直观问题，大幅提升实用性叙事

---

## Pushback / Drift Log

| Round | 审稿人说 | 作者回应 | 结果 |
|-------|---------|---------|------|
| 1→2 | 需要更大规模数据集 | 规模不是贡献来源；缩小到 400 条配合全量人工验证更严格 | 接受简化 |
| 2→3 | 事后知情基线要精确定义 | 降级为天花板参考，从主声明删除 | 接受 |

---

## Remaining Weaknesses

1. **SERAC 异构性**：SERAC 无法使用统一一阶原语，单独报告可能引发"不公平比较"质疑。缓解：明确在实验设计中说明 SERAC 的架构差异，将其作为案例研究而非主要基线之一。
2. **JVP 计算实现**：对大型 LLM（LLaMA-2/3）计算 ⟨Δθ, ∇θ⟩ 仍有内存挑战，需要仔细的分层分批计算。建议在 GPT-2-XL 上先做骨架实验。
3. **分数阈值 8.2/10 < 9.0**：若有额外精炼预算，重点应放在 Method Specificity（8→9+）——具体是 JVP 实现细节和 SERAC 架构的统一处理方案。

---

## Raw Reviewer Responses

<details>
<summary>Round 1 Review (6.1/10, REVISE)</summary>

Overall assessment: Focused benchmark idea with right anchor, but prediction protocol tests LM meta-reasoning rather than editor boundary knowledge. Theory shows "different" not "necessary."

Top issues: (1) Prediction interface - prompting ROME/MEMIT doesn't isolate the editor. (2) Contribution quality - weak correlation ≠ necessity argument.

</details>

<details>
<summary>Round 2 Review (7.4/10, REVISE)</summary>

Overall: Materially better. Anchor preserved. Sharper contribution. Simpler method. Main remaining blocker: edit-level aggregation R̂(e) missing; MEND formula dimensionally invalid; three bespoke scorers not comparable.

</details>

<details>
<summary>Round 3 Review (8.2/10, REVISE)</summary>

Overall: Preserves anchor, close to clean ICML pitch. No dimension below 7. Dominant contribution sharp. Mostly tight. Remaining minor: relation type in calibrator under relation-disjoint split doesn't transfer; a* needs entity-level alias definition.

</details>

---

## Next Steps

- **当前状态**: 提案已 venue-ready 程度达到 REVISE（8.2/10），适合进入实验计划阶段
- **建议行动**:
  1. 在 GPT-2-XL 上运行骨架实验（1-2 周）：验证 s(e,q)=⟨Δθ,∇θ⟩ 信号非随机性的初步证据
  2. 若骨架实验结果理想，扩展到 LLaMA-3 完整实验（2-3 周）
  3. 若需要进一步精炼提案，重点 `/idea-refine` 第二轮应聚焦 SERAC 架构统一处理和 JVP 实现细节
