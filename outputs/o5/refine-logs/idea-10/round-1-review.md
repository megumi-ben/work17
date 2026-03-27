# Round 1 Review — IDEA-10 BoundaryBench

**Overall Score**: 6.1/10
**Verdict**: REVISE
**Thread ID**: 019d0095-73ae-77f2-a080-f7f2122a7007

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 6/10 |
| Method Specificity | 6/10 |
| Contribution Quality | 6/10 |
| Frontier Leverage | 6/10 |
| Feasibility | 7/10 |
| Validation Focus | 6/10 |
| Venue Readiness | 6/10 |
| **Overall** | **6.1/10** |

## Drift Warning

**非平凡漂移存在**：当前预测协议（提示编辑器输出概率）实际上测试的是 LM 的元推理能力，而非编辑器自身的预编辑边界感知能力。若将预测接口改为基于编辑器原生预编辑制品（editor-native pre-edit artifacts），则回到原始锚点。

## Critical Issues

### CRITICAL 1: 预测接口不隔离编辑器（Problem Fidelity, Method Specificity）

**具体弱点**：对 ROME/MEMIT/MEND/SERAC 使用"提示模板要求输出影响概率"，实际测试的是 LM 的元推理或包装器设计，而非编辑器本身的预编辑边界感知。

**具体修复**：将预测定义为仅基于编辑器原生预编辑制品的函数：提议的权重更新 Δθ、编辑定位（causal trace）、梯度支持、SERAC 的路由分类器分数等。评估"编辑器条件化预测器"而非自由形式的提示自报。

**优先级**：CRITICAL

### CRITICAL 2: 方法细节不可实现（Method Specificity）

**具体弱点**：
- `Δlogit_correct(q)` 歧义（哪个 token？哪个位置？）
- 阈值 δ 校准未说明
- "Oracle 上界" 无意义
- 划分策略未排除关系/模板泄漏

**具体修复**：
- 关系不相交的 dev/test 划分
- 候选邻域在任何模型运行前固定生成
- 主标签基于答案翻转（answer flip）或预定义答案集上的概率质量变化
- 按编辑宏平均指标
- 删除 Oracle，改用"事后编辑分数上代理"或直接删除

**优先级**：CRITICAL

### CRITICAL 3: 理论必要性论证不足（Contribution Quality）

**具体弱点**：论文论证该指标"不同于"局部性分数，而非"必要"。弱相关性不足以支撑新基准维度的必要性。

**具体修复**：添加决策论证框架。定义一个在编辑前必须决定是否执行编辑的部署策略。证明校准的预编辑边界估计能在该策略下界定预期意外变化，而事后局部性无法支持该决策。明确提出可证伪假设。

**优先级**：CRITICAL

## Important Issues

### IMPORTANT 4: 边界定义过于 KG 中心（Frontier Leverage）

**修复**：保留 KG 衍生查询作为候选评估条目，但将预测条件化于编辑器原生信号（因果追踪重叠、相关激活的更新范数、SERAC 风格编辑器的检索熵），更符合当前 FM 时代对 LLM 知识编辑的理解。

### IMPORTANT 5: 缺少核心合理性基线（Validation Focus）

**修复**：仅添加核心基线：关系先验、邻域类型先验、词汇/模板基线。添加一个泄漏压力测试（标签置换或 split-swap）。为局部性-相关性声明报告 bootstrap 置信区间。

### IMPORTANT 6: 语言承诺超过当前方法支撑（Venue Readiness）

**修复**：将主张缩窄为"引入用于编辑器条件化预编辑边界预测的基准"。统一使用一个核心术语，减少近义词混用。

## Simplification Opportunities

1. 重用 RippleEdits 候选涟漪查询作为核心邻域，取消三分类邻域分类法（除非每类有独立构建规则和独立假设）
2. 从标题声明中删除 ECE；主要指标对用 macro AUC/PR-AUC + 选择性风险指标
3. 优先构建更小、更干净、人工验证更强的基准（如 300-500 条编辑），而非 1000 条邻域松散的数据

## Modernization Opportunities

1. 用编辑器原生预编辑信号（提议的 Δθ、因果追踪、路由分数）替换提示工程自报
2. 用答案分布漂移或答案翻转替换单 token logit 变化来定义边界
3. 使用风险-覆盖曲线或弃权曲线来匹配实际部署问题："该编辑是否应该执行？"

<details>
<summary>完整原始评审响应</summary>

**Overall assessment**

This is a focused benchmark idea with a real anchor: pre-edit side-effect prediction is meaningfully different from post-hoc locality. The proposal is not yet at ICML bar because the current protocol does not cleanly evaluate the thing it claims to evaluate. As written, it risks benchmarking a prompted wrapper around the base LM rather than the editor's own pre-edit boundary knowledge. The second major gap is theoretical: "low correlation with locality" shows non-redundancy, but not yet necessity.

**Scores**

| Dimension | Score | Rationale |
|---|---:|---|
| Problem Fidelity | 6/10 | The anchor is right, but the current prediction interface does not cleanly isolate the editor. |
| Method Specificity | 6/10 | The pipeline is sketched, but key implementation choices are still underspecified. |
| Contribution Quality | 6/10 | One dominant contribution is good; the theory for why this metric is necessary is still intuitive rather than rigorous. |
| Frontier Leverage | 6/10 | It uses modern editing benchmarks, but the notion of "boundary" is still too KG-centric and not editor-native enough. |
| Feasibility | 7/10 | Plausible if the scope is tightened and the benchmark interface is simplified. |
| Validation Focus | 6/10 | Close to minimal, but missing a few core sanity checks needed for the main claim. |
| Venue Readiness | 6/10 | Timely for ICML, but not yet sharp enough in formalization or threat-model handling. |

**OVERALL SCORE: 6.1/10**

[Full verdict: REVISE — see above for complete details]

</details>
