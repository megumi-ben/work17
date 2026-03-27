# Skeleton: Debiased Swiss Tournaments for LLM Evaluation

## State A (审稿人当前认知)
审稿人知道：(1) LLM judge 有位置偏差和非传递性（P01, P03）；(2) Chatbot Arena 用随机配对+BT 聚合（P04）；(3) 极小极大排序理论在无偏 WST 模型下已成熟（P11, P12）；(4) Swiss 赛制在体育竞赛中效率最高（P16）。审稿人不知道：(a) Swiss 赛制在有偏 LLM judge 下是否仍然有效；(b) 位置交换去偏在极小极大意义下是否最优；(c) 赛制设计与 LLM 评测之间的理论连接。

## State B (审稿人读完后应获得的认知)
审稿人相信：(1) Swiss 赛制在 LLM pairwise 评测中比随机配对效率高 2-3×，但 Swiss 的 "强强配对" 规则会放大位置偏差；(2) Debiased Copeland（位置交换+Copeland 聚合）在有偏情形下恢复无偏极小极大速率，仅付出 2× 常数代价，且该代价不可避免；(3) Debiased-Swiss（Swiss 配对 + 选择性位置交换 + Copeland 聚合）同时获得 Swiss 的效率和去偏的理论保障，是固定预算下近最优的赛制。

## Skeleton Path
Step 1: 形式化 LLM judge 噪声模型（BTL + 位置偏差 δ + 非传递扰动 E）
→ 不可跳过：没有形式化模型，后续理论和实验都缺乏精确语言

Step 2: 证明位置偏差使标准 Copeland 极小极大误差退化 Θ(δ²n)
→ 不可跳过：这建立了 "不去偏的代价"，是 Debiased Copeland 的动机

Step 3: 证明 Debiased Copeland（位置交换 + Copeland）恢复无偏速率，2× 代价不可避免
→ 不可跳过：这是核心理论贡献，为广泛使用的位置交换启发式提供极小极大保障

Step 4: 分析不同赛制（random/round-robin/Swiss/knockout）在有偏+非传递模型下的排序恢复效率
→ 不可跳过：这将理论框架落地到实际赛制选择问题

Step 5: 提出 Debiased-Swiss 并通过仿真+真实 LLM judge 实验验证
→ 不可跳过：这是方法论贡献和实验验证
