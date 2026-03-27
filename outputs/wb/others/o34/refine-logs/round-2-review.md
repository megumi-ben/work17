# Round 2 Review (Claude Self-Review)

**⚠️ 自评模式。SCORE_THRESHOLD = 8。**

## 对比 Round 1 的改进
- Canonicalization 现在有完整的 prompt、edge case handling、fallback 机制 ✓
- 正交性假说已形式化为 OI 指标 + bootstrap 检验 ✓
- 分层实验设计 (pilot → full) ✓
- 增加了 canonicalization variants 用于 ablation ✓
- k 选择分析更充分 ✓

## 7-Dimension Scoring

### 1. Problem Fidelity: 9/10
方法紧扣 Problem Anchor。无 drift。

### 2. Method Specificity: 8/10 (↑ from 7)
Canonicalization prompt 和 edge case 处理大幅改善。OI 定义明确。
**残留弱点**: 对抗性攻击代码的"忠实复现"策略未说明——是使用原作者开源代码还是自行实现？不同实现可能导致攻击强度差异。
- **Fix**: 明确攻击来源（如 "使用 ToolHijacker 原作者代码，commit hash: xxx"），或说明 re-implementation 的验证策略（复现原论文 Table 1 结果在 5% 误差内）。
- **Priority**: IMPORTANT

### 3. Contribution Quality: 9/10 (↑ from 8)
OI 形式化是关键改善。正交性假说现在是可检验的科学假说（OI > 1 vs ≤ 1），正/负结果都有明确的科学价值。贡献边界清晰：不做理论保证，不做新攻击。

### 4. Frontier Leverage: 8/10
LLM 作为 extractor 的使用合理。C_rule baseline 的加入使得 LLM 的额外价值可被量化。

### 5. Feasibility: 8/10
实验估算更精确。$500 API 成本在合理范围内。
**残留弱点**: 50 个目标任务的选择标准未说明——如何确保任务覆盖不同难度和工具类型？
- **Priority**: MINOR

### 6. Validation Focus: 8/10 (↑ from 7)
分层设计 (pilot → full) 大幅改善。但 pilot 只用 1 个攻击可能不够——AMA 可能不代表所有攻击类型的行为。
- **Fix**: Pilot 用 2 个攻击（AMA + ToolTweak）以覆盖黑盒和迭代攻击。
- **Priority**: MINOR

### 7. Venue Readiness: 8/10 (↑ from 7)
标题改进（"Orthogonal Defense Decomposition"）更强调贡献。Framing 从"系统性对比"变为"攻击空间分解"——更有 ICML 的 insight 感。

## Overall Score: 8.4/10

## Verdict: READY ✓

达到 SCORE_THRESHOLD (8) 且无 drift。方法具体、贡献聚焦、实验设计分层合理。

## Drift Warning: NONE

## Simplification Opportunities: NONE — 方法已足够精简（两个顺序预处理步骤）

## Modernization Opportunities: NONE — LLM extractor 使用已合理

## Remaining Minor Items
1. 明确攻击代码来源和复现验证策略
2. 说明目标任务选择标准
3. Pilot 增加到 2 个攻击
