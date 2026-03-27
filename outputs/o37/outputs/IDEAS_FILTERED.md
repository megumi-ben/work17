# 筛选后的研究 Ideas

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**日期**: 2026-03-20
**Pipeline**: 生成 10 个 ideas → 可行性筛选 (10 通过) → 新颖性快检 (10 通过) → 影响力筛选 (10 通过) → Prof. He 四维过滤 (10 通过, 阈值 12/20) → 反模式检查 → 推荐 Top 6
**Landscape 来源**: outputs/LANDSCAPE.md (Phase 1 完整文献调研)
**Codex thread ID**: 019d0949-67fd-7f52-94fa-29ecdf01b69b

---

## 推荐 Ideas（按 Prof. He 综合分排序）

### Rank 1: Margin-Aware MIRT-CAT for Top-k Leaderboard Recovery (IDEA-01)
- **Thesis**: top-k 模型集可以用远少于全排序恢复所需的题量来识别，方法是在多维能力空间中选择最大化 top-k 边界后验熵减少的题目。
- **Gap addressed**: G2, G5
- **Core mechanism**: 用 top-k 成员后验熵减少替代 Fisher-trace 选题；选题策略优先选择区分度向量指向不确定排名方向的题目。
- **Non-obvious because**: 在 MIRT 中，能力估计最优的题目可能与决定 top-k 的排名 margin 方向正交。
- **Contribution type**: new method
- **Risk**: MEDIUM — 后验误规约可能影响采集目标，但 off-policy replay 可快速验证
- **Effort**: 4-6 person-weeks
- **Closest work**: ATLAS (P05) — delta: 排名感知的多维采集替代一维分数导向 Fisher 选题
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第一**: 直接填补最高价值的两个空白（G2+G5），实验可通过 off-policy replay 快速验证（无需跑模型），正负结果均有意义（若 MIRT-CAT 不优于 1D-CAT 做 top-k，本身是重要发现），且方法论贡献清晰。

---

### Rank 2: Leaderboard Projection Error: Why 1D IRT Mis-Ranks Spiky Foundation Models (IDEA-03)
- **Thesis**: leaderboard 不稳定性的相当部分来自将多维能力画像投影到单一标量。
- **Gap addressed**: G1, G6, G7
- **Core mechanism**: 在公开 response matrix 上拟合联合 MIRT，将排名变化分解为投影误差与噪声，量化潜在轴投影独自解释了多少排名方差。
- **Non-obvious because**: 独立域切片忽略跨域协方差和共享区分度结构。
- **Contribution type**: empirical finding / diagnostic
- **Risk**: LOW — 无论结果如何均可发表（正面论证 MIRT 必要性，负面支持一维充分性）
- **Effort**: 3-5 person-weeks
- **Closest work**: MedIRT (P18) — delta: 联合跨 benchmark MIRT + 排名不稳定性定量分解
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第二**: 填补三个空白（G1+G6+G7），风险极低（正负结果均可发表），执行快速（3-5 周），为本方向所有后续工作提供经验基础。最佳"first paper"候选。

---

### Rank 3: Instance-Dependent Sample Complexity for Adaptive Top-k under Multidimensional 2PL (IDEA-02)
- **Thesis**: MIRT 下自适应 top-k 恢复具有严格优于非自适应评测的 instance-dependent 样本复杂度。
- **Gap addressed**: G3, G5
- **Core mechanism**: 在当前后验处线性化 2PL，利用广义线性 bandit / 最优设计论证推导 gap-dependent 界。
- **Non-obvious because**: MIRT 旋转不影响 top-k 恢复，因为相关 margin 几何是旋转不变的。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 需要处理 MIRT 非线性和可识别性的技术难点
- **Effort**: 8-12 person-weeks
- **Closest work**: Top-k ranking under BTL (P25) — delta: 从配对对决转向自适应多维 IRT
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第三**: 唯一的理论贡献，填补 G3 (无任何前驱工作)。若成功，将为整个 MIRT-CAT 方向提供理论基础。风险高但回报极高。

---

### Rank 4: One Budget, Four Paradigms: A Controlled Replay Benchmark (IDEA-07)
- **Thesis**: 许多声称的效率增益在控制性 replay benchmark 下会反转。
- **Gap addressed**: G4
- **Core mechanism**: off-policy replay 所有方法（随机、固定子集、1D-CAT、MIRT-CAT），在匹配预算和统一度量下对比。
- **Non-obvious because**: 该领域对比不可比协议，中立 replay 可能推翻"自适应总是优于固定子集"的信念。
- **Contribution type**: empirical benchmark / diagnostic
- **Risk**: LOW — 核心价值在于公平对比本身
- **Effort**: 2-4 person-weeks
- **Closest work**: "How Benchmark Prediction Misses the Mark" (P20) — delta: 加入自适应 CAT 和 MIRT 到统一对比
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 3 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第四**: 该领域最需要的基础设施工作。执行最快（2-4 周），且为 IDEA-01/02/03 的所有实验提供基线框架。高实用性。

---

### Rank 5: A-Optimal Benchmark Expansion: Designing Items for Identifiability (IDEA-09)
- **Thesis**: 少量新设计的 items 能比数百道遗留题目更有效地降低未来 CAT 的样本复杂度。
- **Gap addressed**: G2, G3, G6
- **Core mechanism**: 估计 item bank 的 Fisher 谱，识别覆盖不足的潜在方向，针对性设计 items 填补盲区。
- **Non-obvious because**: 如果 bank 在几何上退化，任何选题策略都无法有效恢复排名——问题不在选题而在 bank 设计。
- **Contribution type**: new method / new formulation
- **Risk**: HIGH — 生成高价值 items 困难且可能不泛化
- **Effort**: 8-10 person-weeks
- **Closest work**: Benchmark² (P19) — delta: 将质量评估转化为主动 item bank 优化
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第五**: 提出全新视角（从"选更少的题"到"设计更好的题"），高风险高回报。若 Fisher 谱分析证实现有 bank 存在几何退化，本身就是重要发现。

---

### Rank 6: Residual Dependency Graphs Reveal When MIRT Dimensions Are Fake (IDEA-04)
- **Thesis**: 某些 MIRT 能力维度在建模局部 item 依赖后会消失。
- **Gap addressed**: G10, 部分 G1
- **Core mechanism**: 拟合 MIRT → Q3 残差相关 → 聚类 → testlet 因子重拟合 → 测量维度数/排名/CAT 策略变化。
- **Non-obvious because**: LLM benchmark 中克隆 prompt 模板可能制造虚假信息，使自适应策略过度利用。
- **Contribution type**: diagnostic / new formulation
- **Risk**: LOW — 零结果说明假设成立，非零结果揭示重要方法论问题
- **Effort**: 3-4 person-weeks
- **Closest work**: PSN-IRT (P01) — delta: 从 item 质量审计转向残差依赖建模及其对自适应评测的影响
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为什么排名第六**: 重要的方法论检验——如果局部依赖确实制造虚假维度，将改变 MIRT 在 LLM 评测中的应用方式。低风险，快速执行。

---

## 其余通过 Ideas（未进入推荐 Top 6，但通过所有过滤）

### IDEA-10: Cross-Benchmark MIRT Equating for Unified Adaptive Leaderboards
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: ⚠️ A+B stitching (轻微): 多组 MIRT equating + 跨 benchmark CAT 的组合，需充分论证链接可行性
- **Quick novelty**: LIKELY NOVEL
- **Risk**: MEDIUM

### IDEA-05: Graded-Response MIRT-CAT for Partial-Credit LLM Evaluation
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = **14/20**
- **Anti-pattern flags**: ⚠️ A+B stitching (轻微): 三种已有组件组合（GRM + MIRT + CAT），需论证组合非平凡性
- **Quick novelty**: LIKELY NOVEL
- **Risk**: MEDIUM

### IDEA-08: Anchor-Driven MIRT: Testing Whether Latent Axes Are Real Capabilities or Rotational Artifacts
- **He Score**: Longevity 4 + Passion 3 + Application 3 + Uniqueness 4 = **14/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Risk**: MEDIUM

### IDEA-06: Meta-MIRT: Cold-Start Adaptive Evaluation for Newly Released Models
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = **14/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Risk**: HIGH

---

## 淘汰 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| 无 | — | — | 所有 10 个 idea 均通过全部过滤（阈值 12/20），无淘汰 |

---

## 风险分布

| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 3 | IDEA-02, IDEA-06, IDEA-09 |
| MEDIUM | 4 | IDEA-01, IDEA-05, IDEA-08, IDEA-10 |
| LOW | 3 | IDEA-03, IDEA-04, IDEA-07 |

---

## 建议后续步骤
1. 对推荐 Top 6 ideas 运行 `/idea-screen` 进行深度多维筛选
2. 对排名 #1 和 #2 的 idea 运行 `/idea-refine` 进行迭代精炼
3. **推荐研究策略**: IDEA-03 (Projection Error) + IDEA-07 (Controlled Replay) 可在 3-5 周内快速产出第一篇论文，同时为 IDEA-01 (MIRT-CAT Top-k) 提供经验基础

---

## 方法论说明
- 头脑风暴模型: gpt-5.4，reasoning effort 设为 xhigh
- 过滤流水线: 可行性 → 新颖性快检 → 影响力 → Prof. He 四维过滤 (阈值: 12/20) → 反模式检查
- 新颖性检查为快速版本 (每个 idea 2-3 次搜索)；运行 `/idea-screen` 进行深度新颖性验证
- Prof. He 评分基于研究者无关的评估（用户未提供偏好信息，Passion 维度默认 3 分）
