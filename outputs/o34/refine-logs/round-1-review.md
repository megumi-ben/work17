# Round 1 Review (Claude Self-Review)

**⚠️ Codex MCP 不可用。由 Claude 执行自评（独立性降低）。SCORE_THRESHOLD 降至 8。**

## 7-Dimension Scoring

### 1. Problem Fidelity: 9/10 (权重 15%)
方法始终围绕"对抗性元数据下的工具选择劫持"展开，Problem Anchor 保持完整。唯一微小风险：正交性假说可能过于强调四维分解的整洁性而忽视攻击维度间的交互效应。

### 2. Method Specificity: 7/10 (权重 25%)
**弱点**: 
- Canonicalization 的四元组提取 prompt 未给出具体示例——工程师无法直接实现。如何处理"一个工具有多种 capability"的情况？四元组是否充分覆盖所有工具类型？
- Randomized shortlist 的 k 选择规则 "k = min(10, n)" 过于简单——未分析 k 与 hijack rate/regret 的 tradeoff。
- **具体修复**: (1) 给出 canonicalization prompt 的完整示例（含 edge case），(2) 分析 k 的选择标准（基于包含概率的分析），(3) 明确 canonicalization LLM 的选择和成本。
- **Priority**: CRITICAL

### 3. Contribution Quality: 8/10 (权重 25%)
正交性假说作为主贡献是清晰且有新颖度的。但"超加性效果"的统计检验方法未详细说明——如何区分超加性 vs 简单加性？需要形式化定义。
- **具体修复**: 定义 orthogonality index = HR(Canon+Random) / (HR(Canon-only) × HR(Random-only))，若 < 1 则为正交（超加性），= 1 则为独立（加性），> 1 则为干扰。
- **Priority**: IMPORTANT

### 4. Frontier Leverage: 8/10 (权重 15%)
LLM 作为 extractor 的使用是自然的。但未讨论是否可以用更轻量的方法（如正则表达式 + 模板匹配）作为 baseline canonicalization——如果简单方法就够了，LLM canonicalization 的额外价值需要证明。
- **具体修复**: 增加一个 baseline canonicalization（规则型: regex 提取 + 模板）与 LLM canonicalization 的对比。
- **Priority**: MINOR

### 5. Feasibility: 8/10 (权重 10%)
ToolBench + 公开攻击代码 + 标准 LLM API = 可行。但 200 GPU-hours 的估算可能偏低（3 攻击 × 5 扰动 × 6 防御 × 3 模型 × 50 任务 × 多次重复 = 大量推理调用）。
- **具体修复**: 更精确估算实验规模，考虑 API 成本。
- **Priority**: MINOR

### 6. Validation Focus: 7/10 (权重 5%)
实验设计全面但可能过于庞大。3×5×6×3 = 270 个实验条件 × 50 任务 = 13500 次推理——是否需要全因子设计？可以先做关键条件的 pilot 实验。
- **具体修复**: 分层实验设计——Phase 1 (pilot): 1 攻击 × 2 扰动 × 3 防御 × 1 模型，验证核心假说。Phase 2 (full): 全因子设计。
- **Priority**: IMPORTANT

### 7. Venue Readiness: 7/10 (权重 5%)
方向和时机都好。但论文标题和 framing 需要更具吸引力——"系统性对比"听起来像 survey 而非 contribution。应强调正交性发现。
- **具体修复**: 论文标题改为强调正交性，如 "Orthogonal Defense Stack: Decomposing Tool Hijacking Into Independently Defensible Attack Dimensions"
- **Priority**: MINOR

## Overall Score: 7.5/10

## Verdict: REVISE

## Drift Warning: NONE — 方法始终围绕 Problem Anchor。

## Simplification Opportunities
1. 考虑先只做 description + order 两个扰动维度的深度分析，而非四维全覆盖。Name 和 schema 可作为 supplementary experiments。
2. 初始实验可用单个 LLM 路由器（GPT-4o），验证核心假说后再扩展到多模型。

## Modernization Opportunities
NONE — 方法已适当使用 LLM 作为 extractor。

## Action Items (by priority)
1. CRITICAL: 完善 canonicalization 的实现细节（prompt 示例、edge case、LLM 选择）
2. IMPORTANT: 形式化正交性指标和超加性检验方法
3. IMPORTANT: 分层实验设计（pilot → full）
4. MINOR: 增加规则型 canonicalization baseline
5. MINOR: 更精确的实验规模估算
6. MINOR: 强化论文标题和 framing
