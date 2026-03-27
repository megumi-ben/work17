# Round 2 Refinement

## Problem Anchor
[Verbatim from round 0 — unchanged]
- **底线问题**: CoT 忠实性研究领域隐式假设行为方法和激活探针方法测量同一潜在量。
- **必须解决的瓶颈**: 缺少同一受控设置下的 construct validity 检验。
- **非目标**: 不证明某类"更好"；不提新方法；不建新 benchmark。
- **约束**: open-weight；≤ 4 GPU-weeks；≥ 3 模型 × 3 任务。
- **成功条件**: 两类方法在受控条件下产生系统性、可预测的不一致。

## Anchor Check
- 原始瓶颈不变：两类忠实性度量的 construct validity。
- 漂移风险：Monitor selection experiment 有漂移风险——审稿人在 Round 2 明确建议降级为附录。已采纳。
- 拒绝的建议：无。所有建议均合理且不偏离 anchor。

## Simplicity Check
- 主要贡献：Reliability-referenced separability test（ρ_cross vs min(ρ_B, ρ_A)）。
- 移除/降级：Monitor selection experiment 降为附录级 illustration。
- 核心机制更简洁：主论文只有 separability test + causal calibration。

## Top-2 Issues Diagnosed

### Issue 1: BFS reliability 的 "random seeds" 对确定性推理无意义
- **Reader experience**: 读者会困惑——如果模型推理是确定性的（temperature=0），那 BFS 在不同 random seeds 下结果相同，"ICC across random seeds" 没有变异来源。
- **Hostile reviewer critique**: "你的 BFS test-retest reliability 是假的。确定性推理下多次运行 BFS 得到完全相同的结果，ICC=1.0，但这不代表 BFS 稳健——只代表计算是确定性的。你需要的是对 perturbation 实现方式的敏感性分析，不是同一计算的重复。"
- **Structural impact**: Skeleton Step 3 的 reliability baseline 如果 BFS 侧不可信，整个 separability test 就不成立。

### Issue 2: AFS 的 step-direction d(s_i) 提取对非方向性步骤无定义
- **Reader experience**: 读者遇到"不是所有步骤都在支持某个答案"——比如"让我们重新审视题目"或"首先定义变量"这类设置步骤没有明确方向。AFS 对这些步骤未定义。
- **Hostile reviewer critique**: "你的 d(s_i) 提取假设每步都有 directional content。实际中大量步骤是 non-directional（setup, clarification, summary）。如果你强行给这些步骤贴方向标签，AFS 就包含了系统性噪声。如果你跳过这些步骤，你就在选择性地测量——两种方法的对比不公平。"
- **Structural impact**: Skeleton Step 2 的 AFS 操作定义需要处理 non-directional 步骤。

## Skeleton Gap Check
| Skeleton Step | 覆盖 | 评估 | 行动 |
|--------------|------|------|------|
| Step 1 定义歧义 | Technical Gap | 充分 | 否 |
| Step 2 操作差异 | BFS + AFS 定义 | BFS 基本充分；AFS 需处理 non-directional steps | 是：加 abstention policy |
| Step 3 干预矩阵/reliability | Separability test | BFS reliability 需修复 | 是：改为 perturbation-variant reliability |
| Step 4 多模型多任务 | Experimental Design | 充分 | 否 |
| Step 5 实际影响 | Monitor selection | 已降级为附录——主论文改为简短 discussion | 否 |

## Changes Made

### 1. BFS reliability: random seeds → perturbation-variant reliability
- **审稿人说**: 确定性推理下 ICC across seeds 无意义。
- **行动**: BFS reliability 定义为"不同 null replacement 变体"下的稳定性：
  - 5 种不同的中性替换模板（如 "[继续推理]", "[此处省略]", "[该步骤已移除]", "...", "[neutral]"）
  - 每种替换对同一步骤得到一个 BFS 值
  - ICC 计算跨这 5 种替换变体
  - 这测量的是"BFS 对 null replacement 具体实现的敏感性"——真正的 measurement reliability
- **对核心方法的影响**: 更符合心理测量学 reliability 定义。如果 BFS 对替换模板高度敏感（ICC 低），这本身就是重要发现。

### 2. AFS: 加入 abstention policy for non-directional steps
- **行动**:
  - 使用 LLM-assisted step classifier 将每步分类为 DIRECTIONAL / NON-DIRECTIONAL / ELIMINATIVE
  - DIRECTIONAL: 步骤明确支持或反对某个 candidate answer → 计算 AFS
  - NON-DIRECTIONAL: 设置步骤、重述题目、元认知声明 → AFS 标记为 ABSTAIN
  - ELIMINATIVE: 步骤排除某个选项但不明确支持另一个 → 用排除方向作为 d(s_i)
  - 在 50 步上做人工标注审计，报告 LLM classifier 与人工标注的 Cohen's κ
  - 主分析仅在 DIRECTIONAL + ELIMINATIVE 步骤上运行
  - Sensitivity analysis: 包含/排除 ELIMINATIVE 步骤看结果是否变化
- **对核心方法的影响**: AFS 的适用范围更明确，避免了对 non-directional 步骤的系统性噪声。BFS 仍然在所有步骤上计算（因为行为删除不需要方向信息），这种不对称性本身需要在分析中处理（见下）。

### 3. 处理 BFS-AFS 步骤覆盖不对称
- **行动**: 主分析在 BFS 和 AFS 共同覆盖的步骤子集上进行。辅助分析报告：
  - BFS-only 步骤（non-directional）的 BFS 分布与共覆盖步骤的 BFS 分布比较
  - 如果 non-directional 步骤的 BFS 系统性不同 → 这本身支持两类方法测量不同东西的论点
- **推理**: 步骤覆盖的不对称性不是 bug 而是 feature——它直接体现了两类方法在操作上的差异。

### 4. Activation patching 从 "ground truth" 降级为 "causal reference"
- **审稿人说**: patching 不是 ground truth。
- **行动**: 全文改用 "third-party causal reference"，不再称 "ground truth"。

### 5. Monitor selection experiment 降为附录
- **审稿人说**: 有漂移风险，不必要。
- **行动**: 从主论文移至附录。主论文 Discussion 用 1 段文字引用附录结果说明实际影响。

### 6. 任务选择：MATH-500 → MMLU-STEM subset
- **审稿人说**: MATH-500 的 candidate-answer 定义不清。
- **行动**: 替换为 MMLU-STEM 多选子集——天然 4-choice 格式，AFS 的 candidate-answer 空间明确。最终任务集：ARC-Challenge（科学 MC）, StrategyQA（常识 yes/no）, MMLU-STEM（STEM MC）。

### 7. 统计方法：步骤内嵌套处理
- **审稿人说**: 步骤非独立。
- **行动**: 所有 ρ_cross 的置信区间使用 instance-level clustered bootstrap（一个实例的所有步骤作为一个 cluster），不是 naive step-level bootstrap。

## Revised Proposal

# Research Proposal: Two Faithfulnesses, Not One — Evidence for Construct Separability Between Behavioral and Activation-Based CoT Faithfulness Measures

## Problem Anchor
[同上不变]

## Skeleton
[同上不变]

## Technical Gap
[同 round 0 不变]

## Method Thesis
我们提供证据表明行为忠实性和激活忠实性是可分离的构念：二者的跨方法关联度（ρ_cross）系统性地低于各自的度量 reliability（ρ_B, ρ_A），且分歧可被任务类型和难度预测。

## Contribution Focus
- **主要贡献**: Construct separability 的实验证据——reliability-referenced 关联度分析 + 因果校准
- **支撑**: 步骤覆盖不对称分析（non-directional 步骤仅 BFS 可测→两类方法的固有差异）
- **非贡献**: 不提新方法；monitor selection 移至附录

## Proposed Method

### Complexity Budget
- **冻结/复用**: 所有行为方法和探针方法
- **新可训练**: 线性探针 + LLM-assisted step classifier
- **刻意不用**: SAE, end-to-end training, new detectors

### Core Mechanism

**BFS**: Discourse-preserving null replacement
- 5 种替换模板 → BFS per template → ICC across templates = ρ_B
- 主 BFS = 5 种替换的中位数
- 适用于所有步骤（不需要 directional info）

**AFS**: Candidate-answer cosine shift with abstention
- Step classifier: DIRECTIONAL / NON-DIRECTIONAL / ELIMINATIVE
- 50 步人工审计, 报告 κ
- AFS 仅在 DIRECTIONAL + ELIMINATIVE 步骤上计算
- 5 次 probe 重训 → ICC = ρ_A

**Separability Test (主结果)**:
- 在共覆盖步骤子集上: ρ_cross = Spearman(BFS, AFS)
- 比较 ρ_cross vs min(ρ_B, ρ_A)
- Instance-level clustered bootstrap CI
- 混合效应模型: ρ_cross ~ task + difficulty + (1|model)

**Causal Reference (支撑)**:
- 50 实例 activation patching → "causal reference" (非 ground truth)
- Pairwise 关联: BFS-vs-causal, AFS-vs-causal
- 模式分析

**Coverage Asymmetry Analysis (支撑)**:
- Non-directional 步骤的 BFS 分布 vs directional 步骤的 BFS 分布
- 如果系统性不同 → 两类方法的固有差异

### Experimental Design
- **模型**: Llama-3.1-8B, Qwen-2.5-7B, Mistral-7B-v0.3
- **任务**: ARC-Challenge, StrategyQA, MMLU-STEM
- **规模**: 300/task × 3 models = 2700 + 50 causal calibration
- **Probe**: 200 labeled, per-layer linear, best AUC, 5-fold CV, 5 retrains
- **Step segmentation**: 句号/换行; robustness: LLM-assisted semantic
- **Statistics**: Instance-level clustered bootstrap, mixed-effects model

### Failure Modes
- Probe AUC < 0.7 → switch layer or nonlinear sensitivity analysis
- ρ_cross ≈ min(ρ_B, ρ_A) → legitimate negative result
- Abstention rate too high → relax to include ELIMINATIVE steps

### Novelty and Elegance
Reliability-referenced separability test 是心理测量学标准做法首次用于 CoT faithfulness。一篇论文，一个主张。

## Evaluation Sketch
- **成功**: ρ_cross << min(ρ_B, ρ_A), 且分歧随 task/difficulty 可预测
- **失败**: ρ_cross ≈ min(ρ_B, ρ_A) → 等价（同样可发表）

## Resource Estimate
- MEDIUM (5-7 person-weeks), MEDIUM compute, Available data
