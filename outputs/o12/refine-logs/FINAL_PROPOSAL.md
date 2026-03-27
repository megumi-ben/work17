# Research Proposal: SO-DPO — Shortcut-Orthogonal Direct Preference Optimization

## Problem Anchor
- **核心问题**: DPO 隐式奖励 r(x,y) = β log π(y|x)/π_ref(y|x) 从偏好数据中编码捷径特征（如偏好更长回答），导致对齐质量虚假。
- **必须解决的瓶颈**: DPO 无独立奖励模型可去偏。现有 RM 去偏方法（PRISM, SteerRM, InfoRM）全部不适用于 DPO。
- **非目标**: 不替代 DPO, 不做 RM 去偏, 不建通用 benchmark
- **约束**: 开源 7B-8B 模型, 公开偏好数据集, 目标 ICML
- **成功条件**: 长度捷径依赖显著↓, 内容质量 ≥ 标准 DPO, compute-matched

## Skeleton
- **State A**: 审稿人认为 DPO 绕过了 RM 因此不受 shortcut 影响；或认为 KL 约束足以缓解
- **State B**: DPO 隐式奖励同样编码捷径特征于策略表示中；通过在训练时对激活梯度进行 order-randomized 捷径子空间的零空间投影，可以比 KL 约束更精准地消融这些捷径
- **Path**: (1) DPO 隐式奖励编码捷径 → (2) 捷径可在策略 pairwise 差异表示中定位 → (3) Order-randomized 估计解耦捷径与 winner 信号 → (4) Backward hook 零空间投影消融 → (5) 鲁棒性验证 + RDP control

## Method Thesis
在 DPO 训练时，通过 backward hook 将第 L 层激活梯度投影到 order-randomized 偏好差异特征定义的捷径子空间的正交补，减少策略对虚假偏好特征的依赖。这是一个 DPO-specific 的激活梯度干预机制，不是通用表示去偏方法。

## Contribution Focus
- **主贡献**: SO-DPO 方法——DPO 训练内部基于 order-randomized pairwise shortcut subspace 的激活梯度零空间投影
- **支撑贡献**: DPO 隐式奖励确实编码捷径特征的实证证据
- **明确非贡献**: 不声称是"第一个处理 DPO 长度偏置的工作"（SamPO, LD-DPO 已存在）；声称的是"第一个在 DPO 训练内部做 deconfounded representation-level shortcut suppression 的激活梯度干预"

## Proposed Method

### Complexity Budget
- 冻结/复用: LLM 架构, DPO 损失函数, π_ref, 标准 optimizer
- 新增可训练组件: **零**（纯几何干预）
- 刻意排除: SAE 特征发现, 多阶段训练, 额外损失项, 多捷径并行

### Step A: Order-Randomized 捷径子空间估计（每 K=200 步）

```
维护滚动缓冲区 B=500 个偏好对:
  For each pair (x_i, y_w^i, y_l^i):
    1. 随机采样顺序: (a, b) = (y_w, y_l) 或 (y_l, y_w)，各 50% 概率
    2. 提取: Δh_i = mean_pool_response(h_a^i) - mean_pool_response(h_b^i) ∈ R^d
    3. 标签: z_i = sign(len(y_a) - len(y_b)) ∈ {-1, +1}
  
  Ridge regression (dual form, B < d):
    w* = ΔH^T (ΔH ΔH^T + λI)^{-1} z    # O(B^2 d) ≈ 0.1s
    s = w* / ||w*||                        # 单位捷径方向
```

**Order randomization 的关键作用**: 确保 s 只编码长度信息，不混入 winner/loser 信号。验证：s 与"winner 方向"（用 z_i = 1[a is winner] 训练的探针）余弦相似度应接近 0。

### Step B: Backward Hook 投影（每步）

```
在第 L 层 post-residual-stream 注册 backward hook:
  输入: δh ∈ R^{seq_len × d}（激活梯度）
  对每个 response token 位置 t:
    δh'[t] = δh[t] - α · (s^T δh[t]) · s
  Prompt token 位置: 直接通过，不修改
  返回 δh'
  
α = 0.8（默认部分投影，防止过度消融）
```

### Step C: 层选择（训练前一次性校准）

从训练集分出 5% 作为 held-out calibration split：
- 对每层训练 order-randomized 长度探针
- 选择 AUC 最高的层 L
- 该 split 不用于主实验评估

### 为何超越通用正则化

**Random-Direction Projection (RDP) Control**:
- 用随机单位向量 r 替代 s，执行相同 backward hook 投影
- 如果 SO-DPO 改善而 RDP 不改善 → 投影方向的选择是关键，非投影本身的正则化效果
- 这是区分 SO-DPO 与通用正则化的核心实验

### Failure Modes
1. **线性假设不成立**: 捷径非线性编码 → MLP 探针 post-hoc 检查 → 可发表负面发现
2. **过度消融**: 有用信号与捷径方向重叠 → 监控 DPO loss + AlpacaEval → 降低 α
3. **方向漂移**: 训练中捷径方向变化 → cosine similarity 追踪 → 如 cosine < 0.8 增加更新频率

### Novelty 论证
- **vs LEACE/INLP**: 事后闭式消融，不在训练循环内
- **vs NSPO**: 安全对齐的策略零空间投影，目标不同
- **vs SteerRM**: RM 端推理时 SAE 抑制，DPO 无 RM
- **vs SamPO/LD-DPO**: 数据级或损失级长度去偏，非表示级激活梯度干预
- **核心新颖点**: (1) DPO 训练内部的激活梯度零空间投影 (2) Order-randomized pairwise 子空间估计解耦 winner/shortcut (3) RDP control 排除通用正则化

## Evaluation Sketch

**Main table**:
| Method | Length Sensitivity ↓ | LC Win Rate |
|--------|---------------------|-------------|
| DPO (standard) | baseline | baseline |
| SamPO / LD-DPO (prior art) | ? | ? |
| DPO + length penalty | ? | ? |
| **SO-DPO (ours)** | target: ↓≥30% | ≥ baseline |
| SO-DPO (RDP control) | ~baseline | ? |

**Ablation** (main text): α 和 layer L
**附录**: K, B, format 迁移测试, rank-r 子空间扩展

**成功**: 长度敏感度↓≥30%, LC win rate ≥ baseline, RDP control 无改善
**失败**: 训练不稳定 / 质量显著下降 / RDP 同等改善

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: MEDIUM (Llama-3-8B DPO ×5 runs, ≈ 200 GPU-hours)
- Data: Available (UltraFeedback 公开)
