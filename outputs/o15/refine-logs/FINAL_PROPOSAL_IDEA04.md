# Research Proposal: Propagation Coefficients of Retrieval Noise in Multi-Hop Reasoning Chains

## Problem Anchor
- **底线问题**: 多跳 RAG 系统中检索干扰如何跨推理步骤传播，缺乏定量模型
- **必须解决**: 现有工作（Zarinkia 2026, ToR 2024）定性观察级联失败，但无逐步传播系数
- **非目标**: 不提新 RAG 方法；不构建新 benchmark
- **约束**: 公开 benchmark, 开源 LLM, 4×A100 80GB
- **成功条件**: (1) 可测量的逐步传播系数；(2) 系数预测下游错误率 Brier 优于基线；(3) 跨数据集稳定

## Method Thesis
End-to-end retrieval interference in multi-hop reasoning follows a low-dimensional state-transition model where per-hop transition probabilities P(State_{k+1}|State_k, perturbation_type, R_{k+1}) capture cascade dynamics, and learned transitions predict failures in both injected and natural cascades.

## Contribution Focus
- **主要贡献**: 检索干扰的状态转移传播模型——首个定量刻画逐步干扰传播/衰减/自修正的框架
- **验证性贡献**: 从逐步系数预测链级失败率（验证传播模型有用性）
- **非贡献**: 不提新 RAG 系统

## Method

### 端到端级联实验设计
对 K 跳问题（K ∈ {2, 3}）：
1. 基线：所有跳提供 gold evidence → 记录逐步状态
2. 扰动第 k 跳：替换 gold evidence（三种类型：IRRELEVANT/CONTRADICTORY/POSITIONAL）
3. 模型在第 k 跳产生（可能错误的）中间答案（结构化 JSON 输出）
4. 中间答案作为查询输入 Contriever 检索第 k+1 跳证据（**非 oracle**）
5. 继续链条 → 记录 k+1,...,K 的逐步状态

### 状态分类
- CORRECT: 中间答案匹配 gold (EM 或 F1 > 0.8)
- WRONG: 产生答案但不正确
- ABSTAIN: 明确拒绝回答

### 状态转移模型
P(State_{k+1} = j | State_k = i, type_t, R_{k+1}, hop_k/K) via multinomial logistic with partial pooling over hop position

其中 R_{k+1} = 下一跳检索的 Recall@5（作为解释性可观测量，非部署特征）

### 采样
- N=300 实例 per (K, k, t) cell
- 模型: Llama-3.1-70B-Instruct (4-bit, structured output); fallback: 8B
- 数据: HotpotQA (2-hop, 主) + 2WikiMultiHopQA (2-3 hop, 迁移)
- 总 inference: ~30,000 次

### 验证
1. **5-fold CV on HotpotQA**: 逐步转移概率 Brier score + calibration
2. **迁移**: HotpotQA → 2WikiMultiHopQA
3. **自然级联验证** (核心亮点): 在**未扰动**端到端 RAG 运行上，用学习到的转移矩阵预测自然失败率

### 基线
1. First-error-kills 启发式
2. Hop-position-only logistic
3. Base-error-only logistic
4. State_k-only（无 R 协变量）
5. Full transition model（含 R）

### 指标
- 主要: Brier score, calibration (reliability diagram), held-out NLL
- 次要: R², sign accuracy

### Failure Modes
1. Hop 标注不可靠 → 结构化输出 + F1 阈值
2. 系数不稳定 → 部分池化 + 跨数据集比较
3. 自然级联与注入级联不匹配 → 自然级联验证直接检验

## Evaluation Sketch
- 成功: 转移模型 Brier 优于所有基线；自然级联预测有效；跨数据集 NLL 改善
- 失败: 系数 CI 总含 1 → 有价值负结果
- Scale: MEDIUM (4-5 人周), Compute: MEDIUM (~300 GPU-hours)
