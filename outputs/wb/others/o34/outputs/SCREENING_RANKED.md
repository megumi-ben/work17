# 筛选结果：排名 Ideas

**方向**: 对抗性元数据下的真实技能路由：canonicalization 与随机 shortlist 能否抑制 skill hijacking？
**会议**: ICML
**日期**: 2026-03-20
**筛选 Ideas 数**: 6

## 排名

| 排名 | Idea | 新颖性 | Venue | 战略 | 可行性 | 综合 | 建议 |
|------|------|--------|-------|------|--------|------|------|
| 1 | IDEA-04: Canon+Random 防御栈对比 | 8.0 | 5.9 | 7.8 | 7.0 | **7.0** | PROCEED |
| 2 | IDEA-06: BiasBusters 对抗压力测试 | 8.0 | 4.8 | 6.2 | 9.0 | **6.7** | CAUTION |
| 3 | IDEA-01: ToolCanon 结构化 Canonicalization | 8.0 | 4.3 | 7.2 | 7.0 | **6.3** | CAUTION |
| 4 | IDEA-02: 认证鲁棒随机 Shortlisting | 7.0 | 4.8 | 7.2 | 6.0 | **6.1** | CAUTION |
| 5 | IDEA-09: IB Canonicalization | 7.0 | 4.8 | 6.2 | 6.0 | **5.9** | CAUTION |
| 6 | IDEA-08: Regret 紧致界 | 8.0 | 4.0 | 6.2 | 5.0 | **5.6** | CAUTION |

## 逐 Idea 详细报告

### 排名 1: Canon+Random 防御栈系统性对比 (IDEA-04) — PROCEED

#### Module A: 新颖性
- 得分: 8/10
- 关键差异化: 首次系统性对比 raw/canon/canon+random 三种路由机制，首次提出并验证正交性假说
- 最近先行工作: BiasBusters (2025) — 非对抗偏差缓解; ToolCert (2025) — 认证框架（测量不防御）

#### Module B: ICML Venue 模拟
- Reviewer 1 (应用研究者): Accept (8) — "直接解决部署安全痛点，三种机制对比可被工业采用"
- Reviewer 2 (实证主义者): Accept (8) — "4维扰动×3攻击×3防御的全因子设计非常clean"
- Reviewer 3 (理论家): Weak Accept (6) — "正交性需要形式化，缺乏信息损失理论分析"
- Meta: Weak Accept — 加理论分析可更强
- Top risk: 攻击复现忠实度

#### Module C: 战略
- 持久性: 8/10 — 工具安全随MCP扩展只会更重要
- 路线图: 9/10 — 至少3篇后续论文的研究线
- 应用落地: 9/10 — 直接可部署的防御栈
- 独特性: 5/10 — 先发优势但无独特壁垒
- 迭代速度: 8/10 — ToolBench上快速实验

---

### 排名 2: BiasBusters 对抗压力测试 (IDEA-06) — PROCEED WITH CAUTION

#### Module A: 新颖性
- 得分: 8/10
- 关键差异化: 首次在对抗攻击下评估偏差缓解策略
- 最近先行工作: BiasBusters (2025) — 仅非对抗评估

#### Module B: ICML Venue 模拟
- Reviewer 1: Accept (8) — "有用的实际发现"
- Reviewer 2: Weak Accept (6) — "结果可预期"
- Reviewer 3: Weak Reject (4) — "更像消融实验"
- Meta: Weak Accept — 适合作为组件
- Top risk: 贡献量不足以独立发表

#### Module C: 战略
- 持久性: 6, 路线图: 5, 应用: 7, 独特性: 4, 迭代: 9 → **6.2/10**

**建议**: 融入 IDEA-04 作为动机实验（Section 3.1: "Why randomization alone fails"）

---

### 排名 3: ToolCanon 结构化 Canonicalization (IDEA-01) — PROCEED WITH CAUTION

#### Module A: 新颖性
- 得分: 8/10
- 关键差异化: "信息提取即防御"——结构化输出空间压缩对抗信号
- 最近先行工作: ToolTweak (2025) paraphrasing — 表面改写 vs 语义提取

#### Module B: ICML Venue 模拟
- Reviewer 1: Weak Accept (6) — "实用但成本需量化"
- Reviewer 2: Weak Accept (6) — "需与多基线对比"
- Reviewer 3: Weak Reject (4) — "缺乏形式化"
- Meta: Borderline — 需要理论支撑
- Top risk: canonicalization 损失合法工具差异化信息

#### Module C: 战略
- 持久性: 8, 路线图: 7, 应用: 9, 独特性: 5, 迭代: 7 → **7.2/10**

**建议**: 作为 IDEA-04 的核心技术组件（Section 4: "The Canonicalization Layer"）

---

### 排名 4: 认证鲁棒随机 Shortlisting (IDEA-02) — PROCEED WITH CAUTION

#### Module A: 新颖性
- 得分: 7/10
- 关键差异化: ToolCert 测量脆弱性，本工作提供防御+认证。离散工具空间的 smoothing 适配是新的。
- 最近先行工作: ToolCert (2025) — 统计认证框架; LLM MAS Smoothing (2025) — 多代理共识

#### Module B: ICML Venue 模拟
- Reviewer 1: Weak Reject (4) — "多数投票太慢"
- Reviewer 2: Weak Accept (6) — "需实验验证认证界"
- Reviewer 3: Accept (8) — "优雅的理论框架"
- Meta: Weak Accept — R1/R3 分歧
- Top risk: 认证界可能过松

#### Module C: 战略
- 持久性: 9, 路线图: 8, 应用: 7, 独特性: 6, 迭代: 6 → **7.2/10**

**建议**: 与 IDEA-08 合并为理论论文，添加实验验证

---

### 排名 5: IB Canonicalization (IDEA-09) — PROCEED WITH CAUTION

#### Module A: 新颖性
- 得分: 7/10
- 关键差异化: IB 压缩工具描述而非 prompt，结构化元数据使分离更有效
- 最近先行工作: IBProtector (NeurIPS 2024) — IB 压缩 prompt

#### Module B: ICML Venue 模拟
- R1: Weak Accept (6), R2: Weak Accept (6), R3: Weak Accept (6) — 一致但无热情
- Meta: Borderline — 可行但缺乏突破性
- Top risk: 训练数据质量依赖

#### Module C: 战略
- 持久性: 7, 路线图: 7, 应用: 7, 独特性: 5, 迭代: 5 → **6.2/10**

**建议**: 作为 IDEA-01 的理论性更强的替代实现，或作为 ablation study 融入 IDEA-04

---

### 排名 6: Regret 紧致界 (IDEA-08) — PROCEED WITH CAUTION

#### Module A: 新颖性
- 得分: 8/10
- 关键差异化: 全新问题形式化——"描述被污染的 bandit"区别于标准对抗性 bandit
- 最近先行工作: Adversarial bandit (Auer 2002) — reward 被操纵而非描述

#### Module B: ICML Venue 模拟
- Reviewer 1: Reject (3) — "纯理论无实验"
- Reviewer 2: Weak Reject (4) — "至少需合成实验"
- Reviewer 3: Accept (8) — "优雅的问题形式化"
- Meta: Borderline — 需实验或与实验论文合并
- Top risk: 简化假设过强

#### Module C: 战略
- 持久性: 9, 路线图: 7, 应用: 4, 独特性: 7, 迭代: 4 → **6.2/10**

**建议**: 强烈建议与 IDEA-02 合并——IDEA-02 提供算法 + IDEA-08 提供界 = 完整理论论文

---

## 推荐合并策略

| 论文 | 组件 Ideas | 综合潜力 | 建议投稿 |
|------|-----------|---------|---------|
| **论文 A (主线)** | IDEA-04 + IDEA-01 + IDEA-06 | **最强** — 完整的实证防御研究 | ICML 2027 主会 |
| **论文 B (理论)** | IDEA-02 + IDEA-08 | 中上 — 认证防御 + 紧致界 | ICML 2027 或 NeurIPS 2026 |
| **备选: IDEA-09** | IDEA-09 独立或融入论文 A | 中等 — IB 方法 | 作为 ablation 或独立 workshop |

## 下一步

### PROCEED ideas:
- 对 IDEA-04（含 IDEA-01 和 IDEA-06 作为组件）运行 `/idea-refine` 进行详细研发计划制定

### PROCEED WITH CAUTION ideas:
- IDEA-02: 深入核查 ToolCert (arXiv:2510.03992) 的具体方法，确保差异化定位
- IDEA-08: 与 IDEA-02 合并后重新评估
- IDEA-09: 如果 IDEA-01 的简单 canonicalization 效果不佳，再考虑 IB 版本

### 关键风险提醒:
1. **ToolCert 竞争**: IDEA-02/08 必须明确区分"认证脆弱性"vs"认证防御"
2. **攻击复现**: IDEA-04 的核心实验依赖忠实复现 ToolHijacker/AMA/ToolTweak
3. **自适应攻击**: 防御论文必须评估自适应攻击（P22: Adaptive Attacks Break Defenses）
