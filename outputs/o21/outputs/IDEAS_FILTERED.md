# Filtered Research Ideas

**Direction**: 面向"过度思考"失效区间的测试时计算分配机制
**Date**: 2026-03-19
**Pipeline**: Generated 10 ideas -> Feasibility filter (10 pass) -> Novelty quick-check (10 pass) -> Impact filter (10 pass) -> Prof. He 4-dimension filter (threshold: 12/20, 10 pass, top 6 selected) -> Anti-pattern check
**Landscape source**: LANDSCAPE.md (27 papers, 10 gaps)
**Codex thread ID**: 019d04ea-ca37-7e92-b74c-f279ab5c9531

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: Twenty Tokens Beat Zero — Micro-Probes for Near-Zero-Step Compute Allocation (IDEA-02)
- **Thesis**: We show that prompt-only 难度估计是不可识别的（信息论下界），但 5-20 token 的 micro-probes 可以恢复足够信号来做出近最优预算决策。
- **Gap addressed**: G2（"零步"难度估计根本困难未解决）
- **Core mechanism**: 先构造 prompt-only 难度估计的不可能性例子，再用 3 个超短 probe（直接猜答案、提取关键 lemma、一步分解）之间的不一致度/熵作为难度信号。
- **Non-obvious because**: 怀疑者认为"5-20 token 也不够"；但 micro-probe 不是读表面 prompt，而是 probing 模型的局部解流形——极少量计算就能暴露模型对问题的"困惑程度"。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 不可能性证明需要严格信息论论证；micro-probe 在分布外可能不稳定
- **Effort**: 9 person-weeks
- **Closest work**: TALE (P14) / Zero-Step Thinking (P12) — delta: TALE 直接估计预算但无理论下界；Zero-Step 证明了 zero-step 困难但未提出 near-zero-step 替代方案
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 未找到"不可能性证明 + micro-probe 替代"的组合
- **Why this ranks #1**: 同时贡献了理论（不可能性）和方法（micro-probes），对 G2 这个领域核心困难提供了结构性解答。即使 micro-probes 效果一般，不可能性结果本身也是重要贡献。

---

### Rank 2: Give-Up-and-Switch — TTC Policies with Explicit Failure Abstention (IDEA-03)
- **Thesis**: We show that 逆向 TTC 缩放可通过第三动作"abstain-and-switch"显著缓解——将可能完全失效的情况路由到宽度搜索、工具调用或后备模型。
- **Gap addressed**: G3（早退方法不处理完全失效区间）, G5（并行vs串行资源分配）
- **Core mechanism**: 三动作控制器 {stop, continue, switch}，用早期 subgoal 重写频率、跨分支分歧度、答案熵上升趋势作为特征，优化固定 budget 下的期望准确率。
- **Non-obvious because**: 完全失效轨迹在前中期就有可识别动态——答案不收敛、subgoal 循环重写——可以在不知最终结果的情况下检测。AbstentionBench 已证明推理模型在不可回答问题上的失败，但无人将这一洞察转化为动态计算分配策略。
- **Contribution type**: new method
- **Risk**: MEDIUM — 需要失效轨迹数据（可从现有模型采样），控制器训练相对标准
- **Effort**: 7 person-weeks
- **Closest work**: Dynamic Early Exit (P07) / AbstentionBench — delta: 早退假设正确答案已存在；AbstentionBench 只诊断不解决。本工作将放弃纳入动态决策
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — AbstentionBench 研究了放弃能力但未将其集成到 TTC 策略中
- **Why this ranks #2**: 直接填补 G3 这个所有早退方法的盲区。方法论新颖（三动作 vs 二动作），实际部署价值极高。

---

### Rank 3: A Two-Axis Scaling Law for Cross-Task TTC (IDEA-09)
- **Thesis**: We show that 跨域的最优测试时计算主要由两个任务属性预测：solution-branch entropy 和 ex-post verifier identifiability。
- **Gap addressed**: G6（缺少跨任务通用的计算分配理论）
- **Core mechanism**: 用短独立 thoughts 估计 branch entropy，用答案可检查性估计 verifier identifiability；拟合跨任务 scaling law，同时预测最优 TTC 量和 overthinking onset 点。
- **Non-obvious because**: 跨任务似乎不可能压成两维；但要建模的不是性能差异而是"计算分配行为"的差异——后者的结构可能远比前者简单。
- **Contribution type**: new formulation + empirical finding
- **Risk**: HIGH — 两维可能不够；需要在 6+ 个任务类型上验证
- **Effort**: 10 person-weeks
- **Closest work**: Thinking-Optimal Scaling (P03) — delta: P03 每个域独立一条曲线；本工作寻求跨域统一的低维 scaling law
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: ⚠️ 潜在"scale-dependent"风险 — 跨任务验证需要较多计算资源，但可通过精心选择代表性任务缓解
- **Quick novelty**: LIKELY NOVEL — 无人尝试用两个可测量的任务属性统一预测 TTC 行为
- **Why this ranks #3**: 如果成功，将是该领域的"scaling law"级贡献——从经验调参走向理论指导。即使两维不完美，识别出的关键轴也有独立价值。

---

### Rank 4: When Breadth Beats Depth — A Phase Diagram for Parallel vs Serial Reasoning (IDEA-04)
- **Thesis**: We show that 固定预算推理应在分支相关性和深度衰减超过可测阈值时从串行深思切换到并行浅采样。
- **Gap addressed**: G5（并行采样vs串行深思的最优资源分配）
- **Core mechanism**: 将推理形式化为具有"深度收益递减 + 分支相关性 + verifier 噪声"的搜索过程，导出 breadth/depth 切换边界，用少量 resampling 估计统计量。
- **Non-obvious because**: 真正决定策略的不是任务语义而是可测统计量（分支相关系数、深度衰减率），这使得 phase diagram 可以跨任务迁移。
- **Contribution type**: theoretical result + empirical validation
- **Risk**: HIGH — 简化假设可能与实际推理差距大
- **Effort**: 10 person-weeks
- **Closest work**: Snell et al. (P13) / Virtues of Brevity (P04) — delta: P13 做一般性预算优化，P04 用启发式；本工作给出显式的相变图
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: ⚠️ 潜在"scale-dependent" — 理论在小规模可能不精确，但 phase diagram 的定性结论应保持
- **Quick novelty**: LIKELY NOVEL — 并行推理综述存在但无 phase diagram 理论
- **Why this ranks #4**: 理论深度强，但风险较高且与 IDEA-09 有互补关系。

---

### Rank 5: Verifier Collapse Maps (IDEA-05)
- **Thesis**: We show that 过程验证器在高复杂度区间与推理器一同退化，计算最优策略的 verifier 恒稳假设存在系统性偏差。
- **Gap addressed**: G4（过程验证器在失效区间的可靠性未被研究）
- **Core mechanism**: 构造可控任务族（独立操纵 proof length、错误链 plausibility、answer-space size），同时测 reasoner/verifier 失效曲面，重跑 verifier-based allocation 量化策略偏差。
- **Non-obvious because**: 多数人默认 verifier 比 generator 稳定；但在"看似正确的错误链"增多时，verifier 更容易一起坍塌——这是一个可测试的假说。
- **Contribution type**: diagnostic / negative result
- **Risk**: LOW — 实验清晰，负结果（verifier 确实坍塌）和正结果（verifier 足够稳健）都有价值
- **Effort**: 4 person-weeks
- **Closest work**: Snell et al. (P13) — delta: 测试其核心假设在 failure regime 是否成立
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — ProcessBench 研究了 verifier 错误但未在失效区间系统评估
- **Why this ranks #5**: 最低风险、最高确定性的贡献。1 周内就能出第一张关键图。无论结果如何都能发表，且对整个 verifier-based TTC 方向有基础性影响。

---

### Rank 6: Heterogeneous Compute Portfolios (IDEA-10)
- **Thesis**: We show that 额外 TTC 预算的最佳使用方式是购买跨模型和推理策略的多样性，而非同一链的更多 tokens。
- **Gap addressed**: G10（多模型/多策略组合的计算分配）, G5
- **Core mechanism**: 将 direct answer、short-CoT ensemble、long-CoT、tool-augmented、second-model fallback 视为 portfolio arms，用 contextual bandit 基于早期 failure signal 分配预算。
- **Non-obvious because**: 模型切换有协调开销；但过度思考损失高度集中在特定实例上，粗粒度 routing 就可能显著优于继续单链深想。
- **Contribution type**: new method / systems result
- **Risk**: MEDIUM — 需要多模型部署，但可用 API 实现
- **Effort**: 6 person-weeks
- **Closest work**: AdaptiveComp (P16) — delta: 从单模型标量预算扩展到异质策略组合
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: ⚠️ 轻度"A+B stitching"风险 — 需确保 contextual bandit routing 的新颖性超越简单组合
- **Quick novelty**: NEEDS DEEPER CHECK — 存在模型路由相关工作，需确认在 TTC overthinking 场景下无直接先例
- **Why this ranks #6**: 实践价值最高，直接可部署。但学术新颖性需要通过 overthinking 场景的独特洞察来保证。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-01 | The Overthinking Hazard Function | He Filter (14/20) | 通过筛选但未进入 top 6。与 RCPD (P08) 有相似的推理动态分析思路，需更强的差异化。He 评分：Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = 14 |
| IDEA-06 | Reasoning Velocity, Not Length | He Filter (14/20) | 通过筛选但未进入 top 6。核心机制（答案后验跟踪）与 RCPD 和 Dynamic Early Exit 有重叠，增量贡献不够大。He 评分：Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = 14 |
| IDEA-07 | Anti-Curriculum Immunization | He Filter (14/20) | 通过筛选但未进入 top 6。已有相关训练方法（arXiv:2509.23392 "Training Large Reasoning Models to Stop Overthinking"），需要更强的差异化。He 评分：Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = 14 |
| IDEA-08 | Complexity Ladders | He Filter (13/20) | 通过筛选但排名最低。与 Illusion of Thinking (P02) 方法论相似，主要贡献是"正交因子控制"benchmark，学术影响力受限。He 评分：Longevity 4 + Passion 3 + Application 3 + Uniqueness 3 = 13 |

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 3 | IDEA-02 (Micro-Probes), IDEA-09 (Two-Axis Scaling Law), IDEA-04 (Phase Diagram) |
| MEDIUM | 2 | IDEA-03 (Give-Up-and-Switch), IDEA-10 (Portfolios) |
| LOW | 1 | IDEA-05 (Verifier Collapse Maps) |

---

## Suggested Next Steps
1. Run `/idea-screen` on全部 6 个 surviving ideas 进行 ICML 多维深度筛选
2. Run `/idea-refine` on top 2 ideas (IDEA-02 + IDEA-03) 进行迭代精炼
3. IDEA-05 (Verifier Collapse Maps) 可作为"quick win"先行启动——1 周出结果

---

## Methodology Notes
- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility (10/10 pass) -> Novelty quick-check (10/10 pass, 0 ALREADY DONE) -> Impact (10/10 pass, 0 LOW IMPACT) -> Prof. He 4-dimension (threshold 12/20, 10/10 pass, top 6 selected) -> Anti-pattern check (2 flags)
- Novelty checks are quick (2-3 searches per idea); run `/idea-screen` for deep novelty verification
- Prof. He scores reflect researcher-agnostic assessment (Passion dimension defaulted to 3)
- Landscape source: full `/lit-survey` with 27 papers and 10 identified gaps
