# Screening Results: Ranked Ideas

**Direction**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**Reviewer model**: gpt-5.4 (xhigh reasoning)

## Rankings

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-09: Identifiability Theory | 8.0 | 7.3 | 7.4 | 8.0 | **7.6** | PROCEED |
| 2 | IDEA-01: BiPPL Dual Logprob | 7.5 | 4.7 | 7.6 | 9.0 | **6.8** | CAUTION |
| 3 | IDEA-10: Channel Capacity | 8.5 | 5.3 | 7.2 | 7.0 | **6.8** | CAUTION |
| 4 | IDEA-07: Head Relay Failure | 7.0 | 4.7 | 6.4 | 6.0 | **5.9** | CAUTION |
| 5 | IDEA-05: Addressability | 4.5 | 3.3 | 6.0 | 10.0 | **5.5** | CAUTION |
| 6 | IDEA-04: Search-or-Solve | 6.0 | 3.3 | 5.8 | 8.0 | **5.4** | CAUTION |

## Detailed Per-Idea Reports

### Rank 1: IDEA-09 — Identifiability of Localization and Utilization Failures — PROCEED

#### Module A: Novelty
- **Score**: 8.0/10
- **Key differentiator**: 唯一提供形式化可辨识性定理的工作——证明仅凭 end-task accuracy 不可辨识两类失败分解，但在 oracle-highlight + matched relocation 干预下可辨识
- **Closest prior work**: Buchmann & Gurevych 2025 (经验分离 citation/response failure，无理论保证); Du et al. 2025 Sec. 6 明确指出 retrieval/problem-solving 二分"inconclusive"
- **核心claims全部 LIKELY NOVEL**: 无已发表论文给出黑盒场景下的可辨识性条件

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Accept — 黑盒友好，能指导评测设计；但干预集构造可能重
- **R2 (Empiricist)**: Accept — impossibility/sufficiency 边界清楚；matched relocation 是好的实验协议
- **R3 (Theoretician)**: Accept — 有真 theorem；直接回应 Du et al. 留下的理论空白
- **Meta-review**: **Accept** — 核心争议是"定理是否过于 stylized"，但理论贡献清晰。ICML 最重视的理论深度在此idea最强
- **Top risk**: 定理假设范围太窄，经验验证不充分

#### Module C: Strategic Fit
- Longevity: 9/10 — 理论基础，5年以上持续相关
- Roadmap Viability: 7/10 — Paper 2: optimal intervention design; Paper 3: non-parametric extensions
- Application Grounding: 6/10 — 间接指导评测设计和诊断工具开发
- Execution Uniqueness: 8/10 — 需要统计/因果推断专长，非所有团队可做
- Iteration Readiness: 7/10 — 定理证明+小规模验证，反馈周期合理

---

### Rank 2: IDEA-01 — BiPPL: Dual Logprob Decomposition — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 7.5/10
- **Key differentiator**: 首次用 oracle 条件化的 logprob 对比将长上下文退化分解为定位损失和使用损失
- **Closest prior work**: LongPPL (Fang et al. ICLR 2025, Sec. 2.1-2.2) — 单一 long-short salience 分数，不分两类失败; Du et al. 2025 Sec. 4-5 — 证明分离但未给诊断工具
- **需注意**: R&R (Agrawal et al. 2024), LongCite (Zhang et al. 2025) 已用类似的 oracle/citation 方法，但目标不同

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Accept — API-only、低成本、可直接指导调试
- **R2 (Empiricist)**: Weak Reject — API logprob 跨模型可比性差；分解可能只是描述性
- **R3 (Theoretician)**: Weak Reject — 缺 identifiability/causal grounding
- **Meta-review**: **Weak Accept** — 争议在于"真正分解"vs"强诊断启发式"
- **Top risk**: 缺理论支撑；oracle 泄漏；API logprob 异质性
- **建议**: 与 IDEA-09 结合——IDEA-09 提供理论基础，BiPPL 提供实践工具

#### Module C: Strategic Fit
- Longevity: 8/10 — 长上下文诊断需求持久
- Roadmap Viability: 8/10 — 诊断框架 → 干预优化 → 跨模态扩展
- Application Grounding: 8/10 — RAG调试、API评测直接可用
- Execution Uniqueness: 5/10 — API-only 降低门槛但也降低壁垒
- Iteration Readiness: 9/10 — 小时级反馈

---

### Rank 3: IDEA-10 — Evidence Channel Capacity — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 8.5/10 (6个idea中最高)
- **Key differentiator**: 首次用信息论"通道容量"框架将 know-but-don't-tell 从描述性现象升级为可量化的 locate/use 容量曲线
- **Closest prior work**: Lu et al. 2024 (证明 hidden state 知道位置但未量化容量); Context Channel Capacity (2603.07415) 是 CL 遗忘的信息论框架，方向不同
- **核心创新**: 将长上下文建模为低带宽信道，分别测量 bit-level 定位容量和使用容量

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Reject — 太 synthetic，工程可操作性弱
- **R2 (Empiricist)**: Weak Reject — code/bit 任务易被捷径利用
- **R3 (Theoretician)**: Accept — 第一性原理味道强，若形式化好非常 ICML
- **Meta-review**: **Weak Reject** — "理论漂亮"vs"生态效度不足"
- **Top risk**: synthetic criticism; 形式化不够硬; 对自然任务迁移失败
- **建议**: 必须证明容量曲线能预测真实 benchmark (RULER/Loong) 的退化形状

#### Module C: Strategic Fit
- Longevity: 9/10 — 信息论视角永恒
- Roadmap Viability: 8/10 — 容量定义 → scaling laws → capacity-aware training
- Application Grounding: 5/10 — 理论框架，间接应用
- Execution Uniqueness: 7/10 — 需要信息论功底
- Iteration Readiness: 7/10 — synthetic task 设计需要迭代

---

### Rank 4: IDEA-07 — Head Relay Failure — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 7.0/10
- **Key differentiator**: 首次定义 retrieval→reasoning head 的"relay score"并用它专门预测定位成功但使用失败的样本
- **Closest prior work**: Wu et al. ICLR 2025 (retrieval head 缺失→幻觉，但不研究 relay 断裂); HeadKV-R2 (头级别 R+R 评分，但用于 KV 压缩)
- **需注意**: 与 Wu et al. 区分度需在论文中充分论述

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Reject — 白盒、单模型，离部署远
- **R2 (Empiricist)**: Weak Reject — failure label 标注噪声大；1-2个模型不够
- **R3 (Theoretician)**: Weak Accept — 比"发现 retrieval heads"更进一步
- **Meta-review**: **Weak Reject** — "新机制"vs"证据可能太窄"
- **Top risk**: relay score 任意性; 跨模型泛化; 因果证据不足

#### Module C: Strategic Fit
- Longevity: 8/10 — 机制理解持久
- Roadmap Viability: 7/10 — 发现 → 修复 → 跨架构
- Application Grounding: 6/10 — 可指导模型设计
- Execution Uniqueness: 6/10 — 需 mechanistic 技能
- Iteration Readiness: 5/10 — GPU + 分析周期较长

---

### Rank 5: IDEA-05 — Addressability, Not Length — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 4.5/10
- **Key differentiator**: 正交结构干预分离定位和使用的 bottleneck
- **Closest prior work**: R&R (Agrawal et al. 2024) 已让模型先输出 passage numbers; LongCite (Zhang et al. 2025) 对上下文重编号做 citation extraction; Loong Spotlight Locating 已在测定位
- **风险**: 可能被视为 prompt engineering 而非 research contribution

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Reject — 便宜可部署但科学贡献薄
- **R2 (Empiricist)**: Reject — 行号改变 tokenization，confound 重
- **R3 (Theoretician)**: Reject — addressability 未被形式化
- **Meta-review**: **Reject** — 大效应实用发现无法抵消低新颖性
- **建议**: 降级为 IDEA-01/IDEA-09 论文中的一个 motivating experiment，而非独立论文

#### Module C: Strategic Fit
- Longevity: 5/10 — 可能被更好模型解决
- Roadmap Viability: 4/10 — 更像实验发现，非研究线
- Application Grounding: 8/10 — 直接可用
- Execution Uniqueness: 3/10 — 谁都能做
- Iteration Readiness: 10/10 — 极快

---

### Rank 6: IDEA-04 — Search-or-Solve? Hierarchical Sampling — PROCEED WITH CAUTION

#### Module A: Novelty
- **Score**: 6.0/10
- **Key differentiator**: 层次方差分解拆搜索/求解不确定性
- **Closest prior work**: R&R (Agrawal et al. 2024), ICR² (Qiu et al. 2025) 已做两阶段流程分解; Du et al. 2025 Sec. 5 做 retrieve-then-solve mitigation
- **风险**: 可能被视为"统计 bookkeeping"

#### Module B: Venue Simulation (ICML)
- **R1 (Applied)**: Weak Reject — 采样成本不低；span variance 可能只是 prompt instability
- **R2 (Empiricist)**: Reject — 温度/K/M 对结论过敏
- **R3 (Theoretician)**: Reject — ANOVA 不是机制解释
- **Meta-review**: **Reject** — 诊断实用性无法抵消理论薄
- **建议**: 作为 IDEA-01 的辅助验证方法，或降级为 Workshop paper

#### Module C: Strategic Fit
- Longevity: 6/10 — 取决于API采样可获取性
- Roadmap Viability: 5/10 — 较窄
- Application Grounding: 6/10 — 可用于 API 调试
- Execution Uniqueness: 4/10 — 容易被复制
- Iteration Readiness: 8/10 — API 采样即可

---

## Next Steps

### For PROCEED ideas (IDEA-09):
- 立即运行 `/idea-refine` 进行深度精炼
- **强烈建议**: 与 IDEA-01 (BiPPL) 合并为一篇论文——IDEA-09 提供理论 (identifiability theorem)，IDEA-01 提供实践工具 (diagnostic protocol)。这样论文同时有 theory + method + experiments，完美匹配 ICML

### For top CAUTION ideas (IDEA-01, IDEA-10):
- IDEA-01 与 IDEA-09 合并可将 venue score 从 4.7 提升至 6+
- IDEA-10 需要证明 synthetic → real benchmark 迁移才能站稳

### For lower CAUTION ideas (IDEA-07, IDEA-05, IDEA-04):
- IDEA-07 可作为独立的 mechanistic 论文投 NeurIPS（更包容 mechanistic work）
- IDEA-05 降级为 motivating experiment
- IDEA-04 降级为 Workshop paper 或辅助方法

### 推荐的 ICML 投稿策略
**首选方案**: IDEA-09 + IDEA-01 合并论文
- Title: "Separable Modeling of Evidence Localization and Utilization Failures in Long-Context LLMs: Theory and Diagnostics"
- 理论贡献: identifiability theorem (IDEA-09)
- 方法贡献: BiPPL diagnostic protocol (IDEA-01)
- 实验: 用 BiPPL 在 6+ 模型上验证定理预测；IDEA-05 作为 motivating experiment

**备选方案**: IDEA-10 独立论文 (HIGH risk / HIGH reward)
- 需要形式化到位 + 迁移实验成功
