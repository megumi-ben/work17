# 筛选结果：排名 Ideas

**方向**: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）
**目标会议**: ICML
**日期**: 2026-03-19
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-09 HARMBENCH-Train | 8.5 | 6.0 | 7.8 | 9.0 | **7.6** | PROCEED |
| 2 | IDEA-04 Sentinel Subspaces | 7.5 | 6.7 | 7.8 | 8.0 | **7.4** | PROCEED |
| 3 | IDEA-05 Loss is Not Enough | 7.0 | 6.0 | 7.2 | 9.0 | **7.1** | PROCEED |
| 4 | IDEA-08 Cascade Audits | 6.5 | 4.7 | 7.0 | 7.0 | **6.1** | PROCEED WITH CAUTION |
| 5 | IDEA-06 Batch-2 Warning | 5.5 | 3.3 | 6.6 | 6.0 | **5.1** | PROCEED WITH CAUTION |
| 6 | IDEA-07 Type-Conditioned Interventions | 5.0 | 3.7 | 6.4 | 6.0 | **5.0** | PROCEED WITH CAUTION |

## 逐 Idea 详细报告

### Rank 1: HARMBENCH-Train — PROCEED (7.6/10)

#### Module A: 新颖性
- **评分**: 8.5/10
- **关键差异化**: 训练时有害样本在线抑制的分解式 benchmark 目前空白明显。HarmBench (ICML 2024) 面向推理阶段安全/红队，AGT 面向认证框架，两者均与训练数据质量无关
- **最近竞品**: 无直接竞品
- **GPT-5.4 独立推荐**: PROCEED — 空白真实存在

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 空白明显，有社区价值；担忧合成操纵的真实性和维护成本
- Reviewer 2 (Empiricist): **Accept** — 能清理混乱文献的 benchmark；phase flip 和 batch interaction 维度尤其强
- Reviewer 3 (Theoretician): **Weak Reject** — 解释"谁失败"但不解释"为什么"；taxonomy 可能过早固化
- Meta Review: **Accept** — 若明显重排现有方法结论可到 spotlight
- Top risk: 合成-真实差距（realism gap）

#### Module C: 战略评估
- Longevity: 9/10 — benchmark 定义研究议程，持续时间最长
- Roadmap Viability: 8/10 — v2 扩展、竞赛、真实校准均可自然产出后续论文
- Application Grounding: 8/10 — 直接帮助方法选型
- Execution Uniqueness: 5/10 — benchmark 可被复制，先发优势重要
- Iteration Readiness: 9/10 — 基于现有数据集快速原型化

---

### Rank 2: Sentinel Subspaces — PROCEED (7.4/10)

#### Module A: 新颖性
- **评分**: 7.5/10
- **关键差异化**: streaming + validation-aligned low-rank geometry + persistence criterion 三者同时成立是新的。与 OGA 的区别在于在线、流式、带抑制动作
- **最近竞品**: OGA (ICML 2025) — 离线 gradient outlier，目标近但算法壳不同
- **GPT-5.4 独立推荐**: PROCEED — 比 OGA 更像方法新变体

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Accept** — streaming/scaling story 明确，可部署信号
- Reviewer 2 (Empiricist): **Weak Reject** — 可能只是"难样本检测器"的新说法，需区分 harmful/minority/hard-clean
- Reviewer 3 (Theoretician): **Accept** — 比"再造一个 score"更有机制感，sketch 误差有理论潜力
- Meta Review: **Accept** — solid ICML；理论+规模都强可到 spotlight
- Top risk: 把稀有干净样本误当 harmful

#### Module C: 战略评估
- Longevity: 8/10 — 训练中流式检测是持久问题
- Roadmap Viability: 8/10 — 理论、大规模系统、多模态扩展
- Application Grounding: 9/10 — 直接可部署，轻量级
- Execution Uniqueness: 6/10 — 流式 sketch + ML 训练交叉较稀少
- Iteration Readiness: 8/10 — CIFAR/Clothing1M 快速实验，sweep k

---

### Rank 3: Loss is Not Enough — PROCEED (7.1/10)

#### Module A: 新颖性
- **评分**: 7.0/10
- **关键差异化**: 将"loss 不够"从经验口号升级为 formal impossibility + sufficiency theorem
- **最近竞品**: Dynamic Loss-Based Reweighting (Sow et al., 2025) — 重叠在结论直觉但非定理形式
- **GPT-5.4 独立推荐**: PROCEED WITH CAUTION — 定理是否够 sharp 决定成败

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Reject** — 更像 diagnostic 非方法，梯度统计未必便宜
- Reviewer 2 (Empiricist): **Weak Accept** — 强负结果容易做，reproducibility 好
- Reviewer 3 (Theoretician): **Accept** — 干净的 impossibility + sufficiency 理论包
- Meta Review: **Weak Accept** — ICML theory/diagnostic poster
- Top risk: 假设过于理想化，深网中理论到经验桥接不足

#### Module C: 战略评估
- Longevity: 9/10 — 理论结果永不过时
- Roadmap Viability: 6/10 — 后续可做最优估计器，但范围有限
- Application Grounding: 6/10 — 间接指导实践
- Execution Uniqueness: 7/10 — 需要较强理论功底
- Iteration Readiness: 8/10 — 理论 + toy 实验迭代快

---

### Rank 4: Cascade Audits — PROCEED WITH CAUTION (6.1/10)

#### Module A: 新颖性
- **评分**: 6.5/10
- **关键差异化**: 预算约束下的最优选择性审计理论，不是又一个 score
- **最近竞品**: PDS (ICLR 2025) + CADS (arXiv:2510.16806) — 边界很近
- **GPT-5.4 独立推荐**: PROCEED WITH CAUTION — 需要强理论才能区分

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 部署导向强
- Reviewer 2 (Empiricist): **Weak Reject** — 阈值调参风险
- Reviewer 3 (Theoretician): **Weak Reject** — 可能是经典 sequential screening 再包装
- Meta Review: **Weak Accept** (边缘)
- Top risk: 与 PDS/CADS 重叠解释不清

#### Module C: 战略评估
- Longevity: 8/10 — 计算-质量权衡是永恒问题
- Roadmap Viability: 7/10 — 不同审计层、不同信号、不同规模
- Application Grounding: 8/10 — 直接面向产线
- Execution Uniqueness: 5/10 — 需要优化理论背景
- Iteration Readiness: 7/10 — 理论 + 小规模实验

---

### Rank 5: Batch-2 Warning — PROCEED WITH CAUTION (5.1/10)

#### Module A: 新颖性
- **评分**: 5.5/10
- **关键差异化**: 预训练曲率先验 vs 早期训练 loss/error
- **最近竞品**: EL2N/GraNd (NeurIPS 2021) — 容易被视为变体
- **GPT-5.4 独立推荐**: PROCEED WITH CAUTION

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 运维叙事强
- Reviewer 2 (Empiricist): **Strong Reject** — "2 步"可能是 benchmark artifact
- Reviewer 3 (Theoretician): **Reject** — 缺乏第一性原理
- Meta Review: **Reject** — 更适合 workshop 或 data-centric 小会
- Top risk: 打不过简单 baseline

#### Module C: 战略评估
- Longevity: 7/10 | Roadmap: 5/10 | Application: 9/10 | Uniqueness: 5/10 | Iteration: 7/10 = **6.6/10**

---

### Rank 6: Type-Conditioned Interventions — PROCEED WITH CAUTION (5.0/10)

#### Module A: 新颖性
- **评分**: 5.0/10
- **关键差异化**: 新意仅在 type-conditioned routing，四个动作都已有成熟前史
- **最近竞品**: Learning to Reweight + noisy label methods + gradient projection
- **GPT-5.4 独立推荐**: PROCEED WITH CAUTION

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 异质 harm 识别有部署意义
- Reviewer 2 (Empiricist): **Weak Reject** — ablation 负担巨大
- Reviewer 3 (Theoretician): **Strong Reject** — hand-crafted 分解，缺乏理论原理
- Meta Review: **Weak Reject** — 更适合 KDD/AAAI
- Top risk: taxonomy 任意性

#### Module C: 战略评估
- Longevity: 7/10 | Roadmap: 7/10 | Application: 8/10 | Uniqueness: 5/10 | Iteration: 5/10 = **6.4/10**

---

## 下一步

### PROCEED ideas (IDEA-09, IDEA-04, IDEA-05):
- 运行 `/idea-refine` 开发详细研究计划、实验设计和论文大纲
- IDEA-09 和 IDEA-04 可并行推进（互补：benchmark + 方法）

### PROCEED WITH CAUTION ideas (IDEA-08, IDEA-06, IDEA-07):
- IDEA-08: 需强化理论部分，证明 instance-optimal 或 regret bound
- IDEA-06: 需要更强的理论锚点解释 Fisher 残差与有害性的因果关系
- IDEA-07: 建议与 IDEA-09 合并——作为 benchmark 的方法论贡献部分
