# Pipeline Log

**方向**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模(最好是cpu或者api能做，很少gpu资源)
**会议**: ICML
**启动时间**: 2026-03-19T20:00:00Z

---

## [2026-03-19T20:25:00Z] Phase 1 完成: 文献调研
- 分析了 22 篇论文，识别出 10 个研究空白
- 主要主题: (1) 检索-使用失败的可分离性证据 (2) 注意力头功能分化与机制分析 (3) 长上下文评测基准体系
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- 核心发现: P01(Du et al.)证明即使完美检索性能仍退化13.9%-85%；P02(Lu et al.)发现"know but don't tell"现象；但尚无统一诊断框架
- HIGH置信度Gaps: G1(缺统一诊断框架), G2(注意力头未用于诊断), G3(缺轻量级方法), G4(基准无自动归因), G5(know-but-don't-tell与retrieval head未桥接)
- **自动决策**: 进入 Phase 2（Idea 生成），使用所有已识别的 10 个 gaps

## [2026-03-19T20:50:00Z] Phase 2 完成: Idea 生成
- 通过 gpt-5.4 (xhigh reasoning) 生成 10 个 ideas，经可行性/新颖性/影响力/何炳生4维筛选后存活 6 个
- 排名 Top Ideas:
  1. IDEA-01: BiPPL: Dual Logprob Decomposition (He 18/20) — API-only 诊断框架
  2. IDEA-10: Evidence Channel Capacity (He 18/20) — 信息论视角
  3. IDEA-09: Identifiability Theory (He 17/20) — 理论基础
  4. IDEA-04: Search-or-Solve Hierarchical Sampling (He 16/20) — 方差分解
  5. IDEA-05: Addressability, Not Length (He 16/20) — 结构手柄实验
  6. IDEA-07: Head Relay Failure (He 16/20) — 注意力头接力断裂
- 被淘汰: IDEA-02 TwinBench (15), IDEA-03 CoT Wrong Failure (15), IDEA-06 StageShapley (14), IDEA-08 Phase Knockout (14)
- **自动决策**: 对全部 6 个存活 ideas 在 Phase 3 进行深度筛选 (venue: ICML)

## [2026-03-19T21:20:00Z] Phase 3 完成: 多维筛选
- 对 6 个 ideas 进行 ICML 审稿人模拟 (gpt-5.4 xhigh) + 新颖性深度验证 + 战略评估
- 排名（按复合分数）:
  1. IDEA-09: Identifiability Theory — 7.6 — **PROCEED** (唯一达标)
  2. IDEA-01: BiPPL Dual Logprob — 6.8 — CAUTION
  3. IDEA-10: Channel Capacity — 6.8 — CAUTION
  4. IDEA-07: Head Relay Failure — 5.9 — CAUTION
  5. IDEA-05: Addressability — 5.5 — CAUTION
  6. IDEA-04: Search-or-Solve — 5.4 — CAUTION
- 推荐: PROCEED 1 个, CAUTION 5 个, ABANDON 0 个
- 关键发现: 审稿人建议将 IDEA-09 (理论) + IDEA-01 (BiPPL诊断) 合并为一篇论文
- **自动决策**: 对 Top 2 ideas (IDEA-09 + IDEA-01 合并, IDEA-10 独立) 进行 Phase 4 深度精炼 (REFINE_TOP_N=2)

## [2026-03-19T22:00:00Z] Phase 4 完成: Idea 精炼

### IDEA-09+01 合并: When Can We Separate Localization from Utilization Failures?
- **轮次**: 3/3 (MAX_ROUNDS)
- **最终分数**: 8.4/10
- **最终裁决**: REVISE
- **锚点状态**: preserved
- **聚焦状态**: tight — 一个可辨识性定理(含近似版本) + 一个BiPPL诊断协议
- **关键方法升级**: (1) 加入定理2'(近似可辨识性) (2) MCQ-first消除logprob语义问题 (3) 诚实化δ̂为sensitivity proxy
- **剩余关注**: A0假设(失败=猜测)需显式化；interval construction rule需形式化
- ⚠️ 达到 MAX_ROUNDS 但未达 score threshold 9/10。使用最高分版本。

### IDEA-10: Evidence Access-Use Frontier
- **轮次**: 3/3 (MAX_ROUNDS)
- **最终分数**: 8.1/10
- **最终裁决**: REVISE
- **锚点状态**: preserved
- **聚焦状态**: tight — A_L/A_U分解 + dissociation + predictive surplus
- **关键方法升级**: (1) 从"capacity"降级为"frontier" (2) 从free recall改为MCQ probe (3) 用统一DSL程序族
- **剩余关注**: 模型数量有限导致transfer validation统计功效受限
- ⚠️ 达到 MAX_ROUNDS 但未达 score threshold 9/10。使用最高分版本。

- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-19T22:15:00Z] Phase 5 完成: 最终报告
- 生成 IDEA_DISCOVERY_REPORT.md 汇总全流程
- **推荐 IDEA-09+01 合并** ("When Can We Separate Localization from Utilization Failures?") 作为首选，精炼分数 8.4/10
- **备选 IDEA-10** ("Evidence Access-Use Frontier") 作为第二选择，精炼分数 8.1/10
- Pipeline 完成。所有输出已保存。

