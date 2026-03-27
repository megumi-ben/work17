# Skeleton: Nullspace Projection Against Order Nuisance

## State A（审稿人当前认知）
审稿人知道ICL有严重的顺序敏感性问题（Lu 2022），知道因果掩码导致位置偏差（Wu 2025, P06 2026），知道ICL隐状态有separability→alignment两阶段演化（Yang 2025）。他们也知道现有去偏方法要么在输出层操作（Batch Cal.）要么需要微调（Xiang 2024）或架构修改（InvICL）。但他们**不知道**：(1) 排列变化具体破坏的是哪个阶段；(2) 排列引起的偏差是否具有可分离的低秩结构；(3) 是否可以在表示空间直接干预而免训练。

## State B（审稿人读完后的认知）
审稿人相信：(1) alignment（后层标签对齐）比separability（早层任务子空间）对排列显著更敏感——这解释了为什么输出层校准效果有限；(2) 排列引起的alignment偏移可以通过少量swap差异估计为低秩nuisance subspace，且该子空间与稳定的task subspace近乎正交；(3) 在TL-heavy层做零空间投影可以免训练地消除排列偏差，效果优于输出层校准方法。

## Skeleton Path
Step 1: 排列变化差异化地影响ICL两阶段 → Step 2: Alignment阶段是主要受害者 → Step 3: Alignment偏移有低秩结构 → Step 4: Nuisance与task子空间正交 → Step 5: 零空间投影免训练去偏

### 各步不可跳过性
- Step 1 缺失 → 审稿人不知为何不直接做输出校准（无动机）
- Step 2 缺失 → 干预位置（后层TL头）没有理论依据
- Step 3 缺失 → 无法证明少量swap足以估计偏差方向
- Step 4 缺失 → 投影会破坏任务信号的恐惧无法消除
- Step 5 缺失 → 无具体方法和实验验证
