# 过滤后的研究 Idea

**研究方向**: 面向"过度思考"失效区间的测试时计算分配机制
**日期**: 2026-03-19
**Pipeline**: 生成 11 个 idea → 可行性过滤 (0 淘汰) → 新颖性快查 (0 淘汰) → 影响力过滤 (0 淘汰) → Prof. He 四维过滤 (0 淘汰，全部 ≥12/20) → 反模式检查 → 11 个存活，推荐 Top 6
**景观来源**: outputs/LANDSCAPE.md (完整文献调研)
**Codex Thread ID**: 019d0533-2909-76e0-8a8e-690dff9b7183

---

## 存活 Idea（按 Prof. He 综合得分降序排列）

### Rank 1: Utility Curves, Not Budgets: A Common Law for Instance Difficulty and Test-Time Compute (IDEA-07)
- **论点**: We show that 看似不兼容的 TTC 方法一旦将计算按 solution progress 而非 raw token count 归一化，就会坍缩到共享的三阶段效用曲线上。
- **Gap**: G2 (统一理论框架缺失) + 部分 G1
- **核心机制**: 定义 progress-normalized compute；验证 TALE、SelfBudgeter、BAM、IBPO 的不同 proxy 是否是同一 latent utility curve 的 noisy estimator。最快 skeleton 实验：重画公开推理轨迹，看进度归一化后曲线方差是否显著收缩。
- **非显然性**: "这些方法 proxy 完全不同，根本不可比"——错可能在于大家把 token 当横轴，真正应该对齐的是 solution progress。
- **贡献类型**: 理论结果 + 新表述
- **风险**: HIGH — common law 可能不存在，但这个负结果同样会打掉领域里"统一 proxy"假设
- **工作量**: 6-8 person-weeks
- **最近工作**: TTSPM (Wang et al. 2025) — delta: 从 saturation bound 走向完整 rise-plateau-collapse law + 跨方法校准
- **He 得分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 5 = **17/20**
- **反模式标志**: 无
- **新颖性快查**: LIKELY NOVEL — 无直接匹配；AlphaOne 做 progress modulation 但不做跨方法统一
- **为何排名第一**: 如果成立，这将是该领域的统一理论框架，影响所有后续的预算分配方法设计。即使失败（各方法不可统一），负结果也直接推动领域理解。高风险高回报，且 skeleton 实验可在一周内完成。

---

### Rank 2: Beyond Saturation: Predicting the Collapse Boundary of Test-Time Compute (IDEA-01)
- **论点**: We show that 通过在截断推理轨迹上学习 token 级 hazard model，可以在准确率下降之前预测失效区间的起始点。
- **Gap**: G1 (失效区间精确刻画缺失)
- **核心机制**: 对同一题做长度 sweep，给每个 token block 打上"继续增益/持平/伤害"的区间删失标签，训练 survival/hazard model 预测 collapse onset。
- **非显然性**: "失效边界不可观测"——但截断反事实提供了密集局部标签，survival model 天然适合不完全观测。
- **贡献类型**: 新方法 + 新表述
- **风险**: MEDIUM — 技术路径明确，需要 dense truncation 数据
- **工作量**: 5-7 person-weeks
- **最近工作**: TTSPM (2025) — delta: TTSPM 只给饱和上界，本工作预测每个实例进入"主动退化区"的起点
- **He 得分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 4 = **16/20**
- **反模式标志**: 无
- **新颖性快查**: LIKELY NOVEL — 无直接匹配
- **为何排名第二**: 直接命中最高置信度的 Gap G1。如果 hazard model 的 AUROC 足够高，所有下游的早退和预算分配方法都可以直接利用这个预测器。

---

### Rank 3: A State-Space Theory of Overthinking in Language Models (IDEA-06)
- **论点**: We show that 熵尖峰、激活漂移和答案不稳定性是同一潜在动力学不稳定状态的可观测投影。
- **Gap**: G5 (过度思考内部机制理解停留在现象层面)
- **核心机制**: 把 entropy、hidden-state drift、neuron activation change、answer logit instability 当作多传感器观测，拟合低维 state-space model；检验 latent instability 是否比任何单一信号更早更稳地预测 collapse。
- **非显然性**: "这些信号来源完全不同，不可能统一"——但如果它们都在测同一个 dynamical instability，统一是可能的。
- **贡献类型**: 诊断 + 理论结果
- **风险**: HIGH — 统一机制可能根本不存在，但否证本身也有价值
- **工作量**: 7-10 person-weeks
- **最近工作**: NEAT (2026) — delta: 从单一 neuron-dynamics 升级到多信号潜变量动力学模型
- **He 得分**: 持久性 5 + 热情 3 + 应用 3 + 独特性 5 = **16/20**
- **反模式标志**: 无
- **新颖性快查**: LIKELY NOVEL — 无直接匹配；TECA 做累积熵但是单信号
- **为何排名第三**: 具有高度的理论深度，如果成功将重新定义过度思考的理解方式。与 IDEA-01 互补——后者预测 when，本工作解释 why。

---

### Rank 4: Recover, Don't Stop: Compression Resets for Overthinking Reasoners (IDEA-03)
- **论点**: We show that 部分失效区间轨迹可通过周期性压缩思维状态为最小充分摘要并重启来恢复。
- **Gap**: G3 (推理时早退与训练时控制的协同未探索) + G5
- **核心机制**: 检测到失效后做 reset：把当前链压缩成状态摘要（facts, equations, subgoals, candidate answer），然后从摘要继续推理。对比 continue-only / stop-only / reset。
- **非显然性**: "坏链条的摘要还是坏的"——但如果失效来自 context poisoning 和 distraction，lossy compression 反而删掉毒性上下文。
- **贡献类型**: 新方法 + 关键经验发现
- **风险**: HIGH — summary 可能把有用中间状态一起抹掉，但正反结果都可发
- **工作量**: 6-8 person-weeks
- **最近工作**: Manifold Steering (2025) — delta: 预防性缩短 vs 失效后恢复算子
- **He 得分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 4 = **16/20**
- **反模式标志**: 无（LightThinker/InftyThink 做压缩但目标是效率而非失效恢复，角度不同）
- **新颖性快查**: NEEDS DEEPER CHECK — LightThinker 和 InftyThink 做推理链压缩，但目标不同；"失效后 reset"角度新颖
- **为何排名第四**: 提出了全新的行动空间（不只是 stop/continue，还有 reset），如果 reset 确实能恢复准确率，将改变所有过度思考缓解方法的设计思路。

---

### Rank 5: Behavioral Prefix Probes for Black-Box Overthinking Control (IDEA-09)
- **论点**: We show that 有害额外推理可在黑盒 API 中仅通过截断输出、答案切换模式和延迟归一化 self-consistency 来检测。
- **Gap**: G7 (黑盒场景计算分配不足)
- **核心机制**: 对同一 prompt 设多个小 max_tokens 上限，收集 prefix answer、答案 flip、rationale 压缩率、延迟特征，训练黑盒分类器预测"更多 token 是否有害"。
- **非显然性**: "没有内部状态看不到 onset"——但 overthinking 从外部行为泄漏（answer oscillation、marginal agreement slowdown）。
- **贡献类型**: 新方法
- **风险**: MEDIUM — API 行为噪声大，但实验成本低
- **工作量**: 3-5 person-weeks
- **最近工作**: EAT (2025) — delta: 去掉 proxy model 和 post-</think> entropy，完全外部可观测
- **He 得分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 4 = **16/20**
- **反模式标志**: 无
- **新颖性快查**: LIKELY NOVEL — POT 是攻击方，EAT 用 proxy model；无需任何内部信息的方案未见
- **为何排名第五**: 极高的实用价值——所有 API 用户都面临这个问题。实验成本低，可快速验证。

---

### Rank 6: Negative Bids for Extra Thinking: Token Auctions at Inference Time (IDEA-11)
- **论点**: We show that 在固定服务预算下，当实例进入过度思考区间后可以出负价主动归还 token 时，系统级准确率提升。
- **Gap**: G2 (统一框架，服务视角)
- **核心机制**: 每个 query 在线估计"下一段 token 的边际效用"做 auction；失效区实例允许 negative bid，预算回收给其他 query。评估看固定总 token cap 下平均准确率和 tail latency。
- **非显然性**: "TTC 是单题内部问题"——但真实系统里 query 争共享预算，一个实例的过思考直接伤害其他实例。
- **贡献类型**: 新表述 + 系统方法
- **风险**: MEDIUM — 需要 marginal utility estimator，但即使粗糙也有系统收益
- **工作量**: 5-6 person-weeks
- **最近工作**: DRQA (2025) — delta: 训练期资源竞争 vs 推理期 auction + 负价机制
- **He 得分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 4 = **16/20**
- **反模式标志**: 无
- **新颖性快查**: LIKELY NOVEL — token auction 存在于生成(多Agent竞拍)，但用于计算分配+负价未见
- **为何排名第六**: 将过度思考问题提升到系统层面，为 LLM 服务商提供直接可用的调度策略。

---

## 其他存活 Idea (Rank 7-11)

### Rank 7: Counterfactual Continuation Tests (IDEA-02)
- **He 得分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 3 = **15/20**
- **新颖性**: LIKELY NOVEL
- **反模式标志**: 无
- **亮点**: LOW risk，3-4 周可完成，即插即用

### Rank 8: Budget Shapes Transfer Better Than Token Counts (IDEA-08)
- **He 得分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 3 = **15/20**
- **新颖性**: LIKELY NOVEL
- **反模式标志**: 无
- **亮点**: LOW risk，直接回应 G6

### Rank 9: Train Short, Stop Smarter (IDEA-04)
- **He 得分**: 持久性 4 + 热情 3 + 应用 4 + 独特性 3 = **14/20**
- **新颖性**: NEEDS DEEPER CHECK — L1、ALP 做训练时长度控制但不做在线 exit critic
- **反模式标志**: ⚠️ 轻度 "A+B stitching" 风险 — 本质是将训练时长度控制 + 推理时早退组合。需要清晰论证为何组合产生非平凡的协同效应，而非简单叠加。

### Rank 10: Depth or Width at the Brink (IDEA-05)
- **He 得分**: 持久性 4 + 热情 3 + 应用 4 + 独特性 3 = **14/20**
- **新颖性**: NEEDS DEEPER CHECK — ParaThinker/PaCoRe 探索并行推理，但作为固定策略而非触发式切换
- **反模式标志**: ⚠️ 轻度 "overly trendy" — parallel vs sequential reasoning 已有 5+ 篇论文，需差异化

### Rank 11: When Safety Looks Like Overthinking (IDEA-10)
- **He 得分**: 持久性 3 + 热情 3 + 应用 3 + 独特性 3 = **12/20**
- **新颖性**: NEEDS DEEPER CHECK — "Amplification Effects in Test-Time RL" (2603.15417) 有重叠
- **反模式标志**: ⚠️ 轻度 "overly niche" — 安全+过度思考交叉的受众较窄

---

## 已淘汰 Idea

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| — | 无 | — | 所有 11 个 idea 全部通过四轮过滤（所有 He 得分 ≥ 12/20） |

---

## 存活 Idea 风险分布
| 风险等级 | 数量 | Idea |
|----------|------|------|
| HIGH | 3 | IDEA-07, IDEA-06, IDEA-03 |
| MEDIUM | 5 | IDEA-01, IDEA-04, IDEA-05, IDEA-09, IDEA-11 |
| LOW | 3 | IDEA-02, IDEA-08, IDEA-10 |

---

## 建议下一步
1. 对 Top 6 中的前 2-3 个 idea 运行 `/idea-screen` 进行深度多维筛选
2. 对 #1 (Utility Curves) 运行 `/idea-refine` 进行迭代精炼
3. IDEA-07 和 IDEA-01 具有天然互补性（统一理论 + 实例级预测），可考虑合并为一篇论文

---

## 方法说明
- 头脑风暴模型: gpt-5.4 (xhigh reasoning effort) via Codex MCP
- 过滤流水线: 可行性 → 新颖性快查 → 影响力 → Prof. He 四维 (阈值 12/20) → 反模式检查
- 新颖性快查是快速检查（每个 idea 2-3 次搜索）；运行 `/idea-screen` 可进行深度新颖性验证
- Prof. He 得分为研究者无关评估（热情维度默认 3 分），如用户提供偏好信息可调整
