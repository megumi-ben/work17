# new_idea 中 16 个 Idea 总结

以下只总结 `new_idea` 目录中的 `work*.md` 文件，不引入目录外内容。

## work01

`work01` 的核心想法是 `CalibWatch`：把 LLM Judge 的校准漂移监控形式化为一个在线、可无限重启的统计检验问题，在校准残差上维护 witness-based `e-process`，用 anytime-valid 的方式检测 partition-calibration 是否失效，并通过 `alpha-spending` 支持多次重校准而不放大整体虚警率。这个方案的价值在于，它把“API 模型静默更新后评测器是否还可信”从经验担忧推进成有检测延迟下界与实际告警机制的理论问题；主要风险则是最小化检测延迟下界和真实漂移生态效度之间还存在一段需要补强的理论与实证桥梁。

## work03

`work03` 研究的是 `When Entropy Minimization Must Miscalibrate`：它主张 test-time adaptation 里常见的 entropy minimization 并不是“有时碰巧伤害校准”，而是在样本的 `Bayes-compatible temperature` 已经高于当前 sharpening 温度时，进一步压低温度会必然增加 `Brier Score`。这个想法的亮点在于，它首次把 “entropy min 与 calibration 冲突” 变成了一个精确的相变边界问题，并自然导出基于 `T*` 的 skip rule；主要风险则是从真实 entropy gradient 到 temperature-equivalent sharpening 的桥接还主要依赖经验观察，而不是完全闭合的理论证明。

## work04

`work04` 聚焦 `Pooled Conformal Uncertainty for LLM Judges Is Misleading`：它指出 pooled conformal prediction 虽然能在总体上达到名义覆盖率，但会把关键子群上的严重欠覆盖隐藏在平均数里，尤其是在不同 judge 之间以及同一 judge 内部按 item 难度分层时。方案的核心不是发明新的 conformal 方法，而是提出一套针对 LLM judge 的审计协议，识别这些可预测 strata，并用基于 test-time 可观测分层的 `Mondrian` 重校准去修复 worst-group undercoverage。它的价值在于把“总体覆盖率看起来没问题”这件事拆穿为一种虚假的安全感；风险则在于 within-judge effect 是否足够强，以及审稿人可能把修复部分视为对已知 Mondrian 工具的增量应用。

## work05

`work05` 的主题是 `Pre-Verbal Tool-Error Recognition`：它问的不是 agent 在生成批评文本之后能否发现工具错了，而是模型在“开口批评之前”隐状态里是否已经编码了工具输出正确性的信号。为此它设计了 `matched fluent corruptions`，尽量排除长度、格式和 token 分布等表面伪影，再用方向识别、因果投影/注入和 decoupling 测试检验这个信号是否真的中介 `accept/retry` 决策。这个方案最有价值的地方，是把工具验证从昂贵且不稳定的 verbal critique loop 前移到 pre-verbal 隐状态层面；主要风险则是 fixed-action 子集的统计效力和 action parser 覆盖率是否足以支撑最强的 “the model knows but doesn’t act” 叙事。

## work06

`work06` 提出的 `Minimax Proxy Certificates for Machine Unlearning`，核心论点是：在 LoRA/PEFT 这类高维 adapter 参数空间里，有限次黑盒查询的遗忘验证存在信息论下界，任意 `Q-query` 验证者的检测优势都只会以 `O(sqrt(mQ/p))` 这种非常慢的速率增长，因此“多做几次黑盒验证就能确认遗忘”在 minimax 意义下是站不住的。为突破这个限制，方案进一步提出基于 adapter-space `Fisher` 子空间差异的白盒最小证书。它的价值在于把 machine unlearning verification 从工程脆弱性提升成理论壁垒问题，并给出一个受限但可计算的突破路径；主要风险在于 `shallow masking` 家族的定义是否足够有代表性，以及 Fisher witness 充分性证明还没有完全收口。

## work08

`work08` 关注 `Compositional Position Bias in Multi-Hop Long-Context Reasoning`，核心主张是位置偏置在多跳长上下文推理里并不是单跳偏差的简单重复，而会通过错误桥接实体对可达证据图的修剪而超线性复合。基于这个机制，方案提出 `HAR`，即逐跳注意力校准：不是在全局做一次去偏，而是在每个推理 hop 上根据当前子查询重新估计位置模板并独立重校准。这个方向的亮点在于它把“多跳位置偏置”从现象描述推进到因果结构，再自然导出最小干预方法；主要风险则是超线性交互项 `T` 可能不够强，或者只在较弱模型/较干净的 bridge 结构上明显成立。

## work09

`work09` 的核心想法是 `Internal Evidence-Selection Geometry`：它试图解释为什么长上下文 LLM 和显式 RAG 会在大量查询上给出高度重合的答案，并把这个问题落到模型内部一个可因果操控的“证据选择子空间”上。方案通过受控 `Fact-ID` 合成世界、逐层解码、`activation patching` 和与 `BM25 retrieve-then-inject` 的检索锚定实验，去检验这种内部表示是否真的在功能上对应显式检索。它的价值在于把 “LC 为什么像检索” 从经验现象提升为机制问题；主要风险则是受控长上下文训练本身的可行性，以及从 synthetic world 到真实开源模型的桥接目前仍偏观察性。

## work11

`work11` 的核心想法是 `Order Nullspace Projection (ONP)`：它把 in-context learning 中示例顺序敏感性解释为后层表示空间里的一个低秩“顺序干扰子空间”，并试图用少量局部 `swap` 诱发的隐状态差分去估计这个子空间，再在推理时把查询表示投影到其零空间中，从而在不训练模型、不搜索最优顺序的前提下消除顺序偏置。这个方案的价值在于它把顺序问题从输出校准推进到表示几何层面，同时具备即插即用和可缓存的工程优势；主要风险则是顺序干扰未必真是低秩、也未必与任务信号近似正交。

## work13

`work13` 聚焦多智能体共享记忆中的 `Read Freshness vs Collective Lock-In` 问题，核心命题是“永远读取最新共享摘要”并不总是最安全的策略，因为一旦最新摘要过早写入了高置信错误，所有 agent 同步读取反而会把局部错误放大成集体锁定。方案提出通过受控的 `read-lag` 政策研究 freshness 与 lock-in 风险之间的关系，并预测这种关系呈现可识别的 U 形曲线：适度滞后能保留正确少数派、降低同步污染，过度滞后又会拖慢纠错。

## work14

`work14` 的主题是 `Two Faithfulnesses, Not One`，主张 CoT 研究里常被混称为“忠实性”的东西其实至少应分成行为忠实性 `BFS` 和激活忠实性 `AFS` 两个可分离构念。它不是再提一个新 faithfulness 指标，而是用构念效度和心理测量式的思路检验：不同方法测出来的 BFS 与 AFS 相关性是否真的高、二者分歧是否会被任务类型和难度系统性预测。若结果成立，这篇论文的价值就在于重构整个 CoT 忠实性测量问题的定义边界，指出现有文献可能把不同层面的“忠实”混为一谈。

## work15

`work15` 研究 `Phase Diagrams of Retrieval-Reasoning Interference`，要回答的不是“RAG 有没有用”，而是“RAG 在什么条件下会系统性伤害多跳推理”。其核心思想是把检索带来的收益与干扰压缩到一个低维控制空间 `(V, D, O)` 中，并画出可预测的干扰相图与边界，使研究者能根据证据可用性、干扰密度和推理类型判断某个设置更可能进入“检索帮助”还是“检索伤害”的区域。它的贡献偏诊断与科学表征，而非新模块设计，因此更像是在为 RAG 失败建立机制地图。

## work16

`work16` 提出的 `EditShadow` 想解决知识编辑中的一个长期痛点：编辑之前几乎不知道副作用会扩散到哪里。它把编辑器近似成低秩虚拟更新，用 `JVP` 计算无需真实答案监督的方向性 `logit` 敏感度，再通过 `conformal risk control` 把这些分数校准成具有 `FNR` 保证的风险集合，从而把知识编辑流程从“先编辑、再检查”改成“先预测涟漪、再决定是否编辑”。这条路线的亮点是把编辑副作用预测做成事前工具，并且带有明确统计保证。

## work17

`work17` 的主线是 `Trajectory Support Decay (TSD)`，它把“推理越深越容易幻觉”统一解释为中间推理状态逐步离开基础模型先验支持区域的过程。方案用冻结 `base model` 的步骤级似然构造 `TSD` 代理，重点验证两件事：一是 `TSD` 的阈值穿越是否先于事实性幻觉出现，二是基于 `TSD` 的自适应 `logit interpolation` 是否优于预算匹配的常数、熵门控和随机门控基线。它的论文形态不是 detector，也不是训练方法，而是一篇围绕轨迹级机制信号展开的机制型经验论文。

## work18

`work18` 讨论长上下文 LLM 中两类常见失败的可辨识性问题：模型到底是“没找到证据”，还是“找到了但不会用”。它的核心主张是，仅看最终任务准确率时，这两类失败在观测上不可区分；但在可检验干预假设成立时，可以获得近似可辨识性，并给出显式误差界。基于这套理论，方案进一步提出黑盒 `BiPPL` 诊断协议，只需 API 访问就能为每道题输出连续的定位缺陷分数和使用缺陷分数，从而把长上下文错误分析从模糊现象描述推进到结构化诊断。

## work19

`work19` 的 `SymmetryAudit` 针对的是 LLM Judge 偏置审计中的统计低效问题。它不逐一测试单个偏置源，而是把多种 `presentation symmetry` 组织成 `2^K` 全析因设计，再结合 product-group randomization test 与 `maxT` 统计量，联合检验多类 judge 偏置及其交互效应。这个框架的核心优势是有限样本下 `FWER` 可精确控制、统计功效优于逐个检验加 Bonferroni 校正，同时还能更自然地识别不同偏置之间是否相互放大。

## work20

`work20` 的核心问题是 `Online Omission Forecasting via Constraint-Aligned Hidden-State Probes`：模型在生成中途是否已经“知道”自己最终会遗漏哪些约束。方案把这一问题形式化成在线逐约束遗漏预测任务，用共享低秩双线性探针把约束嵌入和生成时的隐状态对齐，从而在生成尚未结束时输出每个约束被遗漏的风险分数。它的价值在于把遗漏检测从后验检查推进到在线预测，并为后续约束感知解码或在线监控提供可行性证据；主要风险则是审稿人可能把它视为 probing 论文，以及最关键结果可能是 `AUROC ≈ 0.5` 的负面发现，不过这种负面结果本身也能支持“在线遗漏控制存在内在困难”这一更强的结论。
