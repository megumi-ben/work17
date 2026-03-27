# Filtered Research Ideas

**Direction**: 语义等价 schema 扰动下的 tool use 误差曲线：参数名重命名、字段重排与描述改写的受控测量(尽量低cpu资源)
**Date**: 2026-03-20
**Pipeline**: Generated 10 ideas -> Feasibility filter (10 pass) -> Novelty quick-check (9 pass, 1 NEEDS DEEPER CHECK) -> Impact filter (10 pass) -> Prof. He 4-dimension filter (10 pass, threshold 12/20) -> Anti-pattern check -> 6 surviving
**Landscape source**: outputs/LANDSCAPE.md (完整文献调研, 25 篇论文)
**Codex thread ID**: N/A (fallback mode — Codex MCP 不可用)

---

## Surviving Ideas (ranked by Prof. He composite score, descending)

### Rank 1: SchemaSpread: Tool Schema 语义等价扰动的因子诊断 (IDEA-01)

- **Thesis**: We show that LLM tool-calling accuracy is differentially sensitive to three semantically equivalent schema perturbation dimensions by constructing the first controlled factorial experiment.
- **Gap addressed**: G1 (因子实验缺失), G2 (FormatSpread 未扩展到 schema), G4 (SGD-X 方法论未迁移)
- **Core mechanism**: 将 FormatSpread 方法论迁移到 tool schema。三维正交扰动：参数名重命名（camelCase ↔ snake_case ↔ 同义词替换）、字段重排（random/reverse/alphabetical）、描述改写（GPT 改述 + BERTScore 控制）。在 BFCL 200+ 函数上执行全因子实验。
- **Non-obvious because**: 怀疑者认为 tool-use SFT 已解决格式鲁棒性。但 Sclar et al. 在 NL prompt 上证明 76pp 敏感性，SGD-X 在对话 schema 上证明泛化失败，且无证据表明 tool schema SFT 覆盖了足够变体。
- **Contribution type**: diagnostic / empirical finding
- **Risk**: LOW — 首个受控测量，无论正负结果均有价值
- **Effort**: 4-6 person-weeks
- **Closest work**: SGD-X (Lee et al., AAAI 2022) — delta: tool calling 领域 + 因子隔离 + 连续测量 + 多模型
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #1**: 直接填补 4 个 HIGH confidence gap，实验设计清晰，低风险高收益，且负面结果（模型已对 schema 鲁棒）同样是重要发现。这是整个研究方向的奠基性工作。

---

### Rank 2: Schema Invariance Score (SIS): Tool-Schema 鲁棒性的标准化指标 (IDEA-05)

- **Thesis**: We propose Schema Invariance Score (SIS), a standardized metric quantifying model robustness to semantically equivalent schema transformations, showing it captures meaningful inter-model differences that raw accuracy cannot.
- **Gap addressed**: G1 (标准化测量缺失), G3 (benchmark 不控制 schema 形式)
- **Core mechanism**: SIS = 1 - Var(accuracy | K variants) / E(accuracy)。定义标准 schema 变换操作集。为 BFCL 每个工具生成 K=10 等价变体。发布 SchemaSpread-Bench 作为 companion benchmark。
- **Non-obvious because**: 准确率混淆了任务难度与 schema 敏感性。SIS 隔离了 schema 敏感性成分，类似 coefficient of variation 但针对 schema 不变性定制。
- **Contribution type**: new method / diagnostic
- **Risk**: MEDIUM — 指标可能无法有效区分模型（但这本身也是发现）
- **Effort**: 5-6 person-weeks
- **Closest work**: SGD-X 的 schema sensitivity metric — delta: tool calling 泛化 + 跨扰动标准化 + 可复用 benchmark
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无。注意与 IDEA-01 高度互补——IDEA-01 提供实验数据，IDEA-05 提供标准化指标。最佳策略是合并为同一篇论文。
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #2**: 提供了 IDEA-01 缺少的指标形式化。SIS 作为新的评估维度可以被整个 tool-use 社区采用，具有 benchmark 论文的长尾影响力。

---

### Rank 3: Schema 扰动的剂量-响应曲线与相变检测 (IDEA-04)

- **Thesis**: We show that tool-calling error exhibits phase-transition behavior as schema perturbation intensity increases, with error remaining stable under mild perturbation then jumping sharply at a critical threshold.
- **Gap addressed**: G5 (缺少扰动强度的连续测量)
- **Core mechanism**: 将扰动强度定义为连续变量：重命名比例 [0,1]、重排距离 (Kendall tau) [0,1]、描述改写程度 (1-BERTScore) [0,~0.5]。在 10+ 强度级别测量 FC 准确率。用 breakpoint regression 检测相变点。
- **Non-obvious because**: 多数人假设线性退化。但相变（改 1 个参数 = 正常，改 3 个 = 灾难）揭示了 schema 理解的容量上限，对架构设计有深远影响。
- **Contribution type**: empirical finding / new formulation
- **Risk**: MEDIUM — 相变可能不存在（但连续曲线本身就是首次测量）
- **Effort**: 4-5 person-weeks
- **Closest work**: Sclar et al. FormatSpread — delta: 连续强度测量 + tool schema + 相变分析
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #3**: 超越二值比较，建立了扰动强度与误差的函数关系。如果发现相变点，这是一个具有高引用潜力的发现（"你可以安全地改名 X 个参数，但不能改 Y 个"这样的实用指南）。

---

### Rank 4: Schema 扰动 × 任务复杂度：多步 Tool Use 中的超线性脆弱性 (IDEA-07)

- **Thesis**: We show that schema perturbation effects compound superlinearly with task complexity — the same perturbation causing 5% error in single-step tool calling causes 20%+ error in multi-step chains.
- **Gap addressed**: G9 (扰动 × 复杂度的交互效应)
- **Core mechanism**: 利用 BFCL 的 simple/parallel/nested 分类和 FuncBenchGen 的 DAG 结构。在每个复杂度级别施加相同 schema 扰动。计算 error_k / error_1 比率。分析误差放大发生在哪个步骤（参数传递 vs 工具选择）。
- **Non-obvious because**: 独立噪声假设 → 线性增长。但 FuncBenchGen 已发现"传播过时参数值"问题——schema 混淆可能在步骤间乘法放大。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 可能只发现线性增长
- **Effort**: 4-5 person-weeks
- **Closest work**: FuncBenchGen (ICLR 2026) — delta: schema 扰动作为受控变量 + 复杂度交互
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 3 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #4**: Multi-step agent 是 2025-2026 的热门部署场景。如果 schema 扰动效应在多步中超线性放大，这对 agent 可靠性设计有直接且紧迫的影响。

---

### Rank 5: JSON Schema 字段排序的位置偏差 (IDEA-02)

- **Thesis**: We show that LLM tool-calling accuracy exhibits a "lost-in-the-middle" positional bias for JSON schema fields — parameters in the middle of the schema are filled less accurately.
- **Gap addressed**: G7 (字段排列顺序效应完全未被研究)
- **Core mechanism**: 选取参数数量 ≥ 5 的工具定义。系统地将目标参数放在首位/中间/末尾。测量各位置的填充准确率。绘制位置-准确率曲线，与 "Lost in the Middle" U 型曲线对比。
- **Non-obvious because**: JSON 开发者假设键顺序无关。但 LLM 是序列模型，attention 对位置敏感。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验极简，正负结果均有价值
- **Effort**: 2-3 person-weeks
- **Closest work**: "Lost in the Middle" (Liu et al., 2024) — delta: 从检索文档到 JSON schema 字段
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #5**: 最简实验（2-3 周），适合作为快速先导研究。发现本身高度可操作（"把重要参数放在 schema 首位"这样的 1 句话实用建议）。

---

### Rank 6: Adversarial Schema Search: 语义等价空间中的最优/最差 Schema (IDEA-10)

- **Thesis**: We show that the gap between the best and worst semantically equivalent schema for a given task exceeds 30 percentage points by using beam search over schema transformations.
- **Gap addressed**: G1
- **Core mechanism**: 定义语义等价 schema 变换的离散搜索空间。使用 beam search (width=5) 搜索最大化/最小化 FC 准确率的 schema。报告 max-min gap 作为脆弱性上界。
- **Non-obvious because**: 随机扰动测量的是"平均"敏感性，低估了实际脆弱性。定向搜索找到的是最坏情况——对安全评估更重要。
- **Contribution type**: empirical finding / diagnostic
- **Risk**: HIGH — 搜索空间大，需要较多 API 调用；gap 可能比预期小
- **Effort**: 5-6 person-weeks
- **Closest work**: "Tool Preferences are Unreliable" (Faghih et al., EMNLP 2025) — delta: 系统搜索 vs 手动编辑 + FC 准确率 vs 工具选择
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: ⚠️ **Scale-dependent**: beam search 需要较多 API 调用（估计 ~5000 次/模型），对于闭源模型可能有 API 成本。缓解方案：限制搜索空间（只在 top-50 工具上搜索）或使用开源模型。
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #6**: 量化了最坏情况脆弱性，这是 IDEA-01 的"平均敏感性"测量的重要补充。但 API 成本和搜索效率是实际挑战。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-06 | Description 改写的信息论分析 | He Filter (14/20, 未被淘汰但排名低) + Risk Assessment | He Score 14/20 可通过但风险 HIGH：理论界可能太松，不够 informative。Application 分 3/5 拖后腿。适合作为 IDEA-01 的理论扩展章节而非独立论文。 |
| IDEA-03 | 命名风格彩票 | He Filter (13/20) + Scope | He Score 13/20 勉强通过。Uniqueness 2/5（任何实验室都能做）和 Longevity 3/5（趋势依赖）拖后腿。Novelty NEEDS DEEPER CHECK（代码分析领域有相关工作）。建议纳入 IDEA-01 作为"重命名"维度的细化子实验。 |
| IDEA-08 | Schema Canonicalization | He Filter (13/20) + Anti-pattern | He Score 13/20。Uniqueness 2/5（方法太简单，缺乏技术壁垒）。⚠️ Anti-pattern: 可能是 "A+B stitching"（规范化 + tool calling = ?）。但作为 IDEA-01 发现问题后的"解法"章节非常合适。 |
| IDEA-09 | Schema Sensitivity 指纹图 | He Filter (13/20) + Risk | He Score 13/20。风险 HIGH（训练方法论关联无法验证）。Application 3/5 和 Uniqueness 3/5 均不突出。有趣但投机性太强，适合作为 IDEA-01 实验结果的"讨论"章节。 |

---

## Risk Distribution of Survivors

| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 1 | IDEA-10 |
| MEDIUM | 3 | IDEA-04, IDEA-05, IDEA-07 |
| LOW | 2 | IDEA-01, IDEA-02 |

---

## Suggested Next Steps

1. **最佳策略**: 将 IDEA-01 + IDEA-05 合并为一篇旗舰论文（SchemaSpread: 实验 + SIS 指标 + benchmark），将 IDEA-02、IDEA-04 的关键发现作为论文的补充实验章节
2. Run `/idea-screen` 对 top 2 ideas (IDEA-01+05 合并, IDEA-04) 进行深度多维筛选
3. Run `/idea-refine` 对 #1 ranked idea 进行迭代精炼
4. IDEA-07 (多步超线性脆弱性) 可作为独立的 follow-up 工作

---

## Methodology Notes
- **Brainstorming model**: Claude (fallback mode) — Codex MCP 不可用（gpt-5.4 额度耗尽），单模型生成，多样性可能低于双模型模式
- **Filtering pipeline**: Feasibility -> Novelty quick-check (2-4 searches/idea) -> Impact ("So What?") -> Prof. He 4-dimension (threshold: 12/20) -> Anti-pattern check
- **Novelty checks are quick**; run `/idea-screen` for deep novelty verification via multi-source cross-check
- **Prof. He scores reflect researcher-agnostic assessment** (Passion 维度默认 3/5，因用户未提供偏好信息)
- **关键建议**: IDEA-01 + IDEA-05 合并后覆盖 G1-G4 四个 HIGH confidence gap，形成对 ICML 有竞争力的完整贡献
