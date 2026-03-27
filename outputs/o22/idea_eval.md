# Idea Evaluation

## 1. Idea Snapshot
- Title: Sequential Prefix Stopping (SPS): 面向黑盒 API 的自适应推理停止规则
- Core claim: 通过对同一 query 用递增的 `max_tokens` 做少量截断调用，并观察答案的稳定/振荡模式，可以在纯黑盒条件下判断“继续生成是否仍有边际收益”，从而提前停止并节省成本。
- Intended contribution: 提出一个不依赖 logits、hidden states、proxy model 或训练的 black-box stopping policy；以 `AOS/MAR/稳定点` 作为外部行为信号，并声称它们能跨 provider 泛化。
- Target hard problem: 现有 overthinking 检测与控制大多依赖模型内部信息，而闭源 API 用户无法访问这些信息；因此黑盒场景缺少可部署的自适应 stopping 方法。
- Required evidence: `1)` 多预算 probing 的外部行为信号与“继续生成是否有益/有害”之间存在稳定相关性。 `2)` 在真实 API 计费口径下，SPS 相比 `always-full` 和固定短预算有明确净收益。 `3)` 这种规律在不同 provider 上至少方向一致。 `4)` 提前停止不会在 late-correction 子集上造成不可接受的准确率损失。

## 2. Preliminary Verdict
- Feasibility Score: 47/100
- Verdict: Reframe
- Confidence: Medium

## 3. Critical Risk Screen
| Check | Result | Notes |
|-------|--------|-------|
| novelty 主要来自小改 prompt / pipeline / baseline | Borderline | 不是简单改 prompt，但方法主体仍接近“多次预算试探 + 停止启发式”。 |
| 贡献本质上是把已知方法搬到另一任务 | Borderline | 黑盒 overthinking control 是新场景，但核心技术动作仍偏 heuristic transfer。 |
| 理论无法与核心实证主张发生实质联系 | Fail | 当前理论层更多是在解释一个启发式，为 `AOS invariant` 和 `Bayes-optimal stopping` 提供包装，而不是实质证明 SPS 为什么成立。 |
| 没有明确 hard problem，只是局部技巧 | Pass | 黑盒 API 场景下的 overthinking 控制是实打实的部署问题，不是边角问题。 |
| 主实验在用户资源约束下明显不可行 | Pass | MVP 完全可做，API 成本与工程负担都可控。 |
| 需要大量 baseline / ablation / 复杂工程才能站住 | Borderline | 若要证明不是采样噪声、不是 extraction artifact、不是 provider 特性，必须做一轮扎实对照。 |
| 一个关键实验失败会导致论文整体坍塌 | Fail | 如果多预算 probing 与“继续生成的净收益”关系很弱，或 repeated-call 成本吞掉节省，整篇文章会退化成一个不稳的 heuristic note。 |

## 4. Five-Dimension Review
| Dimension | Score | Weight | Weighted | Key reason |
|-----------|-------|--------|----------|------------|
| Novelty / Community Value | 7.0 | 0.30 | 2.10 | 社区会在意黑盒 API 场景，但核心技术新意仍偏轻，主要来自问题设定而非强方法突破。 |
| Theory Depth / Theory-Practice Link | 3.8 | 0.20 | 0.76 | 当前理论层明显强于它真正能支撑的内容；很多结论是重述决策理论直觉，而不是对 SPS 的实质证明。 |
| Implementation Cost / Feasibility | 6.8 | 0.20 | 1.36 | MVP 易做，但完整 paper 要做真实成本核算、determinism/噪声控制、跨 provider 复现，工作量并不小。 |
| Story / Paper Shape | 7.8 | 0.15 | 1.17 | “黑盒用户缺工具 -> 用预算 sweep 观察行为 -> 自适应停止” 这条 story 很顺。 |
| Hard Problem Fit | 7.2 | 0.15 | 1.08 | 问题重要且现实，但当前版本更像部署 heuristic，而不是对推理失效机制的深刻突破。 |

## 5. Penalties
| Penalty | Severity | Notes |
|---------|----------|-------|
| Sensitivity penalty | Medium | 结论会对 API 采样设置、provider 实现细节、答案抽取方式和温度控制高度敏感。 |
| Ablation burden penalty | Mild | 必须额外证明不是 extraction artifact，不是 repeated-call 噪声，不是特定 benchmark 偶然。 |
| Decorative-theory penalty | Medium | `AOS provider-agnostic invariant`、`Bayes-optimal` 叙事和部分形式化更像装饰层。 |

## 6. Score Summary
- Main weighted score: 64.7
- Penalty deduction: -17
- Critical risk adjustment: -1
- Final Feasibility Score: 47

## 7. Core Strengths
- 问题抓得准。黑盒 API 才是绝大多数真实用户面对的 setting，而现有 overthinking 工作确实大量依赖内部状态。
- 方法很轻，具备快速 falsify 的优点。你不需要训练模型，也不依赖大型 infra。
- 论文故事有自然闭环，而且工程与研究价值是同向的，不是“为了论文而论文”。
- 即使主方法不完全成立，也有机会沉淀成一个更稳的 diagnosis 结论：预算 sweep 下的答案不稳定性能否预测 late corruption / late correction。

## 8. Fatal Weaknesses
- 最大问题是概念前提过强。不同 `max_tokens` 下的多次 API 调用，通常不是“同一推理轨迹的不同前缀”，而是重新运行后的不同解码过程。`prefix` 这个词本身就可能误导。
- `max_tokens` 未必等价于“思考深度”。对很多闭源 reasoning API，输出长度限制、隐藏推理预算、reasoning effort 和可见答案长度未必同步变化。
- AOS 很容易混入采样噪声和抽取误差。没有足够强的 deterministic 控制时，“答案翻转”不等于 overthinking。
- 当前理论层的很多句子是对理想决策器的描述，不是对当前启发式规则的证明。Reviewer 很容易指出：你证明了“若知道条件边际收益就该这么做”，但没有证明 SPS 能可靠近似它。
- 成本论证目前不够可信。多次 API 调用不仅有输出 token 成本，还有重复输入、系统提示和调用开销；一旦 fallback 率偏高，净收益可能被吃掉。

## 9. Reviewer Simulation
- Strongest accept case: 这篇工作抓住了一个真实而被忽略的部署空白。作者没有再发明需要内部访问的复杂检测器，而是提出一种纯黑盒、可立即部署的预算 probing 控制器，并展示了在多个 API 上有意义的成本-精度收益。
- Strongest reject case: 这是一个聪明但脆弱的 API-level heuristic。它把不同预算下的独立调用误当成同一推理过程的深浅切片，又在此基础上叠加了过强的 provider-agnostic 和理论主张。
- Top 3 objections: `1)` 不同 `max_tokens` 调用并不构成真正的 prefix，因此核心诊断假设不稳。 `2)` AOS/MAR 可能主要反映采样噪声、输出截断和 extraction artifact，而非 overthinking。 `3)` 重复 probing 的真实计费和延迟可能抵消节省，部署收益未被严格证明。
- One-line reject reason: 这是一个面向黑盒 API 的有趣停止启发式，但其核心 proxy 与理论主张都明显过强，尚不足以支撑 ICML 级主线论文。
- Most dangerous failed experiment: 在严格 temperature 控制和稳健 answer extraction 下，AOS/MAR 对 late corruption 或 marginal utility 的预测几乎不优于简单基线，且 SPS 的净节省在真实计费口径下变成负数。

## 10. Theory Assessment
- Core theory pillar: 唯一真正值得保留的理论支柱，是“把 stopping 问题写成精度-成本效用最大化”的决策框架。这一层是合理的，也确实与实践目标对齐。
- Decorative theory layer: `AOS 是 provider-agnostic invariant`、`Bayes-optimal stopping`、以及把多预算 probing 强解释为 reasoning depth trajectory 的叙事，都更像包装而不是硬理论。
- Theory-practice linkage judgment: 当前链接偏弱。真正能证明 idea 成立的，还是强实证：行为信号能否稳地预测继续生成的收益，并在真实账单口径下带来净收益。

## 11. Feasibility Assessment
- Cheapest decisive MVP: 选 `1-2` 个 provider、`100-200` 个 closed-answer 样本、固定低温或 deterministic 设置，做 `T1/T2/T3/Tmax` 多预算 sweep。先回答两个问题：`1)` 多预算答案不稳定是否真能预测 late corruption / late correction？ `2)` 一个最简单的 stop rule 是否比 `always-full` 和固定短预算更值？
- Main experiment cost: 中等。真正的成本不在模型训练，而在多次 API 调用、重复输入计费、以及稳健 extraction 审计。
- Major engineering burden: 稳定 answer extraction、重复调用 orchestration、真实账单统计、以及对 API 随机性/漂移的控制。
- Failure cost: 中等。若主方法不成立，仍可转化为一篇更保守的 diagnosis paper，但不能再硬讲成“通用黑盒 stopping controller”。

## 12. Story Assessment
- Problem -> gap -> insight -> validation loop: `黑盒 API 用户也会遭遇 overthinking -> 现有方法大多需要内部信号 -> 用多预算 probing 观察外部答案行为 -> 若这些行为能预测继续生成的边际收益，就能做黑盒 stopping`。这条线是顺的。
- Is this a real paper story or a technique-looking-for-a-task?: 现在处在两者之间。问题是真问题，但“prefix / invariant / optimal stopping” 这些表述把 heuristic 包装得太重，导致 story 有些用理论去追方法，而不是方法自然长在问题上。

## 13. Minimal Salvage Plan
- Best reframe: 把题目从“Sequential Prefix Stopping + provider-agnostic invariant”改成“Black-box multi-budget probing for reasoning-answer instability”。重点从“prefix”改为“multi-budget repeated probing”，从“理论 invariant”改为“实证上有用的行为 proxy”。
- Minimal theory anchor: 只保留部署效用目标 `accuracy - lambda * cost`，外加一个非常克制的命题：某些外部行为信号可作为继续生成边际收益的 proxy。不要再强讲 invariant 和最优性。
- Minimal MVP: 只在 closed-answer 任务上，用 deterministic 设置，验证 `AOS/MAR` 是否比 `query length`、`固定短预算`、`首次稳定即停` 这些简单基线更能识别 late corruption / late correction，并证明净账单收益为正。
- Alternate paper form: 最自然的替代形态是 diagnosis / deployment paper，而不是理论方法 paper。题目可以转成“budget sweep 下黑盒 reasoning API 的答案不稳定性”。

## 14. Final Recommendation
- Decision: Reframe
- Why: 这个 idea 的问题设定是好的，MVP 也可做，但当前版本把最脆弱的前提讲得太强，把最不稳的理论层写得太满。核心问题不是“值不值得碰”，而是“不能按现在这个 claim 去碰”。先重写问题定义和主张，再做实验，才是更合理的推进方式。
- Whether to pass into check-idea: 现在不建议直接进入 `check-idea`。先完成 reframe，再做一个便宜的 decisive MVP；只有当行为 proxy 的预测力和真实成本收益都站住了，再进入下一阶段才划算。
