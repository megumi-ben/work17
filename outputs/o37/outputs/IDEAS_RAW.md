# 生成的研究 Ideas（原始版）

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**日期**: 2026-03-20
**模型**: gpt-5.4 (xhigh reasoning)
**Landscape 来源**: outputs/LANDSCAPE.md (Phase 1 完整文献调研)
**生成 Ideas 数量**: 10
**Codex thread ID**: 019d0949-67fd-7f52-94fa-29ecdf01b69b

---

## IDEA-01: Margin-Aware MIRT-CAT for Top-k Leaderboard Recovery
- **Thesis**: We show that top-k 模型集可以用远少于全排序恢复所需的题量来识别，方法是在多维能力空间中选择最大化 top-k 边界后验熵减少的题目，而非全局估计能力。
- **Gap addressed**: G2 (MIRT 多维选题未在 LLM 评测中测试), G5 (top-k 识别效率缺失)
- **Core mechanism**: 用 top-k 成员后验熵减少（或第 k 与第 k+1 名边界 margin 的减少）替代 Fisher-trace 选题；选题策略优先选择区分度向量指向不确定排名方向的题目。
- **Non-obvious because**: 默认认为分数最优 CAT "足以" 恢复排名，但在 MIRT 中，能力估计最优的题目可能与决定 top-k 的排名 margin 方向几乎正交。
- **Contribution type**: new method
- **Risk**: MEDIUM — 采集目标可能对后验误规约敏感，但 replay 实验可快速验证
- **Effort**: 4-6 person-weeks
- **Closest work**: ATLAS (P05) — delta: 排名感知的多维采集替代一维分数导向 Fisher 选题

---

## IDEA-02: Instance-Dependent Sample Complexity for Adaptive Top-k under Multidimensional 2PL
- **Thesis**: We show that 在 MIRT 下自适应 top-k 恢复具有严格优于非自适应评测的 instance-dependent 样本复杂度，关键在于利用 item bank 几何和模型 margin 结构。
- **Gap addressed**: G3 (排序恢复理论保证缺失), G5 (top-k 识别效率)
- **Core mechanism**: 假设 item 参数已离线校准，在当前后验处对 2PL 线性化，利用广义线性 bandit / 最优设计论证推导 gap-dependent 界，有效维度项与 item discrimination 矩阵相关。
- **Non-obvious because**: 怀疑者认为 MIRT 旋转使理论无意义，但 top-k 恢复可在锚定等价类上表述，相关 margin 几何是旋转不变的。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 证明需要处理 MIRT 非线性和可识别性
- **Effort**: 8-12 person-weeks
- **Closest work**: Top-k ranking under BTL (P25) — delta: 从配对对决转向自适应多维 item response，使用 IRT 式似然

---

## IDEA-03: Leaderboard Projection Error: Why 1D IRT Mis-Ranks Spiky Foundation Models
- **Thesis**: We show that leaderboard 不稳定性的相当部分来自将多维能力画像投影到单一标量，通过跨 benchmark 拟合联合 MIRT 并将排名变化分解为投影误差与噪声来量化。
- **Gap addressed**: G1 (MIRT 在 LLM 评测中未被应用), G6 (公开 response matrix 上缺乏 MIRT 实证), G7 (维度可解释性未验证)
- **Core mechanism**: 在公开 response matrix 上拟合联合 MIRT，模拟不同 benchmark 加权下排名如何变动，与"隐藏实现选择"研究中的排名波动做对比；核心度量是潜在轴投影独自解释了多少排名方差。
- **Non-obvious because**: 怀疑者认为 per-domain 平均分已经捕获了特化，但独立切片忽略了跨域协方差和共享区分度结构。
- **Contribution type**: empirical finding / diagnostic
- **Risk**: LOW — 无论投影效应强还是弱，结果都有意义（强则论证 MIRT 必要性，弱则支持一维 IRT 的充分性）
- **Effort**: 3-5 person-weeks
- **Closest work**: MedIRT (P18) — delta: 联合跨 benchmark MIRT + 排名不稳定性的定量分解，而非仅描述性的"尖刺画像"

---

## IDEA-04: Residual Dependency Graphs Reveal When MIRT Dimensions Are Fake
- **Thesis**: We show that 某些表面上的 MIRT 能力维度在建模局部 item 依赖后会消失，通过构建 prompt 家族的残差依赖图并添加 testlet 因子来验证。
- **Gap addressed**: G10 (IRT 局部独立性假设未检验), 部分 G1
- **Core mechanism**: 拟合 MIRT，计算 Q3 残差相关，使用残差和模板相似性聚类 items，然后用 testlet / 图残差因子重新拟合，测量维度数、排名和 CAT 策略的变化。
- **Non-obvious because**: 主流观点认为局部依赖是次要的心理测量瑕疵，但 LLM benchmark 中克隆的 prompt 模板可能制造虚假"信息"，使自适应策略反复过度利用。
- **Contribution type**: diagnostic / new formulation
- **Risk**: LOW — 即便零结果也能说明 IRT 假设在 LLM benchmark 上是否成立
- **Effort**: 3-4 person-weeks
- **Closest work**: PSN-IRT (P01) — delta: 从 item 质量审计转向显式残差依赖建模及其对自适应评测的下游影响

---

## IDEA-05: Graded-Response MIRT-CAT for Partial-Credit LLM Evaluation
- **Thesis**: We show that 使用 graded-response MIRT 的自适应测试优于二值正误 CAT，因为可以从部分得分和评委打分中收获维度特定信息。
- **Gap addressed**: G8 (连续评分 + MIRT + CAT 组合缺失), G2
- **Core mechanism**: 用 GRM 或 partial-credit MIRT 替代二值响应，按后验排名不确定性的期望减少选题；加入 item 特定噪声或评委偏差项测试鲁棒性。
- **Non-obvious because**: 直觉认为噪声连续分数不如干净二值标签，但一个多级观测值可以在联合学习阈值后提供比单 bit 正确性多得多的信息。
- **Contribution type**: new method
- **Risk**: MEDIUM — 评委分数可能噪声大或有偏差
- **Effort**: 5-7 person-weeks
- **Closest work**: CAT4AI (P07) — delta: 在真实 LLM 评测中使用 graded response + 自适应选题，而非通用 CAT 或二值一维设置

---

## IDEA-06: Meta-MIRT: Cold-Start Adaptive Evaluation for Newly Released Models
- **Thesis**: We show that 新模型可以在仅做几道题后被排名，方法是使用 side information 初始化 MIRT 能力先验，然后用 CAT 仅解决残余不确定性。
- **Gap addressed**: G9 (冷启动泛化能力不足)
- **Core mechanism**: 从模型家族、参数量、开源性、发布谱系和 benchmark-free 表示签名构建层级先验，然后做 leave-one-family-out 评估，看 CAT 是否能比 flat prior 更快修正先验误规约。
- **Non-obvious because**: Benchmark prediction 论文已经表明外推失败，但此方法不是纯预测——先验只需要缩小搜索区域，让自适应测试完成余下工作。
- **Contribution type**: new method
- **Risk**: HIGH — side-info 先验可能在新家族模型上失败
- **Effort**: 6-9 person-weeks
- **Closest work**: "How Benchmark Prediction Misses the Mark" (P20) — delta: side info 仅作为 MIRT 内的贝叶斯热启动，而非独立的 benchmark 预测器

---

## IDEA-07: One Budget, Four Paradigms: A Controlled Replay Benchmark for Efficient LLM Evaluation
- **Thesis**: We show that 许多声称的效率增益在控制性 replay benchmark 下会反转，通过在相同预算、目标和 response matrix 下对比随机抽样、固定子集、1D CAT 和 MIRT-CAT。
- **Gap addressed**: G4 (自适应与非自适应缺乏公平对比)
- **Core mechanism**: 使用完整 response matrix 做 off-policy replay，在匹配预算和度量（RMSE、Kendall τ、top-k recall、外推到新模型）下对比所有方法；发布带 bootstrap 不确定性的前沿曲线。
- **Non-obvious because**: 人们将此视为"只是 benchmarking"，但该领域目前对比的是不可比协议，一个中立 replay 研究可能推翻"自适应总是优于固定子集"的信念。
- **Contribution type**: empirical benchmark / diagnostic
- **Risk**: LOW — 核心主张是关于可比性本身，而非哪个方法赢
- **Effort**: 2-4 person-weeks
- **Closest work**: "How Benchmark Prediction Misses the Mark" (P20) — delta: 在统一匹配预算协议下加入自适应 CAT 和 MIRT 方法

---

## IDEA-08: Anchor-Driven MIRT: Testing Whether Latent Axes Are Real Capabilities or Rotational Artifacts
- **Thesis**: We show that 可解释的能力维度只有在 MIRT 被少量标注 items 弱锚定时才稳定，否则许多语义因子解读是旋转人工产物。
- **Gap addressed**: G7 (MIRT 维度可解释性未验证)
- **Core mechanism**: 使用 1-5% 专家标注的锚定 items 施加稀疏监督旋转，然后测量因子在重采样中的稳定性、与外部分类法的对齐度、以及 CAT 效率的下游增益。
- **Non-obvious because**: 怀疑者认为因子解读本质上是主观的，但一旦旋转对称性被部分打破，可解释性就变成了可证伪的稳定性问题。
- **Contribution type**: diagnostic / new formulation
- **Risk**: MEDIUM — 语义锚定可能帮助不大
- **Effort**: 4-6 person-weeks
- **Closest work**: MedIRT (P18) — delta: 直接测试语义可识别性，而非仅报告多维分数模式

---

## IDEA-09: A-Optimal Benchmark Expansion: Designing Items for Identifiability, Not Coverage
- **Thesis**: We show that 少量新设计的 items 能比数百道遗留题目更有效地降低未来 CAT 的样本复杂度，方法是填补 item bank 中缺失的区分度方向。
- **Gap addressed**: G2 (MIRT 选题策略), G3 (样本复杂度), G6 (缺乏可复现工具链)
- **Core mechanism**: 估计 item bank 的 Fisher 谱，识别覆盖不足的潜在方向，然后创作或合成针对这些盲区的候选 items，测试增强后的 bank 是否能用更少的施测 items 达到相同排名精度。
- **Non-obvious because**: 默认框架是高效评测纯粹关于"选更少的题"，但如果 bank 在几何上退化，任何选题策略都无法有效恢复排名。
- **Contribution type**: new method / new formulation
- **Risk**: HIGH — 预测或生成高价值 items 困难，且可能不泛化
- **Effort**: 8-10 person-weeks
- **Closest work**: Benchmark² (P19) — delta: 将 benchmark 质量评估转化为面向下游自适应排名的主动 item bank 优化

---

## IDEA-10: Cross-Benchmark MIRT Equating for Unified Adaptive Leaderboards
- **Thesis**: We show that 异构 LLM benchmark 可以通过多组 MIRT equating + 小型锚集被置于共享多维潜在量表上，从而实现混合 bank 自适应评测而无需在每套测试上全量重跑。
- **Gap addressed**: G6 (缺乏 MIRT 实证分析), 部分 G1, G4
- **Core mechanism**: 将不同 benchmark 视为多组 MIRT 中的组，使用锚模型或锚 items + DIF 检测链接量表，然后让 CAT 从联合 bank 中抽题，同时保持校准的潜在估计和不确定性。
- **Non-obvious because**: 直觉认为代码、推理、QA benchmark 不可比，但多维 equating 不要求单一共同构念——它精确量化哪些部分共享、哪些不共享。
- **Contribution type**: new formulation / empirical finding
- **Risk**: MEDIUM — 某些 benchmark 家族可能只能弱链接
- **Effort**: 5-7 person-weeks
- **Closest work**: PSN-IRT (P01) — delta: 正式跨 benchmark equating 和自适应混合 bank 测试，而非分离的多 benchmark 审计
