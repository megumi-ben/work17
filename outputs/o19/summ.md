# Judge Model 可交换评测方案总结（o19）

## 课题主题 / 方向
面向 LLM-as-a-Judge 偏置的“可交换评测协议”设计：通过对称变换（如答案顺序、匿名化、rubric 顺序）把评测偏置转化为可检验的统计问题，并在低资源（CPU/API）条件下构建可复现的偏置审计与排名稳健性分析框架。

## 课题背景
当前 LLM 评测越来越依赖 Judge Model，但现有协议常把“评测结果”当成客观真值，忽略 presentation bias（顺序、标签、模板等）对评分和排名的系统性影响。已有工作多是单偏置、单探针、逐项修补，缺少统一检验框架，也缺少有限样本下严格统计保证（如 FWER 控制、置信区间覆盖）。因此，本方案的核心目标是：在不训练新模型的前提下，用可交换性检验与随机化推断，系统回答“有没有偏置”“偏置有多大”“排名有多脆弱”。

## 10 个 Idea 的核心思想（一段话总览）
这 10 个 idea 共享同一主线：把 Judge 偏置视为“在一组应当不变的对称变换下，输出是否保持可交换性”的问题，再围绕这个核心发展三类方法：第一类做统一偏置检测（omnibus/factorial/sequential test），在统计上替代零散探针；第二类做协议层成本优化与鲁棒排名（half-swap、rank intervals、cost-reliability frontier）；第三类做边界与机制分析（偏置交互是否可交换、domain 条件化可交换性、随机化必要性的理论下界）。整体路线是从“现象级偏置观察”升级到“有显著性保证的机制化评测协议”。

## 10 个 Idea 核心思想介绍
1. **IDEA-01 SymmetryAudit**：用 2^K 因子设计 + product-group randomization test，一次联合检验多种偏置及其交互，提供有限样本下精确 FWER 控制。
2. **IDEA-02 Half-Swap**：每题只做一次随机变换（而非全枚举），用 Horvitz-Thompson/Hajek 估计对称化 leaderboard，实现接近单 judge 成本的去偏评测。
3. **IDEA-03 Sequential Audits**：结合 pilot 效应估计与 anytime-valid e-values，自适应分配 API 调用，在更低成本下维持可交换性审计的统计有效性。
4. **IDEA-04 Non-Commuting Biases**：通过交换 two biases 的施加顺序并测 commutator，检验 pairwise bias 与 scoring bias 是否存在非加性交互。
5. **IDEA-05 BiasScope + P-values**：在 discovery split 搜索未知偏置变换语法，在 held-out split 做有效检验，给未知偏置发现提供后选择显著性保证。
6. **IDEA-06 Conditional Self-Bias Test**：在 style/difficulty 条件匹配后检验 model identity 偏置，分离“自我偏好”与“文风混淆”。
7. **IDEA-07 Rank Uncertainty**：用 2×2 扰动实验（position × anonymization）估计 presentation-averaged win rate 与置信区间，构建含 SCC 的不稳定排名图。
8. **IDEA-08 Randomization Lower Bounds**：理论证明无随机化重复评测时，单视角确定性协议无法同时识别真实排名并给出偏置证书。
9. **IDEA-09 Small but Fair**：在同一对称化协议下比较小模型 judge 与前沿 API judge，研究“每美元可靠性”的成本-公平前沿。
10. **IDEA-10 Domain-Conditional Exchangeability**：在代码/医疗等结构化任务中，只允许满足领域不变量的变换，恢复可交换性检验的有效性。

## 最优秀的两个 Idea（详细介绍）

### 1) 最优方案：IDEA-01 SymmetryAudit（主推荐）
**方向定位**：Factorial Exchangeability Testing for LLM Judge Bias

**为什么最优**：最终报告将其列为主推荐（筛选 7.3/10，精炼 7.8/10），优势是“统一性 + 统计严格性 + 低资源可做”。它不是再加一个偏置探针，而是把多偏置检测一次性变成联合检验问题。

**核心方法**：
- 设计层：选取 K 个精确对称因子（如位置交换、匿名化、rubric 顺序），形成 2^K 个处理单元。
- 推断层：构造主效应与交互效应对比统计量，采用 max-T 随机化检验做 omnibus hypothesis test。
- 结果层：先回答“整体是否偏置显著”，再通过 step-down adjusted p-value 分解到具体偏置与交互项。

**关键创新**：
- 把“多偏置检测”从 K 个独立检验（Bonferroni 惩罚）变成一个联合精确检验。
- 天然捕获交互偏置（例如某偏置只在模型身份可见时出现）。
- 在有限样本下提供明确错误率控制，审稿说服力强。

**难题与解法**：
- 难题 1：多重比较导致 power 下降。解法：factorial + max-T 联合校准。
- 难题 2：偏置交互常被忽略。解法：显式纳入二阶/三阶交互 contrasts。
- 难题 3：资源限制。解法：API-only、CPU-only，几千次调用可完成完整审计。

**资源与可行性**：约 3 周，CPU/API 即可，调用量约 2000-8000；无需训练或额外 GPU。

### 2) 次优方案：IDEA-07 Rank Uncertainty（备选）
**方向定位**：How Fragile Are LLM Leaderboards? Quantifying Presentation-Induced Rank Uncertainty

**为什么是第二优先**：精炼评分 7.9/10（数值略高），但定位更偏“高价值实证框架”；主报告仍将其作为 backup，与 IDEA-01 组合时叙事最完整：先检偏置，再量化其对排名的破坏程度。

**核心方法**：
- 2×2 因子扰动（position × anonymization）下估计 presentation-averaged win rate。
- 双层推断：层 1 用 item 内置换检验判定是否存在 presentation effect；层 2 用 clustered paired bootstrap 给 pairwise 胜率区间。
- 基于同时置信区间建立 dominance graph，并用 SCC 凝聚处理循环胜负，输出 admissible rank sets。

**关键创新**：
- 不再只给 leaderboard 点估计，而是给“可识别排名区间/簇”。
- 把“排名是否稳定”变成可报告、可比较、可复现的统计对象。

**难题与解法**：
- 难题 1：点估计掩盖不稳定性。解法：同时置信区间 + 图结构排名。
- 难题 2：循环胜负导致线性排序失真。解法：SCC 视角输出不稳定簇而非强行全序。

**资源与可行性**：约 4 周，CPU/API-only，典型实验约 1 万次调用，工程强度可控。

## 结论
面向 ICML 的“低资源 + 机制化 + 可审稿辩护”目标，最佳主线是 **IDEA-01 SymmetryAudit**；若希望论文更具应用冲击力，可将 **IDEA-07 Rank Uncertainty** 作为配套模块，形成“偏置检测 + 排名稳健性量化”的完整闭环。