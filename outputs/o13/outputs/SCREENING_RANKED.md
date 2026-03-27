# 筛选结果：排名后的 Ideas

**方向**: 多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| 排名 | Idea | 新颖性 | 会议评分 | 战略评分 | 可行性 | 综合分 | 推荐 |
|------|------|--------|----------|----------|--------|--------|------|
| 1 | IDEA-02: Stale but Stable | 8.0 | 6.0 | 7.6 | 9.0 | **7.4** | PROCEED |
| 2 | IDEA-07: Shared Rationales Rot | 7.5 | 6.0 | 7.2 | 9.0 | **7.2** | PROCEED |
| 3 | IDEA-01: Contamination Thresholds | 8.5 | 6.0 | 7.6 | 7.0 | **7.1** | PROCEED |
| 4 | IDEA-04: Forgetting Together | 7.5 | 6.0 | 6.8 | 8.0 | **6.9** | PROCEED WITH CAUTION |
| 5 | IDEA-09: Drift as Equilibrium | 8.0 | 5.0 | 7.2 | 6.0 | **6.4** | PROCEED WITH CAUTION |
| 6 | IDEA-12: No Free Merge | 7.0 | 5.0 | 6.6 | 5.0 | **5.8** | PROCEED WITH CAUTION |

---

## 详细报告

### Rank 1: Stale but Stable (IDEA-02) — PROCEED

#### Module A: 新颖性
- **评分**: 8.0/10
- **关键差异化**: 首次将一致性强度作为可操纵的因果变量研究，而非纯架构讨论
- **最近相关工作**: DReaMAD (2025) 通过多样性对抗 belief entrenchment，但未操纵 memory consistency level；Multi-Agent Memory Architecture (Yu et al., 2026) 讨论一致性挑战但未做因果实验
- **核心声明新颖性**: "越新越好"假设有误 — HIGH；bounded staleness 减少集体锁定 — MEDIUM-HIGH

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Accept** — 反直觉且有 scaling/deployment story，adaptive staleness 有产品化空间
- Reviewer 2 (Empiricist): **Weak Accept** — 因果操纵清晰，但需拆开 staleness/token load/latency/herd effect
- Reviewer 3 (Theoretician): **Weak Reject** — 仍然是 systems intuition 而非 theory，缺少最小动力学模型
- **Meta Review**: 综合倾向 Accept。最稳的 idea：直觉新、变量干净、应用价值明确。
- **Top 风险**: (1) 简单 diversity baselines 可能达到类似效果 (2) 最优τ可能无法跨任务泛化 (3) 缺少理论支撑

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 8/10 | 一致性vs多样性是分布式系统经典问题，不随模型更迭消失 |
| Roadmap Viability | 7/10 | Paper 1=发现, Paper 2=自适应controller, Paper 3=理论分析 |
| Application Grounding | 9/10 | 直接可用于工业多agent系统的一致性策略设计 |
| Execution Uniqueness | 5/10 | 实验设计直接，竞争门槛较低 |
| Iteration Readiness | 9/10 | 多版本记忆实验几小时内可完成骨架实验 |

---

### Rank 2: Do Shared Rationales Rot? (IDEA-07) — PROCEED

#### Module A: 新颖性
- **评分**: 7.5/10
- **关键差异化**: 操纵"什么推理产物被共享"的因果实验，非事后分析CoT漂移
- **最近相关工作**: DebateSim (2025) 分析CoT漂移但非因果操纵；DReaMAD (2025) 关注多样性而非共享内容类型
- **核心声明新颖性**: 推理链共享加速崩溃 — MEDIUM-HIGH（直觉方向已有线索，但因果证据缺失）

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — 有部署价值，provenance filter 提供实用缓解方案
- Reviewer 2 (Empiricist): **Accept** — 像样的因果操纵，metrics 可操作化
- Reviewer 3 (Theoretician): **Weak Reject** — 几乎没有理论解释，可能沦为 cautionary tale
- **Meta Review**: 综合倾向 Weak Accept。胜负在实验控制。
- **Top 风险**: (1) rationale长度confound (2) 效应可能强依赖任务类型 (3) 缺少机制解释

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 8/10 | 推理透明度与质量的权衡是长期问题 |
| Roadmap Viability | 6/10 | 后续延伸空间中等 |
| Application Grounding | 8/10 | 直接影响 multi-agent debate 系统设计 |
| Execution Uniqueness | 5/10 | 标准实验设计，任何团队可做 |
| Iteration Readiness | 9/10 | HotpotQA/MMLU debate 实验数小时出结果 |

---

### Rank 3: Contamination Thresholds (IDEA-01) — PROCEED

#### Module A: 新颖性
- **评分**: 8.5/10
- **关键差异化**: 将分枝过程理论引入共享记忆污染分析，定义 R_mem 临界阈值
- **最近相关工作**: Drift No More (2025) 用KL散度均衡模型但无闭环；From Spark to Fire (2026) 建模错误级联但用依赖图而非分枝过程
- **核心声明新颖性**: R_mem 阈值作为崩溃预测器 — HIGH；分枝过程建模记忆污染 — HIGH

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Accept** — R_mem 像 engineering control knob，但估计可能太贵
- Reviewer 2 (Empiricist): **Weak Reject** — 需要预注册 intervention protocol，排除 context 变长噪声
- Reviewer 3 (Theoretician): **Accept** — branching reproduction number 理论骨架漂亮，若近充分必要则是 first-principles result
- **Meta Review**: 综合倾向 Weak Accept。上限最高之一。分歧在阈值可识别性和可外推性。
- **Top 风险**: (1) 阈值可能非跨模型/任务通用 (2) agent自修复/反思破坏分枝假设 (3) 估计器计算开销

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 9/10 | 错误传播动力学是不随模型更新消失的基础问题 |
| Roadmap Viability | 8/10 | Paper 1=阈值理论, Paper 2=自适应write gating, Paper 3=异构推广 |
| Application Grounding | 8/10 | 直接指导生产系统的记忆卫生策略 |
| Execution Uniqueness | 6/10 | 需要流行病学+LLM交叉背景 |
| Iteration Readiness | 7/10 | 注错+回放骨架实验可在数小时完成 |

---

### Rank 4: Forgetting Together (IDEA-04) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7.5/10
- **关键差异化**: 从单agent遗忘扩展到多agent依赖感知的协调遗忘
- **最近相关工作**: A-MEM (2025) 单agent遗忘曲线；MaRS (2025) provenance-tracked memory但未做协调遗忘
- **核心声明新颖性**: 依赖图驱动的全局裁剪 — MEDIUM-HIGH

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Accept** — 最容易落地，memory budget/quality/latency 关系清楚
- Reviewer 2 (Empiricist): **Weak Accept** — ablation空间好做，但 future dependency 不能用 hindsight
- Reviewer 3 (Theoretician): **Weak Reject** — 目标函数手工味重，缺乏 formal utility/regret 解释
- **Meta Review**: 综合倾向 Weak Accept。"能发但不惊艳"，标准 ICML method paper。
- **Top 风险**: (1) provenance tracking overhead 吃掉收益 (2) 被视为 A-MEM/MaRS 自然延伸 (3) 缺理论保证

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 7/10 | 记忆管理是持续挑战但可能被架构变革取代 |
| Roadmap Viability | 6/10 | 后续延伸空间中等 |
| Application Grounding | 9/10 | 直接集成到现有多agent框架 |
| Execution Uniqueness | 5/10 | 标准方法论 |
| Iteration Readiness | 7/10 | 在现有框架加 tracing 后较快验证 |

---

### Rank 5: Drift as Equilibrium (IDEA-09) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8.0/10
- **关键差异化**: 统一均衡论与退化论为同一系统的两个 regime
- **最近相关工作**: Drift No More (2025) 只有均衡一面；Agent Drift (2026) 只有退化一面
- **核心声明新颖性**: bifurcation diagram 统一两派 — HIGH

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Weak Reject** — 易滑向 over-parameterized storytelling，工程价值存疑
- Reviewer 2 (Empiricist): **Reject** — 担心 post-hoc fitting，无 intervention 难以说服
- Reviewer 3 (Theoretician): **Accept** — 最 ambitious，bifurcation 若成立是漂亮统一理论
- **Meta Review**: 综合倾向 Weak Reject。最可能因 execution quality 翻盘的题目。
- **Top 风险**: (1) 理论过度参数化 (2) 真实trace验证困难 (3) 可能不可证伪

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 9/10 | 统一理论框架的价值长期持续 |
| Roadmap Viability | 9/10 | Paper 1=理论, Paper 2=控制策略, Paper 3=跨架构验证 |
| Application Grounding | 6/10 | 理论性强，直接应用需中间步骤 |
| Execution Uniqueness | 7/10 | 需要深厚动力学系统功底 |
| Iteration Readiness | 5/10 | 理论推导+模拟验证周期较长 |

---

### Rank 6: No Free Merge (IDEA-12) — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7.0/10
- **关键差异化**: 首个针对 agent 对话记忆 merge 的不可能性结果
- **最近相关工作**: Context Lake Composition Impossibility Theorem 有概念重叠但形式化对象不同；传统 CRDT 不处理语义蕴含
- **核心声明新颖性**: 三性质不可同时满足 — MEDIUM-HIGH（需仔细区分 Context Lake 工作）

#### Module B: ICML 审稿人模拟
- Reviewer 1 (Applied): **Reject** — 离真实系统远，axioms 对不上实际 memory stack
- Reviewer 2 (Empiricist): **Weak Reject** — 与已有 impossibility work 概念重叠是大雷
- Reviewer 3 (Theoretician): **Accept** — 若 tight 则是标准强理论
- **Meta Review**: 严重两极分化。综合倾向 Weak Reject。若补出强 constructive section 可翻盘。
- **Top 风险**: (1) Context Lake overlap (2) axioms 可能过窄显 vacuous (3) ICML audience fit

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| Longevity | 9/10 | 不可能性结果是永久性贡献 |
| Roadmap Viability | 7/10 | Paper 1=定理, Paper 2=constructive放松, Paper 3=系统验证 |
| Application Grounding | 5/10 | 理论性强，需要大量中间工作 |
| Execution Uniqueness | 8/10 | 需要形式化验证独特能力 |
| Iteration Readiness | 4/10 | 定理证明周期长 |

---

## 下一步建议

### PROCEED ideas (综合分 ≥ 7.0):
- **IDEA-02 (Stale but Stable)**: 推荐首先执行——3-5周出结果，风险最低，可与其他idea并行
- **IDEA-07 (Shared Rationales Rot)**: 推荐与 IDEA-02 并行——同为实验性工作，共享评测基础设施
- **IDEA-01 (Contamination Thresholds)**: 推荐作为主线理论工作——如果 R_mem 阈值成立，可串联 IDEA-02 和 IDEA-07 的发现

### PROCEED WITH CAUTION ideas (综合分 5.0-6.9):
- **IDEA-04**: 补充 formal utility 分析后可提升至 PROCEED
- **IDEA-09**: 需要严格 bifurcation 结果和跨域验证，建议等 IDEA-01 先验证分枝过程框架
- **IDEA-12**: 需要解决 Context Lake overlap 和 ICML audience fit，建议考虑 COLT/ALT 等理论会议

### 推荐组合策略:
- **最佳三篇组合**: IDEA-01（理论框架）+ IDEA-02（反直觉发现）+ IDEA-07（因果证据）— 三者形成互补叙事
- **最快出结果**: IDEA-02 → IDEA-07（均可3-6周完成骨架实验）
- **最高上限**: IDEA-01 + IDEA-09（统一理论，但需8-10周且风险高）
