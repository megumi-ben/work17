# Literature Landscape: 语义等价 Schema 扰动下的 Tool Use 误差曲线

**Date**: 2026-03-20
**Papers analyzed**: 25
**Sources**: web (arXiv, Semantic Scholar, Google Scholar, ACL Anthology)

## Executive Summary

Tool use / function calling 已成为 LLM agent 的核心能力，但当前研究主要集中在"能不能正确调用工具"上，对工具 schema 表面形式变化导致的脆弱性缺乏系统性的受控测量。现有工作表明：(1) LLM 对 prompt 格式极度敏感，等价的格式变换可导致最高 76 个百分点的准确率波动 (Sclar et al., ICLR 2024)；(2) 工具描述的微小编辑能使工具使用率变化超过 10 倍 (Faghih et al., EMNLP 2025)；(3) function calling 中参数名命名风格（CamelCase vs snake_case）会降低模型信心 (BFCL 观察)；(4) schema-guided dialogue 系统在语义等价的 schema 变体间泛化能力很差 (SGD-X, AAAI 2022)。

然而，一个关键空白仍然存在：**没有一项工作系统地隔离 tool schema 中三种语义等价扰动维度（参数名重命名、字段重排、描述改写）并绘制出各维度的误差曲线**。现有 benchmark (BFCL, ACEBench, ToolACE) 评估 tool use 正确性但不控制 schema 表面形式；prompt sensitivity 研究 (Sclar et al., "What Did I Do Wrong?") 关注 prompt 但不涉及 tool schema 结构；schema robustness 工作 (SGD-X, Dr.Spider) 针对对话/NL2SQL 而非通用 tool calling。这三条线索的交汇点——**tool schema 等价扰动的受控计量**——是一个清晰的未填补空白，且所需计算资源极低（无需训练，纯推理评估）。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design | Sclar, Choi, Tsvetkov, Suhr | 2024 | ICLR 2024 | FormatSpread: 系统评估不同 prompt 格式的 LLM 敏感性 | 格式变化导致最高 76 个百分点的准确率差异 | 直接相关：证明了 LLM 对表面格式极度敏感，但未涉及 tool schema | web |
| P02 | Tool Preferences in Agentic LLMs are Unreliable | Faghih et al. | 2025 | EMNLP 2025 | 对 tool 描述进行受控编辑，测量工具选择偏好变化 | 策略性描述编辑使工具使用率增加 10 倍以上 | 直接相关：证明 tool description 影响极大，但未隔离具体扰动维度 | web |
| P03 | SGD-X: A Benchmark for Robust Generalization in Schema-Guided Dialogue Systems | Lee, Gupta, Rastogi et al. | 2022 | AAAI 2022 | 为 SGD 的每个 schema 创建语义等价但风格多样的变体 | 顶级对话模型在 schema 变体间泛化能力差 | 高度相关：最接近的先驱工作，但针对对话系统而非 tool calling | web/arXiv |
| P04 | The Berkeley Function Calling Leaderboard (BFCL) | Patil et al. | 2025 | ICML 2025 | AST 评估 + 执行验证的 function calling 标准 benchmark | Query 改述导致 AST 准确率下降 13-19 个百分点 | 基础设施：可作为评估框架，但不控制 schema 扰动 | web |
| P05 | On the Robustness of Agentic Function Calling | Rabinovich, Anaby-Tavor | 2025 | TrustNLP@NAACL 2025 | 评估 FC 对 query 变异和工具集扩展的鲁棒性 | 现有评估方法存在缺陷，模型对 query 变异不鲁棒 | 相关：关注 FC 鲁棒性但从 query 侧而非 schema 侧 | web |
| P06 | A Comprehensive Analysis of Failed Parameter Filling | (EMNLP 2025 authors) | 2025 | EMNLP 2025 Findings | 分析参数填充失败，通过扰动 tool 文档、用户查询和 tool 返回 | 定义了 Failure Rate (FR) 指标，发现 tool 返回规格不可忽视 | 直接相关：分析了参数填充失败模式，涉及 tool 文档扰动 | web |
| P07 | BiasBusters: Uncovering and Mitigating Tool Selection Bias in LLMs | Blankenstein et al. | 2025 | Preprint | 评估功能等价工具之间的选择偏差 | 模型倾向于选择上下文中靠前的工具或预训练中高频出现的端点 | 相关：工具位置/描述偏差，但关注选择公平性而非参数正确性 | web |
| P08 | Schema First Tool APIs for LLM Agents | Sigdel, Baral | 2026 | Preprint (2026.03) | 对比自由文档 vs JSON Schema vs Schema+诊断三种 tool 接口条件 | Schema 减少接口误用但不减少语义误用；任务成功率为零 | 高度相关：最近的受控研究，隔离了 schema 形式化的影响 | arXiv |
| P09 | IFEval-FC: Instruction-Following Evaluation in Function Calling | Skripko | 2025 | Preprint | 将格式约束嵌入 JSON schema 的 description 字段，评估遵从性 | 即使 GPT-5 和 Claude 4.1 也频繁违反基本格式规则 | 相关：证明了 description 字段内容直接影响 FC 行为 | arXiv |
| P10 | Towards Reliable Benchmarking (FuncBenchGen) | Maekawa et al. | 2026 | ICLR 2026 | 生成无污染的多步 FC 任务，建模为函数依赖 DAG 遍历 | "连接干扰项"极难处理；简单重述策略提升 GPT-5 从 62.5% 到 81.3% | 相关：controlled FC 评估框架，可借鉴实验方法论 | web |
| P11 | What Did I Do Wrong? Quantifying LLMs' Sensitivity and Consistency to Prompt Engineering | (NAACL 2025 authors) | 2025 | NAACL 2025 | 定义 Sensitivity 和 Consistency 指标，跨 prompt 改述测量变化 | 46% 的 Copilot 输出在语义等价改述下发生变化 | 方法论借鉴：sensitivity/consistency 指标框架适用于 schema 扰动 | web |
| P12 | The Convergence of Schema-Guided Dialogue Systems and MCP | Schlapbach | 2026 | Preprint (2026.02) | 分析 SGD 与 MCP 的理论收敛，提出 5 个 schema 设计原则 | "语义完整性优于语法精确性"是首要原则 | 理论背景：schema 设计原则中的语义 vs 语法张力 | arXiv |
| P13 | PPTC-R: Robustness Benchmark for PowerPoint Task Completion | Zhang et al. | 2024 | Preprint | 在句子/语义/多语言层面攻击用户指令，变化 API 数量模拟版本差异 | GPT-4 最鲁棒，但所有模型在多重挑战叠加时性能显著下降 | 相关：API 变化影响任务完成，但未隔离 schema 结构变化 | arXiv |
| P14 | ToolACE: Winning the Points of LLM Function Calling | (Team ACE) | 2025 | ICLR 2025 | 自动 agentic pipeline 生成 26,507 API 的训练数据 | 8B 模型达到 BFCL SOTA，可比 GPT-4 | 数据/模型：可作为受测模型来源 | web |
| P15 | ACEBench: A Comprehensive Evaluation of LLM Tool Usage | (EMNLP 2025 authors) | 2025 | EMNLP 2025 Findings | 覆盖 Normal/Special/Agent 三类 tool use 评估，~2000 项 | 全面评估 tool 调用技能和鲁棒性 | 基础设施：可借鉴评估类别和指标 | web |
| P16 | Let Me Speak Freely? | Tam et al. | 2024 | Preprint | 评估 JSON/XML 等格式约束对 LLM 推理的影响 | 结构化格式降低推理性能 10-15%，分类任务相反 | 相关：格式约束对 LLM 能力的非平凡影响 | web |
| P17 | LLM NL2SQL Robustness: Surface Noise vs. Linguistic Variation | (2026 authors) | 2026 | Preprint (2026.03) | 区分表面噪声与语言变异对 NL2SQL 的影响 | LLaMa3.1-8B 在 Spider 上因语言变异准确率下降 20% | 类比参考：NL2SQL 中的 schema 扰动研究方法 | web |
| P18 | Dr.Spider | (various) | 2023 | NeurIPS 2023 | 17 种扰动类型评估 NL2SQL 鲁棒性，包括 schema 扰动 | 列名/表名重命名导致显著性能下降 | 类比参考：schema naming 扰动的先驱方法论，但在 NL2SQL 领域 | web |
| P19 | NESTFUL: Benchmark for Nested Sequences of API Calls | Basu et al. | 2024 | Preprint | 评估嵌套 API 调用序列 | GPT-4o 全序列匹配仅 28%，win-rate 60% | 基础设施：展示 FC 在复杂场景下的脆弱性 | arXiv |
| P20 | Small LLMs Are Weak Tool Learners: A Multi-LLM Agent | Shen et al. | 2024 | Preprint | 将 planner/caller/summarizer 分解到不同 LLM | 多模型框架超越单模型方法 | 背景：tool learning 架构对鲁棒性的影响 | arXiv |
| P21 | MCP-Bench: Benchmarking Tool-Using LLM Agents | Wang et al. | 2025 | NeurIPS 2025 Workshop | 28 个 MCP server, 250 工具的多步评估 | 评估 schema 理解、任务完成、工具使用和规划 | 基础设施：MCP 环境下的 tool use 评估 | web |
| P22 | Enhancing LLM Robustness to Perturbed Instructions | (2025 authors) | 2025 | Preprint | 实证研究 prompt 扰动的鲁棒性增强方法 | LLMs 对输入扰动敏感，微小变化导致输出剧变 | 背景：prompt 扰动的一般性证据 | web |
| P23 | SECA: Semantically Equivalent and Coherent Attacks for Eliciting LLM Hallucinations | (NeurIPS 2025) | 2025 | NeurIPS 2025 | 通过语义保持修改引发幻觉 | 语义等价修改能有效引发 LLM 幻觉 | 方法论借鉴：语义等价扰动的构造方法 | web |
| P24 | Towards Self-Robust LLMs: CoIPO | (2026 authors) | 2026 | Preprint | 构造 clean/noisy prompt 对，最小化语义等价 prompt 的输出差异 | G-RIR 指标量化鲁棒性增强的泛化能力 | 方法论借鉴：语义等价扰动下的鲁棒性指标 | web |
| P25 | Schema as Parameterized Tools (SPT) for Universal IE | Liang et al. | 2025 | Preprint | 将 schema 视为参数化工具，统一 IE 任务 | Schema 检索和填充的自适应方法 | 背景：schema 作为工具接口的理论框架 | arXiv |

## Thematic Analysis

### Theme 1: Prompt / Format Sensitivity 的系统测量
**Status**: active
**Dominant approach**: 构造语义等价但表面形式不同的 prompt 变体，在多任务多模型上测量性能波动
**Papers**: P01, P11, P22, P23, P24

这条线索以 Sclar et al. (ICLR 2024) 为奠基，证明了 LLM 对 prompt 格式（分隔符、标签格式、few-shot 示例排列等）的极度敏感性。后续工作引入了 Sensitivity/Consistency 指标 (P11)、语义等价攻击 (P23)、以及对比鲁棒性增强方法 (P24)。共识发现：即使增大模型规模或增加 few-shot 示例也无法消除格式敏感性。但这些工作均针对**自然语言 prompt**，未触及**结构化 tool schema** 的格式变化。

### Theme 2: Tool Use / Function Calling 评估基础设施
**Status**: active
**Dominant approach**: 构建 benchmark 和 leaderboard，评估 LLM 的工具调用正确性
**Papers**: P04, P05, P10, P14, P15, P19, P21

BFCL (P04) 是事实标准，ACEBench (P15) 提供更全面的维度覆盖，FuncBenchGen (P10) 解决数据泄漏问题，MCP-Bench (P21) 将评估扩展到真实 MCP 环境。这些 benchmark 聚焦于"模型能否正确使用工具"，但**均不系统控制 tool schema 的表面形式变化**。BFCL 观察到 query 改述导致 13-19 pp 下降和 CamelCase/snake_case 影响模型信心，但这些是附带发现而非核心研究变量。

### Theme 3: Tool Description 与选择偏差
**Status**: emerging
**Dominant approach**: 修改工具描述文本，测量 LLM 的工具选择和使用行为变化
**Papers**: P02, P06, P07, P08, P09

这是一个新兴方向，2025 年密集涌现。P02 发现描述编辑使使用率变化 10 倍；P07 发现位置偏差和预训练频率偏差；P08 对比了自由文档 vs JSON Schema 的影响；P09 研究了 description 字段中嵌入的指令遵从。P06 分析了参数填充失败的模式。这条线索最接近本课题，但存在关键区别：(a) 它们大多关注工具**选择**而非参数**填充正确性**；(b) 未将扰动维度（naming, ordering, description）隔离为独立变量进行因子分析。

### Theme 4: Schema Robustness in Dialogue / NL2SQL
**Status**: mature
**Dominant approach**: 对 schema (表名、列名、描述) 进行受控扰动，测量下游任务性能
**Papers**: P03, P12, P17, P18, P25

SGD-X (P03) 是这条线索的经典工作，为对话 schema 创建了语义等价变体并测量模型的泛化失败。Dr.Spider (P18) 在 NL2SQL 领域做了 17 种 schema 扰动。这条线索的方法论（受控 schema 变体 + 敏感性指标）**高度适用于 tool calling schema**，但从未被迁移过来。P12 的理论分析（SGD 与 MCP 的收敛）恰好提供了这种迁移的理论基础。

### Theme 5: 结构化输出格式对 LLM 推理的影响
**Status**: active
**Dominant approach**: 对比自由生成 vs JSON/XML 约束下的 LLM 推理性能
**Papers**: P16

"Let Me Speak Freely?" (P16) 发现 JSON-mode 在推理任务上导致 10-15% 性能下降，但在分类任务上反而提升。这暗示 **tool schema 的结构化格式本身就对 LLM 的处理能力施加了非平凡的约束**，为研究 schema 内部格式变化的影响提供了理论动机。

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | **缺少隔离三种语义等价 schema 扰动维度的因子实验。** 现有工作要么混合多种扰动 (P03, P18)，要么只关注单一维度 (P02 关注描述)，没有一项工作同时隔离参数名重命名、字段重排和描述改写三个维度并绘制各自的误差曲线。 | P01, P02, P03, P04, P06, P08 | missing diagnostic | HIGH |
| G2 | **Prompt sensitivity 研究从未扩展到 tool schema 结构。** Sclar et al. 的 FormatSpread 方法论证明了格式敏感性的严重性，但仅测量自然语言 prompt 的格式变化，从未应用于 JSON schema 结构的等价变化（键名风格、字段顺序、description 措辞）。 | P01, P11, P22 | cross-domain transfer | HIGH |
| G3 | **Tool calling benchmark 不控制 schema 表面形式。** BFCL、ACEBench 等主流 benchmark 使用固定 schema 评估工具调用正确性，但不系统变化 schema 表面形式。BFCL 观察到 CamelCase/snake_case 的影响但未作为受控变量研究。 | P04, P05, P15 | missing diagnostic | HIGH |
| G4 | **Schema robustness 方法论尚未从对话/NL2SQL 迁移到 tool calling。** SGD-X 的"语义等价 schema 变体 + 敏感性指标"方法高度适用于 tool schema，但从未被迁移。两个领域的 schema 结构高度同构（都有名称、描述、参数类型）。 | P03, P12, P18 | cross-domain transfer | HIGH |
| G5 | **缺少 tool schema 扰动强度的连续测量。** 现有工作多采用二值比较（扰动 vs 未扰动），缺少不同扰动强度（如改 1 个参数名 vs 改所有参数名）的连续误差曲线，无法建立剂量-响应关系。 | P01, P03, P06 | missing diagnostic | MEDIUM |
| G6 | **参数名命名风格（CamelCase/snake_case/kebab-case）对 FC 准确率的影响未被量化。** 虽然 BFCL 和实践者社区均报告命名风格影响，但缺乏受控实验的定量测量。 | P04, P08 | untested assumption | MEDIUM |
| G7 | **JSON schema 中字段排列顺序对 LLM tool calling 的影响完全未被研究。** JSON 规范中键的顺序无语义，但 LLM 将 schema 处理为序列化文本，理论上应对顺序敏感。无任何现有工作测量这一效应。 | P01, P07, P16 | untested assumption | MEDIUM |
| G8 | **tool description 改写的"剂量"（改写程度）与误差的函数关系未被建立。** P02 证明描述编辑有巨大影响，但未系统地从"最小改写"到"完全重写"绘制连续曲线。 | P02, P09 | missing diagnostic | MEDIUM |
| G9 | **跨扰动维度的交互效应未被研究。** 如果同时改变参数名和重排字段，误差是加性的还是超加性的？现有工作均单独研究各因素。 | P13 | untested assumption | LOW |

## Trajectory Analysis

轨迹追踪未执行（论文集规模适中，方向已明确）。主要研究群体包括：
- **Berkeley Gorilla 团队** (Patil et al.)：BFCL 系列，tool calling 评估的事实标准
- **Google / SGD 团队** (Lee, Gupta, Rastogi)：schema-guided dialogue 的鲁棒性
- **University of Maryland / Feizi 组** (Faghih et al.)：tool preference 可靠性

这些群体目前各自独立工作，尚未在 tool schema 扰动的受控测量上汇合。

## References

1. Sclar, M., Choi, Y., Tsvetkov, Y., Suhr, A. (2024). "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design." ICLR 2024. arXiv:2310.11324
2. Faghih, K., Wang, W., et al. (2025). "Tool Preferences in Agentic LLMs are Unreliable." EMNLP 2025. arXiv:2505.18135
3. Lee, H., Gupta, R., Rastogi, A., et al. (2022). "SGD-X: A Benchmark for Robust Generalization in Schema-Guided Dialogue Systems." AAAI 2022. arXiv:2110.06800
4. Patil, S., et al. (2025). "The Berkeley Function Calling Leaderboard (BFCL)." ICML 2025. gorilla.cs.berkeley.edu
5. Rabinovich, E., Anaby-Tavor, A. (2025). "On the Robustness of Agentic Function Calling." TrustNLP@NAACL 2025. arXiv:2504.00914
6. (2025). "A Comprehensive Analysis of Failed Parameter Filling." EMNLP 2025 Findings. aclanthology.org/2025.findings-emnlp.907
7. Blankenstein, T., et al. (2025). "BiasBusters: Uncovering and Mitigating Tool Selection Bias in LLMs." arXiv:2510.00307
8. Sigdel, A., Baral, R. (2026). "Schema First Tool APIs for LLM Agents." arXiv:2603.13404
9. Skripko, N. (2025). "IFEval-FC: Instruction-Following Evaluation in Function Calling." arXiv:2509.18420
10. Maekawa, S., et al. (2026). "Towards Reliable Benchmarking (FuncBenchGen)." ICLR 2026. arXiv:2509.26553
11. (2025). "What Did I Do Wrong? Quantifying LLMs' Sensitivity and Consistency to Prompt Engineering." NAACL 2025. arXiv:2406.12334
12. Schlapbach, A. (2026). "The Convergence of Schema-Guided Dialogue Systems and the Model Context Protocol." arXiv:2602.18764
13. Zhang, Z., et al. (2024). "PPTC-R: Robustness Benchmark for PowerPoint Task Completion." arXiv:2403.03788
14. (2025). "ToolACE: Winning the Points of LLM Function Calling." ICLR 2025. arXiv:2409.00920
15. (2025). "ACEBench: A Comprehensive Evaluation of LLM Tool Usage." EMNLP 2025 Findings. aclanthology.org/2025.findings-emnlp.697
16. Tam, Z.R., et al. (2024). "Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of LLMs." arXiv:2408.02442
17. (2026). "LLM NL2SQL Robustness: Surface Noise vs. Linguistic Variation." arXiv:2603.17017
18. (2023). "Dr.Spider." NeurIPS 2023.
19. Basu, K., et al. (2024). "NESTFUL: A Benchmark for Evaluating LLMs on Nested Sequences of API Calls." arXiv:2409.03797
20. Shen, W., et al. (2024). "Small LLMs Are Weak Tool Learners: A Multi-LLM Agent." arXiv:2401.07324
21. Wang, et al. (2025). "MCP-Bench: Benchmarking Tool-Using LLM Agents." NeurIPS 2025 Workshop. arXiv:2508.20453
22. (2025). "Enhancing LLM Robustness to Perturbed Instructions." arXiv:2504.02733
23. (2025). "SECA: Semantically Equivalent and Coherent Attacks." NeurIPS 2025.
24. (2026). "Towards Self-Robust LLMs: CoIPO." arXiv:2603.03314
25. Liang, S., et al. (2025). "Schema as Parameterized Tools (SPT)." arXiv:2506.01276
