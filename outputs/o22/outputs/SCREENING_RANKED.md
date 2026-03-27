# 筛选结果：排名

**研究方向**: 面向"过度思考"失效区间的测试时计算分配机制
**目标会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| 排名 | Idea | 新颖性 | 会议得分 | 战略 | 可行性 | 综合 | 推荐 |
|------|------|--------|----------|------|--------|------|------|
| 1 | IDEA-09: Behavioral Prefix Probes | 8.0 | 6.0 | 7.4 | 9.0 | **7.4** | PROCEED |
| 2 | IDEA-01: Beyond Saturation (Hazard Model) | 8.0 | 6.7 | 7.2 | 7.0 | **7.2** | PROCEED |
| 3 | IDEA-06: State-Space Theory of Overthinking | 8.0 | 6.7 | 7.2 | 6.0 | **7.0** | PROCEED |
| 4 | IDEA-07: Utility Curves, Not Budgets | 7.0 | 6.0 | 7.4 | 8.0 | **6.9** | PROCEED WITH CAUTION |
| 5 | IDEA-03: Recover, Don't Stop | 7.0 | 4.3 | 6.8 | 8.0 | **6.2** | PROCEED WITH CAUTION |
| 6 | IDEA-11: Negative Bids Token Auction | 5.0 | 3.3 | 6.0 | 7.0 | **5.0** | PROCEED WITH CAUTION |

---

## 各 Idea 详细报告

### Rank 1: Behavioral Prefix Probes for Black-Box Overthinking Control (IDEA-09) — PROCEED

#### Module A: 新颖性
- **得分**: 8/10
- **关键差异化**: 完全无需 logits、权重或 proxy model 的黑盒过度思考检测——仅依赖外部可观测行为
- **最近工作**: EAT (Wang et al. 2025) — delta: EAT 需要 proxy model 计算 post-</think> entropy，本方法纯行为特征
- **定位建议**: 以"closed API 的过度思考诊断"为核心卖点，强调跨 provider 鲁棒性

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Accept** — 黑盒场景极其现实，部署故事最强；但需证明净收益为正
- Reviewer 2 (Empiricist): **Weak Accept** — protocol 可复现；需排除 provider 泄漏和做严格显著性分析
- Reviewer 3 (Theoretician): **Weak Reject** — 更像 side-channel classifier；需提出 provider-agnostic 行为不变量
- **Meta Review**: Weak Accept — 争议在"工业重要"能否对上"学术深度"
- **最大风险**: provider-specific artifact；额外 probing 成本；API drift 脆弱性

#### Module C: 战略适配
- 持久性: 7/10 — API-only 场景将持续存在
- 路线图: 6/10 — probes → 自适应控制器，扩展有限
- 应用: 9/10 — 每个 API 用户都面临此问题
- 执行独特性: 6/10 — API 访问是商品化的
- 迭代速度: 9/10 — 仅需 API 调用，最快反馈

---

### Rank 2: Beyond Saturation: Predicting the Collapse Boundary (IDEA-01) — PROCEED

#### Module A: 新颖性
- **得分**: 8/10
- **关键差异化**: 用 survival analysis 框架做实例级 collapse 预测，区间删失标签自然适配
- **最近工作**: TTSPM — delta: 总体饱和上界 vs 实例级退化起点预测
- **定位建议**: 以"survival analysis for reasoning traces"为框架，强调校准的 hazard 估计

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Accept** — 直接对应动态停机和省 token，部署价值清楚
- Reviewer 2 (Empiricist): **Weak Accept** — 目标变量清楚，比启发式干净；需等预算下赢强 baseline
- Reviewer 3 (Theoretician): **Weak Accept** — "预测何时坏"很好，但需解释"为什么坏"
- **Meta Review**: Accept — 不是有没有用的争议，而是机制深度够不够
- **最大风险**: collapse 标签噪声；简单 baseline 追平；所需特征线上不可得

#### Module C: 战略适配
- 持久性: 8/10 — TTC 存在即需要 failure 预测
- 路线图: 7/10 — hazard model → 自适应控制器 → 可辨识性理论
- 应用: 8/10 — 直接转化为 token 节省
- 执行独特性: 6/10 — survival analysis + LLM 的交叉方法
- 迭代速度: 7/10 — 需生成截断数据，但可用小模型快速开始

---

### Rank 3: A State-Space Theory of Overthinking (IDEA-06) — PROCEED

#### Module A: 新颖性
- **得分**: 8/10
- **关键差异化**: 统一多个独立信号（熵、激活漂移、答案不稳定）为单一潜在动力学模型
- **最近工作**: NEAT (单信号), TECA (累积熵) — delta: 多信号潜变量动力学统一
- **定位建议**: 强调"dynamical systems account of overthinking"，benchmark against 所有单信号方法

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 如果 latent state 能驱动更好控制就有系统价值
- Reviewer 2 (Empiricist): **Weak Reject** — 需要 intervention 证据，不只是回顾性拟合
- Reviewer 3 (Theoretician): **Strong Accept** — 理论天花板最高；碰到 first principles
- **Meta Review**: Weak Accept — 争议在"真正机制模型"还是"后验曲线拟合"
- **最大风险**: latent state 不可辨识；传感器诱导伪结构；诊断→控制转化困难

#### Module C: 战略适配
- 持久性: 9/10 — 理解推理失效的根本问题
- 路线图: 9/10 — latent model → controllability → online control theory
- 应用: 6/10 — 当前偏理论/诊断
- 执行独特性: 7/10 — 需动力系统 + LLM 内部专业知识
- 迭代速度: 5/10 — 需 white-box access，反馈较慢

---

### Rank 4: Utility Curves, Not Budgets (IDEA-07) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 7/10
- **关键差异化**: 方法无关的效用坍缩——按 solution progress 归一化后跨方法统一
- **最近工作**: TTSPM, AlphaOne — delta: 从单方法到跨方法统一 law
- **定位建议**: 以 "scaling law / unification" 论文定位，强调可证伪的普适性

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 工程价值高但 progress 定义可能含 hindsight
- Reviewer 2 (Empiricist): **Weak Reject** — normalization 容易被调到"看起来坍缩"
- Reviewer 3 (Theoretician): **Accept** — 在找 common law，不是再造 heuristic
- **Meta Review**: Weak Accept — "真正统一法则"还是"聪明的归一化后处理"
- **最大风险**: progress 含 hindsight 泄漏；跨模型后曲线不共享；停留在描述层

#### Module C: 战略适配
- 持久性: 9/10 — 基本问题
- 路线图: 8/10 — common law → controller → 理论条件
- 应用: 7/10 — 简化 TTC 调参
- 执行独特性: 5/10 — 任何有计算资源的团队都可做
- 迭代速度: 8/10 — 可立即重画公开轨迹

---

### Rank 5: Recover, Don't Stop (IDEA-03) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 7/10
- **关键差异化**: 将过度思考视为可逆状态，测试 reset 作为第三种动作（vs continue/stop）
- **最近工作**: LightThinker, InftyThink — delta: 效率压缩 vs 失效恢复
- **定位建议**: 以"recovery from failure-regime reasoning"为核心，不是压缩效率

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 用户需求真实
- Reviewer 2 (Empiricist): **Weak Reject** — summary 泄漏和等预算比较需审计
- Reviewer 3 (Theoretician): **Reject** — 理论支撑薄，容易被看成 prompt trick
- **Meta Review**: Weak Reject — 更像 AAAI/Findings/强 workshop 题
- **最大风险**: 隐藏额外 compute；summary 泄漏答案；强模型上收益消失

#### Module C: 战略适配
- 持久性: 7/10 | 路线图: 6/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 8/10

---

### Rank 6: Negative Bids Token Auction (IDEA-11) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **得分**: 5/10
- **关键差异化**: 推理期 auction + 负价机制；但与 bandit/knapsack 调度重叠高
- **最近工作**: DRQA, Bandit TTC — delta: 训练期 vs 推理期竞争 + 负价

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Reject** — 简单 knapsack 可能追平
- Reviewer 2 (Empiricist): **Reject** — 新意偏薄
- Reviewer 3 (Theoretician): **Reject** — "auction" 是比喻不是机制
- **Meta Review**: Reject — 更适合 MLSys/industry track
- **最大风险**: 效用估计错误；公平性；被标准 baseline 打平

#### Module C: 战略适配
- 持久性: 6/10 | 路线图: 5/10 | 应用: 8/10 | 独特性: 5/10 | 迭代: 6/10

---

## 下一步

### PROCEED idea (IDEA-09, IDEA-01, IDEA-06):
- 运行 `/idea-refine` 开发详细研究计划、实验设计和论文大纲
- IDEA-01 和 IDEA-06 具有天然互补性（预测 when + 解释 why），可考虑合并

### PROCEED WITH CAUTION idea (IDEA-07, IDEA-03, IDEA-11):
- IDEA-07: 需解决 progress 定义的 hindsight 问题 → 如果能找到在线可估的 progress 定义，升级为 PROCEED
- IDEA-03: 需加强理论基础 → 形式化"哪些信息必须保留"后可投 AAAI 或做进一步提升
- IDEA-11: 需大幅重构 → 放弃 auction 叙事，转向 constrained optimization 理论
