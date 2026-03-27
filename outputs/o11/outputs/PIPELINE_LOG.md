# Pipeline Log

**方向**: 上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏
**会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成：文献调研
- 搜索了 25 篇论文，识别了 10 个研究空白
- 顶部主题：ICL顺序敏感性现象刻画、位置偏差理论解析（因果掩码与架构拓扑）、ICL内部机制与隐状态几何
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- 关键发现：位置偏差的架构拓扑理论(P06)、隐状态几何两阶段机制(P08)、拓扑分析工具(P20)三条线尚未交叉——这正是核心机会
- HIGH置信度Gap 4个：G1(几何/拓扑统一理论缺失)、G2(persistent homology未用于ICL排列分析)、G3(缺乏表示空间层面的免训练去偏)、G4(排列-几何因果实验缺失)
- **自动决策**: 继续进入 Phase 2（Idea 生成），使用所有已识别的 gap

## [2026-03-18] Phase 2 完成：Idea 生成
- 通过 GPT-5.4 (xhigh) 生成了 11 个 ideas
- 经 Prof. He 四维过滤器（阈值 12/20）筛选至 10 个存活，推荐 Top 6
- Top ideas:
  1. IDEA-05: Nullspace Projection Against Order Nuisance (He 18/20)
  2. IDEA-01: Permutation Orbit Phase Transitions (He 16/20)
  3. IDEA-06: Adjacent-Swap Holonomy (He 16/20)
  4. IDEA-02: Alignment Fails Before Separability (He 15/20)
  5. IDEA-08: When Permutation Invariance Hurts (He 15/20)
  6. IDEA-09: RoPE Phase Re-centering (He 15/20)
- 淘汰 1 个: IDEA-11 (He 11/20)
- **自动决策**: 对 Top 6 ideas 进入 Phase 3 筛选

## [2026-03-18] Phase 3 完成：Idea 筛选
- ⚠️ Codex MCP 断连，审稿人模拟由 Claude 执行（self-review模式，venue分数×0.8）
- 排名: IDEA-05 (6.91) > IDEA-02 (6.90) > IDEA-01 (6.77) > IDEA-09 (6.37) > IDEA-08 (6.16) > IDEA-06 (6.15)
- **自动决策**: 精炼 Top 2 ideas 进入 Phase 4

## [2026-03-18] Phase 4a 完成：IDEA-05+IDEA-02 精炼
- **轮次**: 3 / 3 (MAX_ROUNDS)
- **最终分数**: 8.3 / 10
- **最终裁决**: READY
- **Anchor**: preserved
- **Focus**: tight — 单一贡献 (ONP method)
- **关键升级**: (1) 精确化校准查询协议 (2) 分组交叉验证 (3) 合并为单一贡献 (4) per-layer nuisance basis
- **剩余风险**: 低秩nuisance能否从局部swap迁移到全排列空间（核心经验性问题）
- **输出**: refine-logs/FINAL_PROPOSAL.md

## [2026-03-18] Phase 4b 完成：IDEA-01 精炼
- **轮次**: 3 / 3 (MAX_ROUNDS)
- **最终分数**: 8.4 / 10
- **最终裁决**: READY
- **Anchor**: preserved
- **Focus**: tight — 单一贡献 (Permutation Orbit Topology诊断框架)
- **关键升级**: (1) 统一per-(S,q)分析单元 (2) 增量R²替代简单相关 (3) 分组交叉验证 (4) 强零假设控制 (5) 稳定拓扑特征
- **剩余风险**: PH在小样本高维空间中的稳定性（执行层面）
- **输出**: refine-logs/FINAL_PROPOSAL_IDEA01.md

## [2026-03-18] Phase 4 完成：Idea 精炼
- 精炼了 2 个 ideas
- IDEA-05+02 (ONP): 8.3/10, READY, 3 rounds
- IDEA-01 (Permutation Orbit Topology): 8.4/10, READY, 3 rounds
- **自动决策**: 生成最终报告进入 Phase 5

