# Filtered Research Ideas

**Direction**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**Date**: 2026-03-19
**Pipeline**: Generated 12 ideas -> Feasibility filter (12 pass) -> Novelty quick-check (9 LIKELY NOVEL, 3 NEEDS DEEPER CHECK, 0 ALREADY DONE) -> Impact filter (12 pass) -> Prof. He 4-dimension filter (threshold 12/20, 12 pass) -> Anti-pattern check -> 8 surviving (top 6 recommended)
**Landscape source**: LANDSCAPE.md (25 papers, 10 gaps, 6 themes)
**Codex thread ID**: 019d01c5-9dcb-7800-b558-e696af7f6271

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: Optimal Stopping for Reasoning under Factual Risk (IDEA-06)
- **Thesis**: 推理深度应被视为序贯决策问题，学习的停止策略可在知识密集型任务上击败固定深度和 self-consistency 基线
- **Gap addressed**: G6 (最优停止准则缺乏理论基础), G7 (标准化 benchmark 缺失)
- **Core mechanism**: 每个额外推理步骤 = 支付计算成本 + 增加预期效用 + 增加事实风险；用 contextual bandits / offline RL 从轨迹前缀学习停止规则
- **Non-obvious because**: 不只是置信度阈值——优化的是当前轨迹状态下"再走一步"的条件价值
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — 效用估计可能有噪声，但负面结果也挑战 test-time-scaling
- **Effort**: 5-7 person-weeks
- **Closest work**: P10 (Su et al., 2025) — delta: 从描述性非单调关系到规范性决策论控制器
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无精确匹配，决策论框架下的推理停止是新角度
- **Why this ranks #1**: 同时解决两个 HIGH 优先级 gap（G6, G7），具有最高的应用潜力（可直接部署为推理控制器），且正/负结果均有深远意义——无论停止策略是否有效，都会改变对 test-time scaling 的理解

---

### Rank 2: Reasoning Depth as Distribution Shift (IDEA-11)
- **Thesis**: 推理增强带来的额外幻觉来自模型暴露于预训练中不存在的中间状态，而非推理本身
- **Gap addressed**: G2 (tradeoff 可突破条件), G5 (跨步骤传播机制)
- **Core mechanism**: 用预训练支持似然/检索支持度表征中间 CoT 状态，测试幻觉是否恰好在轨迹进入低支持区域时飙升；正则化到高支持中间状态作为缓解
- **Non-obvious because**: 通常归咎于 RL 奖励设计/熵；此想法指向状态分布偏移——不同且更可证伪的机制
- **Contribution type**: theoretical result + empirical finding
- **Risk**: HIGH — 估计预训练支持度间接，但如成立则统一多个不相关观察
- **Effort**: 7-9 person-weeks
- **Closest work**: P06 (Li & Ng, NeurIPS 2025) — delta: 状态分布偏移解释 vs 优化不稳定性解释
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无匹配工作将推理幻觉归因于分布偏移
- **Why this ranks #2**: 最高的理论唯一性（Uniqueness 5），若成立将提供推理-幻觉关系的统一解释，直接指向可操作的缓解策略

---

### Rank 3: Hallucination Percolation in Chain-of-Thought Graphs (IDEA-01)
- **Thesis**: 幻觉级联具有可测量的相变，可通过将每个推理步骤建模为带增益/恢复系数的噪声状态更新来刻画
- **Gap addressed**: G1 (缺乏级联放大速率的定量模型), G6 (最优停止准则)
- **Core mechanism**: 拟合逐步 branching/percolation 模型，估计临界增益 g*——超过此值局部事实错误变为全系统答案腐败
- **Non-obvious because**: CoT 太语义化/异质化？正面结果本身就有趣，负面结果否证"平滑积累"假设
- **Contribution type**: theoretical result + diagnostic
- **Risk**: MEDIUM — 模型可能无法拟合开放域推理，但失败也严格约束哪些级联律合理
- **Effort**: 4-6 person-weeks
- **Closest work**: P02 (Gan et al., ICML 2025) — delta: 从超线性衰减到可辨识的相变模型+预测性停止阈值
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — percolation/phase transition 框架未被应用于 CoT 幻觉
- **Why this ranks #3**: 直接攻击最高优先级 gap G1，提供定量理论框架，是整个研究方向的基础性工作

---

### Rank 4: Counterfactual Step Editing Reveals Causal Pathways of Snowball Hallucinations (IDEA-05)
- **Thesis**: 少数早期无支持承诺因果地决定了大多数下游答案失败
- **Gap addressed**: G5 (跨步骤幻觉传播机制), G10 (自我纠正有限)
- **Core mechanism**: 受控步骤编辑——替换单个中间声明为经验证替代方案，保持后续上下文不变，估计每步因果放大分数
- **Non-obvious because**: 编辑后轨迹是 off-manifold 的；正因如此，比较"原位编辑" vs "前缀重新生成"能揭示级联的性质
- **Contribution type**: diagnostic
- **Risk**: LOW — 框架简单，即使只展示弱因果集中性也可发表
- **Effort**: 2-3 person-weeks
- **Closest work**: P01 (Zhang et al., ICML 2024) — delta: 从记录 snowballing 到步骤级因果干预
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无匹配的步骤级因果干预分析 snowball 幻觉
- **Why this ranks #4**: 最低 effort（2-3 周），最低 risk（LOW），是快速出论文的最佳选择。"skeleton experiment" 仅需 1 周

---

### Rank 5: Sparse Verification Is Enough (IDEA-09)
- **Thesis**: 战略选择 10-20% 的推理步骤进行验证可获得全步骤验证的大部分收益
- **Gap addressed**: G9 (步骤级验证可扩展性), G10 (自我纠正有限)
- **Core mechanism**: 训练 hazard 模型预测哪些中间声明有最高下游放大潜力，仅在那里分配验证器
- **Non-obvious because**: "跳过任何无支持步骤都会毁掉链"——反假设是级联高度倾斜，少数"瓶颈声明"主导失败
- **Contribution type**: new method + empirical finding
- **Risk**: MEDIUM — 依赖 hazard 集中性，但失败也信息丰富
- **Effort**: 4-5 person-weeks
- **Closest work**: P08 (Nie et al., 2026) — delta: 不是训练时步骤级奖励，而是推理时选择性验证
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无匹配的"选择性步骤验证"推理方法
- **Why this ranks #5**: 最高的实用应用价值（直接降低推理成本），且与 IDEA-05 的因果分析互补——若少数步骤确实主导级联，则选择性验证就是解决方案

---

### Rank 6: Factuality Margin: Knowledge-Boundary Signal (IDEA-02)
- **Thesis**: 模型可通过测量语义确定性与可检索证据支持之间的逐步偏差来检测自己何时离开知识前沿
- **Gap addressed**: G3 (知识边界感知缺失), G6 (最优停止准则)
- **Core mechanism**: 逐步 margin = 内部置信度 vs 检索支持 vs 复述一致性；置信度上升但支持度下降 = "认知越界"
- **Non-obvious because**: 不确定性校准太差？不需要绝对校准，只需同轨迹内的相对比较
- **Contribution type**: new method + new formulation
- **Risk**: LOW — 中等预测力即可产出有用基线
- **Effort**: 3-4 person-weeks
- **Closest work**: P14 (Feng et al., EACL 2026) — delta: 预测越界时刻并停止，而非展示更新事实恶化推理
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 3 = **16/20**
- **Anti-pattern flags**: ⚠️ 已有相关工作 (EKBM, arXiv:2503.02233) 探索知识边界建模，但未聚焦于多步推理中的逐步信号
- **Quick novelty**: NEEDS DEEPER CHECK — Xu et al. (2503.02233) "Enhancing LLM Reliability via Explicit Knowledge Boundary Modeling" 有重叠但聚焦不同
- **Why this ranks #6**: 极高实用价值（Application 5），低 risk，但 Uniqueness 因已有相关工作降至 3

---

## Additional Surviving Ideas (ranked 7-8, recommended for portfolio consideration)

### Rank 7: The Breakability Frontier of the Reasoning–Hallucination Tradeoff (IDEA-03)
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Quick novelty**: LIKELY NOVEL
- **Anti-pattern flags**: 无
- **Notes**: Effort 较高（6-8 周），但条件图框架独特。若 IDEA-06（最优停止）成功，本 idea 可作为理论补充

### Rank 8: Self-Correction Is Mostly Prefix Rewriting (IDEA-10)
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 4 = **15/20**
- **Quick novelty**: LIKELY NOVEL
- **Anti-pattern flags**: 无
- **Notes**: HIGH risk，但若证实"自我纠正只是修辞编辑"的声明将极具影响力

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-04 | When More Thinking Hides the Crime (Residual Dynamics) | Anti-pattern | ⚠️ Overly trendy: 5+ papers on hidden state geometry for hallucination detection (Geometry of Truth 2510.04933, ICR Probe 2507.16488, HARP 2509.11536, TDGNet 2602.08048). He Score 14/20 (Uniqueness 3) |
| IDEA-07 | Reasoning-Length Sensitivity Benchmark | He Filter (边际) | He Score 15/20 通过阈值，但 "Limited Reasoning Space" (2602.19281) 和 ReasonBENCH (2512.07795) 已部分覆盖。Uniqueness 3. 降至候选备选 |
| IDEA-08 | Domain-Specific Cascade Regimes | He Filter (边际) | He Score 14/20。跨域标注成本高（Effort 5-6 周），Uniqueness 3（任何有标注资源的团队可复制）|
| IDEA-12 | Anti-Overthinking Curriculum | Anti-pattern (2 flags) | ⚠️⚠️ **Overly trendy** (5+ overthinking papers) + **Closely related work**: "Don't Overthink It: Preferring Shorter Thinking Chains" (2505.17813) 和 "Think in Blocks" (2508.15507) 非常相似。He Score 12/20（Longevity 3, Uniqueness 2）|

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-11 (Distribution Shift), IDEA-10 (Self-Correction) |
| MEDIUM | 3 | IDEA-06 (Optimal Stopping), IDEA-01 (Percolation), IDEA-09 (Sparse Verification) |
| LOW | 3 | IDEA-05 (Counterfactual Editing), IDEA-02 (Knowledge Boundary), IDEA-03 (Breakability Frontier) |

---

## Suggested Next Steps
1. Run `/idea-screen` on top 6 ideas for deep multi-dimensional screening (venue: ICML)
2. Run `/idea-refine` on top 2 ideas (IDEA-06, IDEA-11) for iterative refinement
3. Quick win: IDEA-05 (2-3 weeks, LOW risk) 可作为快速出版物并行推进

---

## Methodology Notes
- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility -> Novelty quick-check (2-4 searches/idea) -> Impact -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- Novelty checks are quick (2-4 searches per idea); `/idea-screen` 将进行深度新颖性验证
- Prof. He scores reflect researcher-agnostic assessment (Passion dimension defaulted to 3)
- 12 ideas 全部通过 12/20 阈值，但通过 anti-pattern check 和 novelty concern 进一步筛选至 8 个（top 6 推荐）
