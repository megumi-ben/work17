# Research Proposal: Phase Diagrams of Retrieval-Reasoning Interference

## Problem Anchor
- **底线问题**: RAG 在多跳推理中何时帮助、何时伤害，缺乏可预测的统一框架。当前研究者只能通过试错判断 RAG 是否适用。
- **必须解决的瓶颈**: 现有干扰研究是碎片化的——上下文长度 (Du 2025)、位置偏置 (Liu 2024)、语义噪声 (Yoran 2024) 被分别研究，无法联合预测。
- **非目标**: 不提出新的 RAG 方法或新的检索策略；不试图"修复"干扰；不追求在某个 benchmark 上刷 SOTA。
- **约束**: 使用公开 benchmark (HotpotQA, 2WikiMultiHopQA, MuSiQue)；单机多 GPU 可完成；不需要训练新模型（仅 inference-time 实验）。
- **成功条件**: (1) 相图在 held-out 设置上能预测 RAG 增益的正负符号（准确率 >70%）；(2) 不同推理类型的相边界位置显著不同（统计检验 p<0.05）。

## Skeleton
- **State A**: 审稿人知道 RAG 有时有害，但只有散落的单轴观察
- **State B**: 审稿人相信干扰可压缩到低维相空间，边界可预测且因推理类型而异
- **Skeleton Path**: 碎片化证据 → 四轴参数化 → 受控扫描 → 拟合预测边界 → 推理类型差异

## Technical Gap
现有方法的失败点不在于缺少某个模块，而在于缺少**诊断框架**。Du et al. 证明上下文长度本身就伤害推理，但不知道在何种条件组合下伤害最大。Liu et al. 证明位置偏置存在，但不知道它与语义噪声如何交互。Zarinkia et al. 证明推理瓶颈大于检索瓶颈，但不知道何时推理瓶颈会被触发。

朴素修复不够：更好的检索器（如 GRITHopper）只改善检索质量轴，不解决上下文长度或位置干扰。更好的推理方法（如 IRCoT）在某些条件下有效但在其他条件下反而增加干扰。**核心缺失是一个可以告诉你"在这个条件下不要用 RAG"的预测模型。**

## Method Thesis
- **一句话论点**: 检索-推理干扰可以被压缩到由 (V, D, O, C) 四轴定义的低维相空间中，在该空间中存在可预测的帮助/伤害相边界，且该边界因推理类型而异。
- **为什么这是最小充分干预**: 不引入新模块，不训练新模型，仅通过受控实验和统计拟合揭示潜在结构。
- **为什么此路线在 foundation-model 时代及时**: 大模型的 RAG 系统正快速部署，但缺乏"何时应该用 RAG"的科学指导。相图直接回答这个部署决策问题。

## Contribution Focus
- **主要贡献**: 检索-推理干扰的低维相图框架——首个将多种干扰机制统一到可预测相空间中的工作。
- **辅助贡献**: 推理类型条件下的边界差异发现——桥接、比较、因果推理在相空间中占据不同区域。
- **显式非贡献**: 不提出新的 RAG 方法；不提出新的检索策略；不声称四轴是完备的。

## Proposed Method

### Complexity Budget
- **冻结/复用**: 现有开源 LLM (Llama-3-8B/70B, GPT-4o 等)；现有 benchmark 数据集；现有检索器 (Contriever, BM25)
- **新组件**: 保答案扰动生成器 (Answer-Preserving Perturbation Generator, APPG)；相边界拟合器 (Phase Boundary Estimator, PBE)
- **有意不用**: 任何需要训练的模块；对抗性训练；复杂的多智能体框架

### System Overview
```
Input: 多跳 QA 实例 (question, gold_evidence, gold_answer)
  ↓
[APPG] 保答案扰动：沿四轴 (V, D, O, C) 生成 4×L 个扰动版本
  ↓
[LLM Inference] 对每个扰动版本运行 RAG pipeline + No-RAG baseline
  ↓
[Measurement] 计算 RAG 增益 = Acc(RAG) - Acc(No-RAG) 在每个 (V, D, O, C) 点
  ↓
[PBE] 在相空间中拟合帮助/伤害决策边界 (logistic boundary / SVM / decision tree)
  ↓
[Validation] 在 held-out 实例上评估边界预测准确率
  ↓
[Analysis] 按推理类型分组，比较边界位置和形状
```

### Core Mechanism: Answer-Preserving Perturbation Generator (APPG)

**四轴定义与操作化**:

1. **证据量 V (Evidence Volume)**: 检索返回的文档数。操作化：从 1 到 20 变化检索文档数，其中 gold evidence 始终包含。
   - V_low: 仅 gold evidence (1-2 docs)
   - V_high: gold + 18 个相关但非必需的文档
   
2. **位置分散度 D (Positional Dispersion)**: gold evidence 在上下文中的位置分布。操作化：固定文档数，改变 gold evidence 的位置。
   - D_low: gold evidence 在开头
   - D_high: gold evidence 分散在 1/4, 1/2, 3/4 位置
   
3. **语义重叠度 O (Semantic Overlap)**: 干扰文档与 gold evidence 的语义相似度。操作化：通过 embedding 相似度筛选干扰文档。
   - O_low: 随机无关文档 (cosine sim < 0.3)
   - O_high: 高度相似但不含答案的文档 (cosine sim > 0.7)

4. **跳间耦合度 C (Inter-hop Coupling)**: 多跳推理中各跳 evidence 的交织程度。操作化：控制 bridge entity 在不同文档中的出现方式。
   - C_low: 每跳 evidence 在独立文档中
   - C_high: bridge entity 散布在多个混合文档中

**保答案不变性**: 所有扰动保证 gold answer 仍可从 gold evidence 中推导。通过模板化扰动 + 人工审计 100 个样本验证不变性。

**扫描协议**: 每个轴取 L=5 个等距水平，总共 5^4=625 个条件。每个条件采样 100 个实例，每个实例 3 个随机种子。

### Phase Boundary Estimator (PBE)

**拟合目标**: 预测 sign(RAG_gain) ∈ {+, −} 作为 (V, D, O, C) 的函数。

**方法选择**:
- 主方法：Logistic regression with quadratic features（可解释性强，可提取交互项）
- 对照方法：Random Forest（非参数，检查线性假设是否过强）
- 可视化：2D 切片投影 + 等高线图

**验证协议**:
- 80/20 split: 80% 条件用于拟合，20% 用于预测
- 交叉验证: 5-fold CV on training conditions
- 报告: sign prediction accuracy, AUC-ROC, calibration plot

### 推理类型分析

**推理类型分类**:
- 桥接推理 (Bridge): A→B, B→C, 问 A→C
- 比较推理 (Comparison): A 属性 vs B 属性
- 因果推理 (Causal): A 导致 B, B 导致 C, 问 A 的因果链
- 时间推理 (Temporal): 事件按时间排序

**分析方法**: 对每种推理类型独立拟合 PBE，比较边界位置（截距项变化）和边界方向（系数比变化）。用 Bootstrap 检验边界差异的统计显著性。

### Modern Primitive Usage
- **LLM 角色**: 纯被测对象（inference-only），不参与方法设计。测试多个模型族以检查相边界的模型依赖性。
- **Embedding 模型角色**: 用于操作化语义重叠度 O 轴（Contriever embeddings）。
- **不使用 LLM 作为方法组件**: 相图框架是统计/因果方法，不需要 LLM-in-the-loop。

### Failure Modes and Diagnostics
1. **四轴不独立**: 诊断——计算四轴的 Pearson/Spearman 相关和 VIF。缓解——在拟合中加入交互项。
2. **相边界不稳定**: 诊断——跨模型族比较边界。缓解——报告模型-条件化边界而非单一边界。
3. **保答案扰动引入伪迹**: 诊断——人工审计 100 个扰动实例。缓解——使用多种扰动模板。

### Novelty and Elegance Argument
最近似工作 Du et al. (2025) 仅扫描单轴（上下文长度），GRADE (2025) 做难度分层但非干扰建模。本工作的核心新颖性在于：(1) 将多种干扰机制统一到一个可预测的低维空间；(2) 从"描述干扰现象"升级到"预测干扰发生条件"；(3) 揭示推理类型作为干扰的调节变量。相图框架的类比来自统计物理——不同于 benchmark 论文，这是一种科学表征 (scientific characterization)。

## Evaluation Sketch
- **验证方式**: 在 3 个多跳 QA benchmark × 4 个 LLM 上运行 APPG+PBE pipeline。核心评测是 held-out sign prediction accuracy。
- **关键指标**: RAG 增益符号预测准确率、AUC-ROC、推理类型间边界差异的 Bootstrap p-value。
- **成功**: held-out 预测准确率 >70%，不同推理类型边界显著不同。
- **失败**: 预测准确率接近随机 (50%)，说明干扰不可低维建模（这是有价值的负结果）。

## Resource Estimate
- Scale: MEDIUM (3-5 人周)
- Compute: MEDIUM (多 GPU inference, ~2000 GPU-hours for full sweep)
- Data: Available (HotpotQA, 2WikiMultiHopQA, MuSiQue 均公开)
