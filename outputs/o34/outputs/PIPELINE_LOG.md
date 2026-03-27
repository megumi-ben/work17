# Pipeline Log

**方向**: 对抗性元数据下的真实技能路由：canonicalization 与随机 shortlist 能否抑制 skill hijacking？
**会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Phase 1 完成: 文献调研
- 分析了 23 篇论文，识别了 9 个研究空白
- 主要主题: (1) 工具元数据操纵攻击 (2) 检测与防御机制 (3) 工具选择偏差与公平性
- Gap矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），使用所有已识别的研究空白

## [2026-03-20] Phase 2 完成: Idea 生成
- ⚠️ Codex MCP 不可用（用量限制），使用 Claude 单模型 fallback
- 生成 10 个 ideas，经 He 筛选后存活 6 个（阈值 12/20）
- 存活 ideas（按 He 得分降序）:
  1. IDEA-04: Canon + Random 防御栈系统性对比 (17/20)
  2. IDEA-01: ToolCanon 结构化 Canonicalization (17/20)
  3. IDEA-02: 认证鲁棒的随机 Shortlisting (17/20)
  4. IDEA-08: 随机 Shortlisting Regret 紧致界 (16/20)
  5. IDEA-09: IB Canonicalization (15/20)
  6. IDEA-06: BiasBusters 对抗压力测试 (14/20)
- 淘汰 4 ideas: IDEA-03 (14,低于推荐线), IDEA-05 (13), IDEA-10 (13), IDEA-07 (12, A+B stitching)
- **自动决策**: 对所有 6 个存活 ideas 进行 Phase 3 多维筛选

## [2026-03-20] Phase 3 完成: 多维筛选
- ⚠️ Codex MCP 不可用，venue 模拟由 Claude 执行（0.8× 惩罚）
- 筛选 6 个 ideas，venue: ICML
- 排名（按综合得分降序）:
  1. IDEA-04: Canon+Random 防御栈对比 — **7.0/10 — PROCEED** ✓
  2. IDEA-06: BiasBusters 对抗压力测试 — 6.7/10 — CAUTION
  3. IDEA-01: ToolCanon 结构化 Canonicalization — 6.3/10 — CAUTION
  4. IDEA-02: 认证鲁棒随机 Shortlisting — 6.1/10 — CAUTION
  5. IDEA-09: IB Canonicalization — 5.9/10 — CAUTION
  6. IDEA-08: Regret 紧致界 — 5.6/10 — CAUTION
- PROCEED: 1 个, CAUTION: 5 个, ABANDON: 0 个
- 关键发现: ToolCert (arXiv:2510.03992) 是 IDEA-02/08 的关键竞争者——需仔细定位差异
- 建议合并策略: 论文 A (IDEA-04+01+06 实证), 论文 B (IDEA-02+08 理论)
- **自动决策**: 对排名前 2 的 ideas 进行 Phase 4 深度精炼 (REFINE_TOP_N=2)
  - 精炼 1: IDEA-04（主线实证论文，含 IDEA-01 和 IDEA-06 作为组件）
  - 精炼 2: IDEA-02（理论论文，含 IDEA-08 的 regret 界）

## [2026-03-20] Phase 4 完成: Idea 精炼
- ⚠️ Codex MCP 不可用，review 由 Claude 自评执行（SCORE_THRESHOLD 降至 8）
- 精炼了 2 个 ideas:
  - IDEA-04 (ToolShield): 2 轮精炼，得分 7.5 → **8.4/10**，Verdict: **READY** ✓
    - Round 1: 完善 canonicalization 实现细节（prompt、edge case、fallback）
    - Round 2: 形式化 Orthogonality Index (OI) + bootstrap 检验
  - IDEA-02 (CertRoute): 1 轮精炼，得分 **7.3/10**，Verdict: REVISE
    - 定理陈述完成但 Clean Selection 假设需实验验证
    - 建议与 IDEA-04 互补定位
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-20] Phase 5 完成: 最终报告
- 生成 IDEA_DISCOVERY_REPORT.md
- Pipeline 完成 ✓
- **推荐论文**: ToolShield (IDEA-04) — 精炼得分 8.4/10, Verdict: READY
- **备选论文**: CertRoute (IDEA-02) — 精炼得分 7.3/10, Verdict: REVISE
- **下一步**: 执行 IDEA-04 的 pilot 实验（AMA + ToolTweak × description+order × Raw/Canon/Canon+Random × GPT-4o）

