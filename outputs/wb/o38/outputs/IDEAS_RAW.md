# 生成的研究 Idea（原始列表）

**方向**: Final-Layer-Only Test-Time Calibration
**日期**: 2026-03-20
**模型**: gpt-5.4 (xhigh reasoning)
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成数量**: 11
**Codex thread ID**: 019d0959-2a51-7332-81de-358a1521440b

---

## IDEA-01: Bias Is the Right Temperature
- **论点**: We show that 在纯 label shift 下，最优目标头校准可通过仅修改 bias 项 b' = b + log π_t - log π_s 精确实现，temperature scaling 是不必要的
- **Gap**: G1 — 缺乏仅最后层的测试时校准框架
- **核心机制**: 证明 softmax 头下 label shift 的最优目标头满足 bias-only 更新，W 完全不用动；π_t 由无标注目标流上的 EM/BBSE 估计
- **为何非显然**: 直觉认为 TS 足够，但 TS 只能各类统一缩放 margin，无法表达 class-specific prior correction
- **贡献类型**: new formulation + theory + simple method
- **风险**: LOW — 闭式结构强，实验极便宜
- **工作量**: 1 person-week
- **最近工作**: Yu et al. NeurIPS 2022 — delta: 从多域温度变为无标注下精确的 bias-only Bayes 校准
- **关键定理**: (i) label shift 下 bias-shift 的充要最优性 (ii) TS 在同设定下的不可表示性 (iii) 目标 NLL/ECE 对 ||π̂_t - π_t||_1 的稳定性界

---

## IDEA-02: Unlabeled Test-Time Calibration Is Unidentifiable without Structure
- **论点**: We show that 没有结构假设，任何仅使用无标注目标输入的最后层算法都无法保证校准改善
- **Gap**: G1/G4 — 缺乏统一框架；校准从未形式化为在线优化
- **核心机制**: 构造两个具有相同目标 p(z)/p(logits) 的环境，但最优 head 更新方向相反；用 Le Cam/Fano 做 minimax lower bound
- **为何非显然**: 许多无监督校准法默认"熵最小化总有帮助"，该定理说明无结构假设时这不可能
- **贡献类型**: theoretical result + diagnostic
- **风险**: HIGH — 证明要很干净，但成立则冲击力极大
- **工作量**: 1-1.5 person-weeks
- **最近工作**: UTS 2019 — delta: 把启发式方法背后的隐含假设显式化为不可能性定理
- **关键定理**: (i) 无标注校准改进的 minimax 下界 (ii) 可识别性的必要条件 (iii) 额外结构假设下的正结果

---

## IDEA-03: How Much of the Head Must Move?
- **论点**: We show that scalar temperature, vector temperature, bias shifts, rank-r head updates 构成严格的表达力层级
- **Gap**: G1/G7/G8 — 缺乏对不同 head 更新族表达力的系统理解
- **核心机制**: 把各种 head family 写成对 logit geometry 的受限变换，给出严格分离例子
- **为何非显然**: 目前只有 empirical ablation，没人说明哪类 shift 从原理上就修不回来
- **贡献类型**: theoretical result + diagnostic
- **风险**: LOW — 构造分离例子是可控的
- **工作量**: 1 person-week
- **最近工作**: g-Layers theory (Rahimi 2020) — delta: 不再证明"加层能修"，而是给出最后一层内部各更新族的必要/充分层级
- **关键定理**: (i) 严格 separation (ii) rank-k shift 至少需要 rank-k 更新 (iii) 各族最优可达 NLL/ECE 下界

---

## IDEA-04: Convex Prior Tracking for Streaming Calibration
- **论点**: We show that 流式校准可归约为目标类先验的在线凸估计，具有 Õ(√T(1+V_T)) dynamic regret
- **Gap**: G2/G4 — 在线温度更新缺乏收敛保证；校准从未形式化为在线凸优化
- **核心机制**: 把在线校准写成目标先验 π_t 的无标注 mixture likelihood 优化，再通过 log π_t 映射到 bias；在 prior-space 里是凸的
- **为何非显然**: 在线校准看起来是无标签、非凸、不可证的，但在 prior-space 里它是凸的
- **贡献类型**: new method + theory
- **风险**: MEDIUM — 依赖 drifting-prior 假设
- **工作量**: 1 person-week
- **最近工作**: UTS 2019 — delta: offline heuristic 变成 streaming OCO with dynamic regret bound
- **关键定理**: (i) 无标注目标 likelihood 对 log π 的凸性 (ii) Õ(√T(1+V_T)) dynamic regret (iii) regret 到 target NLL/ECE 的转换界

---

## IDEA-05: Posterior Precision Is Instance-Adaptive Temperature
- **论点**: We show that 贝叶斯最后层的 posterior predictive 等价（二阶）于实例自适应温度规则 T(x)
- **Gap**: G3/G7 — 贝叶斯最后层从未连接到测试时校准；T(x) 与 p(T|x) 从未形式化关联
- **核心机制**: 对 W ~ N(μ, Σ) 的 posterior predictive 做二阶展开，得到 T(x) 是 frozen feature 上的二次型；测试时只更新 posterior precision
- **为何非显然**: 贝叶斯最后层和 adaptive TS 是两条平行线，该结果把它们合并为同一数学对象
- **贡献类型**: new formulation + theory + method
- **风险**: HIGH — 近似和实验都要站得住
- **工作量**: 1.5-2 person-weeks
- **最近工作**: VBLL 2024 — delta: 从静态 Bayesian head 推到 test-time shift，并给出与 T(x) 的明确等价
- **关键定理**: (i) posterior-predictive ≈ adaptive-TS 展开定理 (ii) posterior contraction 带来的 calibration gain 界 (iii) precision-only 更新的 ELBO 单调性/收敛性

---

## IDEA-06: Unlabeled Prior-Shift Conformalization through Final-Bias Recalibration
- **论点**: We show that 通过估计无标注目标先验并注入最后 bias，可近似恢复目标域 conformal coverage
- **Gap**: G6 — Conformal 覆盖保证与温度标度概率校准从未统一
- **核心机制**: 先做 bias correction，再用 source calibration set 的 conformal score；分析 coverage 和 set size 对 prior estimation error 的依赖
- **为何非显然**: conformal 和概率校准通常是两拨人做的，但同一个 bias 项同时决定两者
- **贡献类型**: new method + theory
- **风险**: LOW — 结构清晰
- **工作量**: 1 person-week
- **最近工作**: 2026 pseudo-calibration — delta: 不重做 reweighting/conformal machinery，只改最后 bias
- **关键定理**: (i) target coverage 误差界 (ii) bias correction 与 conformal score 单调变换的等价 (iii) set size 改善界

---

## IDEA-07: Reliability Transport from Unlabeled Margin Histograms
- **论点**: We show that 当源域 reliability curve r(m) 对 margin 不变时，目标最优温度可从无标注目标 margin 直方图识别
- **Gap**: G1/G7 — 缺乏统一框架；T(x) 与 p(T|x) 未形式化
- **核心机制**: 源域学 r(m)=P(correct|margin=m)，目标域无标签只看 margin histogram，求使二者自洽的 T
- **为何非显然**: 似乎没有标签就没法做 calibration，但源域 reliability curve + 目标域 margin 分布已足够
- **贡献类型**: new formulation + method + theory
- **风险**: MEDIUM — 假设可能脆弱，但失败也有价值
- **工作量**: 1-1.5 person-weeks
- **最近工作**: PTS 2021 — delta: 不训练温度网络，而是做可识别性理论
- **关键定理**: (i) T 的 identifiability (ii) histogram estimator 的一致性 (iii) reliability drift 下的鲁棒性界

---

## IDEA-08: Distributionally Robust Final-Layer Calibration
- **论点**: We show that 在 predictor 周围的 posterior-ambiguity ball 上最小化最坏情形 proper loss 可产生凸的无标注最后层校准目标
- **Gap**: G1/G4 — 缺乏统一框架；校准从未形式化为在线凸优化/DRO
- **核心机制**: 对 q(y|z) 建 KL/Wasserstein ambiguity set，duality 后变成 margin regularizer + KL(head || source-head)
- **为何非显然**: 最坏情形看上去会太保守，但 dual 形式反而给出可算且有证书的目标
- **贡献类型**: new formulation + theory + method
- **风险**: MEDIUM — 需要 duality 推导干净
- **工作量**: 1.5 person-weeks
- **最近工作**: UTS 2019 — delta: heuristic unsupervised loss 变成 DRO objective
- **关键定理**: (i) primal-dual 等价 (ii) 目标凸性与唯一解 (iii) ambiguity radius ρ 下的 target NLL upper bound

---

## IDEA-09: Rank-One Is Often Enough: Spectral Fast Weights for Calibration
- **论点**: We show that 常见偏移下校准误差在 logit 空间近似低秩，rank-r 最后层更新即可恢复大部分收益
- **Gap**: G8 — In-Place TTT 的快权重机制可重新设计为校准目标
- **核心机制**: 无标注目标流上估 source-target logit covariance mismatch，只沿 top eigendirections 更新 ΔW
- **为何非显然**: 大家默认 covariate shift 需要 full-head 更新，但 miscalibration 往往落在少数谱方向
- **贡献类型**: new method + theory
- **风险**: MEDIUM — 低秩假设不一定总成立
- **工作量**: 1-1.5 person-weeks
- **最近工作**: In-Place TTT 2026 — delta: calibration-specific objective + rank sufficiency theorem
- **关键定理**: (i) 截断谱误差界 ≤ Σ_{i>r} λ_i (ii) 投影更新收敛性 (iii) trust-region 下 source risk 不恶化界

---

## IDEA-10: PAC-Bayes Bounds for Unlabeled Last-Layer Calibration
- **论点**: We show that 目标域 proper loss 可用源域标签、无标注目标特征和 head 的 KL 移动量上界
- **Gap**: G3/G4 — 贝叶斯最后层从未连接到测试时校准；缺乏在线学习理论
- **核心机制**: 专门为 frozen features + stochastic last layer 推 covariate-shift PAC-Bayes bound，直接优化 bound
- **为何非显然**: PAC-Bayes 通常太松或需要目标标签，但 head-only specialization 可能第一次可用
- **贡献类型**: new formulation + theoretical result
- **风险**: HIGH — bound tightness 决定成败
- **工作量**: 2 person-weeks
- **最近工作**: Meta-Cal / VBLL — delta: 无标注目标 shift + 最后层 posterior 的专用上界
- **关键定理**: (i) target proper-loss PAC-Bayes bound (ii) Gaussian head 闭式 specialization (iii) bound 最优解导出的校准证书

---

## IDEA-11: ShiftBench-LLC: Analytic Oracles for Final-Layer-Only Calibration
- **论点**: We show that 带解析 Bayes-optimal head 的 feature-space shift generators 可揭示最后层校准何时有效、何时不可能
- **Gap**: G5 — 缺乏最后层校准的专用分布偏移基准
- **核心机制**: 在 frozen embedding 上施加先验漂移、classwise scaling、low-rank rotation、covariance tilt，每种 shift 有解析 oracle head
- **为何非显然**: 现有 benchmark 把 backbone failure 和 head failure 混在一起，无法公平比较
- **贡献类型**: diagnostic + benchmark + theory
- **风险**: LOW — 构造可控
- **工作量**: 1 person-week
- **最近工作**: CIFAR-C/DomainNet corruption suites — delta: 每个 shift family 有 recoverability oracle
- **关键定理**: (i) 各 shift 的 oracle head 闭式解 (ii) 不同 head family 的 recoverability phase diagram (iii) 超出 family 时的不可恢复下界
