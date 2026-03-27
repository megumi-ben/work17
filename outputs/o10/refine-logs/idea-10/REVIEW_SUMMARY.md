# Review Summary — IDEA-10 BoundaryBench

**Problem**: 模型编辑评估体系缺乏对编辑器"副作用自我预知能力"（预编辑边界预测）的评估维度
**Initial Approach**: 要求编辑器通过提示输出影响概率（粗略，实为测 LM 元推理）
**Date**: 2026-03-18
**Rounds**: 3 / 3（MAX_ROUNDS 达到）
**Final Score**: 8.2 / 10
**Final Verdict**: REVISE（MAX_ROUNDS 达到，使用此版本作为最终提案）

---

## Problem Anchor

现有模型编辑评估体系只测量"编辑后副作用是否发生"，完全不测量"编辑器在编辑前是否能预测副作用范围"。缺乏后者，我们无法判断编辑器是否可以安全部署。

---

## Skeleton（最终版）

- **State A**: 编辑评估三指标完整；RippleEdits 测量涟漪效应；领域评估完备。
- **State B**: 事后测量 ≠ 预编辑感知；预编辑边界预测是不可回退部署决策的必要条件；BoundaryBench 证明现有编辑器系统性失败（选择性风险曲线接近随机）。
- **Steps**: 决策必要性论证 → 一阶效应原语形式化 → BoundaryBench 构建+校准 → 多编辑器评估 → 结构性失败分析

---

## Round-by-Round Resolution Log

| Round | 主要审稿人关切 | 本轮简化/现代化 | Top-2 目标问题 | 已解决？ | 残余风险 |
|-------|-------------|----------------|---------------|---------|---------|
| 1 (6.1→) | 预测接口测 LM 元推理而非编辑器；理论只论证"不同"未论证"必要" | 将 RippleEdits 作为邻域；改提示为原生信号方向；添加决策论框架 | Issue1: 预测接口；Issue2: 理论必要性 | 部分 | 具体原语未定义；编辑层级聚合缺失 |
| 2 (7.4→) | 编辑层级聚合 R̂(e) 缺失；三套手工分数不可比且 MEND 公式维度无效 | 统一一阶效应原语 s(e,q)=⟨Δθ_e, ∇θ⟩；定义 R̂(e)=mean p̂(q) 和 C(e) | Issue1: 编辑层级聚合；Issue2: 手工分数不可比 | 已解决 | 校准器 relation type 特征在不相交划分下无法迁移 |
| 3 (8.2→) | 校准器 relation type 在关系不相交划分下泄漏；a* 别名定义；Taylor 过度宣传 | 替换为粗粒度关系族（10类）；统一别名聚合规则；Taylor 降为次要贡献 | Issue1: 校准特征迁移；Issue2: 别名定义 | 已在最终提案中修复 | 轻微：实体聚合实现细节 |

---

## Overall Evolution

- **方法具体化**：从"提示模板输出概率"演变为"统一一阶效应原语 + dev-set 校准读出"
- **主导贡献聚焦**：从"重新定义可信度"收窄为"首个预编辑边界预测基准，实证现有编辑器系统性失败"
- **复杂度削减**：取消三类邻域分类法（用 RippleEdits 直接替代）；删除 ECE；缩小数据规模到 400 编辑+全量人工验证
- **现代技术利用**：一阶效应原语（JVP 计算）；选择性风险曲线；关系不相交防泄漏划分
- **漂移控制**：全程零漂移，三轮均保持原始锚点

---

## Final Status

- **Anchor status**: Preserved ✓
- **Focus status**: Tight ✓（一个主导贡献，一个次要贡献）
- **Modernity status**: Appropriately frontier-aware（编辑器原生信号 + 因果追踪工具 + JVP 计算）
- **Skeleton completeness**: 全部 5 个步骤覆盖 ✓
- **Strongest parts**: 决策论必要性框架；统一一阶效应原语（ROME/MEMIT/MEND 跨编辑器可比）；选择性风险曲线（直观回答"能否减少部署代价"）
- **Remaining weaknesses**: 实体层级聚合实现细节需在代码中仔细实现；SERAC 分开报告可能被审稿人质疑（为何不统一到同一原语）
