# 长上下文证据失败分解方案总结（o18）

## 课题主题 / 方向
长上下文 LLM 中“证据定位失败（找不到）”与“证据使用失败（找到但不会用）”的可分离建模与低资源诊断。

## 课题背景
当前长上下文评测大多只看最终准确率（end-task accuracy），但准确率把多种错误机制混在一起，无法回答“模型到底是没找到证据，还是找到后推理/利用失败”。已有工作虽观察到 context rot、know-but-don't-tell 等现象，但缺乏一个统一、可操作、可低成本复现的分解框架。因此，本方案围绕“可辨识性 + 可执行诊断协议”展开，目标是在 CPU/API 条件下给出可解释、可验证的失败归因。

## 10 个 Idea 的核心思想（一段话总览）
这 10 个 idea 的共同主线是：把“长上下文退化”从单一性能问题重写为“检索/定位阶段 + 利用/求解阶段”的两阶段问题，并通过三类手段完成可分离分析：第一类是黑盒干预与概率分解（如 oracle-highlight、relocation、层次采样）以低成本估计两类失败占比；第二类是结构化或归因方法（matched pairs、stage-Shapley、可寻址手柄）提升可解释性并定位瓶颈；第三类是理论与机制视角（可辨识性定理、通道容量、attention relay）解释为什么“看起来都错”其实来自不同机制。整体上，这是从“现象描述”走向“机制分解+可诊断工具”的研究路线。

## 10 个 Idea 核心思想介绍
1. **IDEA-01 (BiPPL)**：通过原始长上下文、oracle-short、oracle-highlight 等条件下的 logprob 差异，把失败分解为“定位损失”和“使用损失”，实现 API-only 诊断。
2. **IDEA-02 (TwinBench)**：构造单因素控制的 matched pairs，分别只改变证据位置或推理复杂度，从样本级区分纯定位成本与纯使用成本。
3. **IDEA-03 (CoT 修复谁)**：用 CoT/no-CoT 与不同证据条件的析因实验，量化 CoT 到底在修“搜索问题”还是“推理利用问题”。
4. **IDEA-04 (Search-or-Solve)**：通过两层采样（先采证据再采答案）做层次方差分解，把黑盒随机性拆成“搜索不稳定”与“求解不稳定”。
5. **IDEA-05 (Addressability, Not Length)**：用行号/锚点等结构手柄验证“瓶颈是否其实是不可寻址而非长度本身”，观察定位与使用指标的差异响应。
6. **IDEA-06 (StageShapley)**：在“定位效用函数”和“使用效用函数”上分别做 Shapley 归因，得到两套关键 token/片段图谱。
7. **IDEA-07 (Head Relay Failure)**：从机制层面检验 retrieval heads 到 reasoning heads 的跨层信息接力是否断裂，用于解释“找到但不会用”。
8. **IDEA-08 (Phase-specific Knockout)**：对同一注意力头按阅读阶段/生成阶段分别消融，做因果分离，判断头在定位与使用中的阶段性角色。
9. **IDEA-09 (Identifiability Theory)**：证明仅看最终准确率时两类失败不可辨识，并给出在 oracle-highlight + relocation 干预下的可辨识条件与误差界。
10. **IDEA-10 (Evidence Access-Use Frontier)**：用 A_L（access）与 A_U（use）两条能力前沿量化退化，验证“可分离维度”比单纯 context length 更能预测性能下降。

## 最优秀的两个 Idea（详细介绍）

### 1) 首选：IDEA-09 + IDEA-01 合并方案（报告中的主推荐）
**题目方向**：When Can We Separate Localization from Utilization Failures in Long-Context LLMs?

**为什么最优**：在最终报告中是主推荐方案（精炼后 8.4/10），也是唯一在 ICML 审稿模拟里得到 Accept 的路线。它把“理论可辨识性”与“工程可执行协议”结合，兼具学术深度与落地性。

**核心方法**：
- 理论层：建立两阶段潜变量模型（L: 是否定位成功，U: 定位后是否使用成功），先证明无干预时不可辨识，再在弱假设下给出近似可辨识与误差界。
- 方法层：提出 BiPPL（API-only），通过 original/oracle-short/highlight/relocation 多条件概率，估计定位缺陷与使用缺陷，并带有 abstain 与区间输出机制提高稳健性。

**解决的关键难题**：
- 解决“准确率无法归因”的根问题（可辨识性缺口）。
- 解决“黑盒 API 场景无法做机制分析”的实操难点（低资源诊断协议）。
- 解决“强假设不可信”的审稿风险（引入敏感性分析、partial identification）。

**资源与可行性**：CPU/API 即可，不需要 GPU 训练；周期约 3-4 人周，API 成本约中低量级，和你的低资源目标高度匹配。

### 2) 备选最优：IDEA-10（最终报告 backup）
**题目方向**：Evidence Access-Use Frontier: Two Separable Dimensions of Long-Context Degradation

**为什么是第二优先**：精炼后 8.1/10，新颖性分最高（8.5），叙事新鲜，适合打“新框架”贡献；在主方案之外可作为独立备选。

**核心方法**：
- 定义 A_L（证据访问/定位能力）与 A_U（证据使用/计算能力）两个可测维度。
- 用 synthetic + benchmark 组合验证 dissociation（某些模型 A_L 类似但 A_U 差异大，反之亦然）。
- 用 predictive surplus 证明 A_L + A_U 比单一 context length 更能预测真实 benchmark 退化。

**解决的关键难题**：
- 把“know-but-don't-tell”从定性现象变成可测量、可比较的定量对象。
- 把长上下文退化从“一个分数”拆解为两个可解释能力维度。

**资源与可行性**：同样偏 API/CPU，约 4-5 人周，工程可控；主要风险是 synthetic 到自然任务迁移，需要在实验设计中加强外部效度验证。

## 结论
若以“顶会命中率 + 低资源可执行 + 机制深度”为综合目标，当前最稳妥路线是 **IDEA-09+01 合并方案**；若追求更高新颖性与框架感，可并行推进 **IDEA-10** 作为备选或副线。