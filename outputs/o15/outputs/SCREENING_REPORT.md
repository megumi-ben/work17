# 筛选报告

**方向**: 检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害
**会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 执行摘要

对 6 个研究 idea 进行了三维筛选（新颖性验证 × ICML 审稿人模拟 × 战略匹配评估）。**2 个 idea 获得 PROCEED 推荐**，**3 个 PROCEED WITH CAUTION**，**1 个 ABANDON**。

核心发现：ICML 审稿人模拟显示，该领域的 idea 面临一个共同挑战——**理论锚点不足**。ICML 看重可形式化的核心原理，纯诊断或纯工程接口类工作在 ICML 面临阻力。**IDEA-04（传播系数）和 IDEA-01（相图）**因其动力系统/统计力学式的理论视角获得最高评分，被认为最有 ICML 主会潜力。

意外发现：在 idea-gen 阶段排名第一的 IDEA-05（短路诊断）在 ICML 场景下表现不佳——3 位审稿人中 2 位认为纯 benchmark/diagnostic 贡献不足以构成 ICML 论文。这提醒我们 venue 选择对 idea 命运有决定性影响。

## 逐 Idea 详细报告

---

### IDEA-01: Phase Diagrams of Retrieval-Reasoning Interference — PROCEED

#### Module A: 新颖性评估
- **分数**: 8.0/10
- **建议**: PROCEED
- **核心声明**:
  1. 干扰效应可用低维空间建模并预测 — 新颖性: HIGH — 最近似: Du et al. (EMNLP 2025) 仅单轴
  2. 不同推理类型在相图中的边界不同 — 新颖性: HIGH — 最近似: GRADE (EMNLP 2025) 难度矩阵而非干扰边界
  3. 保答案因果干预可产生可靠相边界 — 新颖性: HIGH — 最近似: 各单轴研究无统一框架
- **最近似工作**:

| 论文 | 年份 | 会议 | 重叠 | 关键差异 |
|------|------|------|------|---------|
| Du et al. | 2025 | EMNLP | 单轴（上下文长度）退化 | 从单轴到四轴联合预测图 |
| Liu et al. | 2024 | TACL | 单轴（位置偏置）分析 | 从描述性到预测性框架 |
| GRADE | 2025 | EMNLP | 2D 难度矩阵 | 从难度分类到干扰相变边界 |

- **关键差异化因素**: 将散落的单轴观察统一为低维可预测的相空间
- **定位建议**: 写成"scientific characterization of interference regimes"，不要写成 benchmark paper；核心卖点是预测性

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied Researcher)**: **Weak Accept** — Tier 2。四轴可操作化，支持 same-FLOPs 分析。但相图不等于可迁移策略，若无 policy 产出则像高质量可视化。
- **Reviewer 2 (Empiricist)**: **Weak Reject** — Tier 2。因子化扫描适合受控实验。但轴间耦合会失真，少 benchmark 拟合像 overfitting。需预注册式协议。
- **Reviewer 3 (Theoretician)**: **Accept** — Tier 2（上限高）。把口号变为低维状态空间，有潜力连接相变/分岔分析。但需四轴充分性论证。
- **Meta Review**: 核心争议——"统一规律 vs 高质量描述性地图"。最终裁决: **Weak Accept**。冲击 Best Paper: 把相图从诊断推进成预测工具再落到 controller。Top 3 风险: 四轴不足以压缩真实干扰；相边界对模型族不稳定；合成扰动与真实噪声分布不匹配。
- **Venue Score**: (6+4+8)/3 = **6.0/10**

#### Module C: 战略匹配评估
- **战略分数**: 7.4/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | RAG 干扰是基础性问题，5 年内仍然核心 |
| 路线图可行性 | 8/10 | Paper 1: 相图; Paper 2: 预测性 controller; Paper 3: 推广到 agent/长上下文 |
| 应用落地 | 7/10 | 直接指导 RAG 系统设计决策 |
| 执行独特性 | 5/10 | 框架设计独特但实验可被复制 |
| 迭代速度 | 8/10 | 现有 benchmark + 扰动实验周期短 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.0/10 | 0.25 | 2.00 |
| 会议匹配 | 6.0/10 | 0.35 | 2.10 |
| 战略匹配 | 7.4/10 | 0.20 | 1.48 |
| 可行性 | 8.0/10 | 0.20 | 1.60 |
| **综合** | | | **7.2** |

**建议**: PROCEED — 新颖性强，理论锚点有潜力，迭代快

---

### IDEA-04: Propagation Coefficients of Retrieval Noise in Multi-Hop Reasoning Chains — PROCEED

#### Module A: 新颖性评估
- **分数**: 8.5/10
- **建议**: PROCEED WITH CAUTION（新颖性高但稳定性风险）
- **核心声明**:
  1. 在特定跳位注入扰动可测量传播系数 — 新颖性: HIGH — 无直接先例
  2. 传播系数跨模型/数据集稳定 — 新颖性: HIGH — 无先例（也是最大风险）
  3. 系数可用于预测多跳系统错误预算 — 新颖性: HIGH — 无 forecasting 先例
- **最近似工作**:

| 论文 | 年份 | 会议 | 重叠 | 关键差异 |
|------|------|------|------|---------|
| Zarinkia et al. | 2026 | arXiv | 粗粒度推理失败归因 | 到定量逐步传播系数 |
| ToR (Li et al.) | 2024 | arXiv | 观察到错误级联 | 未量化传播系数 |
| FAIR-RAG | 2025 | arXiv | 迭代间隙填充 | 未建模传播动态 |

- **关键差异化因素**: per-hop perturbation-response、coefficient estimation、error budget forecasting
- **定位建议**: 弱化"普适常数"，强调"locally stable transfer coefficients"——先拿下可测性和可预测性

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied Researcher)**: **Weak Accept** — Tier 2。干预设计干净；系数若稳定可直接指导策略。但分步标注昂贵，不转化为系统收益则像 analysis paper。
- **Reviewer 2 (Empiricist)**: **Weak Reject** — Tier 2。假设可证伪，支持消融。但 hop annotation 不稳定，单条 CoT 不够，系数可能是标注产物。
- **Reviewer 3 (Theoretician)**: **Accept** — Tier 1。六个 idea 中最接近"新机制模型"。动力系统视角有收敛/不稳定性条件潜力。
- **Meta Review**: 核心争议——"系数是机制量还是 trace artifact"。最终裁决: **Accept**。冲击 Best Paper: 证明系数跨模型/任务稳定，据此提出鲁棒多跳 RAG 策略。Top 3 风险: hop 标注噪声；传播/恢复不可识别；系数对提示词不稳定。
- **Venue Score**: (6+4+8)/3 = **6.0/10**

#### Module C: 战略匹配评估
- **战略分数**: 7.4/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 多步推理中的错误传播是基础问题 |
| 路线图可行性 | 8/10 | Paper 1: 系数; Paper 2: 错误预算分配; Paper 3: 传播感知训练 |
| 应用落地 | 7/10 | 指导多跳系统的容错设计 |
| 执行独特性 | 6/10 | 特定的扰动注入方法论 |
| 迭代速度 | 7/10 | 合成 QA 快速迭代，但 trace 对齐较慢 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 8.5/10 | 0.25 | 2.13 |
| 会议匹配 | 6.0/10 | 0.35 | 2.10 |
| 战略匹配 | 7.4/10 | 0.20 | 1.48 |
| 可行性 | 7.0/10 | 0.20 | 1.40 |
| **综合** | | | **7.1** |

**建议**: PROCEED — 最高新颖性分，Theoretician 给出唯一 Tier 1 评价

---

### IDEA-05: Retrieved Evidence Can Collapse Reasoning — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 5.5/10
- **建议**: PROCEED WITH CAUTION
- **核心声明**:
  1. RAG 检索导致推理短路 — 新颖性: MEDIUM — arXiv 2410.00857 已发现 shortcut effect
  2. 答案不变配对隔离短路 — 新颖性: MEDIUM-HIGH — 无 RAG 场景直接先例但 Jiang & Bansal 2019 类似
  3. 短路系统分布偏移下崩溃 — 新颖性: LOW — 多篇论文已部分覆盖
- **关键差异化因素**: RAG-specific answer-invariant paired benchmark + step-faithfulness metric
- **定位建议**: 不要写成"发现 RAG 有 shortcut"；写成"第一个因果隔离 RAG shortcut 的成对诊断协议"

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: **Reject** — Tier 3。评测诊断非学习方法。缺改善闭环。
- **Reviewer 2 (Empiricist)**: **Weak Accept** — Tier 2。强 benchmark paper 仍有影响力。但 pair 构造伪迹和标注可靠性是硬伤。
- **Reviewer 3 (Theoretician)**: **Reject** — Tier 3。理论锚点太弱。本质上是 evaluation protocol。
- **Meta Review**: "强评测能否单独构成 ICML 贡献？" 最终裁决: **Reject**。更适合 ACL/EMNLP Findings 或 benchmark track。
- **Venue Score**: (3+6+3)/3 = **4.0/10**

#### Module C: 战略匹配评估
- **战略分数**: 6.8/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 评测方法论始终有价值 |
| 路线图可行性 | 6/10 | Paper 1: benchmark; Paper 2: 缓解方法; 扩展有限 |
| 应用落地 | 6/10 | 诊断工具，间接应用 |
| 执行独特性 | 5/10 | 配对构造可复制 |
| 迭代速度 | 9/10 | 最快实验周期 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 5.5/10 | 0.25 | 1.38 |
| 会议匹配 | 4.0/10 | 0.35 | 1.40 |
| 战略匹配 | 6.8/10 | 0.20 | 1.36 |
| 可行性 | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **5.9** |

**建议**: PROCEED WITH CAUTION — 可行性极高但 ICML 不适合；考虑改投 EMNLP/ACL

---

### IDEA-09: Less Evidence, Better Reasoning: Evidence Bitrate — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 6.0/10
- **建议**: PROCEED WITH CAUTION
- **核心声明**:
  1. 每种推理类型存在最优比特率曲线 — 新颖性: HIGH — 无直接先例
  2. 超过最优后额外文本主要引入干扰 — 新颖性: MEDIUM — Du et al. 已部分证明
  3. 压缩作为干扰控制变量 — 新颖性: LOW — BRIEF 已明确提及 minimize distractions
- **关键差异化因素**: 比特率作为连续控制变量 + reasoning-type-conditioned optimum
- **定位建议**: 主打"bitrate law of multi-hop RAG"，把 BRIEF/Baleen 变成方法基线

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: **Weak Accept** — 有效率和部署价值。但改进可能来自更好压缩器。
- **Reviewer 2 (Empiricist)**: **Weak Reject** — 实验清楚但需强基线。命题抽取质量是混杂变量。
- **Reviewer 3 (Theoretician)**: **Reject** — "bitrate"更像隐喻而非理论。无非空洞定理。
- **Meta Review**: "bitrate 是基本控制变量，还是 compression heuristic 换名？" 最终裁决: **Weak Reject**。更适合 EMNLP/NAACL/ACL Findings。补出信息论框架才有 ICML 翻盘空间。
- **Venue Score**: (6+4+3)/3 = **4.3/10**

#### Module C: 战略匹配评估
- **战略分数**: 7.0/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 8/10 | 信息效率是基本问题 |
| 路线图可行性 | 7/10 | Paper 1: 曲线; Paper 2: 自适应比特率控制; Paper 3: 理论基础 |
| 应用落地 | 8/10 | 直接降低 RAG 成本同时提质 |
| 执行独特性 | 5/10 | 压缩工具可用，复制门槛低 |
| 迭代速度 | 7/10 | 模块化实验但压缩管线需搭建 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.0/10 | 0.25 | 1.50 |
| 会议匹配 | 4.3/10 | 0.35 | 1.51 |
| 战略匹配 | 7.0/10 | 0.20 | 1.40 |
| 可行性 | 6.0/10 | 0.20 | 1.20 |
| **综合** | | | **5.6** |

**建议**: PROCEED WITH CAUTION — 需补充信息论理论框架才能冲 ICML；否则投 EMNLP

---

### IDEA-03: When to Stop Retrieving: VoI Controller — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **分数**: 5.5/10
- **建议**: PROCEED WITH CAUTION
- **核心声明**:
  1. 用假设熵降低估计信息增益 — 新颖性: MEDIUM — 无完全相同但赛道拥挤
  2. 草稿修改率+注意力扩散估计干扰成本 — 新颖性: MEDIUM-HIGH — 无完全相同
  3. 比置信度/RL 更有原则 — 新颖性: LOW — Stop-RAG/DRAGIN/FLARE 已在此方向
- **关键差异化因素**: gain-cost decomposition + 可解释 model-agnostic estimators
- **定位建议**: 投成"decision-theoretic stopping criterion under retrieval interference"

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: **Weak Accept** — 直指 compute-quality tradeoff。但 proxy 重。
- **Reviewer 2 (Empiricist)**: **Weak Reject** — 实验路线明确但依赖校准。
- **Reviewer 3 (Theoretician)**: **Reject** — mathiness 风险。proxy 不是 principled sufficient statistics。
- **Meta Review**: "有理论骨架的 controller，还是 proxy 堆砌的启发式？" 最终裁决: **Weak Reject**。更适合 EMNLP/AAAI/TMLR。
- **Venue Score**: (6+4+3)/3 = **4.3/10**

#### Module C: 战略匹配评估
- **战略分数**: 6.4/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 自适应检索问题持续但方案快速迭代 |
| 路线图可行性 | 6/10 | 拥挤赛道，follow-up 空间受限 |
| 应用落地 | 8/10 | 直接可部署，降低延迟和成本 |
| 执行独特性 | 4/10 | 赛道拥挤，差异化空间小 |
| 迭代速度 | 7/10 | 可在现有系统上原型验证 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 5.5/10 | 0.25 | 1.38 |
| 会议匹配 | 4.3/10 | 0.35 | 1.51 |
| 战略匹配 | 6.4/10 | 0.20 | 1.28 |
| 可行性 | 7.0/10 | 0.20 | 1.40 |
| **综合** | | | **5.6** |

**建议**: PROCEED WITH CAUTION — 赛道拥挤，需强理论化才能冲 ICML

---

### IDEA-06: Quarantine Before Integration — ABANDON

#### Module A: 新颖性评估
- **分数**: 5.0/10
- **建议**: PROCEED WITH CAUTION
- **核心声明**:
  1. commit-then-revise 接口减少干扰 — 新颖性: MEDIUM — 无严格先例但近邻多
  2. 原子声明优于整段 — 新颖性: LOW — BRIEF 已用 atomic propositions
  3. 整合过载是主要失败机制 — 新颖性: LOW — 多篇已建立
- **关键差异化因素**: transactional retrieval interface + commit semantics
- **定位建议**: 写成"two-phase interface that causally protects intermediate hypotheses"

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: **Weak Reject** — 更像系统接口工程。多阶段流程隐藏 compute。
- **Reviewer 2 (Empiricist)**: **Reject** — confound 太多。强 summarize-then-reason 基线可能吃掉收益。
- **Reviewer 3 (Theoretician)**: **Reject** — 缺 ICML 需要的 formal core。像 prompt design。
- **Meta Review**: 几位审稿人都没看到强理论锚点。最终裁决: **Reject**。更适合 EMNLP Findings / industry track。
- **Venue Score**: (4+3+3)/3 = **3.3/10**

#### Module C: 战略匹配评估
- **战略分数**: 6.0/10
- **维度**:

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 7/10 | 推理保护重要但绑定当前 RAG 范式 |
| 路线图可行性 | 5/10 | 系统接口类，后续论文空间有限 |
| 应用落地 | 7/10 | 可部署但工程复杂 |
| 执行独特性 | 5/10 | 实现依赖性高 |
| 迭代速度 | 6/10 | 多组件流水线拖慢迭代 |

#### 综合分数
| 维度 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 5.0/10 | 0.25 | 1.25 |
| 会议匹配 | 3.3/10 | 0.35 | 1.16 |
| 战略匹配 | 6.0/10 | 0.20 | 1.20 |
| 可行性 | 6.0/10 | 0.20 | 1.20 |
| **综合** | | | **4.8** |

**建议**: ABANDON（对 ICML）— 理论锚点不足，适合 EMNLP Findings 或 industry track
