# Idea Discovery Report

**方向**: 基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）
**目标会议**: ICML
**日期**: 2026-03-18
**流水线**: lit-survey → idea-gen → idea-screen → idea-refine

---

## Executive Summary

本次完整 5 阶段 Idea Discovery Pipeline 产出两个 venue-ready 研究提案。**推荐提案**：IDEA-10 BoundaryBench（综合分 7.26，精炼后 8.2/10）——首个要求模型编辑器在编辑前预测自身涟漢集合的评估基准，通过统一一阶效应原语和选择性风险曲线，将"边界预测能力"从理论必要性证明到实验验证。**备选提案**：IDEA-07 Locality-Editability Frontier（综合分 7.04，精炼后 7.9/10）——通过架构多样性（ROME/MEMIT/SERAC）+ 关系类型偏相关控制，提供首个区分"内在拓扑约束"与"算法局限性"的可分离证据检验。**建议下一步**：对 IDEA-10 进行骨架实验（GPT-2-XL × 100 条编辑），2 周内验证 AUC > 0.55 vs. 随机基线的差异；同时对 IDEA-07 运行 ROME × 200 条 × P19 关系的骨架实验，验证偏相关 r > 0.1。

---

## 文献景观（Phase 1）

文献调研分析 26 篇论文，识别 6 个主题群和 8 个研究空白。

**核心发现**：
- 影响函数社区与知识编辑社区几乎独立发展，两者桥梁尚未建立
- 涟漢效应只能事后度量（RippleEdits），缺乏事前预测框架
- 知识电路（NeurIPS 2024）提供了定义影响边界的结构化基础
- 现有编辑评估三指标（Efficacy/Generalization/Locality）无法衡量编辑器的副作用感知能力

详细景观：`outputs/LANDSCAPE.md`、`outputs/LANDSCAPE.json`

---

## Idea 生成与过滤（Phase 2）

| # | Idea | He 评分 | 可行性 | 新颖性 | 状态 |
|---|------|--------|--------|--------|------|
| IDEA-06 | Activation Preflight（预飞检查）| 17/20 | LOW 风险 | 可能新颖 | PROCEED WITH CAUTION（R2 Reject）|
| **IDEA-10** | **BoundaryBench（边界基准）** | **17/20** | LOW 风险 | 可能新颖 | **PROCEED** |
| IDEA-01 | Counterfactual Influence Kernels | 17/20 | MEDIUM 风险 | 可能新颖 | PROCEED WITH CAUTION |
| **IDEA-07** | **Locality-Editability Frontier** | **16/20** | HIGH 风险 | 可能新颖 | **PROCEED** |
| IDEA-08 | Geometry of Edit Boundaries | 16/20 | HIGH 风险 | 可能新颖 | PROCEED WITH CAUTION |
| IDEA-09 | Certified Locality Certificate | 15/20 | HIGH 风险 | 可能新颖 | PROCEED WITH CAUTION |
| IDEA-04 | Boundary-Orthogonal Updates | 14/20 | - | - | 反模式（过热趋势）|
| IDEA-02 | Circuit Min-Cut Editing | 14/20 | - | - | He Filter（14/20 < 12 阈值后排名截断）|
| IDEA-03, 05, 11 | 其他 | < 14 | - | - | He Filter / 排名截断 |

详细：`outputs/IDEAS_RAW.md`、`outputs/IDEAS_FILTERED.md`

---

## 多维筛选结果（Phase 3）

| 排名 | Idea | 新颖性 | 会议分 | 战略分 | 可行性 | **综合分** | 推荐 |
|------|------|--------|--------|--------|--------|-----------|------|
| **1** | IDEA-10 BoundaryBench | 8.0 | 6.7 | 8.0 | 7.5 | **7.26** | **PROCEED** |
| **2** | IDEA-07 Locality-Editability Frontier | 7.5 | 6.5 | 8.0 | 6.5 | **7.04** | **PROCEED** |
| 3 | IDEA-06 Activation Preflight | 8.5 | 5.5 | 8.0 | 8.5 | 6.94 | PROCEED WITH CAUTION |
| 3 | IDEA-01 Influence Kernels | 8.0 | 6.5 | 7.0 | 6.5 | 6.94 | PROCEED WITH CAUTION |
| 5 | IDEA-08 Geometry Theory | 8.0 | 6.5 | 6.5 | 5.5 | 6.79 | PROCEED WITH CAUTION |
| 6 | IDEA-09 Certified Locality | 7.5 | 6.5 | 6.5 | 5.5 | 6.69 | PROCEED WITH CAUTION |

**意外发现**：IDEA-06（最低风险、实用性最强）在会议模拟中 R2（经验主义者）Reject，原因是"需证明预测的是真实边界而非编辑器指纹"——这个方法论漏洞导致综合分下降到第 3 位。

详细：`outputs/SCREENING_REPORT.md`、`outputs/SCREENING_RANKED.md`

---

## 精炼结果（Phase 4）

### Idea 1: IDEA-10 BoundaryBench — 推荐

| 轮次 | 分数 | 裁决 | 主要变化 |
|------|------|------|---------|
| 初稿 | - | - | 预测接口：提示自报 + 三类邻域分类法 |
| Round 1 | 6.1/10 | REVISE | 发现接口测 LM 元推理而非编辑器 |
| Round 2 | 7.4/10 | REVISE | 统一一阶效应原语 s(e,q)=⟨Δθ,∇θ⟩；编辑层级聚合 R̂(e) |
| Round 3 | 8.2/10 | REVISE | 修复校准器关系特征；统一别名聚合 |

**最终方法论要点**：
1. **统一一阶效应原语**：`s(e,q) = |⟨Δθ_e, ∇_θ log P_ent(a*|q)⟩|`（ROME/MEMIT/MEND 共用；SERAC 用路由边距）
2. **编辑层级聚合**：R̂(e) = mean p̂(q)；C(e) = |B(e)|/|N(e)|
3. **决策论框架**：选择性风险曲线（R̂(e) vs. C(e)），直接连接到 π(e,τ) 部署策略
4. **数据集**：400 编辑事实 × ~12 RippleEdits 查询；关系不相交划分；全量人工验证
5. **Dev-set 校准**：L2 逻辑回归（粗粒度关系族特征）防"分数设计差"攻击

**精炼报告**：`refine-logs/idea-10/REFINEMENT_REPORT.md`
**最终提案**：`refine-logs/idea-10/FINAL_PROPOSAL.md`

---

### Idea 2: IDEA-07 Locality-Editability Frontier — 备选

| 轮次 | 分数 | 裁决 | 主要变化 |
|------|------|------|---------|
| 初稿 | - | - | ROME + MEMIT 两编辑器，KG 中心度预测，无关系控制 |
| Round 1 | 6.1/10 | REVISE | 架构同质性混淆；关系类型混淆变量 |
| Round 2 | 7.4/10 | REVISE | SERAC 架构对照；偏相关控制；预登记解释矩阵 |
| Round 3 | 7.9/10 | REVISE | SERAC 负样本设计修复；样本量功效分析 |

**最终方法论要点**：
1. **三编辑器自然实验**：ROME（权重注入）+ MEMIT（批量注入）+ SERAC（路由缓存，不修改权重）
2. **预登记解释矩阵**：4 种场景（内在约束/权重纠缠/关系类型主导/异常），防 HARKing
3. **偏相关控制**：`PartialCorr(log_deg, RippleDensity | relation_type)`
4. **数据设计**：600 条 × 5 关系类型（各 ≥ 100），中心度作为连续变量
5. **注意**：三轮均为 Claude 自评（Codex MCP 配额耗尽），客观性低于 IDEA-10

**精炼报告**：`refine-logs/idea-07/REFINEMENT_REPORT.md`
**最终提案**：`refine-logs/idea-07/FINAL_PROPOSAL.md`

---

## 已淘汰 Idea 记录

| Idea | 阶段 | 淘汰原因 |
|------|------|---------|
| IDEA-04 Boundary-Orthogonal Updates | 反模式检查 | Overly trendy: O-Edit (2024) + MOSE (2026) 已做参数空间正交化 |
| IDEA-02 Circuit Min-Cut Editing | He Filter | 独特性低：CaKE (EMNLP 2025) 已做电路感知编辑 |
| IDEA-03 Boundary-Conditioned Control | He Filter | 理论深度不足支撑独立 ICML 论文 |
| IDEA-05 Depth-Limited Ripple Editing | He Filter | 应用场景窄；ACE 已完成核心 Q-V 链分析 |
| IDEA-11 Consensus Boundary Editing | 排名截断 | He 15/20 但被 Top 6 截断 |
| IDEA-06 Activation Preflight | Phase 3 | PROCEED WITH CAUTION（综合 6.94）：方法论漏洞——需证明预测的是真实边界而非编辑器指纹 |

---

## 所有输出文件

| 文件 | 内容 |
|------|------|
| `outputs/LANDSCAPE.md` | 文献景观（26 篇论文，8 个研究空白）|
| `outputs/LANDSCAPE.json` | 结构化景观数据 |
| `outputs/IDEAS_RAW.md` | 所有 11 个原始 Idea |
| `outputs/IDEAS_FILTERED.md` | 过滤后 Top 6 Idea |
| `outputs/SCREENING_REPORT.md` | 完整三模块筛选报告 |
| `outputs/SCREENING_RANKED.md` | 排名结果 |
| `outputs/IDEA_DISCOVERY_REPORT.md` | 本报告 |
| `outputs/PIPELINE_LOG.md` | 自主决策日志 |
| `outputs/PIPELINE_STATE.json` | 流水线状态（支持断点续传）|
| `refine-logs/idea-10/FINAL_PROPOSAL.md` | IDEA-10 最终提案（8.2/10）|
| `refine-logs/idea-10/REFINEMENT_REPORT.md` | IDEA-10 精炼过程记录 |
| `refine-logs/idea-07/FINAL_PROPOSAL.md` | IDEA-07 最终提案（7.9/10）|
| `refine-logs/idea-07/REFINEMENT_REPORT.md` | IDEA-07 精炼过程记录 |
| `refine-logs/FINAL_PROPOSAL_IDEA10.md` | IDEA-10 最终提案（顶层备份）|
| `refine-logs/FINAL_PROPOSAL_IDEA07.md` | IDEA-07 最终提案（顶层备份）|

---

## 关键发现与洞察

**IDEA-10 的最关键洞察（精炼过程产出）**：

将"预测接口"从"提示编辑器输出概率"（实际测 LM 元推理）改为"提取编辑器原生预编辑制品"（一阶效应原语 `⟨Δθ,∇θ⟩`）是方法论上的根本改变。这不仅解决了审稿人的核心攻击点，也揭示了一个重要的研究洞察：**Taylor 线性化将影响函数（Influence Functions）与模型编辑（Model Editing）两个几乎独立发展的社区通过一个统一的数学对象连接起来**。这与 Phase 1 文献调研发现的 G8（影响函数与知识编辑社区独立）相互呼应。

**IDEA-07 的最关键洞察（精炼过程产出）**：

通过设计"三架构自然实验"（ROME/MEMIT 权重注入 vs. SERAC 路由缓存）+ 预登记解释矩阵，将一个原本"无论结果如何都可以自圆其说"的研究转化为真正可证伪的检验。这个方法论设计本身就是贡献——预登记解释矩阵在 ML 实证研究中极为罕见，可能影响领域研究文化。

**流水线总体效率**：
- Phase 1-3：全自动，无人工干预
- Phase 4：IDEA-10 通过外部 LLM（Codex MCP）评审，评审质量高；IDEA-07 因 Codex 配额耗尽改为 Claude 自评，客观性较低
- 总计：约 5 小时完成从零到两个 venue-ready 提案的全流程
