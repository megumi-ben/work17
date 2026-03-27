# Pipeline Log

**方向**: Agent/Tool-Use (代理与工具调用)：通过大语言模型内部隐状态进行零样本"反思"（Zero-shot Reflection）
**会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成：文献调研
- 分析了 35 篇论文，识别出 8 个研究空白
- 数据来源：web (arXiv, Semantic Scholar, Google Scholar)
- 主要主题：
  1. 潜在空间推理 (COCONUT 等) — 证明隐状态可承载推理
  2. 隐状态探测与不确定性 — 探针技术成功用于幻觉检测、正确性验证
  3. 自我纠正机制争论 — 无 oracle 反馈时自纠正失效 vs 隐表征偏移驱动自纠正
  4. Agent 反思架构 — Reflexion 系列全部依赖文本反馈
  5. 表征工程与激活引导 — 从只读分析转向读写干预
  6. LLM 内省意识 — 模型可自知但未功能化应用
  7. 工具学习 — Whether/Which/How 框架，全部基于文本决策
- 核心空白：隐状态探测→Agent工具调用 (G1, HIGH)、隐状态作为内部oracle (G6, HIGH)、文本反思假设未检验 (G2, HIGH)
- Gap matrix 写入 outputs/LANDSCAPE.md 和 outputs/LANDSCAPE.json
- **自动决策**：携带全部 8 个已识别空白进入 Phase 2（Idea 生成）

## [2026-03-18] Phase 2 完成：Idea 生成与过滤
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，全部通过可行性、新颖性和影响力过滤
- Prof. He 四维过滤后保留 Top 6（阈值 12/20，全部达标，按分数取前 6）
- Top ideas:
  1. IDEA-02: Reflect Before You Speak (Latent Reflection at Tool Boundaries) — **18/20**, HIGH risk
  2. IDEA-04: Probe-Guided Agent Search (探针作为内部价值函数) — **17/20**, MEDIUM risk
  3. IDEA-01: Knowing You Need Search (工具必要性隐状态探测) — **16/20**, LOW risk
  4. IDEA-07: Introspection Is Not Reflection (Readout Gap 测量) — **16/20**, LOW risk
  5. IDEA-08: Latent Futures Disagree (潜在未来分歧门控) — **16/20**, HIGH risk
  6. IDEA-06: Causal Benchmark for Latent Tool-Error Detection — **15/20**, LOW risk
- 淘汰 4 个 ideas (IDEA-10/03/05/09)，均因 He 分排名靠后
- **自动决策**：Phase 3 筛选全部 6 个存活 ideas

## [2026-03-18] Phase 3 完成：多维筛选
- 对 6 个 ideas 进行三模块筛选（新颖性 × ICML 审稿人模拟 × 战略评估）
- 排名（综合分）：
  1. IDEA-06: Causal Benchmark — **8.1/10** → PROCEED (Novelty 8.5, Venue Accept, Strategic 7.8)
  2. IDEA-01: Knowing You Need Search — **8.0/10** → PROCEED (Novelty 8.0, Venue Accept, Strategic 8.0)
  3. IDEA-07: Introspection Is Not Reflection — **6.8/10** → CAUTION (Novelty 7.0, Venue Weak Accept)
  4. IDEA-02: Latent Reflection — **6.0/10** → CAUTION (Novelty 6.5, Venue Weak Accept)
  5. IDEA-08: Latent Futures Disagree — **5.0/10** → CAUTION (Novelty 6.0, Venue Weak Reject)
  6. IDEA-04: Probe-Guided Agent Search — **4.6/10** → ABANDON (Novelty 3.5, 与 ThoughtProbe 重叠过高)
- PROCEED: 2 个, CAUTION: 3 个, ABANDON: 1 个
- **关键发现**：诊断性工作（IDEA-06, IDEA-01）在 ICML 审稿人模拟中表现最稳，获三审一致 Accept；方法性工作（IDEA-02）上限高但等计算控制争议大
- **自动决策**：Phase 4 精炼 Top 2 ideas (IDEA-06 和 IDEA-01)

## [2026-03-18] Phase 4 完成：深度精炼
- 精炼 2 个 ideas，各 3 轮（MAX_ROUNDS）
- **IDEA-06** (Pre-Verbal Tool-Error Recognition):
  - Score: 6.4 → 7.6 → **8.2/10**, Verdict: REVISE
  - 关键演进: benchmark paper → 因果表征论文；4×4→2×2；加 decoupling test + in-domain controls
  - Anchor: preserved, Focus: tight
  - 剩余弱点: fixed-action 子集样本量; action parser coverage; truncation length 泄漏
- **IDEA-01** (Knowing You Need Search):
  - Score: 5.5 → 7.0 → **8.0/10**, Verdict: REVISE
  - 关键演进: 类别标签→反事实增益标签; vanilla QA→ReAct 决策点; 3 tool families→1 (frozen Wikipedia retrieval); primary test = 0→1 vs 0→0
  - Anchor: preserved, Focus: tight
  - 剩余弱点: SE protocol 需精确化; oracle passage 规则需固定; 需 no-op activation-edit control
- ⚠️ 两个 idea 均未达 9/10 阈值，但无概念性阻碍。使用各自最高分版本作为最终提案。
- **自动决策**：Phase 5 生成最终报告

## [2026-03-18] Phase 5 完成：最终报告
- 汇总报告写入 outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部 5 个 phase 完成
- **最终推荐**:
  - **首选**: IDEA-06 (Pre-Verbal Tool-Error Recognition) — 8.2/10, 新颖性最高, 审稿最稳
  - **互补**: IDEA-01 (Knowing You Need Search) — 8.0/10, 风险最低, 迭代最快
- **建议策略**: 两者可合并为一篇论文("模型在说出来之前就知道——工具错误的 pre-verbal 检测与工具必要性的 pre-action 预测")，或分投
- Pipeline 完成。所有输出文件已生成。

