# Idea 筛选排名摘要 (SCREENING_RANKED)

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**目标会议**: ICML
**日期**: 2026-03-18
**筛选 Ideas**: 12 个
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

---

## 排名总表

| 排名 | Idea | Novelty | Venue | Strategic | Feasibility | **Composite** | 决策 |
|:----:|------|:-------:|:-----:|:---------:|:-----------:|:-------------:|:----:|
| 1 | IDEA-02: Two Faithfulnesses, Not One | 8.0 | 6.7 | 7.2 | 9.0 | **7.6** | PROCEED |
| 2 | IDEA-04: Faithfulness Is Not a Direction | 7.5 | 6.7 | 6.6 | 6.0 | **6.7** | CAUTION |
| 3 | IDEA-05: Universal Faithfulness Subspace | 7.0 | 6.0 | 6.2 | 8.0 | **6.7** | CAUTION |
| 4 | IDEA-09: Where Does Unfaithfulness Enter? | 6.8 | 6.0 | 6.8 | 7.0 | **6.6** | CAUTION |
| 5 | IDEA-11: Can Faithfulness Be Edited? | 6.8 | 6.0 | 7.4 | 5.0 | **6.3** | CAUTION |
| 6 | IDEA-08: Uncertainty Collapse | 5.5 | 4.0 | 6.2 | 7.0 | **5.4** | CAUTION |
| 7 | IDEA-10: FaithCoT-Probe Benchmark | 3.5 | 5.3 | 5.4 | 7.0 | **5.2** | CAUTION |
| 8 | IDEA-07: Premature Commitment | 4.0 | 3.3 | 6.0 | 9.0 | **5.2** | CAUTION |
| 9 | IDEA-03: Which Step Was Theater? | 5.5 | 3.7 | 6.4 | 6.0 | **5.2** | CAUTION |
| 10 | IDEA-01: Belief-Statement Gap Probes | 4.5 | 3.3 | 6.2 | 8.0 | **5.1** | CAUTION |
| 11 | IDEA-06: Probe-Critic Fine-Tuning | 6.0 | 3.3 | 6.8 | 5.0 | **5.0** | CAUTION |
| 12 | IDEA-12: Distilling to Closed Models | 6.0 | 3.3 | 5.4 | 5.0 | **4.7** | ABANDON |

**决策分布**: PROCEED 1 个 / CAUTION 10 个 / ABANDON 1 个

**GPT-5.4 独立排名**: 02 > 04 ≈ 09 ≈ 05 > 11 （与综合排名高度一致）

---

## Tier 1: PROCEED（综合 ≥ 7.0）

### Rank 1 — IDEA-02: Two Faithfulnesses, Not One | Composite 7.6

**核心命题**: 行为忠实性和激活忠实性测量的不是同一个潜在量。通过 2×3 intervention matrix 在受控条件下同时评估两类方法，证明 measurement misspecification。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (8.0)** | 概念最干净：显式 construct-validity 框架，与 arXiv:2602.11201 仅约 30% 重叠 | 需与 arXiv:2602.11201 明确差异化 |
| **审稿模拟 (6.7)** | R3 给 Accept——"重定义 faithfulness 的谈论方式"；R1/R2 均 Weak Accept | "重命名"vs"实质拆分"争议需在论文中正面回应 |
| **战略 (7.2)** | 持久性 9/10（基础度量问题），路线图 7/10（可延伸为统一框架） | 直接应用价值中等 |
| **可行性 (9.0)** | 低计算需求，4-6 人周，所有方法有开源实现 | 无重大风险 |

**为何排名第一**: 本批唯一的"高新颖性 + 高可行性 + 审稿人支持"组合。新颖性来自概念框架而非技术复杂度，因此不需要复杂实验基础设施。R3 的 Accept 说明 construct validity 视角有真正的理论突破潜力。

**关键推进动作**: (1) 覆盖 ≥3 个模型 + ≥3 类推理任务；(2) 正面回应"重命名 vs 实质拆分"争议；(3) 与 arXiv:2602.11201 做直接技术对比。

---

## Tier 2: PROCEED WITH CAUTION（综合 5.0-6.9）

### Rank 2 — IDEA-04: Faithfulness Is Not a Direction | Composite 6.7

**核心命题**: 忠实性由 answer-belief 和 narrative features 之间的稀疏交互编码，而非线性探针方向。使用 SAE feature circuits 验证。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (7.5)** | 核心假设"忠实性是关系型变量"是可被形式化的深层问题 | 若机制证据不扎实则新颖性降级 |
| **审稿模拟 (6.7)** | R3 给 Accept——"少数有机制深度的命题" | SAE 不稳定性和过度因果声称是核心风险 |
| **战略 (6.6)** | 持久性 8（表示结构是基础问题），路线图 7 | 应用前景中等 |
| **可行性 (6.0)** | 需 SAE 训练，8-10 人周 | SAE 调参成本，负面结果影响力有限 |

**关键推进动作**: 先用小规模实验验证线性 vs interaction 效果差距是否 >5%；至少两种 SAE 架构验证鲁棒性。

---

### Rank 3 — IDEA-05: Universal Faithfulness Subspace | Composite 6.7

**核心命题**: 忠实性探针能否跨推理域迁移？通过 leave-one-domain-out IRM/domain-adversarial 训练 + 配对 answer probe 对照。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (7.0)** | 稳健的中档题；配对 answer probe 对照设计消除噪声混淆 | 从 truthfulness 迁移到 faithfulness 的增量有限 |
| **审稿模拟 (6.0)** | 三位审稿人一致 Weak Accept——"扎实但不惊艳" | null result 需有说服力的解释 |
| **战略 (6.2)** | 直接指导探针部署策略 | 执行独特性偏低 (4/10) |
| **可行性 (8.0)** | 标准探针迁移实验，5-7 人周 | 无重大风险 |

**关键推进动作**: 准备好 null result 叙事；覆盖 ≥4 个推理域；给出理论预测而非仅实验观察。

---

### Rank 4 — IDEA-09: Where Does Unfaithfulness Enter? | Composite 6.6

**核心命题**: 不忠实 CoT 至少有两种起源（preplanned divergence vs decoder-stage confabulation），通过 layer-by-token divergence map 定位分裂首发点。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (6.8)** | 若能预测干预位置则新颖性够 | 从"图像学"到"机制诊断"需要因果跟进 |
| **审稿模拟 (6.0)** | 三位审稿人一致 Weak Accept——preplanned vs decoder-stage 区分有价值 | 需包含干预实验 |
| **战略 (6.8)** | 持久性 8（机制基础问题），路线图 7（定位→干预→分类学） | 精细仪器化但标准工具 |
| **可行性 (7.0)** | 6-8 人周，标准工具可用 | 跨模型推广性存疑 |

**关键推进动作**: 必须包含初步干预实验（干预 first-fork 点是否恢复忠实性）；覆盖 ≥2 个模型。

---

### Rank 5 — IDEA-11: Can Faithfulness Be Edited? | Composite 6.3

**核心命题**: 通过 steering hidden activations 改变 CoT 忠实性同时保持答案不变，证明忠实性是可控内部变量。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (6.8)** | answer-preserving faithfulness editing 是独特的因果检验设计 | activation steering 已有先例 |
| **审稿模拟 (6.0)** | R3 给 Accept——"最像可控潜变量检验"；R2 Weak Reject | faithfulness vs style disentanglement 是核心风险 |
| **战略 (7.4)** | **本批战略分最高**：持久性 9，路线图 8，独特性 7 | 迭代准备度低 (5/10) |
| **可行性 (5.0)** | 配对轨迹难找，steering 精细，10-12 人周 | 低维可控方向可能不存在 |

**关键推进动作**: 先解决配对轨迹获取瓶颈；加入行为忠实性测试作为独立验证。**高风险高回报——正负结果都有极高信息量。**

---

### Rank 6 — IDEA-08: Uncertainty Collapse Before Verbal Search | Composite 5.4

**核心命题**: 不忠实 CoT 表现为早期内部 entropy 坍塌，但文本仍模拟对替代方案的搜索。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (5.5)** | 从 top-1 stabilization 扩展到 full entropy trajectory | 与 early-commitment literature 重叠约 70% |
| **审稿模拟 (4.0)** | 三位审稿人均 Weak Reject——与 IDEA-07 概念重叠 | entropy trajectory vs top-1 的增量需证明 |
| **战略 (6.2)** | 不确定性轨迹分析有长期价值 | 与 IDEA-07 概念重叠 |
| **可行性 (7.0)** | 6-8 人周，工具链基本就绪 | 多候选 probe 需要校准 |

**建议**: 与 IDEA-07 合并——以 stabilization time 为简单信号，entropy trajectory 为丰富分析。

---

### Rank 7 — IDEA-10: FaithCoT-Probe: Activation-Level Benchmarking | Composite 5.2

**核心命题**: activation-aware 忠实性基准，以 intervention sensitivity 替代二元标签作为评估准则。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (3.5)** | 与 FaithCoT-Bench/REVEAL/C2-Faith 重叠约 85% | 新颖性是最大短板 |
| **审稿模拟 (5.3)** | 社区价值被认可，R3 偏低（缺理论贡献） | benchmark 论文在 ICML 难中稿 |
| **战略 (5.4)** | 持久性低（容易被超越） | 路线图窄 |
| **可行性 (7.0)** | 5-7 人周，标准流程 | benchmark 构建工程量中等 |

**建议**: 不建议独立投稿。作为 IDEA-02 的配套数据产出更有价值。

---

### Rank 8 — IDEA-07: Premature Commitment Predicts Reasoning Theater | Composite 5.2

**核心命题**: 隐藏状态中异常早期的 answer stabilization 预测 CoT 不忠实性（控制准确率和难度）。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (4.0)** | 与 Reasoning Theater 重叠约 80%，偏现象学 | 仅条件分析不构成 ICML 级贡献 |
| **审稿模拟 (3.3)** | 三位审稿人均 Reject/Weak Reject | 概念深度不够，可能是 epiphenomenon |
| **战略 (6.0)** | 迭代准备度最高 (9/10) | 路线图窄 (4/10) |
| **可行性 (9.0)** | 最低计算需求，3-5 人周 | 无技术风险 |

**建议**: 与 IDEA-08 合并；或作为 IDEA-02/IDEA-09 的辅助分析，不建议独立投稿。

---

### Rank 9 — IDEA-03: Which Step Was Theater? | Composite 5.2

**核心命题**: 通过匹配每步 implied answer update 与 activation patching 因果效应来标记步骤级忠实性。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (5.5)** | 步骤级诊断标签有复用价值 | 与 FRIT/Reasoning Theater 重叠约 70% |
| **审稿模拟 (3.7)** | step 切分噪声、patching artifact 是核心风险 | R3 认为偏 FRIT 诊断版本 |
| **战略 (6.4)** | 应用前景 8/10（步骤标签可复用） | 执行独特性中等 |
| **可行性 (6.0)** | 每步 patching 计算昂贵，7-9 人周 | 步骤分割主观性 |

**建议**: 需探索近似 patching 降低成本；强化与 FRIT 的差异化叙事。

---

### Rank 10 — IDEA-01: Belief-Statement Gap Probes | Composite 5.1

**核心命题**: 测量早期 answer-belief 激活与后续 step-support 信号的持续分歧来检测不忠实性。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (4.5)** | 与 "The Hypocrisy Gap" 重叠约 75% | 差异化是核心挑战 |
| **审稿模拟 (3.3)** | 三位审稿人均认为与已有工作区分不清 | probe confound 和难度混杂风险 |
| **战略 (6.2)** | 应用前景 8/10 | 执行独特性最低 (3/10) |
| **可行性 (8.0)** | 标准基础设施，6-8 人周 | 无技术风险 |

**建议**: 需正面对比 Hypocrisy Gap；若无法差异化，建议放弃或合并至 IDEA-07。

---

### Rank 11 — IDEA-06: Probe-Critic Fine-Tuning | Composite 5.0

**核心命题**: 冻结 belief probe 作为训练 critic，在微调期间惩罚与 probe 的分歧以提升忠实性。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (6.0)** | probe-as-critic 范式概念上有新意 | 与 FRIT 重叠约 65% |
| **审稿模拟 (3.3)** | Goodhart 风险被三位审稿人一致指出为致命问题 | probe gaming 和训练后 probe 失效 |
| **战略 (6.8)** | 持久性和路线图均高，应用前景 9/10 | 迭代准备度低 (4/10) |
| **可行性 (5.0)** | 自定义训练循环复杂，10-14 人周 | probe gaming 可能导致方法无效 |

**建议**: 必须先解决 Goodhart 问题（设计 probe-independent 验证）。高风险高回报，适合长期投入。

---

## Tier 3: ABANDON（综合 < 5.0）

### Rank 12 — IDEA-12: Distilling to Closed Models | Composite 4.7

**核心命题**: 将开源模型的 activation probe 分数蒸馏为闭源模型的黑盒行为 monitor。

| 模块 | 亮点 | 风险点 |
|------|------|--------|
| **新颖性 (6.0)** | 唯一针对闭源模型的 idea | 科学识别性太弱 |
| **审稿模拟 (3.3)** | surface-cue distillation 风险；平台政策变化风险 | R3 指出认识论根本问题 |
| **战略 (5.4)** | 应用前景 8/10（闭源检测是刚需） | 持久性低 (5/10)，依赖 API |
| **可行性 (5.0)** | API 受限，8-10 人周 | 跨模型蒸馏可能失败 |

**放弃理由**: 科学识别性不足——即使实验成功也无法证明蒸馏的是忠实性信号而非表面特征。平台风险叠加后投入产出比过低。

---

## 分维度排名

### 新颖性 Top 5
1. IDEA-02 (8.0) — construct-validity 框架
2. IDEA-04 (7.5) — "忠实性是关系型变量"
3. IDEA-05 (7.0) — 忠实性子空间泛化
4. IDEA-09 (6.8) — 不忠实性起源定位
5. IDEA-11 (6.8) — answer-preserving editing

### 审稿通过率 Top 5
1. IDEA-02 (6.7) — Meta: Accept
2. IDEA-04 (6.7) — Meta: Weak Accept
3. IDEA-05 (6.0) — Meta: Weak Accept
4. IDEA-09 (6.0) — Meta: Weak Accept
5. IDEA-11 (6.0) — Meta: Weak Accept

### 战略适配 Top 5
1. IDEA-11 (7.4) — 因果理解 + 安全应用
2. IDEA-02 (7.2) — 基础度量问题
3. IDEA-06 (6.8) — probe-as-critic 范式推广
4. IDEA-09 (6.8) — 机制基础问题
5. IDEA-04 (6.6) — 表示结构基础问题

### 可行性 Top 5
1. IDEA-02 (9.0) — 直接实验，低计算需求
2. IDEA-07 (9.0) — 最小工作量
3. IDEA-01 (8.0) — 标准探针基础设施
4. IDEA-05 (8.0) — 标准探针迁移
5. IDEA-08 (7.0) — 工具链基本就绪

---

## 合并与互补建议

| 合并组 | Ideas | 合并逻辑 | 预期提升 |
|--------|-------|----------|----------|
| A | IDEA-07 + IDEA-08 | 同为"内部-外部不匹配"——stabilization time (简单) + entropy trajectory (丰富) | 合并后新颖性和深度均提升 |
| B | IDEA-02 + IDEA-10 | 2-factor matrix 自然产出 activation-aware benchmark 数据 | IDEA-10 不必独立投稿 |
| C | IDEA-04 + IDEA-11 | SAE feature circuits (分析) + activation steering (干预) | 分析→干预的完整链条 |

---

## 后续步骤

### 立即行动
1. **运行 `/idea-refine` 对 IDEA-02** — 唯一达到 PROCEED 门槛的 idea，综合排名与 GPT-5.4 独立排名均为第一
2. **为 IDEA-04 和 IDEA-09 准备 backup plan** — 综合分 6.7 和 6.6，若 IDEA-02 在精炼中暴露根本问题，这两个是最佳替补

### 中期准备
3. **IDEA-11 可行性预研** — 战略分最高 (7.4)，R3 给 Accept，但可行性是瓶颈。投入 1-2 人周做配对轨迹获取的预实验
4. **合并 IDEA-07 + IDEA-08** — 独立投稿均有困难，合并后有望达到 ICML 门槛

### 清理
5. **放弃 IDEA-12** — 科学识别性 + 平台风险双重问题
6. **IDEA-01 差异化评估** — 若无法与 Hypocrisy Gap 明确区分，建议降级为辅助分析

---

*报告生成于 2026-03-18 | 审稿模拟: GPT-5.4 (xhigh reasoning) | 会议画像: venue-profiles/ICML.md*
