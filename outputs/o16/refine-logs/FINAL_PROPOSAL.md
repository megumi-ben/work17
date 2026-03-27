# Research Proposal: EditShadow — Pre-Edit Ripple Prediction via Directional Logit Sensitivity and Conformal Risk Control

## Problem Anchor
- **底线问题**: 当前知识编辑无法在编辑前预测涟漪效应影响范围——所有现有方法都是事后评估
- **必须解决的瓶颈**: 无"编辑前安全检查"机制，GIE/SIR 只能事后量化
- **非目标**: 不设计新编辑方法；不提出新评估基准；不做开放世界事实发现
- **约束**: 单 GPU 可运行；不修改编辑器本身；兼容 ROME/MEMIT；4-6 周
- **成功条件**: 在固定候选查询池上，以统计保证的低假阴率预测哪些事实会被涟漪波及，且成本远低于实际编辑

## 声明范围（显式限定）
本方法预测涟漪效应的范围限于**固定的、有标注的候选查询池 Q**。它**不**：
- 发现未知的被影响事实（非开放世界发现）
- 提供逐编辑条件性保证（仅提供边际保证）
- 在分布偏移下无需重校准即可工作

## Skeleton
- **State A**: 涟漪效应只能事后评估——编辑是"盲飞"
- **State B**: 涟漪可以事前预测，通过方向性 logit 敏感性 + conformal risk control 提供统计保证
- **Path**: (1) 编辑器更新低秩可提取 → (2) JVP 计算方向性 logit 偏移 → (3) CRC 校准为有 FNR 保证的预测集 → (4) 实验验证

## 定义
- **编辑请求**: e = (s, r, o*) — 将主体 s 的关系 r 改为新对象 o*
- **编辑器接口**: 任何在提交前暴露 rank-k 虚拟更新 Δθ̂_l 的 locate-and-edit 编辑器
- **候选池**: Q = {q_1,...,q_N} — 固定的事实查询集合（如 RippleEdits 测试查询）
- **受影响标签**: y(q|e) ∈ {0,1} — 直接使用 RippleEdits 基准标注
- **Logit 向量**: z(q) ∈ R^V — 查询 q 最后一个 token 位置的输出 logits

## 核心方法

### Step 1: 虚拟更新提取
给定编辑请求 e，运行编辑器的计算图获得 Δθ̂_l = u·v^T ∈ R^{d_out × d_in}（ROME 为 rank-1）。**不提交到模型参数**。

### Step 2: 无需答案的方向性 Spillover 评分
对每个 q_j ∈ Q，计算：

```
s_j = ||J_l(q_j) · vec(Δθ̂_l)||₂
```

其中 J_l(q_j) = ∂z(q_j)/∂θ_l 是 logit 向量对第 l 层参数的 Jacobian。

**高效计算**通过 JVP（Jacobian-vector product）：
```
δz_j = JVP(z, θ_l, Δθ̂_l)    — 一次 forward-mode AD 调用
s_j = ||δz_j||₂
```

这计算了虚拟更新 Δθ̂_l 对查询 q_j 输出分布的**一阶近似偏移量**。无需知道正确答案。

**成本**: 每查询一次 JVP ≈ 15ms（A100, LLaMA-3-8B）。|Q|=500 → 总计 ~7.5s。

### Step 3: Conformal Risk Control（Angelopoulos et al., 2022）
**校准数据**: D_cal = {(s_j, y_j)} — 在 RippleEdits 的 2K 条目上执行实际编辑获得。

**风险函数**: R(λ) = FNR at threshold λ = P(s < λ | y=1)

**过程**:
1. 在 D_cal 上计算所有 scores {s_j} 和 labels {y_j}
2. 求 λ̂ = inf{λ : R̂(λ) ≤ α}，带 (n+1)/n 有限样本修正
3. **保证**: E[FNR(λ̂)] ≤ α，在校准数据可交换性下成立

**预测集**: Ĉ(e) = {q_j ∈ Q : s_j ≥ λ̂}

**保证的精确表述**: 对未来从校准分布中采样的 (edit, query) 对，在固定池 Q 上的期望对级边际 FNR 不超过 α。

### Step 4: 输出
- 涟漪锥 Ĉ(e)：E[FNR] ≤ α 保证的高风险查询集合
- 按 s_j 降序的风险排名列表

## Baselines
1. **GradNorm**: s_j = ||∂z(q_j)/∂θ_l||_F（忽略编辑方向）
2. **SemanticSim**: s_j = cos(emb(subj(e)), emb(subj(q_j)))（表面实体相似度）
3. **Random**: 匹配大小的随机子集

## 实验设计

### 主实验: LLaMA-3-8B + ROME on RippleEdits
- **数据划分**: 2K 校准 / 1K 验证 / 2K 测试（共 5K 编辑）
- **指标**: α ∈ {0.05, 0.10, 0.20} 下的实际 FNR、平均 |Ĉ|/|Q|、spillover score AUC
- **统计**: 5 随机种子，报告 mean ± std
- **运行时间**: 端到端 per-edit 筛选时间 vs 实际编辑 + 评估时间

### 消融实验（仅 3 个）
1. 方向性 vs 无方向（ours vs GradNorm）— 编辑方向感知的价值
2. CRC vs 固定阈值 — 统计校准的价值
3. 按关系类型分层 vs 混合校准 — 校准鲁棒性

### 诊断分析
- FNR 按 ||Δθ̂||（编辑幅度）、subject 频率、关系类型分解
- 刻画一阶近似何时失效，关联到编辑的几何特征

### 附录
- MEMIT 兼容性检查（同一设置，简要报告）

## 贡献聚焦
- **主要贡献**: EditShadow 预测框架 — 方向性 logit 敏感性评分 + conformal risk control = 编辑前涟漪锥预测，FNR 有统计保证
- **辅助贡献**: 涟漪可预测性的实证刻画 — 何时一阶近似失效（大编辑、罕见实体）
- **显式非贡献**: 不提出新编辑方法、不做开放世界发现、不提供逐编辑条件保证

## 新颖性论证
- **GIE/SIR (2024)**: 事后量化涟漪，需要实际编辑 → EditShadow 是事前预测
- **PRUNE (ICLR 2025)**: 分析编辑矩阵 conditioning，不做预测 → EditShadow 提供校准预测集
- **核心创新**: spillover score 在几何上有明确含义（logit 向量沿编辑更新方向的一阶偏移），CRC 将点估计转化为有统计保证的集合预测。两者不是拼接——低秩结构使 JVP 高效，CRC 使预测可信赖。

## 失败模式
1. **一阶近似对大编辑不准** → 通过 ||Δθ̂|| 检测；诊断分析覆盖
2. **校准-部署分布偏移** → 通过预测集大小监控检测；adaptive conformal 缓解
3. **候选池 Q 覆盖不足** → 显式局限性；未来工作结合 latent association discovery

## 资源估算
- **规模**: MEDIUM（3-4 person-weeks）
- **算力**: LOW-MEDIUM（单 GPU，梯度/JVP 计算为主）
- **数据**: Available（RippleEdits 5K，公开可用）
