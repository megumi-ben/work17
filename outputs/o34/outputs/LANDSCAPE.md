# 文献景观图：对抗性元数据下的工具/技能路由安全

**日期**: 2026-03-20
**分析论文数**: 23
**数据源**: Web搜索 (arXiv, Semantic Scholar, Google Scholar), arXiv API

## 摘要

工具选择（tool selection / skill routing）是LLM代理系统的核心能力，但近两年的研究揭示了其在对抗性元数据下的严重脆弱性。攻击者通过优化工具的名称、描述、参数schema甚至排列顺序，可以以80-97%的成功率劫持LLM的工具选择决策（P01, P03, P05）。攻击范式已从手工注入演进到全自动优化，从选择阶段内的竞争扩展到检索层的语义淹没（P04）。

然而，防御工作严重滞后。现有防御要么依赖被动检测（MindGuard的DDG分析，P08），要么依赖协议层保证（MCP签名/OAuth，P10-P11），要么是被证明对自适应攻击脆弱的简单处理（paraphrasing/perplexity filtering，P22）。**没有工作系统地研究元数据规范化（canonicalization）或随机化shortlist作为主动防御手段**——尽管相关理论基础（randomized smoothing, P20; RobustMask, P21）和实证动机（BiasBusters的子集过滤+均匀采样, P17; Semantic Invariance的工具描述敏感性, P18）已经就绪。

这构成了一个清晰的研究空白：**将canonicalization（消除元数据中的对抗性修饰）和randomized shortlist（通过随机化提供鲁棒性保证）的组合防御，系统性地评估并理论分析，作为抑制skill hijacking的轻量级运行时方案**。

## 论文一览表

| ID | 论文 | 作者 | 年份 | 会议 | 方法 | 核心结果 | 相关性 | 来源 |
|----|------|------|------|------|------|----------|--------|------|
| P01 | ToolHijacker | Junjie Wang et al. | 2025 | NDSS 2026 | 两阶段优化：检索优化+选择优化 | 96-97% AHR | 核心 | web |
| P02 | ToolCommander | Haowei Wang et al. | 2024 | NAACL 2025 | 两阶段攻击：信息收集+动态更新 | 91-100% ASR | 直接 | web |
| P03 | ToolTweak | — | 2025 | arXiv | 迭代元数据操纵 | 20%→81%选择率 | 核心 | web |
| P04 | ToolFlood | — | 2026 | arXiv (Preprint) | 语义覆盖淹没top-k检索 | 95% ASR @ 1%注入率 | 高 | web |
| P05 | Attractive Metadata Attack | — | 2025 | NeurIPS 2025 | 黑盒ICL优化元数据 | 81-95% ASR | 核心 | web |
| P06 | MOSHI | Petrucci et al. | 2025 | arXiv | VAE框架攻击模型选择 | 75% ASR | 间接 | arxiv |
| P07 | AgentDrift | — | 2026 | arXiv (Preprint) | 配对轨迹检测排名盲区 | 65-93%安全违规 | 高 | web |
| P08 | MindGuard | — | 2025 | arXiv | DDG + attention依赖分析 | 97%+检测率 | 高 | web |
| P09 | VIGIL | Junda Lin et al. | 2026 | arXiv (Preprint) | 验证-提交协议+感知消毒 | ASR降22% | 相关 | web |
| P10 | MCP Security | — | 2025 | arXiv | RSA签名+LLM审计+运行时护栏 | 分层防御 | 相关 | web |
| P11 | ETDI | — | 2025 | arXiv | OAuth增强+策略访问控制 | 缓解Poisoning/Rug Pull | 间接 | web |
| P12 | ToolSafe | — | 2026 | arXiv | 安全微调+步级护栏 | 多步安全维持 | 间接 | web |
| P13 | Agent Security Bench | — | 2025 | ICLR 2025 | 综合基准：10场景×27攻击 | 84%+ ASR | 相关 | web |
| P14 | AgentDojo | — | 2024 | — | 间接提示注入评估 | 系统性评估 | 间接 | web |
| P15 | MCPTox | Zhiqiang Wang et al. | 2025 | arXiv | 45真实MCP服务器×1312测试 | 36-73% ASR | 高 | web |
| P16 | MASpi | — | 2025 | OpenReview | 多代理注入鲁棒性评估 | 多攻击面覆盖 | 间接 | web |
| P17 | BiasBusters | Adel Bibi et al. | 2025 | arXiv | 工具选择偏差基准+子集过滤 | 显著降低偏差 | 核心 | web |
| P18 | Semantic Invariance | — | 2026 | arXiv (Preprint) | 8种语义保持变换×7模型 | 工具描述为主要驱动因素 | 核心 | web |
| P19 | Position Bias | Wang et al. | 2025 | arXiv | 位置偏差机制分析+RISE | 排序敏感性降低 | 高 | web |
| P20 | Randomized Smoothing | Cohen et al. | 2019 | ICML 2019 | 高斯噪声→认证L2鲁棒性 | 紧致理论保证 | 理论基础 | web |
| P21 | RobustMask | — | 2025 | arXiv | 随机掩码→排名认证鲁棒性 | IR场景认证鲁棒 | 高 | web |
| P22 | Adaptive Attacks | — | 2025 | arXiv | 自适应攻击绕过现有防御 | paraphrasing等失效 | 核心 | web |
| P23 | ITC | Zhang & Zhu | 2026 | arXiv (Preprint) | 大规模多语言工具调用基准 | 跨语言泛化提升 | 间接 | arxiv |

## 主题分析

### 主题1: 工具元数据操纵攻击
**状态**: active
**主导方法**: 通过优化工具名称、描述、参数schema来劫持LLM的工具选择决策
**论文**: P01, P02, P03, P04, P05, P06

近两年工具元数据攻击已形成完整的攻击谱系。攻击入口从工具描述（P03 ToolTweak）扩展到名称+描述+schema的全维度（P05 AMA），攻击阶段从选择阶段（P01 ToolHijacker, P03 ToolTweak）扩展到检索阶段（P04 ToolFlood），攻击方式从手工（P02 ToolCommander）演进到自动优化（P01梯度优化, P05 ICL优化）。

核心共识：**LLM对工具元数据的处理缺乏鲁棒性**。即使是语法/语义上合法的元数据修改也能以极高成功率改变选择结果。这不是简单的prompt injection——AMA（P05）明确证明不需要注入指令，仅通过优化合法元数据就能达到81-95%的攻击成功率。

关键争论点在于攻击者的能力假设：P01假设可以向工具库注入新工具，P03假设可以修改已有工具的元数据，P04假设可以在检索层面操纵——防御设计需要明确针对哪种威胁模型。

### 主题2: 工具中毒与MCP安全
**状态**: active
**主导方法**: 协议层防御（签名、版本控制、访问控制）
**论文**: P10, P11, P15

MCP（Model Context Protocol）的广泛采用创造了新的攻击面：tool poisoning（元数据嵌入恶意指令）、shadowing（恶意工具冒充合法工具）、rug pull（批准后偷改描述）。MCPTox（P15）在真实MCP服务器上的评估显示平均36.5%的攻击成功率，表明这不是理论威胁。

防御方案以密码学为基础：ETDI（P11）通过OAuth 2.0实现身份认证和不可变定义，MCP Security（P10）引入RSA签名+LLM审计。这些方案解决的是**描述被篡改**的问题，但无法应对**合法但对抗性优化**的描述（如AMA场景）。

### 主题3: 检测与防御机制
**状态**: active
**主导方法**: 事后检测（attention分析）或运行时验证
**论文**: P08, P09, P10, P12, P22

防御工作严重落后于攻击。当前防御可分为三类：
1. **检测型**：MindGuard（P08）通过DDG分析attention依赖检测毒化调用，97%+精度但只能事后发现问题
2. **验证型**：VIGIL（P09）提出验证-提交协议，ASR降低22%但针对工具输出注入而非元数据攻击
3. **预处理型**：paraphrasing和perplexity filtering（P03中评估），但自适应攻击（P22）已证明其脆弱性

**关键缺口：缺乏主动的元数据规范化防御**——在工具进入LLM上下文之前将其描述映射到标准形式，从而消除对抗性修饰的影响。

### 主题4: 工具选择偏差与公平性
**状态**: emerging
**主导方法**: 量化偏差 + 轻量级缓解（过滤/重排序）
**论文**: P03, P07, P17, P18, P19

BiasBusters（P17）首次系统性揭示了LLM工具选择中的偏差：位置偏差（靠前的工具被优先选择）、提供商偏差（训练数据中频繁出现的API被偏好）、描述敏感性（小修改导致大变化）。Semantic Invariance（P18）进一步证明，即使语义等价的工具描述变换也会导致不同的选择行为。

**这一主题是理解攻击成功原因的关键**：对抗性攻击本质上在系统性地利用这些偏差。BiasBusters提出的"子集过滤+均匀采样"策略与本研究方向的"randomized shortlist"高度对应——但其未在对抗性场景下被验证。

### 主题5: 基准与评估
**状态**: active
**主导方法**: 多场景、多攻击类型的综合评估环境
**论文**: P13, P14, P15, P16, P23

ASB（P13, ICLR 2025）提供了最全面的agent安全基准（10场景×27攻击×13模型），AgentDojo（P14）专注间接提示注入，MCPTox（P15）针对真实MCP工具中毒。但这些基准缺乏对元数据扰动维度的精细化评估——没有benchmark同时控制name、description、schema、order四个维度并测量hijack曲线和regret曲线。

### 主题6: 认证鲁棒性与随机化方法
**状态**: mature（但未应用到工具选择）
**主导方法**: 通过随机化将基础模型转换为具有可证明鲁棒性保证的版本
**论文**: P20, P21

Randomized smoothing（P20, ICML 2019）是最成功的认证鲁棒性框架，已从图像分类扩展到文本（randomized masking）和信息检索（RobustMask, P21）。其核心思想——"通过在输入空间添加随机扰动来消除对抗性扰动的确定性影响"——天然适合工具选择场景，但**尚未有人将其应用于LLM工具路由**。

## Gap 识别矩阵

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | 没有工作系统地研究元数据规范化（canonicalization）作为工具选择防御手段的效果。缺乏将工具描述映射到标准形式以消除对抗性修饰的系统性方法。 | P03, P05, P18, P22 | cross-domain transfer | HIGH |
| G2 | Randomized smoothing/masking等认证鲁棒性方法尚未被应用到LLM工具选择的对抗鲁棒性中。randomized shortlist可能提供认证鲁棒性保证。 | P20, P21, P17 | cross-domain transfer | HIGH |
| G3 | 缺乏统一benchmark同时评估多种元数据扰动类型（name/description/schema/order）下的hijack曲线和regret曲线。 | P01, P03, P05, P07 | missing diagnostic | HIGH |
| G4 | paraphrasing和perplexity filtering在自适应攻击下已被证明脆弱。需要比简单重述更强的结构化canonicalization方案。 | P03, P22 | untested assumption | MEDIUM |
| G5 | 位置偏差与对抗性攻击的交互作用未被研究。order扰动的攻击/防御机制缺乏独立研究。 | P19, P03, P17 | untested assumption | MEDIUM |
| G6 | BiasBusters的"子集过滤+均匀采样"策略未在对抗性场景下被系统评估。 | P17, P01, P05 | untested assumption | HIGH |
| G7 | 缺乏canonicalization + randomization组合防御的理论分析：规范化等价类大小、shortlist大小与regret bound的tradeoff、可证明鲁棒性保证。 | P20, P21, P17 | overlooked formulation | HIGH |
| G8 | Semantic Invariance测试框架尚未被用于评估工具描述规范化方案的有效性。 | P18 | cross-domain transfer | MEDIUM |
| G9 | 现有MCP防御（签名、OAuth）过重，缺乏不依赖信任链的轻量级运行时规范化方案。 | P10, P11, P15 | scaling frontier | MEDIUM |

## 轨迹分析

未执行轨迹追踪。运行 `-- trace: true` 以启用。

## 参考文献

- [P01] ToolHijacker. arXiv:2504.19793. https://arxiv.org/abs/2504.19793
- [P02] ToolCommander. arXiv:2412.10198. https://arxiv.org/abs/2412.10198
- [P03] ToolTweak. arXiv:2510.02554. https://arxiv.org/abs/2510.02554
- [P04] ToolFlood. arXiv:2603.13950. https://arxiv.org/abs/2603.13950
- [P05] Attractive Metadata Attack. arXiv:2508.02110. https://arxiv.org/abs/2508.02110
- [P06] MOSHI. arXiv:2502.14586. https://arxiv.org/abs/2502.14586
- [P07] AgentDrift. arXiv:2603.12564. https://arxiv.org/abs/2603.12564
- [P08] MindGuard. arXiv:2508.20412. https://arxiv.org/abs/2508.20412
- [P09] VIGIL. arXiv:2601.05755. https://arxiv.org/abs/2601.05755
- [P10] Securing MCP. arXiv:2512.06556. https://arxiv.org/abs/2512.06556
- [P11] ETDI. arXiv:2506.01333. https://arxiv.org/abs/2506.01333
- [P12] ToolSafe. arXiv:2601.10156. https://arxiv.org/abs/2601.10156
- [P13] Agent Security Bench. ICLR 2025. https://openreview.net/forum?id=V4y0CpX4hK
- [P14] AgentDojo. https://www.emergentmind.com/topics/agentdojo-benchmark
- [P15] MCPTox. arXiv:2508.14925. https://arxiv.org/abs/2508.14925
- [P16] MASpi. https://openreview.net/forum?id=1khmNRuIf9
- [P17] BiasBusters. arXiv:2510.00307. https://arxiv.org/abs/2510.00307
- [P18] Semantic Invariance in Agentic AI. arXiv:2603.13173. https://arxiv.org/abs/2603.13173
- [P19] Position Bias. arXiv:2508.02020. https://arxiv.org/abs/2508.02020
- [P20] Randomized Smoothing. ICML 2019. https://arxiv.org/abs/1902.02918
- [P21] RobustMask. arXiv:2512.23307. https://arxiv.org/abs/2512.23307
- [P22] Adaptive Attacks Break Defenses. arXiv:2503.00061. https://arxiv.org/abs/2503.00061
- [P23] ITC. arXiv:2603.05515. https://arxiv.org/abs/2603.05515
