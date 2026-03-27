# Research Proposal: NC-RM — Nullspace-Constrained Reward Model Training

## Problem Anchor
- **核心问题**: RLHF 奖励模型从偏好数据中利用捷径特征（长度、格式），产生错位的奖励信号
- **必须解决的瓶颈**: 现有去偏方法要么事后干预（LEACE）要么仅推理时抑制（SteerRM），无方法将捷径消融集成到 RM 训练动态中
- **非目标**: 不提新 RM 架构，不做新对齐算法
- **成功条件**: RM 保持偏好准确率同时失去捷径敏感性，compute-matched

## Method Thesis
在 RM 训练时（Bradley-Terry loss），通过 backward hook 将第 L 层激活梯度投影到 order-randomized 捷径子空间的正交补，使 RM 从训练动态层面就无法依赖捷径特征。

## 核心方法: NC-RM

**零额外参数，仅修改梯度流向**

**Step A: Order-Randomized 捷径子空间估计**（每 K=200 步）
- 滚动缓冲区 B=500 对，随机交换 (a,b) 顺序（50/50），Δh = pool(h_a) - pool(h_b)
- 标签: z = sign(len(a) - len(b))，Ridge 回归 → 单位方向 s
- 核心验证仅用长度

**Step B: Backward Hook 投影**（每步）
- 第 L 层 post-residual backward hook，response token: δh' = δh - α·(s^T δh)·s, α=0.8

**Step C: 层选择** — held-out calibration split 选 AUC 最高层

## 核心科学声明（修正后）
训练时零空间约束比事后消融更有效地降低 RM 捷径敏感性。

**验证设计**:
- NC-RM vs Standard RM vs LEACE-RM（事后消融）vs SteerRM（推理时）
- 捷径评估: **反事实翻转率**——相同内容，操纵长度/格式，记录奖励翻转比例
- 偏好准确率: RewardBench
- 简单 baselines: 重加权/平衡, 对抗 nuisance removal, 直接 reward-length 正则化
- PPO 下游评估作为附录，非核心

## Evaluation Sketch
| Method | 反事实翻转率 ↓ | RewardBench |
|--------|---------------|-------------|
| Standard RM | baseline | baseline |
| LEACE-RM (post-hoc) | ? | ? |
| SteerRM (inference) | ? | ? |
| RM + length regularization | ? | ? |
| **NC-RM (ours)** | target: ↓≥30% | ≥ baseline |

- Ablation: α, L (main text), K, B (appendix)
- Scale: MEDIUM (4-6 weeks), Compute: MEDIUM

## Novelty 论证
- vs LEACE: 事后消融 vs 训练时干预
- vs SteerRM: 推理时 SAE 抑制 vs 训练时梯度投影
- vs One Bias After Another: 偏置分类 vs 梯度干预
- 核心新颖: RM 训练循环内部的激活梯度零空间投影 + 反事实翻转率评估

## 剩余风险
1. 训练时 vs 事后优势可能不够显著 → 但这本身是有价值的发现
2. 线性假设对非线性捷径的覆盖有限 → MLP 探针诊断
3. 单一捷径（长度）覆盖窄 → 格式作为扩展
