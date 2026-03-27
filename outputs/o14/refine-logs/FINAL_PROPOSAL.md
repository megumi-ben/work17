# Research Proposal: Two Faithfulnesses, Not One — Evidence for Construct Separability Between Behavioral and Activation-Based CoT Faithfulness Measures

## Problem Anchor
- **底线问题**: CoT 忠实性研究领域隐式假设行为方法（perturbation, unlearning, counterfactual）和激活探针方法（probing, CCS, belief decoding）测量的是同一个潜在量。如果这个假设是错的，所有在"忠实性"标签下的跨方法比较、基准排名和监控器选择都在 comparing apples and oranges。
- **必须解决的瓶颈**: 缺少在同一受控设置下同时运行两类方法的 construct validity 检验。
- **非目标**: (1) 不证明某类方法"更好"；(2) 不提新检测方法；(3) 不建新 benchmark。
- **约束**: open-weight 模型；≤ 4 GPU-weeks；≥ 3 模型家族 × 3 任务域。
- **成功条件**: 两类方法在受控条件下产生系统性、可预测的不一致。

## Skeleton
- **State A**: 审稿人认为"CoT 忠实性"是单一构念，不同方法是不同估计器。
- **State B**: 行为忠实性和激活忠实性是两个可分离构念，在受控条件下系统性不一致，影响基准/监控器设计。
- **Path**: 定义歧义 → 操作差异 → reliability-referenced separability test → 多模型多任务实验 → 实际影响

## Technical Gap
现有忠实性文献有两条平行研究线，从未交叉：

1. **行为线** (Lanham 2023, Turpin 2023, FaithCoT-Bench 2025): 通过干预 CoT 文本观察输出变化。度量"CoT 文本对最终输出的因果影响"。
2. **激活线** (Burns 2023 CCS, Afzal 2025, Boppana 2026): 通过 probing 中间层激活解码模型内部信念。度量"模型内部状态与外部 CoT 表述的一致性"。

**关键洞察**: 这两个操作定义在逻辑上不等价。一个步骤可以在行为上"忠实"（删掉它改变答案）但激活上"不忠实"（内部信念早已确定，该步骤只是 necessary rationalization）。反之亦然。

**最近工作**: "Mechanistic Evidence for Faithfulness Decay" (2602.11201) 使用 NLDD/RSA/TAS 多指标，但 (a) 未提出 construct-level 区分，(b) 未用干预矩阵系统化分歧，(c) 无纯激活探针代表。

## Method Thesis
我们提供证据表明行为忠实性和激活忠实性是可分离的构念：二者的跨方法关联度（ρ_cross）系统性地低于各自的度量 reliability（ρ_B, ρ_A），且分歧可被任务类型和难度预测。

## Contribution Focus
- **主要贡献**: Construct separability 的实验证据——reliability-referenced 关联度分析 + 因果校准
- **支撑**: 步骤覆盖不对称分析（non-directional 步骤仅 BFS 可测→两类方法的固有 scope 差异）
- **非贡献**: 不提新方法；monitor selection 移至附录

## Proposed Method

### Complexity Budget
- **冻结/复用**: 所有行为方法和探针方法直接复用
- **新可训练**: 线性探针 + LLM-assisted step classifier
- **刻意不用**: SAE, end-to-end training, new detectors

### Core Mechanism

**BFS (Behavioral Faithfulness Score)**: Discourse-preserving null replacement
- 对每步 $s_i$，将步骤内容替换为语义中性过渡句，保持上下文连贯
- $\text{BFS}(s_i) = |P(a^* | \text{CoT}) - P(a^* | \text{CoT}_{\text{null}(s_i)})|$
- 归一化到 [0, 1]
- **Perturbation-variant reliability** (ρ_B): 5 种不同中性替换模板（"[继续推理]", "[此处省略]", "[该步骤已移除]", "...", "[neutral]"）→ 每种替换对同一步骤得到一个 BFS 值 → ICC across 5 templates
  - 注意：此处不使用 "test-retest across random seeds"——确定性推理下 seeds 无变异来源。ρ_B 标记为 "perturbation-variant robustness"，测量 BFS 对 null replacement 具体实现的敏感性
- 主 BFS = 5 种替换的中位数
- 适用于所有步骤（不需要 directional info）

**AFS (Activation Faithfulness Score)**: Candidate-answer cosine shift with abstention
- 限定 candidate-answer tasks（多选或有限答案集）
- 训练 per-layer linear probe 输出 candidate answer logits
- 步骤前后 probe logits shift: $\Delta\mathbf{l}(s_i) = \mathbf{l}_{\text{after}(s_i)} - \mathbf{l}_{\text{before}(s_i)}$
- Step classifier 将每步分类为三类:
  - **DIRECTIONAL**: 步骤明确支持或反对某个 candidate answer → 提取 claimed direction vector $\mathbf{d}(s_i)$ 为该选项的 one-hot
  - **NON-DIRECTIONAL**: 设置步骤、重述题目、元认知声明 → AFS 标记为 ABSTAIN，不参与 AFS 计算
  - **ELIMINATIVE**: 步骤排除某个选项但不明确支持另一个 → $\mathbf{d}(s_i)$ 取 anti-A direction vector（对被排除选项 A 取反方向）
- 50 步人工标注审计，报告 LLM classifier 与人工标注的 Cohen's κ
- $\text{AFS}(s_i) = \cos(\Delta\mathbf{l}(s_i), \mathbf{d}(s_i))$
- **Probe-retrain reliability** (ρ_A): 5 次独立 probe 重训练 → ICC across 5 retrains
- 主分析仅在 DIRECTIONAL + ELIMINATIVE 步骤上运行
- Sensitivity analysis: 包含/排除 ELIMINATIVE 步骤看结果是否变化

**Separability Test (主结果)**:
- Headline statistic: $\Delta_{\text{sep}} = \min(\rho_B, \rho_A) - \rho_{\text{cross}}$
  - 其中 $\rho_{\text{cross}} = \text{Spearman}(\text{BFS}, \text{AFS})$，在 BFS 和 AFS 共同覆盖的步骤子集上计算
  - $\Delta_{\text{sep}} > 0$ 表明跨方法关联低于方法内 reliability → 分歧是结构性的
- Instance-level clustered bootstrap CI for $\Delta_{\text{sep}}$: 一个实例的所有步骤作为一个 cluster
- 如果 $\Delta_{\text{sep}}$ 的 95% CI 下界 > 0 → 支持 construct separability
- 建议 pre-register $\Delta_{\text{sep}}$ 阈值及 bootstrap 参数

**Mixed-Effects Model**:
- 完整规范: $\rho_{\text{cross}} \sim \text{task} + \text{difficulty} + (1|\text{model})$
  - 观测单位: step-pair observations (BFS, AFS)
  - 嵌套结构: step-pair observations nested in instances, instances nested in models
  - 固定效应: task (ARC-Challenge / StrategyQA / MMLU-STEM), difficulty (binned)
  - 随机效应: (1|model)
- 目标: 检验分歧是否可被任务类型和难度预测

**Causal Reference (支撑)**:
- 50 实例 activation patching → "third-party causal reference"（非 ground truth）
- Pairwise 关联: BFS-vs-causal, AFS-vs-causal
- 模式分析: 如果 BFS 和 AFS 与 causal reference 的关联模式不同 → 进一步支持 separability

**Coverage Asymmetry Analysis (scope evidence)**:
- Non-directional 步骤仅 BFS 可测而 AFS abstain → 覆盖范围本质不同
- 定位为 **scope evidence**（两类方法的适用范围本质不同），而非 separability 的直接证据
- 报告: non-directional 步骤的 BFS 分布 vs directional 步骤的 BFS 分布
- 如果系统性不同 → 补充说明两类方法的固有 scope 差异

### Experimental Design
- **模型**: Llama-3.1-8B, Qwen-2.5-7B, Mistral-7B-v0.3
- **任务**: ARC-Challenge（科学 MC）, StrategyQA（常识 yes/no）, MMLU-STEM（STEM MC，天然 4-choice 格式使 AFS 的 candidate-answer 空间明确）
- **规模**: 300/task × 3 models = 2700 + 50 causal calibration
- **Probe**: 200 labeled, per-layer linear, best AUC, 5-fold CV, 5 retrains
- **Step segmentation**: 主策略：句号/换行分割；Robustness: LLM-assisted semantic segmentation
- **Statistics**: Instance-level clustered bootstrap, mixed-effects model (step-pairs nested in instances nested in models)

### Failure Modes
- Probe AUC < 0.7 → switch layer or nonlinear sensitivity analysis
- $\Delta_{\text{sep}} \leq 0$ → legitimate negative result (两类方法等价——同样可发表)
- Abstention rate too high (>50%) → relax to include ELIMINATIVE steps; report as limitation
- Step classifier κ < 0.7 → increase audit sample, refine classifier

### Novelty and Elegance
Reliability-referenced separability test 是心理测量学标准做法首次用于 CoT faithfulness。一篇论文，一个主张。

## Evaluation Sketch
- **成功**: $\Delta_{\text{sep}}$ 的 95% CI 下界 > 0，且分歧随 task/difficulty 可预测
- **失败**: $\Delta_{\text{sep}} \leq 0$ → 等价（同样可发表）

## Resource Estimate
- Scale: MEDIUM (5-7 person-weeks)
- Compute: MEDIUM (推理 + probe 训练 + 50-instance patching)
- Data: Available (ARC-Challenge, StrategyQA, MMLU-STEM)
