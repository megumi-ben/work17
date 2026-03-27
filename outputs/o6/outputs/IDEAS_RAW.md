# Generated Research Ideas (Raw)

**Direction**: 机器遗忘中的"低成本遗忘质量评估"：机器遗忘的代理评测与快速诊断（Cheap Diagnostics for Machine Unlearning）
**Date**: 2026-03-19
**Model**: gpt-5.4
**Landscape source**: LANDSCAPE.md (25 papers, 11 gaps)
**Ideas generated**: 10
**Codex thread ID**: 019d03de-717d-78e3-bb21-58701e1b17e5

---

## IDEA-01: Residual Dependency Graphs: Witness-Based Diagnostics for Machine Unlearning
- **Thesis**: We show that unlearning quality can be estimated without retraining by measuring whether influence edges from forget examples to automatically discovered witness examples disappear after unlearning.
- **Gap addressed**: G1（缺乏低成本多维诊断）, G2（代理指标不可靠）, G10（跨模态碎片化）
- **Core mechanism**: 用倒数第二层表征近邻 + penultimate-gradient cosine，自动从 retain/aux pool 中找出与 forget 样本"依赖最强"的 witness；定义诊断分数为 forget→witness 边权的残留量，并用无关边稳定性做归一化。
- **Non-obvious because**: 直觉会说"这不就是换一种 retain test"；错在 witness 不是普通 retain，而是专门暴露跨样本依赖链的高耦合点，正好针对 benchmark 独立评测的盲区。
- **Contribution type**: diagnostic / new formulation
- **Risk**: LOW — 所需信号都便宜，且可在小模型上用有限 oracle 做相关性验证。
- **Effort**: 6-8 person-weeks
- **Closest work**: OpenUnlearning (P10) — delta: 从"独立 forget/retain metric dashboard"变成"基于样本依赖图的 oracle-free 诊断"。

---

## IDEA-02: Linearized IAM: Shadow-Free Sample-Level Completeness for Machine Unlearning
- **Thesis**: We show that IAM-style sample completeness can be approximated without a shadow model by linearizing the retraining interpolation around the deployed weights with Hessian-preconditioned influence estimates.
- **Gap addressed**: G4（IAM 仍需 shadow model）, G11（模型内部信号未被系统性探索）
- **Core mechanism**: 把 IAM 的插值式 completeness 近似成局部曲率下的一次路径积分，只需 Hessian-vector products 或低秩 Gauss-Newton，不再训练 shadow model。
- **Non-obvious because**: 反对者会说 unlearning 是强非线性的，线性化不可信；但 completeness 诊断只需保留"残余影响排序"，不需要精确重建全 retrain 轨迹。
- **Contribution type**: new method / diagnostic
- **Risk**: LOW — 理论工具成熟，主要风险是相关性强不强。
- **Effort**: 5-7 person-weeks
- **Closest work**: IAM (P12) — delta: 去掉 shadow model，把 sample-level completeness 变成一次曲率求解问题。

---

## IDEA-03: Depth-Coverage Mismatch Detects Fake Unlearning
- **Thesis**: We show that fake unlearning can be detected cheaply by comparing the circuit depth a sample should require to forget with the layerwise depth actually touched by the unlearning updates.
- **Gap addressed**: G3（CUD 未与评测框架整合）, G7（先验难度与事后质量缺桥梁）, G11（内部信号未探索）
- **Core mechanism**: 先用 CUD 预测某 forget 样本需要"多深的电路"才能真正忘掉，再在 unlearning 后计算 forget 梯度与各层参数改变量的 attribution overlap；若难样本只触发浅层变化，则大概率是 masking 而非 deep forgetting。
- **Non-obvious because**: 常见反驳是"参数动得足够大就行"；错在遗忘不是 norm 问题，而是是否覆盖了负责该知识的分布式深层路径。
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 关键风险是 depth estimate 和实际路径覆盖之间是否足够稳健。
- **Effort**: 6-9 person-weeks
- **Closest work**: CUD (P13) — delta: 把 a priori difficulty prediction 变成 a posteriori quality diagnosis。

---

## IDEA-04: Counterfactual Basin Stability: Active Stress Tests for Unlearning
- **Thesis**: We show that true forgetting can be distinguished from output masking by whether forgotten behaviors re-emerge under tiny counterfactual fine-tunes on unrelated data.
- **Gap addressed**: G1（低成本多维诊断）, G2（代理指标不可靠）, G6（验证方法脆弱）
- **Core mechanism**: 对 unlearned model 加 3-5 个极小的 LoRA/micro-finetune，只用无关 retained data；定义 rebound ratio 为 forget 行为恢复幅度相对 matched controls 的增量。真正忘掉的知识不应异常容易被"轻推"回来。
- **Non-obvious because**: 直觉会说"任何微调都会扰动模型"；但这里测的是 forget vs control 的差分可恢复性，而不是绝对稳定性。
- **Contribution type**: diagnostic / protocol
- **Risk**: HIGH — 恢复效应可能受架构和优化细节影响较大，但如果成立会直接给出强有力的低成本 falsification 工具。
- **Effort**: 8-10 person-weeks
- **Closest work**: OPC (P20) — delta: 从静态 one-point verification 变成主动式局部反事实应力测试。

---

## IDEA-05: Latent Conformal Witness Sets for Generative Unlearning
- **Thesis**: We show that hidden memorization in generative models can be exposed by conformal prediction sets over semantically constrained witness neighborhoods rather than exact outputs.
- **Gap addressed**: G5（conformal 指标未扩展到 LLM）, G1（低成本多维诊断）
- **Core mechanism**: 对每个 forget fact 自动构造 paraphrase/entity-neighbor witness prompts，并把候选答案限制在一个语义邻域；对该邻域做 conformal calibration，看"被遗忘答案簇"是否仍留在预测集里。
- **Non-obvious because**: 质疑点会是"开放式生成没法做 conformal set"；但这里不是在整个 token space 上做，而是在有语义约束的 latent witness neighborhood 上做。
- **Contribution type**: new method / diagnostic
- **Risk**: MEDIUM — 核心风险是候选集合构造得不好会让 calibration 失真。
- **Effort**: 6-8 person-weeks
- **Closest work**: Conformal Prediction approach (P06) — delta: 从分类标签集推广到生成式、语义约束的 witness set。

---

## IDEA-06: The Metric Jury: Oracle-Free Reliability Ranking for Unlearning Proxies
- **Thesis**: We show that unlearning metrics can be ranked without retraining oracles by testing which ones obey monotone intervention constraints and ignore nuisance interventions.
- **Gap addressed**: G2（代理指标不可靠）, G9（元评估刚起步）
- **Core mechanism**: 设计一组受控干预：forget set 大小递增、unlearning 强度递增、layer-local vs global 更新、只改风格不改知识的 nuisance edits；可靠 metric 应保持单调、且对 nuisance 不敏感。再用 latent ranking model 给 metric 做可靠性排序。
- **Non-obvious because**: 常见看法是"没有 oracle 就没法评 metric"；错在这里不求绝对真值，只用可检验的偏序约束来淘汰不一致 metric。
- **Contribution type**: empirical finding / new formulation
- **Risk**: LOW — 即使结果是"主流 proxy 大面积失效"，也同样可发表。
- **Effort**: 5-7 person-weeks
- **Closest work**: OpenUnlearning (P10) — delta: 不依赖 oracle 的 identification-style meta-evaluation。

---

## IDEA-07: Stage-Resolved Diagnostics for Post-Training Unlearning
- **Thesis**: We show that stage-specific residual influence explains unlearning failures in post-trained LLMs by projecting forget signals into pretraining, SFT, and preference-alignment subspaces.
- **Gap addressed**: G8（多阶段训练缺专门指标）, G1（低成本多维诊断）
- **Core mechanism**: 用 stage checkpoints 或 stage-specific gradient covariance 学出 pretrain/SFT/RLHF 的低秩参数子空间；对 forget 样本计算 influence 在各 stage 子空间中的投影，并在 unlearning 后看哪个 stage 还残留。
- **Non-obvious because**: 反对者会说这只是 bookkeeping；但 retrain equivalence 已被证明在 multi-stage 上不成立，所以不做 stage resolution，评估目标本身就不清楚。
- **Contribution type**: new formulation / diagnostic
- **Risk**: HIGH — 最大风险是 stage subspace 的可识别性不足。
- **Effort**: 10-14 person-weeks
- **Closest work**: Retrain Equivalence Impossibility (P07) — delta: 把"不可能性"转成可操作的 stage-aware 评测框架。

---

## IDEA-08: Fisher Residuals Are Better Leak Detectors than MIA
- **Thesis**: We show that a small set of post-unlearning Fisher-geometry residuals predicts privacy leakage more reliably than UA/MIA by measuring whether forget examples remain high-information anchors in local likelihood geometry.
- **Gap addressed**: G11（模型内部信号未探索）, G2（代理指标不可靠）
- **Core mechanism**: 提取 post-unlearning 的 Fisher top-eigenspace overlap、trace shrinkage、forget/control anisotropy 三类残差信号，训练一个极简 leakage predictor 或直接做 rank-based diagnostic。
- **Non-obvious because**: Fisher 通常被拿来做参数选择或 pruning，不被视为 evaluator；这里的关键 claim 是"泄漏留下的是局部几何痕迹，而不一定是输出层可见痕迹"。
- **Contribution type**: diagnostic / empirical finding
- **Risk**: LOW — 信号便宜、可跨架构复用，最坏情况也能形成一篇扎实的 negative result。
- **Effort**: 4-6 person-weeks
- **Closest work**: SSD (P22) — delta: 把 Fisher 从"用于 unlearning"改成"用于评估 unlearning"。

---

## IDEA-09: Minimax Proxy Certificates for Machine Unlearning
- **Thesis**: We show that any bounded-query black-box unlearning metric can be adversarially fooled, and that nontrivial guarantees require at least one family of white-box trace statistics.
- **Gap addressed**: G6（验证方法脆弱）, G2（代理指标不可靠）, G1（低成本多维诊断）
- **Core mechanism**: 构造在 Q 次查询内不可区分、但对 forget influence 明显不同的模型对，给出 black-box proxy 的下界；再证明某类白盒统计量（如 layerwise gradient trace）可突破该下界并形成最小证书。
- **Non-obvious because**: 如果只有 impossibility，容易显得空；但这里的价值在于同时给出"需要什么最少内部信号"这一正面设计边界。
- **Contribution type**: theoretical result / new formulation
- **Risk**: HIGH — 理论模型若过于玩具化会削弱说服力。
- **Effort**: 8-12 person-weeks
- **Closest work**: Retrain Equivalence Impossibility (P07) — delta: 从"目标概念不稳"推进到"低成本 proxy 为何必然脆弱，以及如何最小化补救"。

---

## IDEA-10: Residual Influence Kernels: A Cross-Modal Diagnostic for Unlearning
- **Thesis**: We show that vision, language, and graph unlearning can be evaluated with the same kernelized statistic by comparing pre/post functional-gradient signatures of forget examples in representation space.
- **Gap addressed**: G10（跨模态碎片化）, G1（低成本多维诊断）, G11（内部信号未探索）
- **Core mechanism**: 定义 representation Jacobian 上的 kernel，把 forget-conditioned functional gradients 与 matched controls 做 MMD；成功遗忘时，forget signature 应向 control signature 收缩，而不依赖输出是 label、token 还是 node score。
- **Non-obvious because**: 常见假设是不同模态必须各用各的指标；这里反过来主张，真正该统一的是"残余函数影响"而不是输出格式。
- **Contribution type**: new formulation / diagnostic
- **Risk**: MEDIUM — 原则统一但实际需要小心做模态归一化。
- **Effort**: 8-10 person-weeks
- **Closest work**: G-effect (P25) — delta: 把梯度视角从"分析 unlearning objective"升级为"跨模态评测统计量"。
