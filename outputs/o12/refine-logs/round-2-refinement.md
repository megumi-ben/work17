# Round 2 Refinement

## Problem Anchor
[不变]

## Anchor Check
- 原始瓶颈: DPO 无独立 RM，捷径在策略表示中
- 修订后方法仍解决它: 是——order-randomized 估计仅改变子空间发现方式，核心干预不变
- 拒绝的审稿人建议: 将 format/sycophancy transfer 保持为附录，不作为核心声明（防止 drift）

## Top-2 Issues Diagnosed

### Issue 1: 捷径方向与 winner-vs-loser 信号混淆
- 读者体验: "如果 Δh 总是 h_w - h_l，探针学到的 s 可能只是'winner 方向'而非'长度方向'"
- 敌意审稿人: "实验 1 的改善可能来自抑制了通用偏好信号，而非捷径特征。如何排除？"
- 结构影响: Skeleton Step 2（捷径可定位）的可信度不足

### Issue 2: Venue readiness — 与通用表示去偏的区分
- 读者体验: "这和在表示层加 L2 正则化有什么本质区别？"
- 敌意审稿人: "online probe + subspace projection 是已有技术的组装，novelty 在哪？"
- 结构影响: 整体叙事的说服力

## Changes Made

### 1. Order-randomized 捷径子空间估计
- 审稿人说: h_w - h_l 混淆了捷径和 winner 信号
- 行动: 对每个偏好对 (y_w, y_l)，随机采样顺序 (a, b)：50% 概率 (a,b) = (y_w, y_l)，50% 概率 (a,b) = (y_l, y_w)。Δh = pool(h_a) - pool(h_b)，标签 z = sign(len(y_a) - len(y_b))。Buffer 中正负标签平衡。
- 理由: 解耦了"谁是 winner"和"谁更长"——探针只能学到长度方向，不能学到 winner 方向
- 影响: 捷径子空间估计更干净，核心干预逻辑不变

### 2. 明确 novelty framing
- 审稿人说: pseudo-novelty 风险
- 行动: 明确 novelty 声明为"DPO-specific 的激活梯度干预 + pairwise order-randomized shortcut subspace estimation"。不声称通用去偏方法。增加一个 control experiment：用随机方向替代 s 做投影，验证投影不是通用正则化。
- 影响: 加强了 novelty 叙事

## Revised Proposal

# SO-DPO: Shortcut-Orthogonal Direct Preference Optimization

## Problem Anchor
- **核心问题**: DPO 隐式奖励 r(x,y) = β log π(y|x)/π_ref(y|x) 从偏好数据中编码捷径特征（如偏好更长回答），导致对齐质量虚假。
- **必须解决的瓶颈**: DPO 无独立 RM 可去偏。现有 RM 去偏方法（PRISM, SteerRM, InfoRM）全部不适用。
- **非目标**: 不替代 DPO, 不做 RM 去偏, 不建 benchmark
- **约束**: 开源 7B-8B 模型, 公开偏好数据集, 目标 ICML
- **成功条件**: 长度捷径依赖显著↓, 内容质量 ≥ 标准 DPO, compute-matched

## Method Thesis
在 DPO 训练时，通过 backward hook 将第 L 层激活梯度投影到 order-randomized 偏好差异特征定义的捷径子空间的正交补，减少策略对虚假偏好特征的依赖。

## Proposed Method

### Complexity Budget
- 冻结/复用: LLM 架构, DPO 损失, π_ref, 标准 optimizer
- 新增可训练组件: **零**
- 刻意排除: SAE, 多阶段训练, 额外损失项, 多捷径并行（核心仅长度）

### Core Mechanism

**Step A: Order-Randomized 捷径子空间估计**（每 K=200 步）

```
For each preference pair (x_i, y_w^i, y_l^i) in rolling buffer B=500:
  1. Randomly sample order: (a, b) = (y_w, y_l) or (y_l, y_w) with prob 0.5
  2. Extract: Δh_i = mean_pool_response(h_a^i) - mean_pool_response(h_b^i) ∈ R^d
  3. Label: z_i = sign(len(y_a) - len(y_b)) ∈ {-1, +1}
  
Train ridge regression (dual form, since B < d):
  w* = ΔH^T (ΔH ΔH^T + λI)^{-1} z    # O(B^2 d), ≈ 0.1s for B=500, d=4096
  s = w* / ||w*||                        # unit shortcut direction
```

**关键设计**: order randomization 确保 s 只编码长度信息，不混入 winner/loser 信号。验证方法：s 与"winner 方向"（用 z_i = 1[a is winner] 训练的探针）的余弦相似度应接近 0。

**Step B: Backward Hook 投影**（每步）

```
Register backward hook at post-residual-stream of block L:
  Input: δh ∈ R^{seq_len × d} (activation gradient)
  For each response token position t:
    δh'[t] = δh[t] - α · (s^T δh[t]) · s
  Return δh'
  
# Prompt token positions: pass through unchanged
# α = 0.8 (default partial projection)
```

**Step C: 层选择**（训练前一次性校准）

在 held-out calibration split（从训练集分出 5%）上：
- 对每层训练 order-randomized 长度探针
- 选择 AUC 最高的层 L（通常为中间偏后层）
- 该 split 不用于主实验评估

### 为何这超越了通用正则化

关键 control experiment：**Random-Direction Projection (RDP)**
- 用随机单位向量 r 替代 s，执行相同的 backward hook 投影
- 如果 SO-DPO 的改善来自"投影本身是正则化"，RDP 应有类似效果
- 如果 SO-DPO 改善而 RDP 不改善，证明投影方向的选择（而非投影本身）是关键

### Failure Modes
1. **线性假设不成立** → MLP 探针 post-hoc 检查 → 可发表的负面发现
2. **过度消融** → 监控 DPO loss + AlpacaEval → 降低 α
3. **方向漂移** → cosine similarity 追踪 → 如 cosine < 0.8 则增加更新频率

### Novelty 论证
- **vs LEACE**: 事后消融，不在训练循环内
- **vs NSPO**: 安全对齐的策略零空间投影，非捷径消融
- **vs SteerRM**: RM端推理时SAE抑制，非策略端训练时
- **核心新颖点**: (1) 第一个在 DPO 训练内部做捷径消融 (2) Order-randomized pairwise subspace estimation 解耦 winner 信号和捷径信号 (3) Random-direction control 排除通用正则化解释

## Evaluation Sketch

**Main table** (3 baselines 足够):
| Method | Length Sensitivity ↓ | LC Win Rate | 
|--------|---------------------|-------------|
| DPO (standard) | baseline | baseline |
| DPO + strong KL (β×2) | ? | ? |
| DPO + length penalty | ? | ? |
| **SO-DPO** | target: ↓≥30% | target: ≥ baseline |
| SO-DPO (RDP control) | ~baseline | ? |

**Ablation** (main text: α 和 L 仅两个; K, B 放附录)

**OOD test** (附录): 训练时消融长度，测试格式迁移

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: MEDIUM (Llama-3-8B DPO ×5 runs, ≈ 200 GPU-hours)
- Data: Available (UltraFeedback)
