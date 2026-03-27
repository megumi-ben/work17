# 筛选报告

**研究方向**: 面向"过度思考"失效区间的测试时计算分配机制
**目标会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 摘要

对 6 个候选 idea 进行了三维度深度筛选（新颖性评估、ICML 审稿人模拟、战略适配分析），3 个获得 PROCEED 推荐（综合得分 ≥ 7.0），3 个获得 PROCEED WITH CAUTION（5.0-6.9），无 ABANDON。

**Top 3 推荐**:
1. **IDEA-09 (Behavioral Prefix Probes, 7.4)** — 新颖性最高（8/10）、可行性最强（9/10）、迭代最快。唯一的纯黑盒方案，工业价值突出，但需证明学术深度足够。
2. **IDEA-01 (Beyond Saturation, 7.2)** — 最稳的 ICML 选择。审稿人一致认可方向价值，survival analysis 框架提供了清晰的科学对象。
3. **IDEA-06 (State-Space Theory, 7.0)** — 理论天花板最高（R3 给出 Strong Accept），但执行风险最大。如果成功将重新定义过度思考的理解方式。

**关键发现**: IDEA-01 和 IDEA-06 具有天然互补性——前者回答"when"（何时失效），后者回答"why"（为什么失效）。两者可以合并为一篇更完整的论文，也可以作为同一研究线上的两篇独立工作。

**意外发现**: IDEA-07（Utility Curves）在 Prof. He 四维评估中排名第一（17/20），但在 ICML 审稿人模拟中表现边界——核心争议在于"真正的统一法则"还是"聪明的归一化后处理"。建议先做快速 skeleton 实验验证曲线是否真的坍缩。

## 各 Idea 综合得分

| 排名 | Idea | 新颖性(×0.25) | 会议(×0.35) | 战略(×0.20) | 可行性(×0.20) | **综合** | 推荐 |
|------|------|---------------|-------------|-------------|---------------|----------|------|
| 1 | IDEA-09: Behavioral Prefix Probes | 8.0 (2.00) | 6.0 (2.10) | 7.4 (1.48) | 9.0 (1.80) | **7.4** | PROCEED |
| 2 | IDEA-01: Beyond Saturation | 8.0 (2.00) | 6.7 (2.35) | 7.2 (1.44) | 7.0 (1.40) | **7.2** | PROCEED |
| 3 | IDEA-06: State-Space Theory | 8.0 (2.00) | 6.7 (2.35) | 7.2 (1.44) | 6.0 (1.20) | **7.0** | PROCEED |
| 4 | IDEA-07: Utility Curves | 7.0 (1.75) | 6.0 (2.10) | 7.4 (1.48) | 8.0 (1.60) | **6.9** | CAUTION |
| 5 | IDEA-03: Recover, Don't Stop | 7.0 (1.75) | 4.3 (1.51) | 6.8 (1.36) | 8.0 (1.60) | **6.2** | CAUTION |
| 6 | IDEA-11: Negative Bids | 5.0 (1.25) | 3.3 (1.16) | 6.0 (1.20) | 7.0 (1.40) | **5.0** | CAUTION |

## 详细报告

### IDEA-09: Behavioral Prefix Probes for Black-Box Overthinking Control — PROCEED (7.4)

**Module A: 新颖性评估 (8/10)**
核心声明：
1. "黑盒 API 中无需任何内部信息即可检测过度思考" — 新颖性 HIGH — 最近: EAT (proxy model + entropy)
2. "截断输出的 answer oscillation 是过度思考的可靠外部信号" — 新颖性 HIGH — 无直接前驱
3. "多 max_tokens 上限的 prefix probing 策略" — 新颖性 HIGH — 无匹配

| 最近论文 | 年份 | 会议 | 重叠 | 关键差异 |
|----------|------|------|------|----------|
| EAT | 2025 | Preprint | 中等 | EAT 需 proxy model + post-</think> entropy；本方法纯行为特征 |
| POT | 2025 | Preprint | 低 | POT 是攻击方（诱导过度思考），非检测方 |

关键差异化：完全无需 logits、权重或 proxy model；首个纯行为特征的过度思考检测
定位建议：以"closed API 过度思考诊断"为核心，强调 provider-agnostic 鲁棒性

**Module B: ICML 审稿人模拟**
- **R1 (Applied)**: Tier 2 | Accept
  - 优点: 黑盒场景极真实，部署故事最强；进入门槛低
  - 弱点: 多次 probing 增加成本/延迟；可能学到 provider quirks；API 变行为就失效
  - "怎样给 Accept": cost-aware 指标证明净收益正，跨 provider + 跨时间稳定
- **R2 (Empiricist)**: Tier 2 | Weak Accept
  - 优点: protocol 可复现，特征集明确；适合 provider-split 评测
  - 弱点: 需排除缓存/速率限制/格式泄漏；简单启发可能够用；需校准评估
  - "怎样给 Accept": 在 held-out API 和未来时间窗打赢强启发 baseline
- **R3 (Theoretician)**: Tier 3 | Weak Reject
  - 优点: prefix-answer instability 是有意思的可观测量
  - 弱点: 像 side-channel classifier；科学解释力有限；输出格式变则结论蒸发
  - "怎样给 Accept": 提出 provider-agnostic 行为不变量并解释其与过度思考的关联
- **Meta Review**: Weak Accept。核心争议: 工业重要 vs 学术深度。冲 Best Paper: 把检测变成 provider-agnostic 定律 + 成本可证明下降的控制器。

**Module C: 战略适配 (7.4/10)**
| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 7 | API-only 场景将持续；但具体行为信号可能随模型迭代变化 |
| 路线图 | 6 | Paper 1: probes; Paper 2: 自适应控制器。扩展相对有限 |
| 应用 | 9 | 每个使用 closed API 的用户/公司都面临此问题 |
| 独特性 | 6 | API 访问是商品化的，行为特征设计是核心独特贡献 |
| 迭代 | 9 | 仅需 API 调用，最快反馈循环 |

---

### IDEA-01: Beyond Saturation: Predicting the Collapse Boundary — PROCEED (7.2)

**Module A: 新颖性评估 (8/10)**
核心声明：
1. "用 survival/hazard model 预测实例级 collapse onset" — 新颖性 HIGH — 无直接前驱
2. "截断反事实提供区间删失标签" — 新颖性 HIGH — survival analysis 在 TTC 中首次应用
3. "AUROC 度量 collapse 预测的实用指标" — 新颖性 MEDIUM — 指标自然但框架新

| 最近论文 | 年份 | 会议 | 重叠 | 关键差异 |
|----------|------|------|------|----------|
| TTSPM | 2025 | Preprint | 中等 | 总体饱和上界 vs 实例级退化起点 |
| DEER/EAT/NEAT | 2025-26 | Preprint | 低 | 启发式停止 vs 校准的 hazard 预测 |

定位建议：以"survival analysis for reasoning traces"为框架

**Module B: ICML 审稿人模拟**
- **R1 (Applied)**: Tier 2 | Accept — 部署价值清楚，方法合理
- **R2 (Empiricist)**: Tier 2 | Weak Accept — 目标变量清楚；需等预算下赢强启发 baseline
- **R3 (Theoretician)**: Tier 2 | Weak Accept — "预测何时坏"好，但需解释"为什么坏"
- **Meta Review**: Accept。最稳的 ICML 选择。冲 Best Paper: 绑上 principled stopping theorem + 跨模型 transfer。

**Module C: 战略适配 (7.2/10)**
| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 8 | TTC 存在即需要 failure 预测 |
| 路线图 | 7 | hazard model → 控制器 → 理论分析 |
| 应用 | 8 | 直接转化为 token 节省和延迟优化 |
| 独特性 | 6 | survival analysis + LLM 交叉 |
| 迭代 | 7 | 需截断数据但可用小模型快速开始 |

---

### IDEA-06: A State-Space Theory of Overthinking — PROCEED (7.0)

**Module A: 新颖性评估 (8/10)**
核心声明：
1. "多个独立信号统一为单一潜在动力学不稳定状态" — 新颖性 HIGH
2. "latent instability 比任何单信号更早更稳地预测 collapse" — 新颖性 HIGH
3. "动力系统视角解释过度思考" — 新颖性 HIGH — 无前驱

定位建议：强调"unified latent instability state"，benchmark against 最佳单信号

**Module B: ICML 审稿人模拟**
- **R1 (Applied)**: Tier 2 | Weak Accept — 如果 latent state 能驱动更好控制就有系统价值
- **R2 (Empiricist)**: Tier 2 | Weak Reject — 需 intervention 证据，不只是回顾性拟合
- **R3 (Theoretician)**: Tier 1 | Strong Accept — 理论天花板最高，碰到 first principles
- **Meta Review**: Weak Accept。争议: 真机制 vs 后验拟合。冲 Best Paper: interventional evidence + observability/controllability 理论结果。

**Module C: 战略适配 (7.2/10)**
| 维度 | 得分 | 理由 |
|------|------|------|
| 持久性 | 9 | 理解推理失效是根本问题 |
| 路线图 | 9 | latent model → controllability → online control |
| 应用 | 6 | 当前偏理论，控制应用需后续 |
| 独特性 | 7 | 需动力系统 + LLM 内部双重专业 |
| 迭代 | 5 | 需 white-box access，反馈较慢 |

---

### IDEA-07: Utility Curves, Not Budgets — PROCEED WITH CAUTION (6.9)

**Module A: 新颖性 (7/10)** | 方法无关的效用坍缩概念新颖，但"三阶段曲线"可能只是重参数化
**Module B: ICML 审稿人** | R1: Weak Accept, R2: Weak Reject, R3: Accept | Meta: Weak Accept
**Module C: 战略 (7.4/10)** | 基本问题(9)，路线图好(8)，但执行独特性低(5)
**关键改进方向**: 需在线可估的 progress 定义 + 跨方法校准在 held-out 方法/任务上验证

---

### IDEA-03: Recover, Don't Stop — PROCEED WITH CAUTION (6.2)

**Module A: 新颖性 (7/10)** | 失效恢复角度新颖，但与 LightThinker/InftyThink 共享组件
**Module B: ICML 审稿人** | R1: Weak Accept, R2: Weak Reject, R3: Reject | Meta: Weak Reject
**Module C: 战略 (6.8/10)** | 实用(8)但理论薄(5独特性)，路线图有限(6)
**关键改进方向**: 需形式化"哪些信息必须保留"、做等预算比较、排除 summary 泄漏。更适合 AAAI/Findings。

---

### IDEA-11: Negative Bids Token Auction — PROCEED WITH CAUTION (5.0)

**Module A: 新颖性 (5/10)** | 与 bandit/knapsack 调度重叠高
**Module B: ICML 审稿人** | R1: Weak Reject, R2: Reject, R3: Reject | Meta: Reject
**Module C: 战略 (6.0/10)** | 应用价值(8)但学术贡献不足
**关键改进方向**: 放弃 auction 叙事，转向新在线学习理论；或转投 MLSys/industry track
