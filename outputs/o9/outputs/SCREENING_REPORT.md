# 筛选报告

**方向**: 长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对 idea-gen 产出的 Top 6 ideas 进行了三模块深度筛选（新颖性验证 + ICML 审稿人模拟 + 战略评估）。

**核心发现**：
1. **IDEA-01（Internal Retrieval Geometry）以综合分 7.0 排名第一**，是唯一达到 PROCEED 阈值的 idea。三位模拟审稿人中两位给出 Accept 或以上，R3（理论家）给出 Strong Accept——这在模拟中极为罕见。其核心优势在于：解答了领域最根本的"为什么长上下文和RAG行为如此相似"这一未解之谜。
2. **IDEA-12（Credibility-Gap Law, 6.7）和 IDEA-04（Reasoning Commitments, 6.6）紧随其后**，均处于 PROCEED WITH CAUTION 区间。IDEA-12 有理论论文潜力但需避免沦为 heuristic；IDEA-04 有方法论价值但需严格区分于 test-time compute 增量。
3. **IDEA-10（Temporary Prior Surgery, 4.5）被建议 ABANDON**——与现有 activation steering 文献边界过薄，新颖性评分仅 3.5/10。
4. 外部 LLM（GPT-5.4）的新颖性排名与 ICML 模拟审稿人的排名高度一致，增强了结论的可信度。

**意外发现**：IDEA-02（Repulsion Fields）在 idea-gen 阶段排名第 2（He 16/20），但经深度筛选后降至第 4（综合 5.8）——主要因为 ICML 审稿人模拟中 R1 给出 Reject（纯诊断工具无部署价值），且新颖性被 CK-PLUG 和 CLEAR 压缩。这印证了"快速筛选≠深度验证"。

## 完整审稿人评审记录

详见 outputs/SCREENING_RANKED.md 中各 idea 的 Module B 部分。每个 idea 均包含三位审稿人的完整评审（校准层级、优点、弱点、裁决、改进建议）和 Meta Review。
