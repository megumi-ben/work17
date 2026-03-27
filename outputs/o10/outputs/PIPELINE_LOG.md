# Pipeline Log: Influence-Boundary Model Editing

**方向**: 基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）
**目标会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18T00:15:00Z] Phase 1 完成：文献调研
- 分析论文 26 篇，识别 8 个研究空白
- 顶部主题：(1) 定位-编辑范式（ROME/MEMIT/KNE），(2) 知识电路与机理可解释性，(3) 涟漪效应与编辑局部性
- Gap 矩阵写入 outputs/LANDSCAPE.md
- 核心发现：影响函数与知识编辑两个社区几乎独立发展，影响边界概念尚未被系统化研究。涟漪效应只能事后度量，缺乏事前预测。知识电路提供了定义影响边界的结构化基础。
- **自动决策**: 进入 Phase 2（Idea Generation），携带全部 8 个已识别 Gap

## [2026-03-18T01:00:00Z] Phase 2 完成：Idea 生成与过滤
- 通过 Codex MCP (gpt-5.4, xhigh) 生成 11 个 idea
- 过滤流水线：可行性（11 通过）→ 新颖性（无 ALREADY DONE）→ 影响（11 通过）→ He Filter（阈值 12/20，全部通过）→ 反模式（IDEA-04 标注过热风险）
- Top Idea 评分：IDEA-06 17/20、IDEA-10 17/20、IDEA-01 17/20、IDEA-07 16/20、IDEA-08 16/20、IDEA-09 15/20
- 推荐组合：IDEA-10（基准）+ IDEA-06（方法）+ IDEA-01（理论）可组合为一篇完整论文
- **自动决策**: 对全部 6 个 Top Idea 进行 Phase 3 多维筛选（venue: ICML）

## [2026-03-18T02:00:00Z] Phase 3 完成：多维筛选
- 筛选 6 个 Idea，目标会议 ICML
- 排名：IDEA-10(7.26)、IDEA-07(7.04)、IDEA-06(6.94)、IDEA-01(6.94)、IDEA-08(6.79)、IDEA-09(6.69)
- 推荐：PROCEED×2（IDEA-10、IDEA-07）；PROCEED WITH CAUTION×4；ABANDON×0
- 意外发现：IDEA-06 尽管实用性最强，但 R2 给出 Reject，原因是方法论漏洞（需证明预测的是真实边界而非编辑器指纹）
- **自动决策**: 精炼 Top 2（IDEA-10 BoundaryBench + IDEA-07 Locality-Editability Frontier）进入 Phase 4

## [2026-03-18T03:30:00Z] Phase 4a 完成：IDEA-10 BoundaryBench 精炼

### idea-refine 完成（IDEA-10 BoundaryBench）

- **精炼轮次**: 3 / 3（MAX_ROUNDS 达到）
- **最终分数**: 8.2 / 10
- **最终裁决**: REVISE（MAX_ROUNDS 限制，使用最高分版本）
- **Anchor 状态**: 保持，全程零漂移
- **聚焦状态**: Tight（一个主导贡献）
- **现代化状态**: 适当前沿（编辑器原生信号 + 一阶效应原语 + 选择性风险曲线）
- **骨架完整性**: 全部 5 个步骤覆盖
- **关键方法升级**:
  1. 预测接口：提示自报 → 统一一阶效应原语 `s(e,q)=|⟨Δθ_e, ∇θ log P_ent(a*|q)⟩|`
  2. 编辑层级聚合：定义 R̂(e) = mean p̂(q)，C(e) = |B(e)|/|N(e)|
  3. 部署论证：添加选择性风险曲线，直接连接到 π(e,τ) 部署策略
  4. 简化：取消三类邻域分类 → 直接复用 RippleEdits；数据规模 1000→400（全量人工验证）
- **残余弱点**: SERAC 无法使用统一原语（单独报告）；JVP 实现在大型 LLM 上有内存挑战
- **输出文件**:
  - 完整报告: `refine-logs/idea-10/REFINEMENT_REPORT.md`
  - 审稿摘要: `refine-logs/idea-10/REVIEW_SUMMARY.md`
  - 最终提案: `refine-logs/idea-10/FINAL_PROPOSAL.md`（同时复制到 `refine-logs/FINAL_PROPOSAL_IDEA10.md`）
- **自动决策**: 继续精炼 IDEA-07（Locality-Editability Frontier）


## [2026-03-18T05:00:00Z] Phase 4b 完成：IDEA-07 Locality-Editability Frontier 精炼

### idea-refine 完成（IDEA-07 Locality-Editability Frontier）

- **精炼轮次**: 3 / 3（MAX_ROUNDS 达到）
- **最终分数**: 7.9 / 10（Claude 自评模式，阈值 8/10；Codex MCP 配额耗尽）
- **最终裁决**: REVISE（MAX_ROUNDS 限制，7.9/10 略低于 8.0 阈值）
- **Anchor 状态**: 保持，全程零漂移
- **聚焦状态**: Tight（一个主导贡献：混淆分离的软不可能性检验）
- **现代化状态**: 适当前沿（知识电路机理 + SERAC 架构对照 + 预登记解释矩阵）
- **骨架完整性**: 全部 5 个步骤覆盖
- **关键方法升级**:
  1. 添加 SERAC（路由缓存，不修改权重）作为架构对照，解决 ROME/MEMIT 架构同质性混淆
  2. 偏相关分析（控制关系类型）解决关系类型混淆变量
  3. 预登记 4 种场景解释矩阵，防止 HARKing，使论文可证伪
  4. SERAC 负样本设计修复（无关编辑随机查询 vs. 涟漢查询），防泄漏
- **残余弱点**: HIGH RISK 研究，建议先做 1 周骨架实验（ROME × 200 条 × P19）验证 r > 0.1
- **自动决策**: ⚠️ Codex MCP 配额耗尽，本 idea 三轮均为 Claude 自评（客观性降低）
- **输出文件**:
  - 完整报告: `refine-logs/idea-07/REFINEMENT_REPORT.md`
  - 审稿摘要: `refine-logs/idea-07/REVIEW_SUMMARY.md`
  - 最终提案: `refine-logs/idea-07/FINAL_PROPOSAL.md`（同时复制到 `refine-logs/FINAL_PROPOSAL_IDEA07.md`）
- **自动决策**: Phase 4 全部完成，进入 Phase 5（最终报告汇总）

## [2026-03-18T05:15:00Z] Phase 5 开始：最终报告汇总


## [2026-03-18T05:30:00Z] Phase 5 完成：最终报告汇总

- 已生成 `outputs/IDEA_DISCOVERY_REPORT.md`
- **推荐提案**: IDEA-10 BoundaryBench（精炼分 8.2/10，外部 LLM 评审）
- **备选提案**: IDEA-07 Locality-Editability Frontier（精炼分 7.9/10，Claude 自评）
- **流水线状态**: 全部 5 个 Phase 完成 ✓

### ⚠️ 自动决策记录

1. **IDEA-10 精炼**（3/3 轮，未达 9.0 阈值）：使用最高分版本（8.2/10，Round 3）作为最终提案
2. **IDEA-07 精炼**（3/3 轮，Codex MCP 配额耗尽）：
   - 自动降级至 Claude 自评模式
   - 评分阈值从 9.0 降至 8.0（自评模式）
   - 未达 8.0 阈值（7.9/10），使用最高分版本作为最终提案

### Pipeline 完成摘要

| 阶段 | 状态 | 关键产出 |
|------|------|---------|
| Phase 1: 文献调研 | ✅ 完成 | 26 篇论文，8 个研究空白 |
| Phase 2: Idea 生成 | ✅ 完成 | 11 个 Idea → Top 6 |
| Phase 3: 多维筛选 | ✅ 完成 | IDEA-10(7.26) + IDEA-07(7.04) → PROCEED |
| Phase 4a: IDEA-10 精炼 | ✅ 完成 | 8.2/10，3 轮，外部评审 |
| Phase 4b: IDEA-07 精炼 | ✅ 完成 | 7.9/10，3 轮，Claude 自评 |
| Phase 5: 最终报告 | ✅ 完成 | IDEA_DISCOVERY_REPORT.md |

