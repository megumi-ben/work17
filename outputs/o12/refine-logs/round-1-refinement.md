# Round 1 Refinement

## Problem Anchor
[不变 — 与 Round 0 相同]
- **核心问题**: DPO 策略通过隐式奖励学习偏好，但策略表示中编码了捷径特征，导致对齐质量虚假。
- **必须解决的瓶颈**: DPO 没有独立 RM 可以去偏——捷径直接嵌入策略参数化的隐式奖励中。
- **非目标**: (1) 不替代 DPO (2) 不解决所有 reward hacking (3) 不做 RM 去偏
- **约束**: 单卡到多卡 GPU, 开源 7B-13B 模型, 公开偏好数据集, 目标 ICML
- **成功条件**: 捷径依赖↓，内容质量≥标准DPO，compute-matched有效

## Anchor Check
- 原始瓶颈: DPO 无独立 RM，捷径在策略表示中
- 修订后方法仍解决它: 是——从参数梯度投影修正为激活梯度 backward hook，仍在 DPO 训练循环内消融捷径
- 拒绝的审稿人建议: 无需拒绝，两个 CRITICAL 修改均合理且不改变问题

## Simplicity Check
- 修订后主贡献: 在 DPO 训练时，通过 backward hook 将激活梯度投影到偏好差异特征定义的捷径子空间的正交补
- 删除/合并的组件: 删除三种捷径并行处理，聚焦长度（核心验证），格式作为扩展
- 拒绝的不必要复杂性: 无
- 为何仍是最小充分路线: 仍是零额外参数的纯几何干预

## Top-2 Issues Diagnosed

### Issue 1: 激活空间 vs 参数空间混淆
- 读者体验: 当读到 "g_L' = g_L - SS^T g_L" 时，无法理解 S（隐藏状态空间的方向）如何与 g_L（参数梯度）相乘——维度不匹配
- 敌意审稿人攻击: "公式 (4) 维度不兼容——S ∈ R^d 是激活方向，g_L ∈ R^{d_in × d_out} 是权重梯度矩阵。作者似乎不理解自己的方法。"
- 结构影响: Skeleton Step 4（零空间投影消融）完全崩溃

### Issue 2: 捷径子空间应基于 DPO 相关的偏好差异特征
- 读者体验: 如果在独立的 h_w 和 h_l 上定义捷径方向，探针捕获的是"这个响应长不长"的通用属性，而非"DPO 偏好信号中长度是否被利用"
- 敌意审稿人攻击: "探针在独立表示上训练，但 DPO 的问题是偏好 margin 中的捷径利用。消除通用长度表示可能不消除偏好 margin 中的长度捷径。"
- 结构影响: Skeleton Step 2（捷径可定位）和 Step 3（梯度可分解）均受损

## Skeleton Gap Check
| Skeleton Step | 覆盖章节 | 评估 | 需要行动? |
|---------------|----------|------|----------|
| Step 1: DPO隐式奖励编码捷径 | Technical Gap | 充分 | 否 |
| Step 2: 捷径可在策略中定位 | Core Mechanism | **需修正** — 应基于Δh定义 | 是：重定义探针输入 |
| Step 3: 梯度可分解 | Core Mechanism | **需修正** — 应用backward hook而非参数梯度 | 是：重写干预机制 |
| Step 4: 零空间投影消融 | Core Mechanism | **需修正** — backward hook实现 | 是：重写公式 |
| Step 5: OOD鲁棒性验证 | Evaluation Sketch | 充分 | 否 |

## Changes Made

### 1. 干预点从参数梯度改为激活 backward hook
- 审稿人说: g_L 作为参数梯度与 S 维度不兼容
- 行动: 将干预重定义为 residual stream 的 backward hook——在反向传播经过第 L 层时，对激活梯度 δh 进行投影
- 理由: 激活梯度 δh ∈ R^d 与捷径方向 S ∈ R^{d×k} 维度兼容，投影在数学和实现上都是良定义的
- 对核心方法的影响: 更精确、更可实现，核心思想不变

### 2. 捷径子空间从独立表示改为偏好差异特征
- 审稿人说: 应在 Δh = pool(h_w) - pool(h_l) 上定义
- 行动: 探针训练输入改为 Δh_i = mean-pool(h_w^i) - mean-pool(h_l^i)，探针预测"此偏好对中 y_w 是否因长度优势而被选择"
- 理由: 直接捕获 DPO 偏好 margin 中的捷径利用，而非通用属性
- 对核心方法的影响: 更精准地针对 DPO 偏好信号中的捷径

## Revised Proposal

# Research Proposal: Shortcut-Orthogonal DPO (SO-DPO)

## Problem Anchor
[与 Round 0 相同，此处略]

## Skeleton
[与 Round 0 相同]

## Technical Gap
DPO 损失梯度通过策略的隐藏表示传播。当偏好数据包含虚假相关性（y_w 总是更长），梯度信号中包含"生成更长回答即可获胜"的分量。标准 KL 约束限制整体偏离幅度但不区分捷径与内容。现有 RM 去偏方法（PRISM, SteerRM）不适用于无独立 RM 的 DPO。

## Method Thesis
- **一句话**: 在 DPO 训练时，通过 backward hook 将激活梯度投影到偏好差异特征定义的捷径子空间的正交补，减少策略对虚假偏好特征的依赖。
- **为何最小充分**: 不改 DPO 目标，零额外参数，仅修改反向传播中的激活梯度流向。

## Contribution Focus
- **主贡献**: SO-DPO——DPO训练中基于激活梯度零空间投影的捷径消融方法
- **支撑贡献**: DPO隐式奖励确实编码捷径特征的实证证据
- **明确非贡献**: 不提新对齐算法, 不做RM去偏, 不建通用benchmark

## Proposed Method

### Complexity Budget
- **冻结/复用**: LLM架构, DPO损失, π_ref, 标准optimizer
- **新增可训练组件**: 无（零额外参数）
- **刻意排除**: SAE特征发现, 多阶段训练, 额外正则化损失项, 多种捷径并行处理（核心验证仅用长度）

### System Overview

```
SO-DPO 训练循环:
  对每个 batch (x_i, y_w^i, y_l^i):
    1. 前向传播 → 获取第 L 层隐藏状态 h_w^i, h_l^i
    2. 计算 DPO loss (标准)
    3. 反向传播，但在第 L 层注册 backward hook:
       - hook 接收激活梯度 δh ∈ R^{seq_len × d}
       - 对 response token 的 δh 应用投影: δh' = δh - α · δh · SS^T
       - 返回修改后的 δh'
    4. 标准参数更新

  每 K=200 步更新捷径子空间 S:
    a. 收集最近 B=500 个偏好对的偏好差异特征:
       Δh_i = mean_pool_response(h_w^i) - mean_pool_response(h_l^i)  ∈ R^d
    b. 收集捷径标签 z_i（核心: z = 1 if len(y_w) > len(y_l) else 0）
    c. 训练 ridge 回归: w* = argmin_w Σ(w^T Δh_i - z_i)^2 + λ||w||^2
    d. 归一化: s = w*/||w*||
    e. [扩展] 对格式捷径重复 c-d，Gram-Schmidt 正交化得到 S = [s_1, s_2]
```

### Core Mechanism: Activation-Gradient Backward Hook

**输入**: 偏好数据对 (x, y_w, y_l)，捷径标签由简单启发式生成（核心验证仅用长度: z = 1[len(y_w) > len(y_l)]）

**捷径子空间估计**:
- 在偏好差异特征 Δh = pool(h_w) - pool(h_l) 上训练线性探针
- Δh 直接反映"y_w 相对于 y_l 的表示差异"——如果长度方向在 Δh 中可解码，说明 DPO 的偏好信号确实包含长度捷径
- 使用滚动缓冲区（最近 B=500 对）进行在线更新，避免全量重训练
- Ridge 回归闭式解: w* = (Δ H^T ΔH + λI)^{-1} ΔH^T z，计算开销 O(d^2) 可忽略

**Backward hook 投影**:
- 在第 L 层的反向传播中，对 response token 位置的激活梯度 δh ∈ R^{seq×d}:
  - δh'[t] = δh[t] - α · (S^T δh[t]) · S    对每个 token t
  - 等价于: δh' = δh · (I - α SS^T)
- α ∈ (0, 1] 控制投影强度，默认 α=0.8（保留部分捷径梯度以防过度消融）
- 仅对 response token 应用，不修改 prompt token 的梯度

**为何这是正确的干预点**:
1. δh 和 S 都在 R^d 空间——维度兼容，投影良定义
2. 修改 δh 等价于修改所有下游层参数的梯度中来自第 L 层捷径方向的分量
3. 比参数梯度投影更精准：一个激活方向 s 影响多个参数矩阵的梯度，在激活层投影一次即可

**层选择**: 选择 DPO 偏好差异特征中捷径线性可分性最高的层。预实验在所有层训练探针，选 AUC 最高的层 L。基于 LEACE 和 SteerRM 的经验，通常在中间偏后层。

**理论直觉（非严格证明）**:
DPO 偏好损失 L = -log σ(β · Δr)，其中 Δr 通过 Δh 传播。当 Δh 包含沿捷径方向 s 的大分量时，Δr 可以通过"识别 y_w 更长"来区分偏好，而非通过内容质量。投影移除了 Δh 中的捷径分量，迫使梯度信号仅通过内容相关方向传播。

### Failure Modes and Diagnostics
1. **线性假设不成立**: 捷径特征非线性编码 → 消融后用 MLP 探针检查 → 如果 MLP 仍能解码，报告为重要负面发现
2. **过度消融**: 有用信号与捷径方向部分重叠 → 监控 DPO loss 曲线和 AlpacaEval → α < 1 的部分投影作为缓冲
3. **方向漂移**: 训练过程中捷径方向变化 → 追踪 cosine similarity，K=200 步更新频率足够（实验验证）

### Novelty and Elegance Argument
- **vs LEACE**: LEACE 是事后闭式消融，不在训练循环内；SO-DPO 在训练时干预梯度流
- **vs NSPO**: NSPO 投影策略梯度到安全方向零空间；SO-DPO 投影激活梯度到捷径方向零空间，目标完全不同
- **vs SteerRM**: SteerRM 在 RM 端用 SAE 推理时抑制；SO-DPO 在策略端用线性探针训练时消融，且 DPO 无独立 RM

## Evaluation Sketch
- **核心实验**: 标准 DPO vs SO-DPO on UltraFeedback，7B 模型 (Llama-3-8B)
- **捷径指标**: 长度敏感度（matched-content 长/短对的偏好率差异）
- **质量指标**: AlpacaEval 2.0 length-controlled win rate
- **OOD 测试**: 训练时只消融长度，测试时检查格式/谄媚是否也减弱（迁移效应）
- **Ablation**: α 值影响、层选择、更新频率 K、缓冲区大小 B
- **Baselines**: 标准 DPO, DPO + 强 KL, DPO + length penalty, DPO + IPO
- 成功: 长度敏感度↓≥30%, LC win rate ≥ baseline
- 失败: 训练不稳定或质量显著下降

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: MEDIUM (多卡 GPU, 7B DPO 训练约 5 次)
- Data: Available (UltraFeedback 公开)
