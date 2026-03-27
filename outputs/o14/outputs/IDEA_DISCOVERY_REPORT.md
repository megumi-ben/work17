# Idea Discovery Report

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**日期**: 2026-03-18
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine
**运行时间**: 2026-03-18T14:30 → 16:40 (约 2 小时 10 分钟)

---

## Executive Summary

本次 pipeline 围绕"通过中间层激活探针检测 Chain-of-Thought 推理的忠实性"方向，经过四阶段系统化流程（27 篇文献调研、12 个 idea 生成、ICML 多维筛选、top-2 深度精炼），最终推荐 **IDEA-02: Two Faithfulnesses, Not One** 作为首选研究方案。该工作提出行为忠实性 (BFS) 和激活忠实性 (AFS) 是可分离的构念，通过 reliability-referenced construct separability test 验证这一假设，是第一个对 CoT 忠实性度量进行心理测量学级别 construct validity 检验的工作。经过 3 轮精炼，综合评分 6.2 → 7.6 → 8.3/10（REVISE），核心优势在于概念极度简洁（一个论断、一个统计量）、正负结果均可发表、且计算成本低（4-6 人周）。备选方案 **IDEA-04: Faithfulness Is Not a Direction** 评分 7.3/10，在 SAE feature 空间上构建稀疏二次读出与线性探针对比，揭示忠实性的表示结构。

**关键发现**: 在 Phase 2 中 He 评分最高的 IDEA-11 (18/20, Can Faithfulness Be Edited?) 在 Phase 3 因 venue 风险和可行性降至第 5；而 He 评分中等的 IDEA-02 (15/20) 凭借"高新颖性 + 高可行性 + 审稿人支持"的组合跃升至综合第 1——这体现了多维筛选对单一评分的矫正价值。

---

## Phase 1: 文献调研

**输入**: 研究方向关键词
**输出**: `outputs/LANDSCAPE.md`, `outputs/LANDSCAPE.json`
**规模**: 27 篇论文, 6 个主题, 8 个研究空白

### 主题概览

| 主题 | 论文数 | 状态 | 代表性工作 |
|------|--------|------|-----------|
| T1: CoT 忠实性度量方法 | 6 | active | Lanham et al. (NeurIPS 2023), Turpin et al. (NeurIPS 2023), FaithCoT-Bench |
| T2: 内部表示与忠实性探针 **[核心]** | 7 | active | Knowing Before Saying (P05, ACL 2025), Reasoning Theater (P06, 2026), CCS (P12, ICLR 2023) |
| T3: CoT 的机械可解释性 | 6 | active (快速发展) | Step-Level SAE (P14, 2026), SAE+Activation Patching (P07) |
| T4: 不忠实推理的安全影响 | 4 | active | Alignment Faking (P04), Monitoring Monitorability (P22) |
| T5: CoT 忠实性基准与评估 | 4 | emerging | FaithCoT-Bench (P09), C2-Faith (P23) |
| T6: 不忠实 CoT 的类型学与现象学 | 3 | active | Chain-of-Thought Reasoning In The Wild (P03) |

### 关键论文

- **P05 — Knowing Before Saying** (Afzal et al., ACL 2025 Findings): LLM 在生成第一个 CoT token 之前就在内部表示中编码了关键推理信息。Probing classifier 可在 CoT 完成前预测其成功。
- **P06 — Reasoning Theater** (Boppana et al., 2026): 在 DeepSeek-R1 671B 上比较 activation probing、early forced answering 和 CoT monitor，发现模型最终答案可从激活中被解码的时间远早于 monitor 检测时间，probe-guided early exit 可在 MMLU 上减少 80% 的 token。
- **P09 — FaithCoT-Bench** (2025): 首个 instance-level 忠实性基准，评估 11 种检测方法，但不含激活探针类方法。
- **P11 — LLMs Know More Than They Show** (Orgad et al., ICLR 2025): 内部表示编码的真实性信息远超外部输出，但编码是"多面的"——错误检测器难以跨数据集泛化。
- **P12 — CCS** (Burns et al., ICLR 2023): 从内部激活中无监督提取真实性方向的奠基性工作。

### 核心研究空白

| Gap | 描述 | 置信度 | 优先级 |
|-----|------|--------|--------|
| G1 | 探针可预测 CoT 成功但未用于检测不忠实性——truthfulness → faithfulness probing 迁移缺失 | HIGH | 最高 |
| G2 | 行为方法与激活探针方法从未在同一受控设置下系统比较 | HIGH | 高 |
| G3 | 步骤级忠实性诊断缺失——现有方法均为 trace-level | HIGH | 高 |
| G4 | SAE 特征分析尚未应用于忠实性分类 | MEDIUM | 中 |
| G5 | 忠实性探针跨域泛化能力未知 | MEDIUM | 中 |
| G6 | Probe-in-the-loop 训练信号尚无先例 | MEDIUM | 中 |
| G7 | 现有基准 (FaithCoT-Bench) 不含激活探针类方法 | HIGH | 中 |
| G8 | 闭源模型的忠实性监控缺乏可行方案 | MEDIUM | 低 |

---

## Phase 2: Idea 生成与初筛

**输入**: 8 个研究空白 + 27 篇论文景观
**输出**: `outputs/IDEAS_RAW.md`, `outputs/IDEAS_FILTERED.md`
**生成引擎**: GPT-5.4 (xhigh reasoning effort)
**生成数量**: 12 个 ideas
**筛选**: Prof. He 四维评分 (持久性 + 热情 + 应用 + 独特性), 阈值 12/20
**存活率**: 12/12 (100%, 最低分 13/20)

### 额外文献发现

在新颖性快检中发现 3 篇未包含在初始景观中的重要论文:

| 论文 | arXiv | 影响 |
|------|-------|------|
| The Hypocrisy Gap | 2602.02496 | SAE-based belief-explanation divergence metric，与 IDEA-01 高度重叠 |
| Mechanistic Evidence for Faithfulness Decay | 2602.11201 | 多指标忠实性分析框架 (NLDD, RSA, TAS)，与 IDEA-02 部分重叠 |
| FRIT: Faithful Reasoning by Intervention Training | 2509.13334 | 步骤级因果干预用于训练忠实推理，与 IDEA-03/06 部分重叠 |

### He 评分总表

| Rank | IDEA | 标题 | 持久性 | 热情 | 应用 | 独特性 | 总分 | 风险 | 新颖性状态 |
|:----:|:----:|------|:------:|:----:|:----:|:------:|:----:|:----:|:----------:|
| 1 | 11 | Can Faithfulness Be Edited? | 5 | 3 | 5 | 5 | **18** | HIGH | NEEDS DEEPER CHECK |
| 2 | 06 | Probe-Critic Fine-Tuning | 5 | 3 | 5 | 4 | **17** | HIGH | LIKELY NOVEL |
| 3 | 03 | Which Step Was Theater? | 4 | 3 | 5 | 4 | **16** | MEDIUM | LIKELY NOVEL |
| 4 | 07 | Premature Commitment | 4 | 3 | 5 | 4 | **16** | LOW | LIKELY NOVEL |
| 5 | 02 | Two Faithfulnesses, Not One | 5 | 3 | 3 | 4 | **15** | LOW | NEEDS DEEPER CHECK |
| 6 | 01 | Belief-Statement Gap Probes | 4 | 3 | 5 | 2 | **14** | MEDIUM | NEEDS DEEPER CHECK |
| 7 | 04 | Faithfulness Is Not a Direction | 4 | 3 | 4 | 3 | **14** | MEDIUM | LIKELY NOVEL |
| 8 | 05 | Universal Faithfulness Subspace | 4 | 3 | 4 | 3 | **14** | LOW | LIKELY NOVEL |
| 9 | 08 | Uncertainty Collapse | 4 | 3 | 4 | 3 | **14** | MEDIUM | LIKELY NOVEL |
| 10 | 09 | Where Does Unfaithfulness Enter? | 3 | 3 | 3 | 4 | **13** | MEDIUM | LIKELY NOVEL |
| 11 | 10 | FaithCoT-Probe Benchmark | 3 | 3 | 4 | 3 | **13** | LOW | LIKELY NOVEL |
| 12 | 12 | Distilling to Closed Models | 3 | 3 | 4 | 3 | **13** | HIGH | LIKELY NOVEL |

### 反模式警告

| IDEA | 反模式 | 说明 |
|------|--------|------|
| IDEA-01 | **Overly trendy** | The Hypocrisy Gap (arXiv:2602.02496) 已以高度相似的研究问题发表 |
| IDEA-03 | 轻微 A+B stitching | 步骤语义 + activation patching 拼接，但匹配机制本身新颖 |
| IDEA-08 | 概念重叠 | 与 IDEA-07 在"内部-外部不匹配"主题上有实质性重叠 |
| IDEA-10 | 轻微 Overly niche | Benchmark 论文在 ICML 投稿困难 |
| IDEA-12 | **Scale-dependent** | 依赖闭源模型 API 的 logprobs 可用性，平台政策变化有风险 |

---

## Phase 3: 多维筛选 (ICML)

**输入**: 12 个存活 ideas
**输出**: `outputs/SCREENING_REPORT.md`, `outputs/SCREENING_RANKED.md`
**筛选架构**:
- **Module A**: 新颖性交叉验证 (GPT-5.4, xhigh)
- **Module B**: ICML 3-reviewer + meta-review 模拟 (GPT-5.4, xhigh)
- **Module C**: 5 维战略适配评估 (持久性、应用前景、路线图、迭代准备度、执行独特性)
- **Composite 权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

### 排名总表

| 排名 | Idea | Novelty | Venue | Strategic | Feasibility | **Composite** | 决策 |
|:----:|------|:-------:|:-----:|:---------:|:-----------:|:-------------:|:----:|
| 1 | IDEA-02: Two Faithfulnesses, Not One | 8.0 | 6.7 | 7.2 | 9.0 | **7.6** | PROCEED |
| 2 | IDEA-04: Faithfulness Is Not a Direction | 7.5 | 6.7 | 6.6 | 6.0 | **6.7** | CAUTION |
| 3 | IDEA-05: Universal Faithfulness Subspace | 7.0 | 6.0 | 6.2 | 8.0 | **6.7** | CAUTION |
| 4 | IDEA-09: Where Does Unfaithfulness Enter? | 6.8 | 6.0 | 6.8 | 7.0 | **6.6** | CAUTION |
| 5 | IDEA-11: Can Faithfulness Be Edited? | 6.8 | 6.0 | 7.4 | 5.0 | **6.3** | CAUTION |
| 6 | IDEA-08: Uncertainty Collapse | 5.5 | 4.0 | 6.2 | 7.0 | **5.4** | CAUTION |
| 7 | IDEA-10: FaithCoT-Probe Benchmark | 3.5 | 5.3 | 5.4 | 7.0 | **5.2** | CAUTION |
| 8 | IDEA-07: Premature Commitment | 4.0 | 3.3 | 6.0 | 9.0 | **5.2** | CAUTION |
| 9 | IDEA-03: Which Step Was Theater? | 5.5 | 3.7 | 6.4 | 6.0 | **5.2** | CAUTION |
| 10 | IDEA-01: Belief-Statement Gap Probes | 4.5 | 3.3 | 6.2 | 8.0 | **5.1** | CAUTION |
| 11 | IDEA-06: Probe-Critic Fine-Tuning | 6.0 | 3.3 | 6.8 | 5.0 | **5.0** | CAUTION |
| 12 | IDEA-12: Distilling to Closed Models | 6.0 | 3.3 | 5.4 | 5.0 | **4.7** | ABANDON |

**决策分布**: PROCEED 1 | CAUTION 10 | ABANDON 1

**GPT-5.4 独立排名**: 02 > 04 ≈ 09 ≈ 05 > 11 （与综合排名高度一致）

### 排名显著变化分析

IDEA-02 从 He 评分第 5 (15/20) 跃升至综合排名第 1 (7.6)，原因：
1. **新颖性最高** (8.0/10): Construct validity 框架在 CoT faithfulness 文献中无先例，与 arXiv:2602.11201 仅约 30% 重叠
2. **审稿人模拟最优**: R3 给出 Accept——"重定义 faithfulness 的谈论方式"
3. **可行性最高** (9.0/10): 低计算需求，4-6 人周，所有方法有开源实现

IDEA-11 从 He 评分第 1 (18/20) 降至综合第 5 (6.3)，原因：
1. **可行性低** (5.0/10): 配对轨迹难找，steering 精细化困难，10-12 人周
2. **Venue 风险**: R2 给出 Weak Reject，faithfulness vs style disentanglement 是核心方法论争议

---

## Phase 4: Idea 精炼 (top 2)

**输入**: IDEA-02 (综合 7.6) + IDEA-04 (综合 6.7)
**精炼引擎**: GPT-5.4 (xhigh) 迭代评审 + Claude 修改提案
**最大轮次**: 3 (MAX_ROUNDS)
**阈值**: 9/10 (未达到，使用最佳版本)

### IDEA-02: Two Faithfulnesses, Not One — 推荐

**输出**: `refine-logs/FINAL_PROPOSAL.md`, `refine-logs/REFINEMENT_REPORT.md`

**问题**: CoT 忠实性研究隐式假设行为方法和激活探针方法测量同一潜在量，缺少 construct validity 检验。如果它们测量不同构念，现有所有跨方法比较、基准排名和监控器选择的前提都不成立。

**评分演化**:

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|:----:|:----------------:|:------------------:|:--------------------:|:-----------------:|:-----------:|:----------------:|:---------------:|:-------:|:-------:|
| 1 | 6 | 5 | 7 | 6 | 7 | 8 | 6 | **6.2** | REVISE |
| 2 | 8 | 7 | 8 | 8 | 7 | 6 | 8 | **7.6** | REVISE |
| 3 | 9 | 8 | 8 | 8 | 8 | 9 | 8 | **8.3** | REVISE |

**最终方法 (Round 3)**:
- **核心框架**: Reliability-referenced construct separability test
- **BFS (Behavioral Faithfulness Score)**: Discourse-preserving null replacement + perturbation-variant reliability (5 种替换模板的 ICC)
- **AFS (Activation Faithfulness Score)**: Candidate-answer cosine shift + abstention policy (3 类分类，处理 non-directional 步骤)
- **核心统计量**: Δ_sep = min(ρ_B, ρ_A) - ρ_cross + clustered bootstrap CI
- **因果参考**: 50-instance activation patching 子集作为 causal calibration
- **实验设计**: ARC-Challenge, StrategyQA, MMLU-STEM × 3 models (Llama / Qwen / Mistral 7-8B)

**关键方法演化**:
1. Round 1→2: 从 2×2 taxonomy + FII 升级为 reliability-referenced continuous correlation——根本性转变
2. Round 1→2: BFS 从 raw deletion 改为 discourse-preserving null replacement；AFS 从模糊 align 改为 candidate-answer cosine shift
3. Round 2→3: BFS reliability 从 random seeds（无意义）改为 perturbation-variant reliability
4. Round 2→3: Naive bootstrap 升级为 instance-level clustered bootstrap + mixed-effects 嵌套规范

**关键优势**:
- 概念极度简洁: 一个论断 ("两类忠实性测量不同构念") + 一个统计量 (Δ_sep)
- 心理测量学严谨: reliability-referenced test 是 construct validity 的标准方法
- 负面结果同等可发表: 若两类方法高度相关，则验证了领域假设
- 低计算需求: 4-6 人周，不需训练新模型

**关键风险**:
1. Δ_sep decision rule 需 pre-registration（bootstrap 参数和"显著"阈值）
2. ELIMINATIVE 步骤的 anti-A direction vector 映射需人工审计验证
3. Mixed-effects 嵌套结构可能在实际数据中变异不足

**漂移评估**: 三轮无 anchor drift，所有修改均在 construct validity 框架内。

---

### IDEA-04: Faithfulness Is Not a Direction — 备选

**输出**: `refine-logs/FINAL_PROPOSAL_IDEA04.md`, `refine-logs/REFINEMENT_REPORT_IDEA04.md`

**问题**: 线性探针隐含假设忠实性是线性可分方向，但忠实性可能是 feature interactions 编码的关系属性。若线性假设不成立，现有探针方法系统性地遗漏关键信号。

**评分演化**:

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|:----:|:----------------:|:------------------:|:--------------------:|:-----------------:|:-----------:|:----------------:|:---------------:|:-------:|:-------:|
| 1 | 6 | 6 | 6 | 8 | 7 | 6 | 6 | **6.4** | REVISE |
| 2 | 6 | 6 | 8 | 8 | 7 | 8 | 6 | **7.0** | REVISE |
| 3 | 6 | 7 | 8 | 8 | 7 | 8 | 7 | **7.3** | REVISE |

**最终方法 (Round 3)**:
- **核心对比**: L1-sparse quadratic logistic model on pretrained SAE features (Gemma Scope) vs linear probe, head-to-head
- **标签**: 纯行为方法——truncation test + multi-trace consistency (解决 probe-derived labels 循环性问题)
- **粒度**: Trace-level prediction (非 step-level)
- **控制**: Random interactions, diagonal-only, instance-level CV, 参数量匹配的 MLP baseline
- **Pre-registered**: Feature selection rule K ∈ {50, 100, 200}

**关键优势**:
- 对忠实性表示结构的基础性问题给出直接答案
- 干净的读出对比设计 + 强控制条件
- SAE 工具链成熟 (Gemma Scope)

**关键风险**:
1. **Problem Fidelity 瓶颈 (6/10)**: Truncation test + multi-trace consistency 度量的信号更接近 non-rationalization 而非广义 faithfulness，三轮未完全解决
2. 两种行为标签的 agreement 率未知，可能导致可用样本量缩减
3. Cross-task transfer 中线性探针本身表现差时，二次模型优势可能来自容量而非结构

**漂移评估**: 三轮无 anchor drift，标签方法经历两次重构 (null-replacement → probe-derived → behavioral) 但核心论点不变。

---

## 全部 12 Ideas 命运总表

| IDEA | 标题 | He Score | Composite | 最终阶段 | 状态 | 原因 |
|:----:|------|:--------:|:---------:|:--------:|:----:|------|
| 02 | Two Faithfulnesses, Not One | 15 | 7.6 | Phase 4 | **RECOMMENDED** | 精炼至 8.3/10，概念简洁，正负结果可发表 |
| 04 | Faithfulness Is Not a Direction | 14 | 6.7 | Phase 4 | **BACKUP** | 精炼至 7.3/10，表示结构基础问题，Problem Fidelity 瓶颈 |
| 05 | Universal Faithfulness Subspace | 14 | 6.7 | Phase 3 | CAUTION | 稳健但执行独特性不足 (4/10)，跨域泛化测试范式成熟 |
| 09 | Where Does Unfaithfulness Enter? | 13 | 6.6 | Phase 3 | CAUTION | 机制诊断价值高，但 preplanned vs decoder-stage 区分可能仅是 cartography |
| 11 | Can Faithfulness Be Edited? | 18 | 6.3 | Phase 3 | CAUTION | He 最高但 venue 风险 (R2 Weak Reject) + steering disentanglement 困难 + 可行性低 (5.0) |
| 08 | Uncertainty Collapse | 14 | 5.4 | Phase 3 | CAUTION | 与 IDEA-07 概念重叠，entropy trajectory vs top-1 增量需证明 |
| 10 | FaithCoT-Probe Benchmark | 13 | 5.2 | Phase 3 | CAUTION | Benchmark 新颖性弱 (3.5/10)，与 FaithCoT-Bench/REVEAL/C2-Faith 重叠约 85% |
| 07 | Premature Commitment | 16 | 5.2 | Phase 3 | CAUTION | 新颖性低 (4.0/10)，与 Reasoning Theater 重叠约 80%，偏现象学 |
| 03 | Which Step Was Theater? | 16 | 5.2 | Phase 3 | CAUTION | 与 Reasoning Theater / FRIT 重叠约 70%，步骤切分噪声为核心风险 |
| 01 | Belief-Statement Gap Probes | 14 | 5.1 | Phase 3 | CAUTION | 与 The Hypocrisy Gap (arXiv:2602.02496) 重叠约 75%，独特性最低 (2/5) |
| 06 | Probe-Critic Fine-Tuning | 17 | 5.0 | Phase 3 | CAUTION | Goodhart / probe gaming 风险，venue 三位审稿人均 Weak Reject |
| 12 | Distilling to Closed Models | 13 | 4.7 | Phase 3 | ABANDON | 科学识别性弱，闭源 API 政策依赖，scale-dependent 反模式 |

---

## 关键洞察与反思

### 多维筛选的矫正效应

He 评分（基于持久性、热情、应用、独特性）偏重 idea 的内在品质和原创度，而不考虑 venue 适配和实际竞争态势。引入 ICML 审稿人模拟和新颖性交叉验证后，排名发生了显著重排:
- IDEA-11 (He 第 1) → 综合第 5: 高风险/高回报的 steering 实验在 ICML 审稿中被视为"概念验证不足"
- IDEA-06 (He 第 2) → 综合第 11: Probe-as-training-critic 范式虽新颖，但审稿人对 probe gaming 和训练稳定性的担忧压低了 venue 分
- IDEA-02 (He 第 5) → 综合第 1: Construct validity 框架的新颖性来自概念而非技术，降低了实验风险

### 精炼过程的核心教训

1. **操作定义的精确性决定方法得分**: IDEA-02 的最大跃升 (6.2 → 7.6) 来自将 BFS/AFS 从模糊描述精确到可复现操作定义
2. **标签循环性是隐蔽陷阱**: IDEA-04 在 Round 2 被发现 probe-derived labels 造成循环（用探针标签训练探针），改为纯行为标签后方法论才站稳
3. **概念降级比功能膨胀更有价值**: IDEA-02 的 monitor selection experiment 从核心贡献降为附录，反而使论文更聚焦、更强

### 领域态势判断

CoT 忠实性检测领域在 2025-2026 年进入快速分化期:
- **行为方法线** (Lanham → Turpin → Arcuschin → FaithCoT-Bench) 已成熟，但本质是黑箱
- **激活探针线** (CCS → Knowing Before Saying → Reasoning Theater) 在快速发展，但尚未专门针对"不忠实性"设计探针
- **交汇点**——"利用内部激活检测 CoT 不忠实性"——是明确的 next frontier
- 2026 年初已出现 The Hypocrisy Gap、Faithfulness Decay 等直接竞争者，窗口正在缩小

---

## 下一步建议

1. **立即启动 IDEA-02 实验**: Pre-register Δ_sep 阈值和 clustered bootstrap 参数；先在 Llama-3.1-8B + ARC-Challenge 上跑 pilot study 验证 BFS/AFS 的 within-method reliability
2. **IDEA-04 作为并行 B 计划**: 若资源允许，在 Gemma-2-9B + Gemma Scope 上跑 IDEA-04 pilot，验证 truncation test 与 multi-trace consistency 的 label agreement 率
3. **差异化准备**: 在论文 Related Work 中明确与 Faithfulness Decay (arXiv:2602.11201) 的技术差异（他们有多指标但无 intervention matrix，无 reliability-referenced test）
4. **合并建议**: IDEA-07 + IDEA-08 可合并为辅助分析（stabilization time 为简单信号，entropy trajectory 为丰富分析），嵌入 IDEA-02 的讨论章节
5. **高风险储备**: IDEA-11 (Can Faithfulness Be Edited?) 作为长期方向保留——若 IDEA-02 证实两类忠实性可分离，steering 实验的设计空间将大幅清晰化

---

## 所有输出文件

### 文献调研
- `outputs/LANDSCAPE.md` — 研究景观图 (27 篇论文, 6 主题, 8 gaps)
- `outputs/LANDSCAPE.json` — 结构化景观数据

### Idea 生成与筛选
- `outputs/IDEAS_RAW.md` — 全部 12 个生成 ideas (GPT-5.4 原始输出)
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas (He 评分 + 反模式检查 + 新颖性状态)

### 多维筛选
- `outputs/SCREENING_REPORT.md` — 详细筛选报告 (Module A/B/C 逐项分析)
- `outputs/SCREENING_RANKED.md` — 综合排名结果

### IDEA-02 精炼
- `refine-logs/FINAL_PROPOSAL.md` — 最终提案 (8.3/10)
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 评审总结
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 评分演化
- `refine-logs/round-0-initial-proposal.md` — Round 0 初始提案
- `refine-logs/round-1-review.md` — Round 1 评审
- `refine-logs/round-1-refinement.md` — Round 1 修改
- `refine-logs/round-2-review.md` — Round 2 评审
- `refine-logs/round-2-refinement.md` — Round 2 修改

### IDEA-04 精炼
- `refine-logs/FINAL_PROPOSAL_IDEA04.md` — 最终提案 (7.3/10)
- `refine-logs/REFINEMENT_REPORT_IDEA04.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY_IDEA04.md` — 评审总结
- `refine-logs/skeleton-idea04.md` — 逻辑骨架
- `refine-logs/score-history-idea04.md` — 评分演化
- `refine-logs/round-0-initial-proposal-idea04.md` — Round 0 初始提案

### Pipeline 状态
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态数据
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
