# 筛选结果：排名 Idea

**方向**: 小模型偏好学习中的主动数据选择（Active Preference Learning for Small-scale Alignment）
**会议**: ICML
**日期**: 2026-03-18
**筛选 Idea 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| 排名 | Idea | 新颖性 | 会议评分 | 战略 | 可行性 | 综合分 | 建议 |
|------|------|--------|---------|------|--------|--------|------|
| 1 | IDEA-07: Policy-Leverage Active RM | 8.0 | 6.7 | 7.2 | 7.0 | **7.2** | PROCEED |
| 2 | IDEA-05: Distribution-Shift Diagnostic | 7.5 | 6.0 | 7.0 | 9.0 | **7.2** | PROCEED |
| 3 | IDEA-06: Capacity Misspecification Bounds | 8.5 | 6.7 | 6.0 | 5.0 | **6.7** | PROCEED WITH CAUTION |
| 4 | IDEA-09: Token-Leverage Queries | 7.5 | 6.7 | 7.0 | 5.0 | **6.6** | PROCEED WITH CAUTION |
| 5 | IDEA-01: Capacity-Calibrated Sampling | 7.0 | 5.3 | 6.8 | 7.5 | **6.5** | PROCEED WITH CAUTION |
| 6 | IDEA-08: Saturation Stopping | 6.0 | 4.3 | 6.6 | 9.0 | **6.1** | PROCEED WITH CAUTION |

---

## 逐 Idea 详细报告

### 排名 1: IDEA-07 Policy-Leverage Active Reward Modeling for 1-3B RLHF — PROCEED

#### Module A: 新颖性
- **评分**: 8.0/10
- **核心差异**: 将主动 RM 采样目标从"RM 估计精度"转向"下游策略改进"，这一重新定义在文献中尚无直接对应
- **最接近工作**: Active Reward Modeling (ICML 2025) — 重叠点在 Fisher 信息选择，但目标函数根本不同；Policy Likelihood-Based Query (ICLR 2026) — 用策略似然选查询，但不是为 RM 训练优化
- **核心 claims 新颖性**: (1) "策略杠杆评分优于不确定性评分" — HIGH，无直接验证 (2) "RM 精度与策略改进在小模型上分歧" — HIGH，未被系统研究 (3) "联合优化 RM 采样和策略学习" — MEDIUM，概念上有 bilevel 优化先例但偏好学习中未实现

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Accept — 目标函数直接对准部署指标，小模型场景切口正确
- **Reviewer 2 (Empiricist)**: Weak Reject — 高耦合 active-training loop，seed 敏感性堪忧
- **Reviewer 3 (Theoretician)**: Accept — 目标定义符合第一性原理，有自然理论锚点
- **Meta Review**: **Accept** — 核心争议在于这是否只是 uncertainty sampling 的昂贵近似。如接收，需同时做到理论证明 + compute-matched 实验 + 小模型独特收益。
- **最大风险**: leverage 估计噪声过大，额外计算成本抵消标注节省

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 8/10 | RM-策略脱节是 RLHF 管线的基本架构问题，5 年内持续相关 |
| 路线图 | 8/10 | Paper 1 方法 → Paper 2 理论 → Paper 3 多目标/安全扩展 |
| 应用 | 8/10 | 直接减少标注成本，对工业部署有直接价值 |
| 执行独特性 | 5/10 | 任何有 RM+DPO 设置的团队都能做 |
| 迭代速度 | 7/10 | 1-3B 模型迭代快，但需 RM+policy 双循环 |

---

### 排名 2: IDEA-05 Active RLHF Can Hurt Small Models — PROCEED

#### Module A: 新颖性
- **评分**: 7.5/10
- **核心差异**: 系统性诊断主动偏好学习对小模型的覆盖偏移伤害，并提供密度比校正
- **最接近工作**: ADPO (ICML 2024) — 关注分布内效率而非分布外退化；covariate shift 文献广泛但未应用于 active preference learning
- **风险**: 理论贡献可能被视为"经典 covariate shift 换皮"

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Weak Accept — 对部署非常重要，但不是最高 novelty 天花板
- **Reviewer 2 (Empiricist)**: Accept — 命题清晰、可控因素多、实验叙事强
- **Reviewer 3 (Theoretician)**: Weak Reject — 危险在于经典 covariate shift 换皮
- **Meta Review**: **Weak Accept** — 争议点："此前未被正视的 failure mode" vs "教科书搬到新场景"。需把负结果做成不可回避的现象。
- **最大风险**: 密度比估计崩溃，混淆变量伪装成 distribution shift

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 7/10 | 分布偏移是持久问题，但具体到 active RLHF 可能较窄 |
| 路线图 | 6/10 | 诊断 → 校正 → 理论；中等扩展潜力 |
| 应用 | 8/10 | 直接相关于部署安全性 |
| 执行独特性 | 5/10 | 设置简单，多团队可复制 |
| 迭代速度 | 9/10 | 极快（2-4 人周），可快速获得信号 |

---

### 排名 3: IDEA-06 Capacity Misspecification Lower Bounds — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 8.5/10
- **核心差异**: 容量受限下主动偏好学习的信息论下界是开放问题
- **最接近工作**: APO (Das et al. 2024) 假设可实现性；"Active Learning Beyond Realizability" (2506.00316) 处理一般 AL 但非偏好学习
- **定位建议**: 强调与 APO 的差异——可实现性假设在小模型中失效这一关键洞察

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Weak Accept — 对小模型预算决策有现实意义，但需 operational implication
- **Reviewer 2 (Empiricist)**: Weak Reject — 若无 synthetic 实验验证趋势，相关性太弱
- **Reviewer 3 (Theoretician)**: Strong Accept — 理论锚点最干净，开放问题的实质性贡献
- **Meta Review**: **Weak Accept** — 争议：优雅理论纠偏 vs 难以落地。需 lower+upper bound + phase transition 验证。
- **最大风险**: 假设过 toy，核心参数不可测，与真实 pipeline 桥接不足

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 9/10 | 基础理论，长期引用价值 |
| 路线图 | 7/10 | 下界 → 算法 → 实践指南 |
| 应用 | 4/10 | 间接实践影响 |
| 执行独特性 | 6/10 | 需理论专长 |
| 迭代速度 | 4/10 | 理论推导耗时，难以快速验证 |

---

### 排名 4: IDEA-09 Token-Leverage Active Preference Queries — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7.5/10
- **核心差异**: 将偏好查询从全 response 级推进到 span 聚焦级，改变"标什么"而非"选什么"
- **最接近工作**: TIS-DPO (Liu et al. 2024) — token 重要性用于训练加权，非查询设计；"Fine-Tuning LLMs with Fine-Grained Human Feedback on Text Spans" (Wang et al. 2025) — span 反馈用于修订链，非主动查询选择
- **风险**: "Fine-Grained Feedback on Spans" 论文存在概念重叠，需仔细区分

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Accept — novelty ceiling 最高，改变偏好信号粒度
- **Reviewer 2 (Empiricist)**: Accept — 实验判别力强，ablation 丰富
- **Reviewer 3 (Theoretician)**: Weak Reject — 局部标签不对应全局偏好函数，学习目标需重定义
- **Meta Review**: **Accept** — 争议：新学习对象 vs 破坏原任务语义。需 formal reduction + annotator study + 全局 gains。
- **最大风险**: 局部标签与全局 reward 不一致，标注协议过于复杂

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 8/10 | 偏好获取范式变革，长期价值 |
| 路线图 | 8/10 | 查询设计 → 理论 → 标注工具 |
| 应用 | 7/10 | 标注成本削减 |
| 执行独特性 | 7/10 | 需标注研究设计专长 |
| 迭代速度 | 5/10 | 需人类标注研究，较慢 |

---

### 排名 5: IDEA-01 Capacity-Calibrated Active Preference Sampling — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 7.0/10
- **核心差异**: 容量感知过滤在标注前（查询规则），而非标注后（丢弃规则）
- **最接近工作**: SelectiveDPO (ICML 2025) — 标注后过滤；ActiveDPO (2025) — 主动选择但不考虑容量
- **风险**: 审稿人可能视为 SelectiveDPO 的简单前移

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Weak Accept — 问题抓得准，但更像聪明的 query rule 而非新范式
- **Reviewer 2 (Empiricist)**: Weak Accept — ablation 干净，但需跨模型族验证
- **Reviewer 3 (Theoretician)**: Weak Reject — 理论锚点偏弱，可能只是 hard-example avoidance 的别名
- **Meta Review**: **Weak Accept** — 争议：有用的 inductive bias vs 缺理论支撑的启发式。
- **最大风险**: realizability proxy 不稳定，相对简单 baseline 增益过小

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 8/10 | 容量约束是小模型的基本属性 |
| 路线图 | 7/10 | 方法 → 理论 → 跨域迁移 |
| 应用 | 7/10 | 实用标注策略 |
| 执行独特性 | 5/10 | 设置通用 |
| 迭代速度 | 7/10 | 1-3B 模型快速迭代 |

---

### 排名 6: IDEA-08 Capacity-Saturation Stopping Criteria — PROCEED WITH CAUTION

#### Module A: 新颖性
- **评分**: 6.0/10
- **核心差异**: 偏好学习 + 小模型容量饱和的在线停止标准
- **最接近工作**: Less is More (NeurIPS 2025) — 离线发现少量数据可超越全量；经典 AL 停止标准文献广泛
- **风险**: 可能被视为 "active learning early stopping heuristic"

#### Module B: ICML 审稿人模拟
- **Reviewer 1 (Applied)**: Weak Reject — 实用但 novelty ceiling 低
- **Reviewer 2 (Empiricist)**: Weak Accept — 需 prospective 实验，非 hindsight
- **Reviewer 3 (Theoretician)**: Reject — 经验诊断，不像学习原理
- **Meta Review**: **Weak Reject** — 更适合 AISTATS、COLM 或 EMNLP Findings。补足理论后才具 ICML poster 竞争力。
- **最大风险**: stopping rule 事后拟合，跨任务迁移失败

#### Module C: 战略评估
| 维度 | 评分 | 理由 |
|------|------|------|
| 长期性 | 6/10 | 有用但范围窄 |
| 路线图 | 5/10 | 有限的后续扩展 |
| 应用 | 9/10 | 直接节省标注成本 |
| 执行独特性 | 4/10 | 任何团队可做 |
| 迭代速度 | 9/10 | 极快 |

---

## 下一步建议

### PROCEED ideas (综合分 ≥ 7.0):
- **IDEA-07** 和 **IDEA-05**: 运行 `/idea-refine` 进行深度精炼
- IDEA-07 是方法论贡献（高天花板），IDEA-05 是诊断性贡献（低风险）—— 二者互补

### PROCEED WITH CAUTION ideas:
- **IDEA-06**: 如果团队有理论能力，值得追求（理论天花板最高）
- **IDEA-09**: 如果能解决 local-to-global reduction，独特性最强
- **IDEA-01**: 可作为 IDEA-07 的简化版本或 ablation 组件
- **IDEA-08**: 建议降级到 workshop 或合并为其他 paper 的附加贡献

### ABANDON ideas:
- 无（所有 idea 均高于 5.0 阈值）
