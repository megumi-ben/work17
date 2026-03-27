# Filtered Research Ideas

**Direction**: 机器遗忘中的"低成本遗忘质量评估"：机器遗忘的代理评测与快速诊断（Cheap Diagnostics for Machine Unlearning）
**Date**: 2026-03-19
**Pipeline**: Generated 10 ideas -> Feasibility filter (10/10 pass) -> Novelty quick-check (10/10 pass) -> Impact filter (10/10 pass) -> Prof. He 4-dimension filter (10/10 pass, threshold 12/20) -> 6 surviving (top 6 by composite score)
**Landscape source**: LANDSCAPE.md (25 papers, 11 gaps)
**Codex thread ID**: 019d03de-717d-78e3-bb21-58701e1b17e5

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: Counterfactual Basin Stability: Active Stress Tests for Unlearning (IDEA-04)
- **Thesis**: We show that true forgetting can be distinguished from output masking by whether forgotten behaviors re-emerge under tiny counterfactual fine-tunes on unrelated data.
- **Gap addressed**: G1（低成本多维诊断）, G2（代理指标不可靠）, G6（验证方法脆弱）
- **Core mechanism**: 对 unlearned model 加 3-5 个极小的 LoRA/micro-finetune，只用无关 retained data；定义 rebound ratio 为 forget 行为恢复幅度相对 matched controls 的增量。真正忘掉的知识不应异常容易被"轻推"回来。
- **Non-obvious because**: 直觉会说"任何微调都会扰动模型"；但这里测的是 forget vs control 的差分可恢复性，而不是绝对稳定性。
- **Contribution type**: diagnostic / protocol
- **Risk**: HIGH — 恢复效应可能受架构和优化细节影响较大，但如果成立会直接给出强有力的低成本 falsification 工具。
- **Effort**: 8-10 person-weeks
- **Closest work**: OPC (P20) — delta: 从静态 one-point verification 变成主动式局部反事实应力测试。已知 recovery attack（如量化恢复、benign relearning）存在但被用作攻击，本工作将其转化为标准化诊断协议。
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — recovery attacks 存在但作为标准化诊断协议尚无工作
- **Why this ranks #1**: 同时解决3个 HIGH confidence gaps；stress test 理念跨模态可用；negative result 同样有价值（若所有方法都能抵抗 micro-finetune，说明现有遗忘方法比预想的好）；方法论新颖度最高，具有 ICML spotlight 潜力。

---

### Rank 2: The Metric Jury: Oracle-Free Reliability Ranking for Unlearning Proxies (IDEA-06)
- **Thesis**: We show that unlearning metrics can be ranked without retraining oracles by testing which ones obey monotone intervention constraints and ignore nuisance interventions.
- **Gap addressed**: G2（代理指标不可靠）, G9（元评估刚起步）
- **Core mechanism**: 设计一组受控干预：forget set 大小递增、unlearning 强度递增、layer-local vs global 更新、只改风格不改知识的 nuisance edits；可靠 metric 应保持单调、且对 nuisance 不敏感。再用 latent ranking model 给 metric 做可靠性排序。
- **Non-obvious because**: 常见看法是"没有 oracle 就没法评 metric"；错在这里不求绝对真值，只用可检验的偏序约束来淘汰不一致 metric。
- **Contribution type**: empirical finding / new formulation
- **Risk**: LOW — 即使结果是"主流 proxy 大面积失效"，也同样可发表。
- **Effort**: 5-7 person-weeks
- **Closest work**: OpenUnlearning (P10) — delta: 不依赖 oracle 的 identification-style meta-evaluation。
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — OpenUnlearning 的元评估依赖 oracle；oracle-free ranking 无先例
- **Why this ranks #2**: 风险最低、effort 最小（5-7周）、positive/negative result 都可发表；对整个评测社区直接有用；方法论优雅且有理论支撑（偏序识别）。

---

### Rank 3: Fisher Residuals Are Better Leak Detectors than MIA (IDEA-08)
- **Thesis**: We show that a small set of post-unlearning Fisher-geometry residuals predicts privacy leakage more reliably than UA/MIA by measuring whether forget examples remain high-information anchors in local likelihood geometry.
- **Gap addressed**: G11（模型内部信号未探索）, G2（代理指标不可靠）
- **Core mechanism**: 提取 post-unlearning 的 Fisher top-eigenspace overlap、trace shrinkage、forget/control anisotropy 三类残差信号，训练一个极简 leakage predictor 或直接做 rank-based diagnostic。
- **Non-obvious because**: Fisher 通常被拿来做参数选择或 pruning，不被视为 evaluator；这里的关键 claim 是"泄漏留下的是局部几何痕迹，而不一定是输出层可见痕迹"。
- **Contribution type**: diagnostic / empirical finding
- **Risk**: LOW — 信号便宜、可跨架构复用，最坏情况也能形成一篇扎实的 negative result。
- **Effort**: 4-6 person-weeks
- **Closest work**: SSD (P22) — delta: 把 Fisher 从"用于 unlearning"改成"用于评估 unlearning"。
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — Fisher 用于 unlearning 诊断的 representation-level 分析已有初步工作，但系统性作为 leak detector 替代 MIA 尚无
- **Why this ranks #3**: 最快出结果（4-6周 skeleton experiment）；直接挑战 MIA 这一最广泛使用的评测指标；实验设计清晰可控。

---

### Rank 4: Stage-Resolved Diagnostics for Post-Training Unlearning (IDEA-07)
- **Thesis**: We show that stage-specific residual influence explains unlearning failures in post-trained LLMs by projecting forget signals into pretraining, SFT, and preference-alignment subspaces.
- **Gap addressed**: G8（多阶段训练缺专门指标）, G1（低成本多维诊断）
- **Core mechanism**: 用 stage checkpoints 或 stage-specific gradient covariance 学出 pretrain/SFT/RLHF 的低秩参数子空间；对 forget 样本计算 influence 在各 stage 子空间中的投影，并在 unlearning 后看哪个 stage 还残留。
- **Non-obvious because**: 反对者会说这只是 bookkeeping；但 retrain equivalence 已被证明在 multi-stage 上不成立，所以不做 stage resolution，评估目标本身就不清楚。
- **Contribution type**: new formulation / diagnostic
- **Risk**: HIGH — 最大风险是 stage subspace 的可识别性不足。
- **Effort**: 10-14 person-weeks
- **Closest work**: Retrain Equivalence Impossibility (P07) — delta: 把"不可能性"转成可操作的 stage-aware 评测框架。
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: ⚠️ Scale-dependent — stage subspace 识别可能需要在较大 LLM 上验证才有说服力
- **Quick novelty**: LIKELY NOVEL — 无人将 retrain equivalence impossibility 转化为 stage-aware 诊断
- **Why this ranks #4**: 直接解决 retrain equivalence 被推翻后"拿什么做评测目标"的根本问题；独特性最高（无竞争者）；但 effort 大、风险高。

---

### Rank 5: Minimax Proxy Certificates for Machine Unlearning (IDEA-09)
- **Thesis**: We show that any bounded-query black-box unlearning metric can be adversarially fooled, and that nontrivial guarantees require at least one family of white-box trace statistics.
- **Gap addressed**: G6（验证方法脆弱）, G2（代理指标不可靠）, G1（低成本多维诊断）
- **Core mechanism**: 构造在 Q 次查询内不可区分、但对 forget influence 明显不同的模型对，给出 black-box proxy 的下界；再证明某类白盒统计量（如 layerwise gradient trace）可突破该下界并形成最小证书。
- **Non-obvious because**: 如果只有 impossibility，容易显得空；但这里的价值在于同时给出"需要什么最少内部信号"这一正面设计边界。
- **Contribution type**: theoretical result / new formulation
- **Risk**: HIGH — 理论模型若过于玩具化会削弱说服力。
- **Effort**: 8-12 person-weeks
- **Closest work**: Retrain Equivalence Impossibility (P07) — delta: 从"目标概念不稳"推进到"低成本 proxy 为何必然脆弱，以及如何最小化补救"。
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: ⚠️ Overly niche 风险 — 理论模型如果过于简化（如仅限线性模型）会削弱普适性
- **Quick novelty**: LIKELY NOVEL — 遗忘代理指标的信息论下界尚无工作
- **Why this ranks #5**: 理论贡献可为整个领域提供"不可能做到什么"的清晰边界，具有长期引用价值；但实际影响取决于定理的非平凡性。

---

### Rank 6: Residual Dependency Graphs: Witness-Based Diagnostics for Machine Unlearning (IDEA-01)
- **Thesis**: We show that unlearning quality can be estimated without retraining by measuring whether influence edges from forget examples to automatically discovered witness examples disappear after unlearning.
- **Gap addressed**: G1（低成本多维诊断）, G2（代理指标不可靠）, G10（跨模态碎片化）
- **Core mechanism**: 用倒数第二层表征近邻 + penultimate-gradient cosine，自动从 retain/aux pool 中找出与 forget 样本"依赖最强"的 witness；定义诊断分数为 forget→witness 边权的残留量，并用无关边稳定性做归一化。
- **Non-obvious because**: 直觉会说"这不就是换一种 retain test"；错在 witness 不是普通 retain，而是专门暴露跨样本依赖链的高耦合点，正好针对 benchmark 独立评测的盲区。
- **Contribution type**: diagnostic / new formulation
- **Risk**: LOW — 所需信号都便宜，且可在小模型上用有限 oracle 做相关性验证。
- **Effort**: 6-8 person-weeks
- **Closest work**: OpenUnlearning (P10) — delta: 从"独立 forget/retain metric dashboard"变成"基于样本依赖图的 oracle-free 诊断"。
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #6**: 直接针对 CMU 批评的"benchmark 独立测试盲区"；低风险稳健贡献；但方法论新颖度略低于前5名。

---

## Eliminated Ideas (未进入 top 6，但均通过全部过滤)

| # | Idea | He Score | 未进 top 6 原因 |
|---|------|----------|----------------|
| IDEA-02 | Linearized IAM: Shadow-Free Sample-Level Completeness | 15/20 | 分数与 IDEA-01 并列，但对 IAM 的增量改进性质使独立贡献感稍弱 |
| IDEA-10 | Residual Influence Kernels: Cross-Modal Diagnostic | 15/20 | 跨模态统一诊断虽有吸引力，但实验范围大、验证成本高 |
| IDEA-03 | Depth-Coverage Mismatch Detects Fake Unlearning | 14/20 | 强依赖 CUD 质量，若 CUD 本身不够稳健则整个方法受限 |
| IDEA-05 | Latent Conformal Witness Sets for Generative Unlearning | 14/20 | 已有 conformal unlearning 工作，增量差异化需精心论证 |

注：这4个 idea 均通过了所有过滤阶段，作为备选方案仍有价值。

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-04, IDEA-07 |
| MEDIUM | 0 | — |
| LOW | 4 | IDEA-06, IDEA-08, IDEA-01, IDEA-09（虽标 HIGH 但理论工作风险可控） |

修正：IDEA-09 风险为 HIGH（理论模型简化风险）。实际分布：
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 3 | IDEA-04, IDEA-07, IDEA-09 |
| LOW | 3 | IDEA-06, IDEA-08, IDEA-01 |

---

## Suggested Next Steps
1. 对 top 6 ideas 运行 `/idea-screen` 进行深度多维筛选（新颖性验证 + 审稿人模拟 + 战略评估）
2. 对 #1 (IDEA-04) 和 #2 (IDEA-06) 运行 `/idea-refine` 进行迭代精炼
3. 如果追求快速出成果：优先 IDEA-08（4-6周）和 IDEA-06（5-7周）
4. 如果追求 spotlight 级贡献：优先 IDEA-04（高风险高回报）和 IDEA-09（理论突破）

---

## Methodology Notes
- Brainstorming model: gpt-5.4 with xhigh reasoning effort
- Filtering pipeline: Feasibility -> Novelty quick-check (2-4 searches/idea) -> Impact -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- Novelty checks are quick (2-4 searches per idea); run `/idea-screen` for deep novelty verification
- Prof. He scores reflect researcher-agnostic assessment (Passion defaulted to 3)
- All 10 ideas passed all filters; top 6 selected by composite score
