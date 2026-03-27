# 筛选结果：Idea 排名

**方向**: 长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6 个 ideas（Top 6 from idea-gen）
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| 排名 | Idea | 新颖性 | 会议评分 | 战略 | 可行性 | 综合分 | 建议 |
|------|------|--------|----------|------|--------|--------|------|
| 1 | IDEA-01: Internal Retrieval Geometry | 7.0 | 8.0 | 7.2 | 5.0 | **7.0** | PROCEED |
| 2 | IDEA-12: Credibility-Gap Law | 6.0 | 6.0 | 7.6 | 8.0 | **6.7** | PROCEED WITH CAUTION |
| 3 | IDEA-04: Reasoning Commitments | 6.5 | 6.0 | 7.2 | 7.0 | **6.6** | PROCEED WITH CAUTION |
| 4 | IDEA-02: Repulsion Fields | 5.0 | 4.3 | 6.2 | 9.0 | **5.8** | PROCEED WITH CAUTION |
| 5 | IDEA-08: Task-Conditioned Arbitration | 4.0 | 4.3 | 6.4 | 7.0 | **5.2** | PROCEED WITH CAUTION |
| 6 | IDEA-10: Temporary Prior Surgery | 3.5 | 4.3 | 5.6 | 5.0 | **4.5** | ABANDON |

---

## 逐 Idea 详细报告

### Rank 1: IDEA-01 — When Long Context Behaves Like Retrieval: Internal Retrieval Geometry — PROCEED

#### Module A: 新颖性
- **评分**: 7.0/10
- **关键区分点**: 首篇解释 LC/RAG 60%+ 答案重叠的机制论文——不是路由统计，而是潜在检索几何
- **最近工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|----------|
| Self-Route | 2024 | arXiv | 中 | 报告重叠现象但无机制解释 |
| P09 (Farahani) | 2024 | EMNLP | 中 | ATLAS上因果中介，非长上下文LLM |
| LaRA | 2025 | ICML | 低 | 路由基准，不解释为什么重叠 |

- **定位建议**: 标题和实验应强调 LC 内部状态与 RAG latent retrieval 的对齐几何及可操控性。写成"解释 Self-Route 现象的第一篇机制论文"。

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Accept — 科学问题强，但产品价值需后续routing/architecture落地
- **R2 (Empiricist)**: Accept — 唯一ID让hidden fact neighborhood可被严谨识别；因果补丁是强实验设计
- **R3 (Theoretician)**: Strong Accept — 真正第一性原理问题；从相关到因果比多数mechanistic papers更硬
- **Meta Review**: Accept — 争议不在idea本身，在于合成可控结果能否外推到现实模型
- **冲击 Best Paper**: 把 controlled-model 结果和较大开源 LLM 的非侵入式证据接上，给出能预测 LC/RAG 优劣边界的 formal criterion
- **Top 风险**: 1. synthetic artifact 2. probe confounding 3. 训练成本高

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | LC vs RAG 是LLM时代的根本问题，5年内仍是核心议题 |
| 路线图可行性 | 9/10 | 几何发现→路由/架构启示→LC vs RAG 统一理论，至少3篇论文 |
| 应用落地 | 7/10 | 可直接影响LC vs RAG的系统选型决策 |
| 执行独特性 | 7/10 | 受控预训练设置创造了进入壁垒 |
| 迭代速度 | 4/10 | 需要自定义预训练，初始迭代慢 |
- **战略评分**: 7.2/10

#### 综合评分
| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 7.0 | 0.25 | 1.75 |
| 会议 | 8.0 | 0.35 | 2.80 |
| 战略 | 7.2 | 0.20 | 1.44 |
| 可行性 | 5.0 | 0.20 | 1.00 |
| **综合** | | | **7.0** |

**建议**: PROCEED — 移入 /idea-refine 进行精炼

---

### Rank 2: IDEA-12 — The Credibility-Gap Law — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.0/10
- **关键区分点**: 生成前的预测性阈值法则——CK-PLUG是事后熵变，Astute RAG是可靠性估计但非预测法则
- **最近工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|----------|
| CK-PLUG | 2025 | arXiv | 高 | 事后token级熵变，非生成前预测 |
| Astute RAG | 2024 | ICLR 2025 | 中 | 可靠性估计但无阈值法则形式化 |

- **定位建议**: 必须做成可证伪的predictive law，少量模型参数、生成前可计算、跨任务迁移。若只是回归一个threshold会被降格为heuristic。

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Accept — 若成立能直接指导abstention/routing/追加retrieval
- **R2 (Empiricist)**: Weak Reject — claim强但最容易被curve-fitting伪装
- **R3 (Theoretician)**: Accept — 最像理论paper的一个；log-odds threshold是有力的理论对象
- **Meta Review**: Accept — 争议在于"有预测力的法则"还是"包装好的calibration heuristic"
- **冲击 Best Paper**: theorem上避免空泛Bayes重述，多模型多域证明threshold可迁移性和失效边界
- **Top 风险**: 1. 理论过于同义反复 2. prior/reliability估计循环定义 3. threshold只在单分布下成立

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 9/10 | 理论法则具有长久生命力 |
| 路线图可行性 | 8/10 | 法则→扩展→统一理论→系统设计原则 |
| 应用落地 | 8/10 | 直接指导RAG系统何时信任检索 |
| 执行独特性 | 6/10 | 独特形式化但依赖标准工具 |
| 迭代速度 | 7/10 | 可在现有benchmark上快速测试 |
- **战略评分**: 7.6/10

#### 综合评分
| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.0 | 0.25 | 1.50 |
| 会议 | 6.0 | 0.35 | 2.10 |
| 战略 | 7.6 | 0.20 | 1.52 |
| 可行性 | 8.0 | 0.20 | 1.60 |
| **综合** | | | **6.7** |

**建议**: PROCEED WITH CAUTION — 需强化理论深度，避免沦为heuristic

---

### Rank 3: IDEA-04 — Reasoning Commitments as Conflict Amplifiers — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.5/10
- **关键区分点**: 首个明确提出"冲突在推理内部生成而非仅从prompt继承"的机制账户
- **最近工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|----------|
| FaithfulRAG | 2025 | ACL | 中 | 预生成fact对齐，非在线推理干预 |
| MCTS-RAG | 2025 | EMNLP | 中 | 搜索树错误放大，非承诺检测 |
| R3-RAG | 2025 | EMNLP | 低 | 步骤级检索，非冲突干预 |

- **定位建议**: 不要写成"又一个step-level RAG"，要写成"first mechanistic account of reasoning-time conflict amplification"

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Accept — 在线干预贴近实际；compute若可控有部署价值
- **R2 (Empiricist)**: Weak Reject — 承诺步标签不稳定；需固定budget比较
- **R3 (Theoretician)**: Accept — 有sequential belief revision味道；entropy collapse触发器有第一性原理直觉
- **Meta Review**: Weak Accept — 争议在于"新原则"还是"更聪明的test-time compute"
- **Top 风险**: 1. detector不因果 2. 收益被额外算力解释掉 3. 矛盾标注噪声大

#### Module C: 战略评估
| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 | 8/10 | CoT推理+冲突是持久性问题 |
| 路线图可行性 | 8/10 | 承诺检测→干预→理论框架→多模态 |
| 应用落地 | 8/10 | 直接改善推理pipeline |
| 执行独特性 | 5/10 | 需要probing基础设施但非独有 |
| 迭代速度 | 7/10 | 可用现有CoT+冲突benchmark快速原型 |
- **战略评分**: 7.2/10

#### 综合评分
| 组件 | 分数 | 权重 | 加权 |
|------|------|------|------|
| 新颖性 | 6.5 | 0.25 | 1.63 |
| 会议 | 6.0 | 0.35 | 2.10 |
| 战略 | 7.2 | 0.20 | 1.44 |
| 可行性 | 7.0 | 0.20 | 1.40 |
| **综合** | | | **6.6** |

**建议**: PROCEED WITH CAUTION — 需把承诺formalize为posterior support collapse + compute-matched wins

---

### Rank 4: IDEA-02 — Repulsion Fields — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 5.0/10
- **风险**: CK-PLUG已有token级连续分数；CLEAR已做句子级定位。真正新的只有"场形状预测失败"这一点。

#### Module B: ICML 审稿人模拟
- **R1**: Reject — 更像分析工具，部署价值弱
- **R2**: Weak Reject — 可证伪但attribution方法高方差
- **R3**: Weak Accept — 有符号接受/拒绝几何framing有理论味
- **Meta Review**: Reject — 争议在于连续场是实质机制还是描述可视化。更适合 TMLR/workshop
- **战略评分**: 6.2/10 | **综合**: **5.8** | 需要加入因果干预环节才能冲ICML主会

---

### Rank 5: IDEA-08 — Task-Conditioned Arbitration — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 4.0/10
- **风险**: Task Matters已占住"task-dependent"；CK-PLUG/Astute做reliance control。新增部分主要是学一个小策略。

#### Module B: ICML 审稿人模拟
- **R1**: Weak Accept — practical但像controller paper
- **R2**: Weak Reject — 太容易被benchmark artifact养活
- **R3**: Reject — 理论锚点太弱
- **Meta Review**: Weak Reject — 更适合 TMLR/ACL Findings
- **战略评分**: 6.4/10 | **综合**: **5.2** | 需强化理论或转投TMLR

---

### Rank 6: IDEA-10 — Temporary Prior Surgery — ABANDON

#### Module A: 新颖性
- **评分**: 3.5/10
- **风险**: 与现有activation steering/transient adapter边界太薄

#### Module B: ICML 审稿人模拟
- **R1**: Weak Accept — reversible/query-local有产品吸引力
- **R2**: Reject — 效应可能脆弱，需强negative controls
- **R3**: Weak Reject — 更像rebranding非新机制
- **Meta Review**: Weak Reject — 更适合 TMLR/workshop
- **战略评分**: 5.6/10 | **综合**: **4.5** | 新颖性不足，不建议投入

---

## 下一步

### PROCEED ideas:
- **IDEA-01** → 运行 `/idea-refine` 进行详细研究方案开发

### PROCEED WITH CAUTION ideas:
- **IDEA-12** → 运行 `/idea-refine`，重点强化理论深度和跨模型可迁移性
- **IDEA-04** → 需先把承诺检测做因果化，再考虑精炼
- **IDEA-02** → 需增加干预实验才能冲ICML；否则考虑TMLR
- **IDEA-08** → 建议转投TMLR/ACL Findings

### ABANDON ideas:
- **IDEA-10** → 新颖性不足，记录备查
