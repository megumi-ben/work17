# Refinement Report

**Problem**: 对抗性元数据下的工具选择劫持缺乏有效运行时防御
**Initial Approach**: 三种路由机制（raw/canon/canon+random）的系统性对比
**Date**: 2026-03-20
**Rounds**: 2 / 3 (MAX_ROUNDS)
**Final Score**: 8.4 / 10
**Final Verdict**: READY

## Problem Anchor
- **Bottom-line problem**: LLM 工具路由在对抗性元数据扰动下极度脆弱（ASR 80-97%），缺乏有效运行时防御。
- **Must-solve bottleneck**: 现有防御（paraphrasing/perplexity filtering）对自适应攻击脆弱，MindGuard 只是被动检测。
- **Non-goals**: 不做协议层防御，不做模型微调，不做多轮安全。
- **Constraints**: 单 GPU，公开数据/代码，8 周，目标 ICML。
- **Success condition**: 组合防御 HR < 10%（raw > 80%），TR 增幅 < 15%。

## Skeleton
State A → State B via 5 steps:
1. 四维攻击结构 → 2. 现有防御维度盲区 → 3. Canonicalization 信息提取机制 → 4. Randomization 概率稀释机制 → 5. 正交性假说实验验证

## Output Files
- Review summary: `refine-logs/REVIEW_SUMMARY.md`
- Final proposal: `refine-logs/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/skeleton.md`

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 9                | 7                  | 8                    | 8                 | 8           | 7                | 7               | 7.5     | REVISE  |
| 2     | 9                | 8                  | 9                    | 8                 | 8           | 8                | 8               | 8.4     | READY   |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues Targeted | What Was Changed | Result |
|-------|-------------------------|-----------------------|------------------|--------|
| 1 | Method specificity 不足; 正交性缺形式化 | (1) Canonicalization 实现细节 (2) OI 定义+检验 | 完整 prompt、edge case、fallback; OI 公式+bootstrap | ✓ 解决 |

## Method Evolution Highlights
1. **最重要的具体化**: Canonicalization prompt 从 high-level 描述变为可复制的完整 prompt + JSON schema 约束
2. **最重要的形式化**: Orthogonality Index (OI) 定义，将"超加性"从直觉转变为可检验假说
3. **最重要的实验设计改进**: 分层设计（pilot → full），避免前期过度投入

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | "增加规则型 baseline" | 同意——增加 C_rule 作为 canonicalization ablation | 采纳 |
| 1 | "考虑只做 2 个扰动维度" | 拒绝——4 维全覆盖是正交性分析的前提 | 拒绝 |

## Remaining Weaknesses
1. 攻击代码来源和复现验证策略需在实验中明确
2. 目标任务选择标准需说明
3. 自适应攻击（在 canonicalized 空间内优化）是已知限制，需量化其额外难度但不在本文完全解决

## Next Steps
- Verdict: READY — 提案已达 venue-ready 标准
- 下一步: 进行实验实施，首先执行 pilot 实验验证核心假说
