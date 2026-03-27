# Skeleton: SymmetryAudit

## State A (审稿人当前信念)
LLM-as-a-Judge 存在多种已知偏置（位置、冗长、自我偏好等），但检测它们需要针对每种偏置设计独立的 attack-detect 探针（如 CALM 的 12 种独立测试），计算成本高且无法发现未定义的偏置。审稿人认为这是一个工程问题，而非统计理论问题。

## State B (审稿人读后应信)
存在一个统一的数学框架——基于可交换性检验——可以用一次 omnibus test 同时检测多种 judge 偏置。该框架具有有限样本 validity，power 可控，且计算成本与单类偏置检测相当。这不仅是工具改进，更是将 judge bias 审计从工程实践提升为统计推断问题的范式转变。

## Skeleton Path
Step 1: Judge 偏置可以被统一建模为对 nuisance transformations 的可交换性违反（为什么这是自然的形式化）
→ Step 2: 构造 per-item transformation orbit 将多种变换组织为代数结构（技术核心）
→ Step 3: Studentized within-orbit discrepancy + max-T permutation test 提供有限样本 omnibus 检验（统计保证）
→ Step 4: 合成偏置注入实验证明 power/FWER/calibration 满足实用需求（实验验证）
→ Step 5: 在真实 leaderboard 上发现之前未报告的偏置模式（实用价值展示）

### 为什么每一步不可跳过
- Step 1 缺失：读者不理解为什么可交换性是正确的形式化，会认为是"把统计方法套到新问题上"
- Step 2 缺失：读者不知道如何将不同偏置统一在同一数学对象下
- Step 3 缺失：读者无法相信 omnibus test 的 validity 和 power
- Step 4 缺失：读者无法判断方法在实践中是否有用
- Step 5 缺失：读者看不到超越 CALM/BiasScope 的实际价值
