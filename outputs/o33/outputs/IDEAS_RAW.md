# Generated Research Ideas (Raw)

**Direction**: 语义等价 schema 扰动下的 tool use 误差曲线：参数名重命名、字段重排与描述改写的受控测量(尽量低cpu资源)
**Date**: 2026-03-20
**Model**: Claude (fallback mode — Codex MCP 不可用，单模型生成，多样性可能降低)
**Landscape source**: outputs/LANDSCAPE.md (完整文献调研)
**Ideas generated**: 10
**Codex thread ID**: N/A (fallback mode)

---

## IDEA-01: SchemaSpread: Tool Schema 语义等价扰动的因子诊断

- **Thesis**: We show that LLM tool-calling accuracy is differentially sensitive to three semantically equivalent schema perturbation dimensions (参数名重命名、字段重排、描述改写) by constructing the first controlled factorial experiment with separate error curves for each dimension.
- **Gap addressed**: G1 (缺少隔离三维扰动的因子实验), G2 (FormatSpread 未扩展到 tool schema), G4 (SGD-X 方法论未迁移)
- **Core mechanism**: 将 Sclar et al. 的 FormatSpread 方法论迁移到 tool schema 领域。定义三个正交扰动维度：(a) 参数名重命名（camelCase ↔ snake_case ↔ PascalCase ↔ 同义词替换），(b) 字段重排（random shuffle, reverse, alphabetical），(c) 描述改写（GPT 改述 + BERTScore 控制语义等价性）。在 BFCL 的 200+ 函数定义上执行全因子实验，测量各维度的独立效应和交互效应。
- **Non-obvious because**: 怀疑者会说"现代 LLM 经过大量 tool-use SFT，应该对格式鲁棒"。但 Sclar et al. 在 NL prompt 上证明了 76pp 的格式敏感性，且没有证据表明 tool schema 的 SFT 覆盖了足够的格式变体。此外，SGD-X 在对话 schema 上已经证明了类似的泛化失败。
- **Contribution type**: diagnostic / empirical finding
- **Risk**: LOW — 无论结果如何（高敏感/低敏感/维度差异），都是首个受控测量，具有发表价值
- **Effort**: 4-6 person-weeks
- **Closest work**: SGD-X (Lee et al., AAAI 2022) — delta: tool calling 领域 + 因子隔离（SGD-X 不区分扰动维度）+ 连续测量 + 多模型

---

## IDEA-02: JSON Schema 字段排序的位置偏差：Tool Calling 中的 Lost-in-the-Middle 效应

- **Thesis**: We show that LLM tool-calling accuracy exhibits a "lost-in-the-middle" positional bias for JSON schema fields — parameters defined in the middle of the schema are filled less accurately than those at the beginning or end.
- **Gap addressed**: G7 (JSON schema 字段排列顺序对 tool calling 的影响完全未被研究)
- **Core mechanism**: JSON 规范中键的顺序无语义，但 LLM 将 schema 处理为序列化文本。选取参数数量 ≥ 5 的工具定义，系统地将目标参数放在不同位置（首位/中间/末尾），测量各位置的参数填充准确率。绘制位置-准确率曲线，与 Liu et al. (2024) 的 "Lost in the Middle" U 型曲线对比。
- **Non-obvious because**: JSON 解析器不关心键顺序，开发者自然假设 LLM 也不关心。但 LLM 是序列模型，attention 机制对位置敏感。此外，Transformer 的位置编码理论上可能使中间位置的键被注意力稀释。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验设计清晰，正面结果（有位置偏差）和负面结果（无偏差）都有价值
- **Effort**: 2-3 person-weeks
- **Closest work**: "Lost in the Middle" (Liu et al., 2024) — delta: 从检索文档迁移到 JSON schema 字段，首次在 tool calling 中测量

---

## IDEA-03: Function Calling 中的命名风格彩票

- **Thesis**: We show that parameter naming convention (camelCase, snake_case, PascalCase, kebab-case) causes statistically significant and model-specific accuracy variations in LLM function calling.
- **Gap addressed**: G6 (参数名命名风格对 FC 准确率的影响未被定量测量)
- **Core mechanism**: 构建 4 种命名风格 × 6+ 模型 × 200+ 工具定义的全因子矩阵。使用 BFCL 的评估框架（AST matching + execution verification）测量准确率。分析是否存在"命名风格彩票"效应：对特定模型最优的命名风格对另一模型可能最差。
- **Non-obvious because**: MCP 生态中 >90% 使用 snake_case，开发者可能默认这是最优选择。但如果某些模型的预训练语料以 camelCase 为主（如 JavaScript 为主的语料），snake_case 可能反而不利。
- **Contribution type**: empirical finding
- **Risk**: LOW — 直接的实验设计
- **Effort**: 2-3 person-weeks
- **Closest work**: "How Does Naming Affect LLMs on Code Analysis Tasks?" (2023) — delta: tool calling 而非代码分析，系统化的命名风格 × 模型矩阵

---

## IDEA-04: Schema 扰动的剂量-响应曲线与相变检测

- **Thesis**: We show that tool-calling error exhibits phase-transition behavior as schema perturbation intensity increases — error remains stable under mild perturbation then jumps sharply at a critical threshold — by constructing continuous dose-response curves across three perturbation dimensions.
- **Gap addressed**: G5 (缺少扰动强度的连续测量，无法建立剂量-响应关系)
- **Core mechanism**: 将扰动强度定义为连续变量：(a) 重命名比例 = 被重命名的参数数 / 总参数数，从 0 到 1；(b) 重排距离 = 置换的 Kendall tau 距离，从 0 到 1；(c) 描述改写程度 = 1 - BERTScore(原始, 改写)，从 0 到 ~0.5。在每个强度级别上测量 FC 准确率，绘制连续曲线。用统计检验检测是否存在相变点（breakpoint regression）。
- **Non-obvious because**: 大多数研究者假设误差随扰动强度线性增长。但如果存在相变（例如改名 1 个参数无影响，改名 3 个参数导致灾难性失败），这揭示了 LLM 的 schema 理解存在容量上限——这是对架构设计有深远影响的发现。
- **Contribution type**: empirical finding / new formulation
- **Risk**: MEDIUM — 相变可能不存在（但渐进退化的连续曲线本身也是有价值的首次测量）
- **Effort**: 4-5 person-weeks
- **Closest work**: Sclar et al. FormatSpread (ICLR 2024) — delta: 连续强度测量 + tool schema 领域 + 相变分析

---

## IDEA-05: Schema Invariance Score (SIS): Tool-Schema 鲁棒性的标准化指标

- **Thesis**: We propose Schema Invariance Score (SIS), a standardized metric that quantifies a model's robustness to semantically equivalent schema transformations, and show it captures meaningful differences between model families that raw accuracy cannot.
- **Gap addressed**: G1 (缺少标准化测量), G3 (benchmark 不控制 schema 表面形式)
- **Core mechanism**: 定义 SIS = 1 - Var(accuracy | K schema variants) / E(accuracy)。提供一组标准 schema 变换操作（命名规范化、字段排列置换、描述同义改写）。为 BFCL 中的每个工具生成 K=10 个等价变体。SIS 范围 0（极度敏感）到 1（完全不变）。发布 companion benchmark SchemaSpread-Bench。
- **Non-obvious because**: 为什么不直接用准确率？因为准确率混淆了任务难度和 schema 敏感性。SIS 通过测量"同一任务在不同等价 schema 下的方差"来隔离 schema 敏感性成分。这类似于 coefficient of variation，但针对 schema 不变性定制。
- **Contribution type**: new method / diagnostic
- **Risk**: MEDIUM — 指标可能无法有效区分模型（但如果所有模型都同样敏感/不敏感，这本身就是重要发现）
- **Effort**: 5-6 person-weeks
- **Closest work**: SGD-X 的 schema sensitivity metric — delta: 泛化到 tool calling + 标准化跨扰动类型 + 发布为可复用 benchmark

---

## IDEA-06: Description 改写的信息论分析：Token 分布散度与 FC 错误率的定量关系

- **Thesis**: We show that tool-calling error rate is bounded by the token-level distributional divergence between original and rewritten descriptions, establishing an information-theoretic relationship between description variation and function calling accuracy.
- **Gap addressed**: G8 (tool description 改写程度与误差的函数关系未被建立)
- **Core mechanism**: 用 KL 散度或 Jensen-Shannon 散度测量原始描述与改写描述的 token 分布差异（比 BERTScore 更细粒度）。同时测量 FC 错误率。拟合 error = f(divergence) 的函数关系。尝试从互信息框架推导理论界：I(tool_output; schema_description) ≤ H(schema_description)，从而建立描述变化导致的信息损失上界。
- **Non-obvious because**: 语义等价意味着信息不变？不然——LLM 处理的是 token，不是语义。同义替换改变了 token 分布，即使语义不变，互信息也可能变化。这个张力正是 "语义完整性 vs 语法精确性" (Schlapbach 2026) 的定量化。
- **Contribution type**: theoretical result / empirical finding
- **Risk**: HIGH — 理论界可能太松（不够 informative），实验中的噪声可能掩盖信号
- **Effort**: 6-8 person-weeks
- **Closest work**: "Let Me Speak Freely?" (Tam et al., 2024) — delta: 信息论形式化 + description-specific + tool calling 领域

---

## IDEA-07: Schema 扰动 × 任务复杂度：多步 Tool Use 中的超线性脆弱性

- **Thesis**: We show that schema perturbation effects compound superlinearly with task complexity — the same perturbation that causes 5% error in single-step tool calling causes 20%+ error in multi-step chains — revealing an error amplification mechanism.
- **Gap addressed**: G9 (跨扰动维度的交互效应未被研究 — 此处扩展为扰动 × 复杂度的交互)
- **Core mechanism**: 使用 BFCL 的 simple/parallel/nested 分类和 FuncBenchGen 的 DAG 结构。在每个复杂度级别施加相同的 schema 扰动。测量 error_k_steps / error_1_step 的比率。如果比率 > k（超线性），则存在误差放大效应。分析误差是在哪个步骤被放大的（是参数传递还是工具选择）。
- **Non-obvious because**: 直觉上每步加独立噪声 → 线性增长。但如果 schema 混淆导致参数在步骤间的传递出错（如 FuncBenchGen 发现的"传播过时参数值"），误差会乘法放大。这意味着 multi-step agent 的 schema 设计比 single-step 更关键——一个不被当前 benchmark 捕捉的洞察。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 可能只发现线性增长（较不有趣但仍可发表）
- **Effort**: 4-5 person-weeks
- **Closest work**: FuncBenchGen (Maekawa et al., ICLR 2026) — delta: schema 扰动作为受控变量 + 复杂度交互分析

---

## IDEA-08: Schema Canonicalization：通过预处理消除表面形式敏感性

- **Thesis**: We show that a lightweight schema canonicalization preprocessing step (normalizing naming conventions, sorting fields deterministically, standardizing description templates) eliminates 60-80% of schema sensitivity without any model modification.
- **Gap addressed**: G1 的解法侧
- **Core mechanism**: 定义 tool schema 的标准形式：(a) 所有参数名转为 snake_case；(b) 字段按字母序排列；(c) 描述使用标准模板（"[verb] the [noun]. Type: [type]. Required: [yes/no]."）。在推理前自动将任意 schema 转换为标准形式。测量标准化前后的 SIS 变化。
- **Non-obvious because**: 标准化似乎太简单——但如果敏感性主要来自表面形式（如 Sclar et al. 对 prompt 的发现），那么表面形式的规范化就应该有效。关键洞察是：不需要改模型，只需要改输入。
- **Contribution type**: new method
- **Risk**: MEDIUM — 如果敏感性来自更深层的原因（如 schema 语义理解缺陷），标准化改善可能有限
- **Effort**: 3-4 person-weeks
- **Closest work**: Sclar et al. 的 prompt 格式建议 — delta: schema-specific 标准化 + 防御性部署工具

---

## IDEA-09: Schema Sensitivity 指纹图：模型家族间的扰动敏感性差异揭示了什么

- **Thesis**: We show that different model families (GPT, Claude, Gemini, Llama, Qwen) exhibit characteristic "sensitivity fingerprints" — model-specific patterns of vulnerability to different schema perturbation types — and these patterns cluster by training paradigm.
- **Gap addressed**: G1, G3
- **Core mechanism**: 对每个模型测量三个扰动维度的敏感性向量 [S_naming, S_ordering, S_description]。画雷达图（"指纹"）。用层次聚类分析模型间的相似性。将聚类结果与已知的训练差异（RLHF vs DPO, tool-use SFT 数据量, 预训练语料构成）进行关联分析。
- **Non-obvious because**: 人们可能认为所有模型以相同方式敏感。但如果 GPT 对 naming 极度敏感而 Claude 对 ordering 极度敏感，这揭示了 tool-use SFT 数据的构成差异——对模型选择有直接指导意义。
- **Contribution type**: empirical finding
- **Risk**: HIGH — 训练方法论的关联分析可能无法验证（因为训练细节不公开）
- **Effort**: 5-7 person-weeks
- **Closest work**: Sclar et al. (发现模型间的格式性能弱相关) — delta: tool schema 领域 + 模型家族分析 + 训练方法论关联

---

## IDEA-10: Adversarial Schema Search：语义等价空间中的最优/最差 Schema 搜索

- **Thesis**: We show that the gap between the best and worst semantically equivalent schema for a given task exceeds 30 percentage points by using beam search over schema transformations to find optimal and adversarial schemas.
- **Gap addressed**: G1
- **Core mechanism**: 定义语义等价 schema 变换的离散搜索空间：参数名同义替换（每个参数 3-5 候选名）× 字段排列（N! 种排列，采样 top-K）× 描述改写（每个描述 3 种改写）。使用 beam search（beam width = 5）在这个空间中搜索使 FC 准确率最大化 / 最小化的 schema。报告 max-min gap 作为脆弱性的上界估计。
- **Non-obvious because**: 随机扰动低估了脆弱性——它测量的是"平均"敏感性。定向搜索找到的是"最坏情况"，这对安全性评估更重要。如果 gap > 30pp，意味着同一工具的 schema 编写方式可以决定它是否可靠——对 MCP 生态中的工具互操作性有深远影响。
- **Contribution type**: empirical finding / diagnostic
- **Risk**: HIGH — 搜索空间可能太大导致计算量增加；gap 可能比预期小
- **Effort**: 5-6 person-weeks
- **Closest work**: "Tool Preferences in Agentic LLMs are Unreliable" (Faghih et al., EMNLP 2025) — delta: 系统化搜索而非手动编辑 + 测量 FC 准确率而非仅工具选择
