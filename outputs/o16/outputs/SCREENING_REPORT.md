# 筛选报告

**方向**: 模型知识编辑的涟漪效应：单点修改对关联知识的级联影响
**会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**综合分权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对 6 个经过初步筛选的 idea 进行了三模块深度评估：新颖性验证（Module A，通过 gpt-5.4 交叉验证）、ICML 审稿人模拟（Module B，3 位审稿人 + Meta Review）、战略适配评估（Module C，5 维度量化）。

**结果总结**：1 个 idea 获得 PROCEED 推荐（EditShadow, 7.8/10），3 个获得 PROCEED WITH CAUTION（Latent Ripple Graphs 6.5, Commutator Theory 6.5, Causal Mediation 5.9），2 个 ABANDON（Budgeted Ripple 4.6, Deliberation Amplifies 3.8）。

**核心发现**：EditShadow 是唯一通过所有三个模块强检验的 idea——新颖性充分（7/10），ICML 审稿人 Meta Review 给出 Accept，且战略维度全面优秀。其"预编辑安全预测"的定位在知识编辑领域属于真正的范式转变（从事后评估到事前预测）。排名 2-4 的 idea 各有亮点但都有明确的改进方向需要在 refine 阶段解决。

**意外发现**：Deliberation Amplifies（初始 He 评分 15/20）在深度筛选后暴跌至 3.8——原因是 RippleCOT、EditCoT、CaKE、DeCoT 等已有工作已覆盖大部分现象空间，新颖性严重不足（3/10）。这验证了深度筛选的价值：初步评估中看起来有趣的 idea 可能在文献深查后被淘汰。

## 详细报告

（详见 outputs/SCREENING_RANKED.md 中的完整 per-idea 分析）

## 综合评估矩阵

| 排名 | Idea | 新颖性 | R1 | R2 | R3 | Meta | 会议分 | 战略分 | 可行性 | 综合分 | 建议 |
|------|------|--------|-----|-----|-----|------|--------|--------|--------|--------|------|
| 1 | EditShadow | 7 | Accept | WA | SA | Accept | 8.0 | 8.0 | 8 | **7.8** | PROCEED |
| 2 | Latent Ripple | 6 | WR | WA | Accept | WA | 6.0 | 7.4 | 7 | **6.5** | CAUTION |
| 3 | Commutator | 5 | WR | WA | Accept | WA | 6.0 | 7.6 | 8 | **6.5** | CAUTION |
| 4 | Causal Med. | 6 | WR | WA | Reject | WR | 4.3 | 7.2 | 7 | **5.9** | CAUTION |
| 5 | Budgeted | 4 | WR | Reject | Reject | Reject | 3.3 | 6.2 | 6 | **4.6** | ABANDON |
| 6 | Deliberation | 3 | Reject | WR | SR | Reject | 2.7 | 5.6 | 5 | **3.8** | ABANDON |

（WA=Weak Accept, WR=Weak Reject, SA=Strong Accept, SR=Strong Reject）

## 交叉模型验证发现的新竞争对手

通过 gpt-5.4 的深度新颖性验证，发现以下初步调研中未覆盖的重要相关工作：
- **PRUNE** (ICLR 2025): 通过 edited-matrix conditioning 解释 sequential degradation（与 Commutator Theory 竞争）
- **O-Edit** (2024): 正交化更新方向减少干扰（与 Commutator Theory 竞争）
- **SAKE** (ACL 2025): 用 activation steering 跨 paraphrase 编辑（与 Latent Ripple Graphs 竞争）
- **EditCoT** (EMNLP 2025): 通过 CoT refinement 做知识编辑（与 Deliberation Amplifies 竞争）
- **CaKE** (EMNLP 2025): 编辑知识必须整合进推理回路（与 Deliberation Amplifies 竞争）
- **REACT** (EMNLP 2025): 显式可控调优保持编辑范围（与 Budgeted Ripple 竞争）
- **RuleEdit** (ACL 2025): 控制规则级泛化（与 Budgeted Ripple 竞争）
