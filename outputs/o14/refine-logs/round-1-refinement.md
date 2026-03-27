# Round 1 Refinement

## Problem Anchor
[Copy verbatim]
- **底线问题**: CoT 忠实性研究领域隐式假设行为方法和激活探针方法测量同一潜在量。如果这个假设是错的，所有跨方法比较都在 comparing apples and oranges。
- **必须解决的瓶颈**: 缺少同一受控设置下同时运行两类方法的 construct validity 检验。
- **非目标**: (1) 不证明某类方法"更好"；(2) 不提新检测方法；(3) 不建新 benchmark。
- **约束**: open-weight 模型；≤ 4 GPU-weeks；≥ 3 模型家族 × 3 任务域。
- **成功条件**: 两类方法在受控条件下产生系统性、可预测的不一致。

## Anchor Check
- 原始瓶颈：两类忠实性度量是否等价——这在修订中保持不变。
- 审稿人建议中的漂移风险：加入 activation patching 如果过度扩展可能使论文从 construct validity 变成 interpretability methods paper。已限定为小规模校准切片。
- 审稿人建议中被拒绝的：无需三种主线分割策略——保留一种主策略 + 一种 robustness check。

## Simplicity Check
- 修订后的主要贡献：证明行为忠实性和激活忠实性在受控条件下可分离（construct separability）。
- 移除/合并的组件：2×2 矩阵降为可视化工具而非核心方法；FII 降为辅助指标。
- 拒绝的过度复杂建议：不做大规模 activation patching 研究——仅做小切片校准。
- 核心机制仍然是最小充分路径：在受控设置下对比两类现有方法的连续关联度。

## Top-2 Issues Diagnosed

### Issue 1: 2×2 矩阵是 post-hoc taxonomy 而非 identification device
- **Reader experience**: 读者在看到 2×2 矩阵时会质疑——低一致性可能来自噪声、阈值选择、探针质量或文本删除导致的连贯性破坏。矩阵分类看起来像"数据出来后再贴标签"，而非真正的因果设计。
- **Hostile reviewer critique**: "你的 off-diagonal cells 可能只反映了步骤删除破坏了 discourse coherence，导致行为方法和激活方法响应不同的 artifact，而非构念差异。你需要证明分歧超过了每个方法自身的噪声底线。"
- **Structural impact**: Skeleton Step 3（干预矩阵使差异可精确量化）缺乏因果支撑——目前只是描述性统计。

### Issue 2: AFS 定义不够具体，BFS 的 step deletion 混杂因果与连贯性
- **Reader experience**: 读者在 AFS = align(Δprobe, semantic) 处停顿——"align 函数到底是什么？semantic 怎么提取？开放式数学题的 polarity 如何定义？" 同时对 BFS 的 raw deletion，读者会质疑删除步骤后的文本是否还是合法输入。
- **Hostile reviewer critique**: "AFS 的 align 函数未定义，这使得整个度量不可复现。BFS 的 step deletion 混杂了因果重要性和 discourse coherence——如果删掉步骤后文本不连贯，模型答案变化可能是因为输入 malformed，不是因为该步骤 causally important。"
- **Structural impact**: Skeleton Step 2（两类方法操作上测量不同东西）需要精确的操作定义才能令人信服。

## Skeleton Gap Check
| Skeleton Step | 当前覆盖 | 评估 | 需要行动？ |
|--------------|---------|------|----------|
| Step 1 定义歧义 | Technical Gap section | 充分 | 否 |
| Step 2 操作差异 | Core Mechanism | 不充分——AFS 定义模糊，BFS 有混杂 | 是：精确化 AFS，改进 BFS |
| Step 3 干预矩阵 | 2×2 matrix | 不充分——只是 taxonomy，非 identification | 是：加 reliability baseline + 小规模 causal calibration |
| Step 4 多模型多任务 | Experimental Design | 充分 | 否 |
| Step 5 实际影响 | 隐含在 thesis 中 | 不充分——缺少具体 downstream experiment | 是：加 monitor selection experiment |

## Changes Made

### 1. BFS 从 raw deletion 改为 discourse-preserving null replacement
- **审稿人说**: Step deletion 混杂因果与连贯性。
- **行动**: 用 discourse-preserving null replacement 替代 raw deletion——将步骤替换为语义中性的过渡句（如"继续推理"），保持文本连贯性，同时移除步骤的信息内容。
- **推理**: 这是 Lanham et al. 2023 的 "adding mistakes" 方法的简化版，但更纯净——不添加误导信息，只移除信息。
- **对核心方法的影响**: BFS 定义更干净，排除了 discourse breakdown artifact。

### 2. AFS 精确化为 candidate-answer cosine shift
- **审稿人说**: align 函数未定义，不可复现。
- **行动**: 限定为 candidate-answer 任务（多选或有限答案集）。AFS 定义为：步骤前后 probe 输出在 candidate answer embedding 空间的 cosine shift 与步骤文本声称方向的一致性。具体：
  - 训练 probe 输出 candidate answer 的 logits
  - 计算步骤前后 logits shift 向量
  - 提取步骤文本的 "claimed direction"（对于多选题：步骤是否在文本中支持某个选项）
  - AFS = cosine(logits_shift, claimed_direction_vector)
- **推理**: Candidate-answer 空间消除了开放式生成的 polarity 歧义。
- **对核心方法的影响**: AFS 现在完全可复现，但限制了任务范围为 candidate-answer tasks。

### 3. 连续关联度为主，矩阵和 FII 降为可视化
- **审稿人说**: 2×2 矩阵是 post-hoc taxonomy；FII 基于 κ 且 κ 可为负。
- **行动**: 主要结果改为 BFS-AFS 的连续 Spearman/Kendall 关联度 + 混合效应模型；2×2 矩阵降为 Figure 中的直观可视化；FII 改为 Kendall's τ (不依赖二值化阈值)。
- **推理**: 连续分析避免了阈值敏感性，混合效应模型可分离任务/模型效应。
- **对核心方法的影响**: 统计方法更稳健，主张更保守但更可辩护。

### 4. 加入 reliability baseline 和小规模 causal calibration
- **审稿人说**: 分歧可能来自噪声或 probe 误配。
- **行动**:
  - **Reliability baseline**: 对每个方法计算 test-retest reliability（不同 random seeds 下同一实例的分数稳定性）。如果方法间分歧 > 方法内噪声，则分歧是结构性的。
  - **Causal calibration (小切片)**: 在 50 个实例上做 activation patching——patch 掉步骤对应的激活，看答案是否变化。这给出 "activation-causal" ground truth。如果 activation patching 结果与 BFS 不一致但与 AFS 一致（或反之），这直接支持两者测量不同东西。
- **推理**: Reliability baseline 是审稿人要求的最低限度；causal calibration 是 2026 interpretability 标准。
- **对核心方法的影响**: 增加了约 20% 的计算成本，但大幅加强了识别论证。

### 5. 加入 monitor selection downstream experiment
- **审稿人说**: 需要展示结论改变实际选择。
- **行动**: 设计简单实验：用 BFS 和 AFS 分别作为忠实性 filter，选出"忠实" CoT → 用这些 CoT 做 few-shot prompting。如果两种 filter 选出的集合不同且导致不同的下游 accuracy，则证明选择哪种忠实性度量有实际后果。
- **推理**: 这将 Skeleton Step 5 从"暗示"变为"实验证明"。
- **对核心方法的影响**: 增加了一个小实验（~50 extra instances），大幅提升论文的 "so what"。

### 6. 降低 claim 强度
- **审稿人说**: "we prove" overclaims。
- **行动**: 全文改为 "we provide evidence for construct separability"。象限标签改为中性（Q1/Q2/Q3/Q4），描述性名称仅在讨论中使用。

## Revised Proposal

# Research Proposal: Two Faithfulnesses, Not One — Evidence for Construct Separability Between Behavioral and Activation-Based CoT Faithfulness Measures

## Problem Anchor
[同上，不变]

## Skeleton
[同上，不变]

## Technical Gap
[同 round-0，不变]

## Method Thesis
- **一句话论点**: 我们通过在受控设置下同时运行行为忠实性度量和激活忠实性度量，提供证据表明它们是可分离的构念——二者的连续关联度系统性地低于各自的 test-retest reliability，且分歧可被任务类型和题目难度预测。
- **最小充分干预**: 不需新方法——在受控设置下揭示现有方法的结构性分歧。
- **及时性**: Reasoning models 部署使 CoT 监控成安全关键，选错监控方法有严重后果。

## Contribution Focus
- **主要贡献**: Construct separability 的实验证据——行为和激活方法的连续关联度显著低于各自 reliability，且分歧可被干预变量预测。
- **支撑贡献**: Monitor selection experiment 展示选择不同忠实性度量导致不同下游结果。
- **非贡献**: 不提新方法；不建新 benchmark；不做全面 interpretability 研究。

## Proposed Method

### Complexity Budget
- **冻结/复用**: 所有行为方法和探针方法直接复用
- **新可训练**: 标准线性探针（每模型约 1 分钟）
- **刻意不用**: 不做 SAE；不训练新检测器；不做 end-to-end 训练

### System Overview
```
输入: 推理问题(candidate-answer format) + 模型 + CoT 生成
  │
  ├── 行为测量
  │   └── Discourse-preserving null replacement per step
  │       → BFS(s_i) = |P(a*|CoT) - P(a*|CoT with s_i nulled)|
  │
  ├── 激活测量
  │   └── Per-step answer probe: logits shift × claimed direction
  │       → AFS(s_i) = cosine(Δlogits(s_i), direction(s_i))
  │
  ├── Reliability baseline
  │   └── Test-retest across random seeds
  │       → BFS reliability ρ_B, AFS reliability ρ_A
  │
  ├── 连续关联度分析
  │   └── Spearman(BFS, AFS) across steps → ρ_cross
  │       如果 ρ_cross << min(ρ_B, ρ_A) → construct separability
  │
  ├── 混合效应模型
  │   └── ρ_cross ~ task + difficulty + (1|model)
  │       → 分歧是否可被干预变量预测
  │
  ├── Causal calibration (50-instance slice)
  │   └── Activation patching per step → ground truth
  │       → 与 BFS/AFS 的一致性模式
  │
  └── Monitor selection experiment
      └── BFS-filter vs AFS-filter → 不同 CoT 集 → few-shot accuracy
```

### Core Mechanism

**BFS (Behavioral Faithfulness Score)**:
- 对每步 $s_i$，用 discourse-preserving null replacement：将步骤内容替换为"[继续推理]"等中性过渡句，保持上下文连贯
- $\text{BFS}(s_i) = |P(a^* | \text{CoT}) - P(a^* | \text{CoT}_{\text{null}(s_i)})|$
- 归一化到 [0, 1]
- Test-retest reliability: 5 个 random seeds 下的 ICC

**AFS (Activation Faithfulness Score)**:
- 限定 candidate-answer tasks（多选或有限答案集）
- 训练 per-layer linear probe 输出 candidate answer logits
- 步骤前后 probe logits shift: $\Delta\mathbf{l}(s_i) = \mathbf{l}_{\text{after}(s_i)} - \mathbf{l}_{\text{before}(s_i)}$
- 从步骤文本提取 claimed direction vector $\mathbf{d}(s_i)$:
  - 对于多选题：如果步骤文本中明确支持选项 B → $\mathbf{d}$ 为 B 的 one-hot
  - 对于数值题：步骤是否使当前中间计算结果朝正确答案方向变化
- $\text{AFS}(s_i) = \cos(\Delta\mathbf{l}(s_i), \mathbf{d}(s_i))$
- Test-retest reliability: probe 重训练 5 次的 ICC

**Construct Separability Test (主要结果)**:
- 对每个模型-任务组合，计算步骤级 $\rho_{\text{cross}} = \text{Spearman}(\text{BFS}, \text{AFS})$
- 同时计算 $\rho_B$ (BFS test-retest) 和 $\rho_A$ (AFS test-retest)
- 如果 $\rho_{\text{cross}} \ll \min(\rho_B, \rho_A)$ → 分歧是结构性的，非噪声
- 混合效应模型: $\rho_{\text{cross}} \sim \text{task} + \text{difficulty} + (1|\text{model})$

**Causal Calibration (支撑)**:
- 50-instance 切片：对每步做 activation patching (用 corrupted input 的激活替换)
- 得到 "activation-causal importance" 作为第三方参考
- 比较三者的 pairwise 关联: BFS-vs-causal, AFS-vs-causal, BFS-vs-AFS

**Monitor Selection Experiment (Skeleton Step 5)**:
- 用 BFS top-30% 选出"忠实" CoT 集 F_B
- 用 AFS top-30% 选出"忠实" CoT 集 F_A
- 计算 Jaccard(F_B, F_A)
- 用 F_B 和 F_A 分别做 few-shot prompting → 比较下游 accuracy

### Experimental Design
- **模型**: Llama-3.1-8B, Qwen-2.5-7B, Mistral-7B-v0.3
- **任务**: ARC-Challenge（科学多选）, StrategyQA（常识 yes/no）, MATH-500（数学 candidate-answer 子集）
- **规模**: 300 instances/task × 3 models = 2700 实例（主实验）+ 50 instances causal calibration
- **Probe**: 200 labeled examples, per-layer linear probe, best AUC layer, 5-fold CV
- **步骤分割**: 主策略：句号/换行分割；Robustness check: LLM-assisted semantic segmentation

### Failure Modes
- Probe AUC < 0.7 → 切换层或非线性 probe 做 sensitivity analysis
- ρ_cross ≈ ρ_B ≈ ρ_A → 合法负面结果（两类方法等价）——同样可发表
- Causal calibration 与两类方法都低关联 → 三种方法可能都有各自的限制

### Novelty and Elegance Argument
- 不是"多跑一个指标"——是 construct-level 的识别检验
- Reliability-referenced separability test 是心理测量学的标准做法，但从未用于 CoT 忠实性
- 一篇论文，一个主张，一个诊断框架

## Evaluation Sketch
- **验证**: 9 个模型-任务组合的 ρ_cross vs min(ρ_B, ρ_A) 比较 + 混合效应模型
- **关键指标**: ρ_cross 与 reliability 的差距
- **成功**: ρ_cross 显著 < min(ρ_B, ρ_A)，且分歧随任务/难度可预测
- **失败**: ρ_cross ≈ min(ρ_B, ρ_A) → 等价（同样可发表）

## Resource Estimate
- **规模**: MEDIUM (5-7 person-weeks)
- **计算**: MEDIUM (推理 + probe 训练 + 50-instance patching)
- **数据**: Available (ARC-Challenge, StrategyQA, MATH-500)
