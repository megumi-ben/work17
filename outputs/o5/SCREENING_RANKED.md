# Screening Results: Ranked Ideas

**方向**: Agent/Tool-Use：通过 LLM 内部隐状态进行零样本反思
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6

## Rankings

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-06: Causal Benchmark for Latent Tool-Error Detection | 8.5 | 8.0 | 7.8 | 8.0 | **8.1** | PROCEED |
| 2 | IDEA-01: Knowing You Need Search Before You Search | 8.0 | 7.3 | 8.0 | 9.0 | **8.0** | PROCEED |
| 3 | IDEA-07: Introspection Is Not Reflection | 7.0 | 5.3 | 7.0 | 9.0 | **6.8** | CAUTION |
| 4 | IDEA-02: Latent Reflection at Tool Boundaries | 6.5 | 5.3 | 6.6 | 6.0 | **6.0** | CAUTION |
| 5 | IDEA-08: Latent Futures Disagree | 6.0 | 3.7 | 5.8 | 5.0 | **5.0** | CAUTION |
| 6 | IDEA-04: Probe-Guided Agent Search | 3.5 | 3.3 | 6.0 | 7.0 | **4.6** | ABANDON |

## Detailed Per-Idea Reports

### Rank 1: IDEA-06 — Does the Model Know the Tool Is Wrong? — PROCEED

#### Module A: Novelty
- Score: 8.5/10
- Key differentiator: 问"批评文本前模型是否已知道工具错了"——比自纠正问题更尖锐
- Closest prior work: ToolScan (2025, 输出文本错误模式) / CRITIC (2024, 交互式纠正) — delta: 探测隐状态 pre-verbal 信号

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): **Accept** — 非常实用的 reliability 问题
- Reviewer 2 (Empiricist): **Accept** — matched corruptions + layerwise probing + causal ablation 实验链条很强
- Reviewer 3 (Theoretician): **Accept** — 真正的 first-principles 问题
- Meta-review: **Accept** — 6 个里最稳的
- Top risk: artifact-free benchmark 构建难度可能被低估

#### Module C: Strategic Fit
- Longevity: 8/10 — Benchmark 持久有价值
- Roadmap Viability: 8/10 — 三篇论文路径清晰
- Application Grounding: 8/10 — 直接用于 agent trust policy
- Execution Uniqueness: 7/10 — 匹配流畅损坏设计独特
- Iteration Readiness: 8/10 — 快速迭代

---

### Rank 2: IDEA-01 — Knowing You Need Search Before You Search — PROCEED

#### Module A: Novelty
- Score: 8.0/10
- Key differentiator: 标签是"工具反事实效用"，不是 correctness/uncertainty
- Closest: The LLM Already Knows (2025, 问题难度) — delta: 预测外部信息需求

#### Module B: Venue Simulation (ICML)
- Reviewer 1 (Applied): **Weak Accept** — 需落到 gating policy
- Reviewer 2 (Empiricist): **Accept** — counterfactual matching 设计优秀
- Reviewer 3 (Theoretician): **Accept** — value-of-information 的隐状态编码
- Meta-review: **Accept** — 争议仅在诊断 vs 策略
- Top risk: 反事实配对可能被 generic uncertainty 混淆

#### Module C: Strategic Fit
- Longevity: 9/10 — 信息论基础问题
- Roadmap Viability: 8/10 — 诊断→策略→理论
- Application Grounding: 8/10 — 节省 API 调用成本
- Execution Uniqueness: 6/10 — 可复现但设计独特
- Iteration Readiness: 9/10 — 小时级反馈

---

### Rank 3: IDEA-07 — Introspection Is Not Reflection — CAUTION

#### Module A: Novelty
- Score: 7.0/10
- Key differentiator: 直接比较 latent vs text access 用于 agent 工具决策
- Closest: Anthropic Introspective Awareness (2025) — delta: agent 决策而非自知 QA

#### Module B: Venue Simulation (ICML)
- Reviewer 1: **Weak Accept** — Reviewer 2: **Weak Accept** — Reviewer 3: **Weak Reject**
- Meta-review: **Weak Accept** — 需更强 baseline + 形式化
- Top risk: self-report baseline 不够强

#### Module C: Strategic Fit
- Longevity 8 + Roadmap 7 + Application 6 + Uniqueness 5 + Iteration 9 = **7.0/10**

---

### Rank 4: IDEA-02 — Latent Reflection at Tool Boundaries — CAUTION

#### Module A: Novelty
- Score: 6.5/10
- Key differentiator: latent recurrence 插入 agent observation-action 循环
- Closest: COCONUT (ICLR 2025) — delta: agent 场景而非纯推理

#### Module B: Venue Simulation (ICML)
- Reviewer 1: **Weak Accept** — Reviewer 2: **Weak Reject** — Reviewer 3: **Weak Accept**
- Meta-review: **Weak Accept** — 核心争议：新机制 vs 多给计算
- Top risk: 等计算控制做不干净

#### Module C: Strategic Fit
- Longevity 8 + Roadmap 8 + Application 7 + Uniqueness 5 + Iteration 5 = **6.6/10**

---

### Rank 5: IDEA-08 — Latent Futures Disagree — CAUTION (borderline)

#### Module A: Novelty
- Score: 6.0/10
- Top risk: disagreement 可能只是 entropy 换皮；stable-wrong-belief 是致命 failure mode

#### Module B: Venue Simulation (ICML)
- Meta-review: **Weak Reject** — elegance 高但 identification 弱
- Venue Score: 3.7/10

---

### Rank 6: IDEA-04 — Probe-Guided Agent Search — ABANDON

#### Module A: Novelty
- Score: 3.5/10 — 与 ThoughtProbe / Self-Verification / LiLaVe 重叠过高

#### Module B: Venue Simulation (ICML)
- Meta-review: **Weak Reject** — "又一个 reranker"
- Venue Score: 3.3/10

---

## Next Steps

### For PROCEED ideas (IDEA-06, IDEA-01):
- 运行 `/idea-refine` 进行详细研究方案开发
- 考虑合并为一篇论文："模型在说出来之前就知道——工具错误的 pre-verbal 隐状态编码与工具必要性预测"
- IDEA-01 的反事实配对 + IDEA-06 的因果 benchmark 互补性极强

### For CAUTION ideas (IDEA-07, IDEA-02):
- IDEA-07: 加入信息论形式化分析 + 更强的 self-report baseline（多 prompt、best-of-n、自校准）
- IDEA-02: 确保等计算控制的严格性；考虑先做 IDEA-06 的 benchmark 作为评估平台
- 两者均可作为 PROCEED ideas 的后续工作

### For ABANDON ideas (IDEA-04):
- 记录备查。如果隐状态探针领域出现新的差异化机会再考虑。
- 其 "探针作为价值函数" 的子概念可融入 IDEA-01 的 downstream policy extension。
