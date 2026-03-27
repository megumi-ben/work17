# Round 1 Review (GPT-5.4)

**Overall Score**: 6.1/10
**Verdict**: REVISE

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 8 |
| Method Specificity | 5 |
| Contribution Quality | 6 |
| Frontier Leverage | 7 |
| Feasibility | 5 |
| Validation Focus | 6 |
| Venue Readiness | 6 |

**核心批评**:
1. V_nuis操作定义不清：未明确使用哪个隐状态、校准查询数量、缓存粒度、层/秩选择规则
2. 前向传播预算超标：5-shot需要M=10次swap+1次原始=11次，超出≤5约束
3. 贡献过多：诊断+方法+正交性扩展=三个贡献，削弱优雅性
4. 正交性验证需要正确标签→违反免训练定义
5. 相邻swap是否覆盖全排列空间的nuisance？

**Simplification**: 移除oblique projection和正交性验证从主方法；预设最后1-2层干预；确定性秩规则
**Drift Warning**: 可能从"免训练去偏"漂移到"模板特异的离线激活校准+多个启发式"
