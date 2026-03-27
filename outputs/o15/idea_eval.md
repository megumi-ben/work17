# Idea Evaluation

## 1. Idea Snapshot
- Title: Phase Diagrams of Retrieval-Reasoning Interference
- Core claim: 在 `gold evidence` 始终可用的受控前提下，RAG 对多跳推理的净帮助/净伤害并非杂乱噪声，而是可由低维控制空间 `(V, D, O)` 与 reasoning type 条件化地预测。
- Intended contribution: 提出一个面向 multi-hop RAG 的 interference diagnosis / risk mapping 框架，而不是新的 RAG 模块；进一步把学到的风险规律转成一个轻量 `risk-aware gate` 作为部署验证。
- Target hard problem: 回答“当证据已经可用时，为什么额外检索上下文仍会破坏推理，以及这种破坏是否存在可迁移、可校准、可决策化的结构规律”。
- Required evidence: `1)` `(V, D, O)` 确实能解释大部分干扰变异，而不是事后拟合。 `2)` reasoning type 条件化边界稳定存在。 `3)` 规律至少在数据集或模型之间部分迁移。 `4)` gate 只是规律验证，而不是靠额外工程技巧硬撑出收益。

## 2. Preliminary Verdict
- Feasibility Score: 63/100
- Verdict: Cheap MVP First
- Confidence: Medium

## 3. Critical Risk Screen
| Check | Result | Notes |
|-------|--------|-------|
| novelty 主要来自小改 prompt / pipeline / baseline | Pass | 不是小修小补，问题定义本身有研究价值。 |
| 贡献本质上是把已知方法搬到另一任务 | Borderline | “低维风险地图 + 条件化边界”并非纯搬运，但与近年的 difficulty matrix / gold-context diagnostics 存在明显邻接。 |
| 理论无法与核心实证主张发生实质联系 | Borderline | 当前 theory 已比很多 idea 更克制，至少清楚区分了 `availability gain` 和 `interference effect`；但二阶 WLS / latent representation 仍主要是解释框架，不是硬机制。 |
| 没有明确 hard problem，只是局部技巧 | Pass | 这是 RAG 多跳推理里的核心问题，不是边角技巧。 |
| 主实验在用户资源约束下明显不可行 | Pass | 资源可控，主实验不是大训练问题。 |
| 需要大量 baseline / ablation / 复杂工程才能站住 | Borderline | 为了说服 reviewer，必须做足 omitted-axis、transfer、GAM 对照、bootstrap 稳定性和 gate 非主线化验证。 |
| 一个关键实验失败会导致论文整体坍塌 | Borderline | 如果 `(V, D, O)` 解释力不强、type-conditioned boundary 不稳、或跨数据迁移很弱，paper 会迅速退化成“漂亮但局部的诊断图”。 |

## 4. Five-Dimension Review
| Dimension | Score | Weight | Weighted | Key reason |
|-----------|-------|--------|----------|------------|
| Novelty / Community Value | 6.8 | 0.30 | 2.04 | 问题很重要，但 novelty 被近年的 GRADE、gold-context diagnostic、adaptive/selective retrieval 文献压缩了。 |
| Theory Depth / Theory-Practice Link | 6.2 | 0.20 | 1.24 | 理论层至少在定义对象与分解效应上有实质作用，但离“机制理论”还有距离。 |
| Implementation Cost / Feasibility | 6.6 | 0.20 | 1.32 | 资源可控，但要做到 reviewer 满意的稳健性并不轻。 |
| Story / Paper Shape | 8.2 | 0.15 | 1.23 | 问题-盲点-受控设计-规律-风险地图-轻量 gate 的叙事很完整。 |
| Hard Problem Fit | 7.6 | 0.15 | 1.14 | 解决的是一个真实的、会影响 RAG 设计与评测的硬问题。 |

## 5. Penalties
| Penalty | Severity | Notes |
|---------|----------|-------|
| Sensitivity penalty | Medium | 结论会对 `gold context` 构造、hard negative 采样、语义重叠定义和 LHS 设计敏感。 |
| Ablation burden penalty | Mild | 必须额外证明三轴不是任意拼装出来的、遗漏变量没有主导结论。 |
| Decorative-theory penalty | Mild | `phase diagram`、optional latent layer 和部分几何叙事有过度包装风险。 |

## 6. Score Summary
- Main weighted score: 69.7
- Penalty deduction: -7
- Critical risk adjustment: +0.3
- Final Feasibility Score: 63

## 7. Core Strengths
- 问题对象抓得对。它不是泛泛研究“RAG 好不好”，而是专门研究“证据已在场时，额外上下文为何仍伤害推理”，这比继续堆新模块更像一个值得做的科学问题。
- 受控设定是强点。把 retrieval recall 问题和 reasoning integration 问题拆开，至少在实验上避免了很多混淆。
- 当前版本的理论框架比常见 idea 更干净。`availability gain / interference effect / net gain` 三分法是合理的，也直接服务于论文主张。
- 论文故事完整，而且 diagnostic -> deployable risk gate 的过渡是自然的，只要 gate 被压成验证而不是主贡献。

## 8. Fatal Weaknesses
- novelty 的边界没有你草稿里写得那么宽。`GRADE` 已经在做“联合建模 reasoning depth 与 retrieval difficulty 的 difficulty matrix”，`When Iterative RAG Beats Ideal Evidence` 也已经把 `Gold Context` 设定变成了机制诊断对象。你的 idea 仍然新，但不是在真空里新。
- `(V, D, O)` 是不是“足够”的三轴，是整篇论文最脆弱的假设。如果最后只是说明三轴有一点解释力，而遗漏轴很多，paper 会显得像一个有启发但不闭环的压缩尝试。
- `phase diagram` 这个包装有风险。若边界不 sharp、不稳定、不可迁移，这个词会让 reviewer 觉得你在借物理隐喻抬高工作。
- gate 很容易把论文拉向拥挤赛道。只要你把 gate 写成主贡献，就会立刻和 selective retrieval / adaptive retrieval 的现有工作正面对比，稀释 diagnostic 主线。

## 9. Reviewer Simulation
- Strongest accept case: 这篇工作把一个真实但长期碎片化的问题收束成了可实验、可解释、可迁移的对象。作者没有再发明一个新的 RAG 模块，而是建立了在证据已可用条件下的 retrieval-induced interference risk map，并展示了这一规律如何指导部署决策。
- Strongest reject case: 这更像一个经过精致包装的 diagnostic fitting paper。低维空间、边界图和解释性回归都很整齐，但难以证明这些结构不是由任务设定、特征选择和数据构造共同制造出来的局部现象。
- Top 3 objections: `1)` `(V, D, O)` 并不充分，遗漏变量可能决定结论。 `2)` Gold-context 设定虽然干净，但离真实 end-to-end RAG 太远。 `3)` 所谓“phase boundary”如果缺少强迁移和稳定性证据，只是 response surface 的视觉化。
- One-line reject reason: 这是一个问题定义很好的 RAG 诊断工作，但核心规律的充分性与迁移性尚未被强证据建立，当前更像局部风险拟合而非稳健 interference law。
- Most dangerous failed experiment: 在跨数据集或跨模型迁移中，`(V, D, O)` 只能拟合训练域中的 gain surface，type-conditioned 边界无法稳定复现，导致“可迁移规律”这一主张失效。

## 10. Theory Assessment
- Core theory pillar: `availability gain / interference effect / net deployment gain` 的分解，以及 observed-scale boundary 的定义，是目前理论中最有价值、最该保留的部分。
- Decorative theory layer: optional latent representation、二阶局部几何、以及 `phase diagram` 叙事，都应被视为辅助解释层，而不是论文成败依赖的硬支柱。
- Theory-practice linkage judgment: 当前理论与实践链接是“合格但不深”。它能帮助你定义对象、说明为什么 gate 是从规律导出的，但还不足以单靠理论撑起 paper。

## 11. Feasibility Assessment
- Cheapest decisive MVP: 先做 `E1 + E2 + E3` 的最小版。也就是只问三件事：`1)` 三轴是否真有稳定解释力；`2)` 至少一个 interaction / type-conditioned boundary 是否清晰存在；`3)` 这种结构是否在第二个数据集上保留方向一致的迁移信号。
- Main experiment cost: 中等。真正的负担不在训练，而在受控上下文构造、cell 级采样、bootstrap、GAM 对照与跨数据验证。
- Major engineering burden: hard negative 池构造、gold evidence 注入协议、cell-level evaluation pipeline、以及稳健的 uncertainty / calibration 分析。
- Failure cost: 中等。如果规律不够强，这个 idea 不一定死，但会从 ICML 主线 diagnostic paper 降级成较局部的 evaluation study。

## 12. Story Assessment
- Problem -> gap -> insight -> validation loop: `RAG 在 multi-hop 中并非只受 retrieval recall 限制 -> 证据已可用时额外上下文仍可能伤害推理 -> 用受控三轴构造把这一干扰对象显式化 -> 学得帮助/伤害边界 -> 再把规律转为轻量 gate 验证`。这条链路是成立的。
- Is this a real paper story or a technique-looking-for-a-task?: 更像真实 paper story，不是技术找任务。但必须压住“新控制器”冲动，保持主角是 diagnostic law 而不是 gate。

## 13. Minimal Salvage Plan
- Best reframe: 把主标题里的 `Phase Diagrams` 降级成副标题或图形隐喻，主 framing 改成 `retrieval-induced reasoning interference law` 或 `risk map under evidence availability control`。
- Minimal theory anchor: 保留 observed-scale 三分法和双边界定义；把 latent margin、二阶几何和物理化语言全部降级成 optional interpretation。
- Minimal MVP: 只要你能拿出 `一个清晰 interaction`、`一个稳定 type-conditioned boundary`、`一次像样的跨数据迁移`，这篇 paper 就会站得住。没有这三件事，别急着扩写 gate。
- Alternate paper form: 如果迁移弱但局部规律强，可以转成 dataset-specific diagnostic / evaluation paper；如果 gate 表现反而更强，也可以把 diagnostic 变成 gate 的 supporting analysis，但那会进入更拥挤赛道。

## 14. Final Recommendation
- Decision: Cheap MVP First
- Why: 这是目前几个 idea 里问题定义较强、理论也相对成形的一条，但它的上限不由包装决定，而由“有没有一条真的 interference law”决定。先做 decisive MVP，比继续加理论和叙事更重要。
- Whether to pass into check-idea: 现有材料已经接近 `check-idea` 之后的状态，但我仍不建议直接进入写 paper。先跑出最关键的三块证据：interaction、type-conditioned boundary、cross-dataset transfer；它们站住后，再继续推进最划算。
