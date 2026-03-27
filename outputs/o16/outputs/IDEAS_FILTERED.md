# 筛选后的研究 Idea

**方向**: 模型知识编辑的涟漪效应：单点修改对关联知识的级联影响
**日期**: 2026-03-19
**筛选管线**: 生成 10 个 idea → 可行性过滤 → 新颖性快查 → 影响力过滤 → 何炳生四维评估（阈值 12/20）→ 反模式检查 → 6 个存活
**景观来源**: outputs/LANDSCAPE.md（完整文献调研，20 篇论文，10 个 gap）
**Codex Thread ID**: 019d01c2-9ca5-7213-a5cc-a122e138e200

---

## 存活 Idea（按何炳生四维评分降序排列）

### 排名 1: EditShadow: Conformal Prediction of Ripple Cones Before Editing (IDEA-01)
- **论点**: We show that post-edit ripple sets can be predicted before editing by approximating an editor as a low-rank virtual update and calibrating spillover scores with conformal prediction.
- **解决的 Gap**: G1（缺乏涟漪效应的理论预测模型）
- **核心机制**: 构造编辑器诱导的虚拟更新 Δθ̂，用候选查询的梯度投影 g(q)^TΔθ̂ 估计波及事实，conformal calibration 提供高召回外包络
- **非显然性**: LLM 非线性很强，但编辑器本身是局部低秩更新，conformal 只要求覆盖性不要求点估计精确
- **贡献类型**: diagnostic + theoretical result
- **风险**: LOW — 即使预测不精确，稳定筛出高风险 ripple 即有实用价值
- **工作量**: 4-6 person-weeks
- **最相近工作**: GIE/SIR (2024) — delta: 事后量化 vs 事前预测 + 可校准风险边界
- **He 评分**: 持久性 5 + 热情 3 + 应用 5 + 独特性 4 = **17/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未发现 conformal prediction + 知识编辑预测的组合
- **为何排名第一**: 直接填补 G1 这个 HIGH 置信度空白，LOW 风险，4 周可出 skeleton，事前预测范式比事后评估更有根本价值。负结果（预测失败）同样可发表——证明涟漪效应本质上不可预测。

---

### 排名 2: When Edits Do Not Commute: A Commutator Theory of Ripple Superposition (IDEA-04)
- **论点**: We show that amplification, cancellation, and novel-ripple creation under sequential edits are predicted by the commutator of their low-rank update subspaces.
- **解决的 Gap**: G4（序列编辑场景下涟漪效应叠加规律未明）
- **核心机制**: 每次编辑写成低秩更新 Δ_i = U_iV_i^T，用交换子范数 ||Δ_iΔ_j - Δ_jΔ_i|| 预测编辑顺序敏感性，分类为 amplify / cancel / novel 三种 regime
- **非显然性**: LLM 复杂性 vs 编辑器本身低秩局部性——二阶交互正是最该看的对象
- **贡献类型**: theoretical result + empirical finding
- **风险**: LOW — pairwise order 实验成本低，发现强非交换性即可成文
- **工作量**: 4-6 person-weeks
- **最相近工作**: WISE (NeurIPS 2024) — delta: WISE 解决存储问题，不预测编辑交互
- **He 评分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 5 = **17/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未发现交换子理论用于序列编辑交互分析
- **为何排名第二**: 理论优雅（ICML 偏好），实验成本极低，200 对 sequential edits 一周内可验证核心 claim。独特性满分——需要线性代数 + 知识编辑的交叉视角。

---

### 排名 3: From Ripple to Drift: Causal Mediation Analysis of Post-Edit Behavioral Changes (IDEA-09)
- **论点**: We show that a substantial share of measured ripple effects are heuristic answer drift rather than genuine knowledge propagation by decomposing total post-edit change into mediated and direct effects.
- **解决的 Gap**: G9（缺乏基于因果推断的涟漪效应分析框架）
- **核心机制**: 将 premises、reasoning tokens、特定 heads 设为 mediator，用 activation intervention 估计 natural indirect effect，分离"知识链传播"和"直接输出偏移"
- **非显然性**: 社区默认"答案变了就是 ripple"——但可能只是模板偏置或置信度漂移，不代表世界知识更新
- **贡献类型**: new formulation + diagnostic
- **风险**: MEDIUM — transformer 因果识别不完美，但下界估计足以挑战现有解释
- **工作量**: 6-8 person-weeks
- **最相近工作**: Pitfalls (ICLR 2024) — delta: 定性 vs 可量化因果分解
- **He 评分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 5 = **17/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — 未发现因果中介分析用于知识编辑涟漪效应分解
- **为何排名第三**: 挑战领域基本假设——"测到的 ripple 可能大部分不是真的 ripple"。ICML 审稿人喜欢这种"重新审视评测方法论"的工作。负结果（drift 占比低）同样有价值。

---

### 排名 4: Budgeted Ripple Editing: Constrained Diffusion on Latent Association Graphs (IDEA-07)
- **论点**: We show that propagation boundaries can be explicitly controlled by optimizing edits as constrained diffusion over a latent association graph with separate budgets for missed and spurious propagation.
- **解决的 Gap**: G7（编辑传播的可控性缺失）
- **核心机制**: 双重预算的拉格朗日优化——under-propagation 和 over-propagation 分别受约束，传播质量沿关联图扩散
- **非显然性**: 关联图有噪声 vs benchmark 本身评测的就是传播校准度，显式区分漏传和误传就比无约束更优
- **贡献类型**: new method
- **风险**: MEDIUM — 依赖关联图质量和优化稳定性
- **工作量**: 7-9 person-weeks
- **最相近工作**: AlphaEdit (ICLR 2025) — delta: null-space 保护总体知识 vs 传播半径作为一等优化对象
- **He 评分**: 持久性 4 + 热情 3 + 应用 5 + 独特性 4 = **16/20**
- **反模式标记**: ⚠️ 轻度 "A+B stitching"（约束优化 + 知识编辑），但双重预算框架是真正的新机制
- **新颖性快查**: LIKELY NOVEL — 未发现约束扩散用于编辑传播边界控制
- **为何排名第四**: 方法论贡献强——ICML 喜欢有优化框架的 new method。应用潜力高（部署场景需要精细控制），但工作量偏大。

---

### 排名 5: Latent Ripple Graphs from Infinitesimal Counterfactual Steering (IDEA-02)
- **论点**: We show that implicit associated knowledge can be recovered without a KG by measuring which prompts change coherently under infinitesimal steering along an edited-fact direction.
- **解决的 Gap**: G2（隐式关联知识检测缺失）
- **核心机制**: 从待编辑事实的主体-关系表征中抽取 fact direction，做极小 activation steering，通过多 paraphrase 一致性检验过滤噪声
- **非显然性**: 表面相似 vs 稳定语义耦合——relation-swapped controls 和别名一致性可区分
- **贡献类型**: diagnostic / new formulation
- **风险**: MEDIUM — 噪声控制是核心挑战
- **工作量**: 5-7 person-weeks
- **最相近工作**: MAKE (TACL 2025) — delta: 编辑时召回 vs 编辑前从敏感性恢复隐式关联图
- **He 评分**: 持久性 4 + 热情 3 + 应用 4 + 独特性 4 = **15/20**
- **反模式标记**: 无
- **新颖性快查**: LIKELY NOVEL — activation steering 用于隐式知识关联发现是新角度
- **为何排名第五**: 解决 G2 HIGH 置信度空白，方法论新颖。但噪声控制风险使其略逊于前四名。

---

### 排名 6: Deliberation Amplifies Edits: Phase Transitions of Ripple Effects in Reasoning Models (IDEA-03)
- **论点**: We show that ripple breadth grows superlinearly with reasoning depth because an edited premise is repeatedly reused across the scratchpad.
- **解决的 Gap**: G3（推理时代模型上的涟漪效应行为未知）
- **核心机制**: 强制不同推理长度 + causal tracing 定位首次取用事实前提的状态 + 三种编辑位置对比
- **非显然性**: "推理能纠错"直觉 vs 错误前提在 scratchpad 被反复复用导致放大
- **贡献类型**: empirical finding + diagnostic
- **风险**: HIGH — 需要可见 CoT 的推理模型，可解释性和跨模型一致性不保证
- **工作量**: 6-8 person-weeks
- **最相近工作**: RippleCOT (EMNLP 2024) — delta: CoT 作为传播手段 vs 内生推理作为放大机制
- **He 评分**: 持久性 5 + 热情 3 + 应用 4 + 独特性 3 = **15/20**
- **反模式标记**: ⚠️ "Scale-dependent" — 核心 claim 需要推理模型（o1/o3 级别），但可用开源 reasoning 模型（如 DeepSeek-R1）部分验证
- **新颖性快查**: LIKELY NOVEL — 推理模型上的涟漪效应研究未见
- **为何排名第六**: HIGH risk / HIGH reward，时效性极强（推理时代刚开始），但依赖特定模型访问。

---

## 淘汰的 Idea

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-08 | Text Facts, Visual Concepts: Asymmetric Ripple Paths in Multimodal KE | He 过滤 | 评分 14/20（独特性 3——任何有 VLM 的组都能做，工具链不成熟增加风险） |
| IDEA-06 | Beyond Parameter Count: Representation Anisotropy Governs Scaling Law | He 过滤 | 评分 13/20（应用 3——scaling law 本身难以直接指导实践；热情 3） |
| IDEA-10 | Tracing the Edit Signal: Layerwise Transport Paths | He 过滤 | 评分 13/20（应用 3，独特性 3——activation patching 方法论已成熟，增量有限） |
| IDEA-05 | Cross-Lingual Ripple: Bridge-Token Mediation | He 过滤 | 评分 12/20（独特性 2——跨语言编辑已有 XME 范式和多种方法 MEMAT/MPN/MEMLA；持久性 3——该子领域可能快速饱和） |

---

## 存活 Idea 风险分布
| 风险等级 | 数量 | Idea |
|----------|------|------|
| HIGH | 1 | IDEA-03 (Deliberation Amplifies) |
| MEDIUM | 3 | IDEA-09 (Causal Mediation), IDEA-07 (Budgeted Ripple), IDEA-02 (Latent Ripple Graphs) |
| LOW | 2 | IDEA-01 (EditShadow), IDEA-04 (Commutator Theory) |

---

## 建议的下一步
1. 对排名前 2-3 的 idea 运行 `/idea-screen` 进行深度多维筛选
2. 对排名第 1 的 idea 运行 `/idea-refine` 进行迭代精炼
3. ICML 最稳投组合：IDEA-01 + IDEA-04（均 LOW 风险，4 周可起 skeleton）
4. 最大胆组合：IDEA-03 + IDEA-09（挑战基本假设，HIGH/MEDIUM 风险但潜在影响大）

---

## 方法论说明
- 头脑风暴模型：gpt-5.4，xhigh reasoning effort
- 筛选管线：可行性 → 新颖性快查 → 影响力 → 何炳生四维（阈值 12/20）→ 反模式检查
- 新颖性检查为快速检查（每个 idea 2-3 次搜索）；运行 `/idea-screen` 可进行深度新颖性验证
- 何炳生评分中"热情"维度统一给 3（无用户偏好信息），其余维度基于客观分析
- Codex Thread ID 019d01c2-9ca5-7213-a5cc-a122e138e200 可用于后续 follow-up
