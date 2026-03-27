# Research Proposal: Knowing You Need Search — Latent Encoding of Retrieval Utility in LLMs

## Problem Anchor
- **核心问题**: LLM agent 的工具调用决策仅依赖启发式或全调用策略。模型隐状态是否在 SEARCH/ANSWER 决策点就编码了"检索是否会挽救错误答案"的信号——且该信号可与不确定性分离？
- **Must-solve bottleneck**: 无方法区分"工具必要性"和"泛化不确定性"。
- **Non-goals**: 不构建工具调用策略系统，不训练 agent，不追求 SOTA。
- **Constraints**: 开放权重模型，无 fine-tuning，ICML 投稿。
- **Success condition**: 在模型失败案例中，探针区分可检索恢复 vs 不可恢复，且信号独立于不确定性和文本特征。

## Method Thesis
在 LLM 无工具时回答错误的问题中，模型在 SEARCH/ANSWER 决策点的隐状态编码了 oracle 检索是否能挽救答案——作为可与不确定性和文本特征分离的线性信号。

## Dominant Contribution
在模型失败空间内发现隐状态的检索可恢复性 (retrievability) 信号 (0→1 vs 0→0)，超越 entropy 和文本基线。

## 方法

### 设置
- **模型**: LLaMA-3.1-8B-Instruct，ReAct 格式 (SEARCH/ANSWER 决策)
- **工具**: BM25 search over frozen Wikipedia (Dec 2025 snapshot)
- **数据**: Natural Questions + TriviaQA
- **标签**: 模型特定，实证验证

### 标签构建
对每个问题 q:
1. 无工具运行 → 答案 a₀, 正确性 c₀ (exact-match, normalized: 小写化+冠词移除+Wikidata 别名匹配)
2. 有 oracle passage (gold entity 的 top-1 BM25 passage) → 答案 a₁, 正确性 c₁
3. 类别:
   - **RESCUABLE** (0→1): 检索翻转错→对
   - **IRRECOVERABLE** (0→0): 检索无法挽救
   - **ALREADY_CORRECT** (1→1): 模型已知 (secondary)

### PRIMARY 比较: RESCUABLE vs IRRECOVERABLE
两类都从错开始。唯一区别是检索是否有帮助。消除了"我已知道"混淆。

### 置信度匹配
- Semantic entropy (Kuhn et al. 2023 protocol: sample 10 sequences at T=0.7, 按语义聚类, 计算 cluster 上的 entropy)
- 保留 |SE(rescuable) - SE(irrecoverable)| < δ 的对 (δ 在 val 上选择)
- 目标: 300 matched pairs for primary

### 隐状态提取
- ReAct prompt 中 SEARCH/ANSWER 决策点前最后一个 token 的 residual stream, 所有层

### 探测
- Linear probe per layer, 5-fold CV on train
- Best layer on validation, report on test: AUC-ROC

### 分离控制

| 基线 | 测试目标 | 方法 |
|------|---------|------|
| Semantic entropy only | 信号=不确定性? | SE 上的 LR |
| Bag-of-words | 信号=词汇? | 问题 token 的 BoW LR |
| Sentence embedding | 信号=语义表面? | all-MiniLM-L6-v2 + LR |
| Combined surface | 全部表面特征 | SE + BoW + 句向量 combined |
| Entity OOD split | 泛化性? | 在 train 未见的 entity 上测试 |

核心结果: probe AUC - best baseline AUC = incremental value

### 功能相关性测试 (Functional Relevance)
- 方向 d 在 best layer (train split mean-difference)
- α = 1.0 × ||d||, frozen on validation
- IRRECOVERABLE traces: 注入 +d → SEARCH 倾向增加?
- RESCUABLE traces: project out d → SEARCH 倾向下降?
- 控制: random direction (same norm), shuffled-label direction, SE direction, no-op (same layer/norm/position, random orthogonal direction)
- 报告: flip rates + 95% bootstrap CIs
- 定位为"功能相关性"而非"完全因果性"

### 主论文结果 (3 core)
1. Layerwise probe curve on RESCUABLE vs IRRECOVERABLE (primary) + vs ALREADY_CORRECT (secondary)
2. 分离: incremental AUC over all baselines + entity OOD generalization
3. 功能相关性: steering flip rates with all controls

Appendix: Qwen-32B 复现, gating demo, per-dataset breakdown, δ sensitivity, prompt template ablation

## Evaluation Sketch
- **成功**: Primary AUC > 0.70, incremental > 0.08, steering significant
- **部分成功**: AUC > 0.70 但 incremental 小 → 表征论文
- **失败**: AUC ≈ 0.5 → 强负面结果

## Resource Estimate
- **Scale**: SMALL (2-3 person-weeks core)
- **Compute**: LOW-MEDIUM
- **Data**: ~600 matched pairs, 基于现有 QA 数据集
