# Idea Filter Report

**Constraints**: NeurIPS 甜点区；AI 大方向；实验要求低；CPU 可跑或短时间小显存 GPU 可跑；如涉及 API 调用需极少且省钱；不做大模型训练和微调；不做长推理；可考虑其他学科概念耦合、创造新概念；可做已有架构上的轻量新模块；可接受 A+B；理论密集、容易堆公式；几个小时可出结果；不超过一天基本完成全部实验；三天内完成实验加论文初稿；最好是研究空白，有新颖度和实际价值，最好贴近热点。  
**Venue**: NeurIPS  
**Date**: 2026-03-20  
**Directions explored**: 5  
**Topics generated**: 8  
**Ideas crystallized**: 2  
**Mode**: 单模型自治筛题；按用户要求未调用 MCP；2026-03-20 用近两年公开论文与会议页面做活跃度/新颖性快速核验

---

## 用户约束摘要

| 约束 | 值 |
|---|---|
| 资源 | CPU-only 优先；允许短时间小显存 GPU；避免大规模 API |
| 禁区 | 不训练/微调大模型；不做长链条推理；不做重工程系统 |
| 风格 | 理论密、易堆公式、最好能写成主定理+推论+下界/反例 |
| 时间 | 几小时出首版结果；一天内跑完实验；三天内连写作闭环 |
| 创新方式 | 轻模块、A+B、跨学科概念迁移均可 |
| 目标 | 研究空白、实际价值、最好蹭热点但不进红海 |

### 本次自动补全假设

1. “NeurIPS 甜点区”被解释为：2025-2026 明显活跃、审稿人能快速理解价值、但尚未被 benchmark/算力战彻底挤满。
2. “一天内完成实验”被解释为：完成主图、主 ablation、主 sanity check；不是 camera-ready 全量实验。
3. “三天内完成包括论文撰写”被解释为：适合短平快 workshop-to-main-track 风格雏形，即 theorem skeleton + 2-3 个控制实验 + narrative 初稿。
4. 因用户明确要求“不调用 MCP”，方向发现、交叉排序和 crystallization 由当前模型完成；近年活跃度与邻近工作用网络快速核验。

---

## Phase 1：方向发现与收缩

### 方向 1：风险可控的自适应深度 / Early Exit for Frozen Transformers  
**适配度**: 9.5/10  `SURVIVED`

这是当前最像 NeurIPS 甜点区的方向之一。它直接挂在“test-time compute / efficient reasoning / depth usage”这条大热点上，但你可以完全避开长推理、RL、再训练和大模型微调。最好的切法不是重新做一个新模型，而是在冻结 backbone 上加极轻的 exit head / confidence probe / conformal gate，让模型在“该停时停、该继续时继续”，并给出明确风险控制。

**为什么适合你的约束**
- 属于 AI 大方向，且近一年非常热；
- 可以只加轻模块，不动大模型参数；
- 可以用小 transformer、BERT-small、ViT-tiny、甚至 toy transformer 跑；
- 很容易包装成“选择性预测 + 最优停止 + 深度利用理论”的公式密集论文；
- 主实验能压缩到一台 CPU 或短时间小 GPU。

**活跃度核验（2025-2026）**
- [Do Language Models Use Their Depth Efficiently?](https://openreview.net/pdf/0691d8df4fdd96ae898d5845e2735b7f050f858f.pdf)（NeurIPS 2025）指出很多深层语言模型没有高效使用深度。
- [A Little Depth Goes a Long Way: the Expressive Power of Log-Depth Transformers](https://openreview.net/forum?id=zDze7VtB5C)（ICLR 2025）给出 depth 的理论价值。
- [ADEPT: Adaptive Dynamic Early-Exit Process for Transformers](https://arxiv.org/abs/2601.03700)（2026-01）说明 transformer early exit 仍在迅速推进。
- [LYNX: Learning Dynamic Exits for Confidence-Controlled Reasoning](https://arxiv.org/abs/2512.05325)（2025-12）把 conformal 风格的风险控制和动态退出连起来，但聚焦 reasoning 大模型。

**创新空间**
- 在分布偏移下做在线校准的 early exit，而不是静态阈值；
- 给“最浅安全退出层”做选择性风险保证；
- 用 sequential testing / optimal stopping 观点重写 early exit；
- 只在冻结模型上加 probe/head，避免再训练。

**公式/理论密度**
- 很高。selective prediction、conformal risk control、optimal stopping、martingale、lower bound 都能上。

**最小资源需求**
- 小模型 + 轻量 exit heads；SST-2/AGNews/TinyStories/合成 formal language 任务即可。

**典型论文结构**
- 主定理（风险-深度保证） + shift 下失败案例/下界 + 轻量实验。

**主要风险**
- 如果只做“阈值调参”，会像工程改良；必须补有限样本保证或下界。

---

### 方向 2：稀疏特征几何 / SAE 可识别性 / Feature Splitting 理论  
**适配度**: 9.2/10  `SURVIVED`

这条线和你的资源约束几乎天然匹配。它一方面是 mechanistic interpretability 热点的一部分，另一方面实验可以极轻：纯 synthetic 就能支撑主结果，再加 tiny transformer 激活做一个 AI 叙事钉子。比起“把 SAE 跑得更大”，更值得切的是“什么时候 feature 会 split / absorb、什么时候能 recover 真 feature”。

**为什么适合你的约束**
- 不需要训练或微调大模型，只分析固定激活；
- 纯 synthetic + 小模型就能出图；
- 数学上非常好堆：字典学习、可识别性、KKT、相变、下界；
- 近两年持续活跃，但还没彻底收敛成固定范式。

**活跃度核验（2024-2026）**
- [Scaling Sparse Feature Circuits For Studying In-Context Learning](https://openreview.net/forum?id=Mp8Og8Rpop&noteId=v2vdO1kWqF)（ICML 2025 poster）说明 sparse feature circuits 仍是热点。
- [Towards Principled Evaluations of Sparse Autoencoders for Interpretability and Control](https://arxiv.org/abs/2405.08366)（2024）明确指出 feature splitting / over-splitting 是核心痛点。
- [Taming Polysemanticity in LLMs: Provable Feature Recovery via Sparse Autoencoders](https://arxiv.org/abs/2506.14002)（2025）说明“provable SAE”窗口已打开。
- [OrtSAE: Orthogonal Sparse Autoencoders Uncover Atomic Features](https://arxiv.org/abs/2509.22033)（2025）和 [From Atoms to Trees: Building a Structured Feature Forest with Hierarchical Sparse Autoencoders](https://arxiv.org/abs/2602.11881)（2026-02）都在继续推 feature absorption / splitting / hierarchy。

**创新空间**
- 异方差幅值下的 splitting / absorption 阈值；
- 层级共现结构下的可识别性；
- 对 uniform penalty SAE 的不可能性结果；
- 从“重构好”推进到“恢复对”和“干预 faithful”。

**公式/理论密度**
- 极高。字典学习、互相干性、支持恢复、相图、lower bound 很自然。

**最小资源需求**
- synthetic sparse model 即可；补 tiny transformer 激活实验即可形成 AI 主叙事。

**典型论文结构**
- 统计模型 + 主恢复定理 + failure 下界 + 相图 + 轻量激活实验。

**主要风险**
- 若只有 synthetic 没有哪怕一个小模型激活验证，审稿人可能觉得更像稀疏表示理论而非 AI 论文。

---

### 方向 3：选择性测试时更新 / One-Step Test-Time Adaptation for Small Foundation Models  
**适配度**: 8.5/10  `SURVIVED`

这是更偏“热点嫁接”的方向。test-time training / updates 在 2025-2026 很活跃，但你完全没必要碰长上下文 LLM 或重型 continual adaptation。最小成本版本是：只研究小 foundation model 或 TabPFN 风格模型的一步更新，重点问“什么时候值得更新、什么时候不该更新”，再把这个判断变成可证明的预算/风险控制规则。

**活跃度核验（2025-2026）**
- [Test-Time Training Provably Improves Transformers as In-context Learners](https://openreview.net/forum?id=bma2FB5MNs)（ICML 2025）给出 one-step TTT 理论与 TabPFN 实证。
- [The Surprising Effectiveness of Test-Time Training for Few-Shot Learning](https://openreview.net/forum?id=asgBo3FNdg)（ICML 2025）说明 TTT 在 few-shot 中仍有效。
- [The 3rd Workshop on Test-Time Updates (TTU)](https://openreview.net/forum?id=q5rrlq8UMd)（ICLR 2026 workshop proposal）说明 TTU 已经成为清晰的活跃方向。

**创新空间**
- selective / gated TTT，而不是每个样本都更新；
- update budget 与风险改善的 tradeoff；
- 在小 foundation model / tabular FM 上用最小代价验证理论。

**主要风险**
- 与 2025 的一波 TTT 理论工作太近；若不加入“什么时候更新”的新问题，容易显得只是小修小补。

---

### 方向 4：纯 conformal / calibration / abstention 理论  
**适配度**: 7.4/10  `ELIMINATED`

它极其省资源，也非常公式密，但单独拿出来时“AI 大方向”的味道不够强，更像统计学习理论正线。作为 A+B 模块非常合适，但单独做成主方向不够甜。

**活跃度核验**
- [Language Models with Conformal Factuality Guarantees](https://arxiv.org/abs/2402.10978)（2024）
- [Conformal Language Model Reasoning with Coherent Factuality](https://arxiv.org/abs/2505.17126)（2025）
- [CAP: A General Algorithm for Online Selective Conformal Prediction with FCR Control](https://jmlr.org/beta/papers/v26/24-0452.html)（JMLR 2025）

**淘汰原因**
- 单独做时太“统计”；
- 更适合作为方向 1 或方向 3 的理论引擎，而不是独立主叙事。

---

### 方向 5：递归/循环深度扩展或 retrofitted recurrence  
**适配度**: 6.9/10  `ELIMINATED`

这个方向热点很强，但通常需要动架构、做更多训练或至少较大规模实验，不符合你“三天闭环”的要求。

**活跃度核验**
- [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://openreview.net/forum?id=Oq3Xblt0x1&noteId=WV9KbSBIqK)（NeurIPS 2025 ER workshop）
- [Test-Time Layer Recurrence Enables Ultra-Deep Thinking in LLMs Without Chain-of-Thought](https://openreview.net/forum?id=3ninW3Z5ko)（ICLR 2026 withdrawn）

**淘汰原因**
- 热但偏大；
- 想做漂亮结果通常逃不过训练/再训练；
- 与“不考虑长推理”冲突。

---

## Phase 2：具体题目生成与交叉排序

### 生成题目总表

| Rank | Direction | Topic | Constraint Fit | Theory Density | Closure Speed | Novelty Signal | Venue Fit | Score | Quick Check | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 自适应深度 | **Conformal Early Exit under Distribution Shift for Frozen Transformers** | 9 | 9 | 8 | 8 | 9 | **8.6** | `NEEDS DEEPER CHECK`：已有 conformal early exit 在 vision/LM 边缘出现，但“frozen transformer + shift-aware online calibration + shortest-safe-exit theorem”组合仍有空间 | `CRYSTALLIZE` |
| 2 | SAE 理论 | **Provable De-Splitting of Sparse Autoencoder Features under Heteroskedastic Magnitudes** | 9 | 10 | 9 | 8 | 8 | **8.8** | `LIKELY NOVEL`：feature splitting 活跃，但“异方差幅值 + 层级共现 + lower bound”这组尚未标准化 | `CRYSTALLIZE` |
| 3 | 选择性 TTT | **Update Only When Necessary: Conformal Triggering of One-Step Test-Time Training** | 9 | 9 | 8 | 8 | 8 | **8.4** | `NEEDS DEEPER CHECK`：TTT 很热，但“是否更新”的问题相对新 | `CANDIDATE` |
| 4 | 自适应深度 | **Sequential Probability Tests for Earliest Safe Exit in Small Transformers** | 8 | 9 | 8 | 8 | 8 | 8.2 | `LIKELY NOVEL`：更理论，但应用叙事稍弱 | `CANDIDATE` |
| 5 | conformal | **Online Selective Calibration of Frozen FM Confidence Scores under Shift** | 8 | 9 | 9 | 7 | 7 | 8.0 | `LIKELY NOVEL`：但单独主叙事偏统计 | `CANDIDATE` |
| 6 | SAE 理论 | **Hierarchical Sparse Dictionaries for Circuit Faithfulness in Tiny Transformers** | 8 | 8 | 7 | 7 | 8 | 7.6 | `NEEDS DEEPER CHECK`：靠近已有 hierarchical SAE 工作 | `ELIMINATE` |
| 7 | 选择性 TTT | **Budgeted One-Step TTT for Tabular Foundation Models under Label Shift** | 8 | 8 | 8 | 7 | 7 | 7.6 | `NEEDS DEEPER CHECK`：靠近 TabPFN/TTT 邻域，差异化压力大 | `ELIMINATE` |
| 8 | 自适应深度 | **Token-Level Early Exit for Long-Generation LLMs with Risk Control** | 5 | 8 | 4 | 7 | 8 | 6.4 | `ALREADY HOT & HEAVY`：与“不要长推理”直接冲突 | `ELIMINATE` |

### 交叉排序结论

最终 crystallize 的两题为：

1. **Provable De-Splitting of Sparse Autoencoder Features under Heteroskedastic Magnitudes**
2. **Conformal Early Exit under Distribution Shift for Frozen Transformers**

排序理由如下：

- 第 1 题闭环速度最快、理论最密、最稳，最符合“三天内从 idea 到 draft”的目标。
- 第 2 题更贴近 NeurIPS 甜点区热点叙事，实际价值也更强，但新颖性要靠“shift-aware + frozen + shortest-safe-exit”三个点钉死。

---

## Phase 3：Top 2 题目结晶化

## Idea 1: Provable De-Splitting of Sparse Autoencoder Features under Heteroskedastic Magnitudes

### 一句话描述

把 SAE 的 feature splitting / absorption 问题形式化为“异方差幅值 + 层级共现”下的可识别性问题，设计一个极轻的幅值校准 penalty 或 bias-adaptation 模块，证明它何时能恢复 monosemantic features，而标准 SAE 何时必然合并或拆错 feature。

### 正式问题定义

设固定模型某层激活满足稀疏生成模型
$$
x = D z + \xi,\qquad z \in \mathbb{R}^m,
$$
其中 $D=[d_1,\ldots,d_m]$ 是未知 feature 字典，$z$ 是稀疏潜变量。与标准 sparse coding 不同，我们显式加入：

1. **Heteroskedastic magnitudes**：不同 latent 的幅值尺度明显不同；
2. **Hierarchical co-occurrence**：一般 feature 与具体 feature 存在偏序或蕴含关系。

标准 SAE 优化
$$
\min \|x-\hat x\|_2^2 + \lambda \|f(x)\|_1
$$
在统一惩罚下会偏向“大幅值具体 feature 吸收小幅值一般 feature”或反向 splitting。

研究目标是分析并替换为轻量修正：
$$
\min \|x-\hat x\|_2^2 + \sum_j \lambda_j |f_j(x)|,\qquad \lambda_j=\phi(\widehat \sigma_j,\widehat p_j),
$$
其中 $\widehat \sigma_j$ 估计 feature 幅值，$\widehat p_j$ 估计激活频率或共现模式。

### 主定理路线图

- **Main Theorem**  
  在 mutual incoherence、稀疏度 $s$、最小幅值 $\beta_{\min}$、幅值比 $\kappa$ 与样本数 $n$ 满足一定条件时，幅值校准 SAE 以高概率恢复全部 monosemantic 原子到置换缩放等价类：
  $$
  \max_j \min_{\pi}\|\hat d_j - d_{\pi(j)}\|_2 \le \varepsilon.
  $$

- **Corollary 1**  
  对一般-具体 feature 对，若 $\kappa$ 超过阈值且仍使用统一 $\lambda$，则标准 SAE 必然更偏好 absorption 或 splitting。

- **Corollary 2**  
  存在 phase transition：当 $\kappa / (\mu s)$ 穿过阈值时，split rate 会发生突变。

- **Lower Bound / Impossibility**  
  对统一惩罚 SAE，可构造二层级 toy model，使其不可能同时实现低 reconstruction loss 与正确 feature 分离。

### 数学工具

**必须掌握**
- sparse coding / dictionary learning
- identifiability / support recovery
- mutual coherence / KKT
- concentration inequalities

**最好会**
- restricted isometry
- phase transition analysis
- sparse factor models

### 最小可行实验

1. **纯 synthetic 稀疏生成实验**  
   控制幅值比、共现图和噪声，画 split/absorb 相图。

2. **tiny transformer 激活实验**  
   在字符级 transformer 或 tiny language model 的中间层抓激活，比较标准 SAE 与你的方法的 split 率和 intervention faithfulness。

3. **小规模 ablative sanity check**  
   比较 L1 SAE、TopK SAE、orthogonal penalty 以及你的方法。

- 技术栈：`numpy`、`scipy`、`pytorch`
- CPU 时间：纯 synthetic 2-4 小时；加 tiny transformer 总计 4-8 小时

### 论文骨架

- **Section 1**：现有 SAE 论文关注“能否重构/能否找 feature”，但不清楚“为何 split / absorb”。
- **Section 2**：引入异方差与层级共现统计模型。
- **Section 3**：恢复定理与阈值条件。
- **Section 4**：统一惩罚 SAE 的 failure lower bound。
- **Section 5**：synthetic 相图与 tiny transformer 激活验证。
- **Section 6**：与 hierarchical / orthogonal / switch SAE 的关系。

### 风险清单

- **技术风险**：完全一般的非线性 SAE 难直接证明。  
  `fallback`: 先在线性化 encoder-decoder 或 TopK 近似模型下完成主结果。

- **新颖性风险**：2025-2026 已有 provable recovery 和 hierarchical SAE 邻近工作。  
  `fallback`: 把贡献钉死在“异方差幅值 + 层级共现 + 标准 SAE 不可能性”。

- **审稿风险**：会被质疑是否足够“AI”。  
  预防：至少补一个 tiny transformer 激活实验，不要只有 synthetic。

### 三天闭环路线

- **Day 1**：搭建 synthetic 生成器；复现标准 SAE split/absorb failure；完成相图初版。
- **Day 2**：写出主定理和下界骨架；补 tiny transformer 激活实验。
- **Day 3**：整理 narrative、proof sketch、图表和论文初稿。

### 必读论文

1. [Towards Principled Evaluations of Sparse Autoencoders for Interpretability and Control](https://arxiv.org/abs/2405.08366)
2. [Scaling Sparse Feature Circuits For Studying In-Context Learning](https://openreview.net/forum?id=Mp8Og8Rpop&noteId=v2vdO1kWqF)
3. [Taming Polysemanticity in LLMs: Provable Feature Recovery via Sparse Autoencoders](https://arxiv.org/abs/2506.14002)
4. [OrtSAE: Orthogonal Sparse Autoencoders Uncover Atomic Features](https://arxiv.org/abs/2509.22033)
5. [From Atoms to Trees: Building a Structured Feature Forest with Hierarchical Sparse Autoencoders](https://arxiv.org/abs/2602.11881)

---

## Idea 2: Conformal Early Exit under Distribution Shift for Frozen Transformers

### 一句话描述

给冻结 transformer 加若干极轻 exit heads 或 confidence probes，用在线 conformal / selective calibration 学到“最浅安全退出层”，在分布偏移下控制早退错误风险，同时最小化平均推理深度。

### 正式问题定义

给定冻结 backbone $f$，在深度 $1,\ldots,L$ 处加退出头，得到每层预测 $\hat y_\ell(x)$ 与置信分数 $s_\ell(x)$。决策器在输入 $x$ 上选择最早满足安全条件的深度
$$
\tau(x) = \min\{\ell: s_\ell(x)\ge \theta_\ell\},
$$
然后输出 $\hat y_{\tau(x)}(x)$；若不存在，则走到最深层。

目标：
$$
\min_{\theta_1,\ldots,\theta_L} \mathbb E[\tau(X)]
\quad \text{s.t.}\quad
\Pr(\hat y_{\tau(X)}(X)\neq Y \mid \tau(X)=\ell)\le \alpha_\ell.
$$

进一步考虑在线或 shift setting，其中测试分布 $P_t$ 会缓慢变化，阈值需动态更新。

### 主定理路线图

- **Main Theorem**  
  对每个 exit 层，若用 split conformal 或 online conformal 对分数阈值进行校准，则在有限样本下可控制早退样本上的选择性错误率：
  $$
  \Pr(\hat y_{\tau(X)}\neq Y \mid \tau(X)=\ell) \le \alpha_\ell + \varepsilon_n.
  $$

- **Corollary 1**  
  在 score 单调性和嵌套退出条件下，选择“最早满足阈值的层”在所有安全策略中达到最小期望深度。

- **Corollary 2**  
  在 online shift 下，动态阈值更新可保证长期平均风险不超过目标水平加上小的漂移项。

- **Lower Bound / Impossibility**  
  对固定离线阈值策略，存在子群偏移使其在同等平均深度下产生显著更高的早退风险。

### 数学工具

**必须掌握**
- selective prediction
- conformal risk control / dynamic conformal
- martingale / online calibration
- optimal stopping / monotone policy analysis

**最好会**
- selective classification under shift
- nested decision rules
- confidence calibration theory

### 最小可行实验

1. **小 transformer 分类实验**  
   用冻结 DistilBERT / tiny transformer，只训练 exit heads；比较 full depth、fixed threshold、entropy threshold、你的 conformal 规则。

2. **synthetic formal language / algorithmic task**  
   用 toy transformer 检验“简单样本浅层即够、难样本需要深层”的深度分配规律。

3. **shift robustness 实验**  
   轻度 covariate shift 或 subpopulation shift 下，比较静态阈值和在线校准阈值的风险失控情况。

- 技术栈：`pytorch`、`numpy`、`scikit-learn`
- 资源：CPU 可跑 toy 版；短时间小 GPU 跑冻结 backbone + heads 更稳
- 总时间：6-12 小时可完成主实验

### 论文骨架

- **Section 1**：深度是算力预算的一种；但现有 early exit 多靠经验阈值。
- **Section 2**：问题定义与 shift 模型。
- **Section 3**：选择性风险保证与最浅安全退出定理。
- **Section 4**：固定阈值的 failure lower bound。
- **Section 5**：小模型/冻结模型上的轻量实验。
- **Section 6**：与 TTS、depth efficiency、conformal risk control 的关系。

### 风险清单

- **技术风险**：多 exit 层的理论若写太满，三天内可能来不及。  
  `fallback`: 先做 2-exit 或 3-exit 版本，再推广到一般 $L$。

- **新颖性风险**：early exit + risk control 已有零散工作。  
  `fallback`: 明确强调“frozen transformers + distribution shift + shortest-safe-exit optimality + online calibration”这一组合。

- **审稿风险**：若实验只在 vision backbone 上做，AI 大方向叙事会弱。  
  预防：至少补一个小 transformer/NLP toy 任务。

### 三天闭环路线

- **Day 1**：选定小 backbone；训练/挂载 exit heads；跑静态 early exit 基线。
- **Day 2**：写 conformal/online calibration 理论骨架；补 shift 实验。
- **Day 3**：补 lower bound 或 failure proposition；写初稿。

### 必读论文

1. [Do Language Models Use Their Depth Efficiently?](https://openreview.net/pdf/0691d8df4fdd96ae898d5845e2735b7f050f858f.pdf)
2. [A Little Depth Goes a Long Way: the Expressive Power of Log-Depth Transformers](https://openreview.net/forum?id=zDze7VtB5C)
3. [ADEPT: Adaptive Dynamic Early-Exit Process for Transformers](https://arxiv.org/abs/2601.03700)
4. [LYNX: Learning Dynamic Exits for Confidence-Controlled Reasoning](https://arxiv.org/abs/2512.05325)
5. [CAP: A General Algorithm for Online Selective Conformal Prediction with FCR Control](https://jmlr.org/beta/papers/v26/24-0452.html)

---

## Phase 4：可直接使用的 `/idea-pipeline` Prompt

### Prompt for Idea 1

```text
/idea-pipeline "研究主题：Provable De-Splitting of Sparse Autoencoder Features under Heteroskedastic Magnitudes。这次任务不是发散找方向，而是围绕 SAE 的 feature splitting/absorption、异方差幅值、层级共现结构、轻量幅值校准 penalty 或 bias-adaptation 模块做完整 novelty gate、同题变体生成、筛选与 refine。Phase 1 / survey 的重点：检索 2024-2026 关于 sparse autoencoders、feature splitting、feature absorption、provable feature recovery、hierarchical SAE、orthogonal SAE、mechanistic identifiability 的论文，明确哪些工作只做 reconstruction/scaling，哪些工作真正做了 recoverability/identifiability；不要重复更大 SAE、更长训练、更大模型的工程路线。Phase 2 / gen 的重点：只围绕同一候选题生成版本，优先覆盖以下变体轴：线性化 SAE vs TopK/ReLU 近似；幅值校准 penalty vs bias adaptation；层级共现图假设；exact vs approximate recovery；standard SAE lower bound 的构造方式；实验载体是 pure synthetic 还是 tiny transformer activation。要求：偏理论、证明密度高、实验极轻量、CPU-only 或短时间小 GPU、三天内能闭环。Phase 3 / screen 的重点：比较 theorem 新颖性、few-hour experiment feasibility、与现有 provable SAE 邻域工作的差异、NeurIPS 口味。Phase 4 / refine 的重点：只精炼 1-2 个版本，明确 statistical model、main theorem、phase transition 或 lower bound、minimal experiments、novelty risk 与 fallback。" -- venue: NeurIPS
```

### Prompt for Idea 2

```text
/idea-pipeline "研究主题：Conformal Early Exit under Distribution Shift for Frozen Transformers。这次任务不是发散找方向，而是围绕 冻结 transformer + 轻量 exit heads / confidence probes + conformal/selective calibration + distribution shift 下的 earliest safe exit 做完整 novelty gate、同题变体生成、筛选与 refine。Phase 1 / survey 的重点：检索 2025-2026 关于 depth efficiency、early exit、confidence-controlled exits、conformal risk control、dynamic conformal、selective prediction 的论文，明确现有工作哪些只做经验阈值、哪些做了风险控制、哪些聚焦长推理大模型；不要重复需要长推理或大模型再训练的路线。Phase 2 / gen 的重点：只围绕同一候选题生成版本，优先覆盖以下变体轴：2-exit/3-exit/L-exit；静态阈值 vs online calibration；IID vs subpopulation shift；classification backbone vs tiny transformer sequence task；是否加入 shortest-safe-exit optimality 或 lower bound。要求：偏理论、实验极轻量、CPU 或短时间小 GPU、几小时出主结果、不训练或微调大模型。Phase 3 / screen 的重点：比较理论差异化、few-hour experiment feasibility、与已有 early exit/risk control 工作的距离、NeurIPS 口味。Phase 4 / refine 的重点：只精炼 1-2 个版本，明确 formal setup、main theorem、online calibration、lower bound、minimal experiments、novelty risk 与 fallback。" -- venue: NeurIPS
```

---

## Recommendation

**首选**: **Provable De-Splitting of Sparse Autoencoder Features under Heteroskedastic Magnitudes**  
这是最稳的三天闭环题。资源最友好，理论最密，实验最快，不需要碰大模型训练和长推理。

**备选**: **Conformal Early Exit under Distribution Shift for Frozen Transformers**  
这题更贴 NeurIPS 2025-2026 的热点主叙事，实际价值也更直接，但新颖性包装要更小心。

### 如果你想最快出一版能写的东西

选 **Idea 1**。  
原因：synthetic + tiny transformer 就能成型；一天内做完主实验最现实。

### 如果你想更像“热点甜点区”

选 **Idea 2**。  
原因：它贴着 depth efficiency / test-time compute 主线，NeurIPS 审稿人更容易立刻理解价值。

### 最终建议

若你只能押一个方向，我建议先做 **Idea 1**，因为闭环速度和成功率最高；  
若你愿意承担略高的新颖性论证压力，**Idea 2** 更像热点甜点区题。

