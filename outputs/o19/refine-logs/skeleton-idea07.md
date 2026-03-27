# Skeleton: Bias-Robust Leaderboards via Conformal Rank Intervals

## State A
审稿人认为 LLM leaderboard 上的排名差距是有意义的——如果模型 A 的 win rate 比模型 B 高 2%，A 就"更好"。审稿人知道 judge bias 存在，但认为这主要是噪声问题，可以通过更多数据或更好的 judge 解决。

## State B
审稿人认识到许多 leaderboard rank gaps 在 judge bias 下是不可识别的——交换答案顺序、匿名化模型名称等 presentation perturbations 可以翻转排名。通过构建 bias-robust conformal rank intervals，可以量化哪些排名差距是真实的、哪些只是 judge bias 的 artifact。

## Skeleton Path
Step 1: Leaderboard 排名受 presentation perturbations 影响的实证证据 → Step 2: 将 transformation residuals 作为 conformal calibration distribution 的理论合理性 → Step 3: Split-conformal rank interval 的构造和 coverage 保证 → Step 4: 在真实 leaderboard 上展示排名区间大幅重叠
