# Research Proposal: Decision-Conformal Leaderboards — Finite-Sample Promotion Certificates for LLM-as-a-Judge Rankings

## Problem Anchor
- **核心问题**: 基于 LLM-as-a-Judge 的排行榜在做 top-k 晋级决策时缺乏统计安全保证——错误晋升概率不受控。
- **必须解决的瓶颈**: 现有 score-level conformal prediction 仅提供 marginal per-score coverage，在异质 judge 环境下无法保证 leaderboard 决策安全。
- **非目标**: 不提出新 judge、不是通用 CP 理论、不是偏差缓解。
- **约束**: 单 GPU、不训练模型、公开数据、ICML。
- **成功条件**: (a) Impossibility theorem; (b) Wrong-promotion rate ≤ α; (c) Certificate width < 0.3N。

## Skeleton
- **State A**: 审稿人认为 score-level conformal 足以保障排行榜可靠性
- **State B**: 审稿人认识到 score-level CP 在异质 judge 下不够，decision-level certification 是必要且充分的
- **Path**: Negative result → 问题转化 → 方法 → 理论保证 → 实验

## Technical Gap

Sheng et al. (EMNLP 2025) 为 LLM judge 单条评分构建 conformal 预测区间，保证 marginal coverage。但排行榜的 top-k 决策依赖所有评分的联合分布。当 judge 有不同的 severity 和 discrimination 时，marginal coverage 可以在某些 judge-item 子群上灾难性失配，导致系统性错误晋升。

Naive 修补不够: (1) 扩大 score interval → 所有排名不可区分; (2) Bonferroni → 过于保守; (3) Judge-aware BTL → 无 finite-sample decision risk control。

## Method Thesis
通过在 top-k boundary pairs 的 item-level margins 上做 conformal risk control，为 LLM judge 排行榜的晋级决策提供 finite-sample certificates，无需修改 judge 或训练新模型。

## Contribution Focus
- **主导贡献**: Boundary-Conformal Risk Control (B-CRC) — 三路分割 + boundary margin certification
- **支撑贡献**: Impossibility lemma — score-level marginal CP 在异质 judge 下的 sharp error floor
- **非贡献**: IRT 建模（仅 ablation）、全局 rank interval（extension）

## 方法

### 数据协议：三路分割
T 个 test items → I_rank (排名估计 + boundary 识别) ∪ I_cal (校准) ∪ I_test (评估)。
所有分割不相交。典型比例: 20%-40%-40%。

### Step 1: 排名估计 (在 I_rank 上)
对每个模型 i: μ̂_i = (1/|I_rank|) Σ_{t∈I_rank} s̄(i,t)，其中 s̄(i,t) = (1/M) Σ_m S[i,m,t]。

### Step 2: Boundary Set 识别 (在 I_rank 上)
B = {(i,j): i ∈ top-k(μ̂), j ∉ top-k(μ̂)}。
Safe-screening lemma: 移除 gap > δ_safe 的 pair（不可能被翻转）。

### Step 3: Boundary Margin Estimation (I_rank 提供中心估计)
对每个 (i,j) ∈ B:
- 在 I_rank 上估计 margin 中心: Δ̂_rank(i,j) = (1/|I_rank|) Σ_{t∈I_rank} [s̄(i,t) - s̄(j,t)]

### Step 4: Conformal Certification (在 I_cal 上)
对每个 (i,j) ∈ B:
- 计算 per-item margins: d_t(i,j) = s̄(i,t) - s̄(j,t)，t ∈ I_cal
- 使用 I_rank 的中心估计 Δ̂_rank 和 I_cal 的残差进行校准
- 计算 conformal band: V(i,j) = 适当分位数
- **Certification rule**: CERTIFIED(i≻j) 当且仅当 margin 的 one-sided lower confidence bound > 0

### Step 5: Top-k Certificate
- 若 ∀(i,j) ∈ B: CERTIFIED(i≻j) → "Top-k promotion safe at level α"
- 若 ∃ UNCERTAIN pairs → 选择性认证：报告哪些 promotion 可靠、哪些需额外评测

### 定理

**Theorem 1 (Guarantee)**: 在 item exchangeability 下，B-CRC 的三路分割保证:
P(wrong promotion in top-k) ≤ α + |B|/(|I_cal|+1)

**Theorem 2 (Impossibility)**: 在双 judge 异质模型下（severity 差异 Δα），score-level marginal CP 允许 promotion error ≥ min(1, Δα/(4σ))，与样本量无关。B-CRC 将此控制到 ≤ α，因为它直接校准聚合后的 decision margin。

### 为什么 B-CRC 在 score-CP 失败处成功
Score-CP 校准 per-score residuals——这些残差是 judge-specific 的，看不到决定哪个模型胜出的 cross-judge 相关结构。B-CRC 直接校准聚合 margin d_t(i,j)。Judge 异质性被吸收到 d_t 的变异性中，conformal 校准原生处理这种变异性，无需建模异质性本身。

### 选择性认证（部署模式）
Foundation-model 时代的自然部署模式: 统计证据充分时认证 promotion、不确定时标记为需要人类审核或额外评测轮次。

## 评估方案
1. **合成实验** (Theorem 2 验证): 双 judge 模型，变化 Δα，展示 score-CP error floor vs B-CRC control
2. **Chatbot Arena**: 多 judge (GPT-4, Claude, Llama-3)，trusted reference = human preference votes，比较 wrong-promotion rate @ α ∈ {0.05, 0.10, 0.20}
3. **Sensitivity**: certificate coverage vs α, |I_cal|, |B|, split ratio 的 tradeoff 曲线

## 资源估计
- 规模: MEDIUM (5-8 person-weeks)
- 计算: LOW (单 GPU，纯推理时校准)
- 数据: Available (Chatbot Arena, JudgeBench)

## 待精炼的技术细节
1. **Certification predicate 的精确形式**: 当前版本中 certification rule 需进一步对齐到 mean margin 的 one-sided bound（Round 3 审稿人指出的关键问题）。候选方案：(a) 使用 conformal 框架下的 one-sided lower confidence bound; (b) 对比纯 concentration inequality 的优劣并给出 conformal 框架的独特优势论证。
2. **I_rank 与 I_cal 之间的信息传递**: 中心估计在 I_rank、校准在 I_cal——需确保两阶段之间的独立性严格成立。
3. **δ_safe 的理论保证**: Safe-screening lemma 的精确条件和失效概率需要完整证明。
