# Generated Research Ideas (Raw)

**Direction**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Model**: gpt-5.4 (xhigh reasoning)
**Landscape source**: outputs/LANDSCAPE.md (22 papers, 10 gaps)
**Ideas generated**: 10
**Codex thread ID**: 019d046d-f752-7e01-b981-9fb9052d1dec

---

## IDEA-01: BiPPL: Dual Logprob Decomposition of Localization and Utilization Failures
- **Thesis**: We show that 长上下文退化可通过对比证据锚点 logprob 和答案 logprob 在 full/oracle-short/oracle-highlight 条件下的差异，分解为证据定位损失和证据使用损失
- **Gap addressed**: G1(缺统一诊断框架), G3(缺轻量级方法), G4(基准无自动归因)
- **Core mechanism**: API-only；对每题采集 3-4 个条件下的 logprob：原始长上下文、只给 oracle 证据短上下文、长上下文但高亮 oracle 证据、可选的证据 relocation；用证据锚点/行号的 logprob 估计定位损失，用答案 logprob 在高亮条件下的残差估计使用损失
- **Non-obvious because**: 反对意见：证据锚点 logprob 只是在测 copyability。反驳：如果目标是行号/anchor 而非原文复制，且它只对 relocation/highlight 敏感、对答案算子复杂度不敏感，测的就是可定位性
- **Contribution type**: diagnostic + new method
- **Risk**: LOW — 只要 logprobs 和已有 benchmark 就能起跑
- **Effort**: 3-4 人周
- **Closest work**: LongPPL (Fang et al. 2024) — delta: LongPPL 只有单一 long-short salience 分数，BiPPL 用 oracle 证据暴露把两类损失分开估计

---

## IDEA-02: TwinBench: Matched Long-Context Minimal Pairs for Failure Attribution
- **Thesis**: We show that 现有长上下文基准混淆了定位和使用失败，通过构造控制单因素的成对样本，可分别度量纯定位成本和纯使用成本
- **Gap addressed**: G1(缺统一诊断框架), G4(基准无自动归因), G7(位置偏差混淆两类失败)
- **Core mechanism**: 从自然长文档自动构造成对样本；一类 pair 固定证据位置和内容，只改变推理算子复杂度（直接抽取→一跳/两跳变换），测纯使用成本；另一类 pair 固定推理算子，只移动/分散/遮蔽证据，测纯定位成本
- **Non-obvious because**: 反对意见：matched pairs 太 synthetic。反驳：底层文档是真实的，变换只控制单因素；如果模型排名在控制后重排，结果本身就足够强
- **Contribution type**: new formulation + benchmark
- **Risk**: LOW — 即使主结论是否定性的，也能作为"现有 benchmark 混淆了失败类型"的贡献
- **Effort**: 4-6 人周
- **Closest work**: Loong (EMNLP 2024) — delta: Loong 在任务级别区分，TwinBench 在实例级做 matched control 并给出自动归因标签

---

## IDEA-03: When Chain-of-Thought Repairs the Wrong Failure
- **Thesis**: We show that CoT 主要修复被误诊为定位失败的使用失败，通过 CoT/no-CoT × 原始/oracle-highlight/oracle-snippet 的 factorial 设计量化差分修复率
- **Gap addressed**: G6(CoT对两类失败的修复效果未分离度量), G1
- **Core mechanism**: API-only；做 CoT / no-CoT × 原始长上下文 / oracle-highlight / oracle-snippet 的 factorial 设计。若 CoT 只在原始长上下文有用→搜索脚手架；若只在高亮后有用→修使用；若两边都有效→混合修复
- **Non-obvious because**: 常识说 CoT 主要帮助 reasoning；但在长上下文里，它也可能只是延迟决策、让模型显式暴露已找到但未使用的证据
- **Contribution type**: empirical finding + diagnostic
- **Risk**: LOW — 实验小、结论明确，负结果也能发
- **Effort**: 2-3 人周
- **Closest work**: Yu et al. 2024 — delta: 他们指出部分 retrieval failure 被误判，我们用受控实验直接估计 CoT 对两种失败的差分修复率

---

## IDEA-04: Search-or-Solve? Hierarchical Sampling for Failure Decomposition in Long Context
- **Thesis**: We show that 黑盒采样方差可分解为搜索不确定性和求解不确定性，通过嵌套采样证据选择和答案实现层次方差分解
- **Gap addressed**: G1(缺统一诊断框架), G3(缺轻量级方法)
- **Core mechanism**: API-only；先以较高温度采样 K 次"证据位置/span 预测"，再对每个 span 采样 M 次"给定该 span 的答案"，做层次方差分解：跨 span 的方差=定位不稳定，固定 span 后的方差=使用不稳定
- **Non-obvious because**: 直觉会认为 sampling noise 是 nuisance；这里它反而是可利用的信号，因为两层采样把"找哪段"和"怎么用这段"拆成了两个随机变量
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 风险在于 locator prompt 的 faithful 程度，但可用 oracle span 校准
- **Effort**: 3-4 人周
- **Closest work**: Du et al. 2025 — delta: 他们用 perfect retrieval 做单点对照，我们用层次采样直接估计每题的两阶段不确定性贡献

---

## IDEA-05: Addressability, Not Length: Structural Handles Reveal the True Bottleneck of Long Context
- **Thesis**: We show that 大部分看似长上下文"检索失败"在添加结构化可寻址手柄（行号、section anchors）后消失，而使用失败保持不变
- **Gap addressed**: G7(位置偏差混淆两类失败), G10(干预修复的是哪类失败不清楚), G1
- **Core mechanism**: API-only；对同一文档施加两类正交干预：搜索辅助型结构手柄（行号、section anchors、stable IDs）和使用辅助型摘要手柄（证据摘要、operator hints）；再分别看 quote 指标和 answer-given-highlight 指标谁提升
- **Non-obvious because**: 反对意见：这只是 prompt hack。反驳：如果结构手柄只修定位、不修使用，且跨模型稳定，那说明它碰到的是真 bottleneck
- **Contribution type**: empirical finding
- **Risk**: LOW — 非常快，且能直接挑战 "length 本身导致失败" 的默认叙事
- **Effort**: 1-2 人周
- **Closest work**: Lost in the Middle (Liu et al. 2024) — delta: 他们描述 U-shape，我们用正交结构干预去分离"不可寻址"与"不会使用"

---

## IDEA-06: StageShapley: Stage-Separated Attribution for Evidence Finding and Use
- **Thesis**: We show that 搜索关键 token 和使用关键 token 往往是不同的集合，通过在两种效用函数（证据定位正确率、oracle 证据后答案正确率）上分别运行 Shapley 归因实现
- **Gap addressed**: G3(缺轻量级方法), G4(基准无自动归因), G10
- **Core mechanism**: API-only；把 TokenShapley 改成两阶段效用函数：U_loc 是证据定位正确率，U_use 是高亮 oracle 证据后的答案正确率；在 chunk/line 级近似 Shapley，输出每题的"定位关键片段图"和"使用关键片段图"
- **Non-obvious because**: 现有 attribution 把最终答案当唯一目标，会把"只干扰搜索的 distractor"和"真正用于推理的 token"混在一起
- **Contribution type**: diagnostic + new method
- **Risk**: MEDIUM — 成本主要是近似 Shapley 的 API 调用数，但 chunk-level 可控
- **Effort**: 4-5 人周
- **Closest work**: TokenShapley (2025) — delta: TokenShapley 只有 answer-level attribution，StageShapley 用 oracle 条件化把搜索归因和使用归因拆开

---

## IDEA-07: Head Relay Failure: From Retrieval Heads to Reasoning Heads in Long-Context LMs
- **Thesis**: We show that 定位成功但使用失败对应的是 retrieval heads 到晚层 reasoning heads 的信息接力断裂，而非证据表征的缺失
- **Gap addressed**: G2(注意力头未用于诊断), G5(know-but-don't-tell与retrieval head未桥接)
- **Core mechanism**: 单张 3090 + 7B-8B 开源模型；先用 matched tasks 标注三类样本：定位失败、定位成功但使用失败、完全成功；再提取 head-level 特征，计算早层 retrieval heads 与晚层 reasoning heads 之间的跨层 relay score，看它是否专门预测第二类失败
- **Non-obvious because**: 反对意见：head 功能太分布式，没法和失败类型对上。反驳：测的不是单头一一对应，而是跨头群的信息接力是否断掉
- **Contribution type**: empirical finding + diagnostic
- **Risk**: MEDIUM — 需要 mechanistic analysis，但不需要训练大模型
- **Effort**: 5-6 人周
- **Closest work**: Wu et al. ICLR 2025 "Retrieval Head Mechanistically Explains Long-Context Factuality" — delta: Wu et al. 研究 retrieval head 缺失→幻觉；我们研究 retrieval head 到 reasoning head 的接力失败→使用失败

---

## IDEA-08: Phase-Specific Head Knockout for Causal Separation of Localization and Utilization Circuits
- **Thesis**: We show that 同一 head 在证据阅读阶段和答案生成阶段的因果角色不同：阅读时是定位关键，生成时是使用关键
- **Gap addressed**: G8(注意力头消融未用于量化两类失败), G2, G5
- **Core mechanism**: 单张 3090 + 7B-8B 开源模型；对同一 head 做两种时间窗 knockout：只在处理证据所在 token 时 ablate，或只在生成 CoT/答案时 ablate；分别看 quote 和 final answer 的变化
- **Non-obvious because**: 现有 head importance 排名默认"头的重要性是静态的"；这个假设可能错，因为长上下文失败是阶段性的
- **Contribution type**: new method + diagnostic
- **Risk**: HIGH — 因果效应可能较分散，但负结果（不可干净分离）也有价值
- **Effort**: 6-8 人周
- **Closest work**: HeadKV-R2 (Fu et al. ICLR 2025) — delta: HeadKV 做全局 head importance 压缩，我们做按时间阶段切开的因果归因

---

## IDEA-09: Identifiability of Localization and Utilization Failures from Black-Box Outputs
- **Thesis**: We show that 仅从 end-task accuracy 无法辨识两类失败的分解，但在 oracle-highlight + matched relocation 干预集下可辨识
- **Gap addressed**: G1(缺统一诊断框架), G4(基准无自动归因), G7
- **Core mechanism**: 建一个带潜变量的两阶段模型：L 表示是否成功定位，U 表示是否在已定位条件下成功使用；先证明仅观察最终答对/答错时 P(L),P(U) 不可辨识；再证明加入 oracle-highlight 和 evidence relocation 两类干预后，在弱单调性下可辨识
- **Non-obvious because**: 大家默认 benchmark 上的 task type 等价于 failure type；这个理论如果成立，直接说明这个默认做法在统计上站不住
- **Contribution type**: theoretical result + diagnostic formulation
- **Risk**: MEDIUM — 定理本身可控，难点在于把假设压到足够弱
- **Effort**: 4-6 人周
- **Closest work**: Buchmann & Gurevych 2025 — delta: 他们经验上分 citation/response failure，我们给出黑盒场景下何时"能分、何时不能分"的可辨识性条件

---

## IDEA-10: The Evidence Channel Capacity of Long-Context Language Models
- **Thesis**: We show that 长上下文退化可刻画为从证据阅读到答案生成的低带宽信道，通过测量可同时定位和使用的独立证据 bit 数量化
- **Gap addressed**: G1(缺统一诊断框架), G5(know-but-don't-tell未量化)
- **Core mechanism**: API-only 或小模型均可；构造 hybrid task，把自然证据片段嵌入受控 bit/code 字段，先测模型能否恢复这些 bit/行号（定位容量），再测它能否对已恢复信息做简单函数计算（使用容量）；对 bit 数、距离、distractor 类型画出容量曲线
- **Non-obvious because**: 常规 accuracy 把所有失败压成一个标量；如果发现"定位容量远高于使用容量"，就能把 know-but-don't-tell 变成可量化的通信瓶颈
- **Contribution type**: theoretical-empirical result
- **Risk**: HIGH — synthetic 味道较重，但只要能预测真实 benchmark 的退化形状就很强
- **Effort**: 5-7 人周
- **Closest work**: Lu et al. 2024 — delta: 他们证明 hidden state 里"知道位置"，我们把"知道但不会用"刻画成可测的通道容量上限
