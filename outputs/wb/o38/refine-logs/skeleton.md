# Skeleton: IDEA-08 Distributionally Robust Final-Layer Calibration

## Problem Anchor
- **根本问题**: 模型部署到新环境后分布变了，预测概率不再可靠，但不重训整个模型——只动最后一层让预测概率重新靠谱
- **必须解决的瓶颈**: 现有 post-hoc 校准方法（TS 及变体）在域偏移下严重退化，且无理论保证；无监督方法（UTS）是 ad-hoc 的，无法提供校准证书
- **非目标**: (1) 不追求提升准确率 (2) 不修改 backbone (3) 不需要目标域标注 (4) 不做全模型适配
- **约束**: 极低计算资源（CPU 或单卡 ≤24GB）、几小时出结果、理论密集适合 ICML、无大规模 API 调用
- **成功条件**: 在标准域偏移基准上，方法在无标注目标数据下的 ECE/NLL 优于 UTS 和标准 TS，且附带非空洞的校准证书（worst-case proper loss upper bound）

## State A → State B
- **State A**: 审稿人认为 post-hoc 校准在域偏移下要么需要目标域标注数据，要么依赖无理论保证的启发式方法（UTS）。DRO 在校准问题中从未被使用。
- **State B**: 审稿人理解到，围绕源域 predictor 构建后验模糊集并最小化最坏情形 proper loss，可以产生一个（1）凸的（2）无标注的（3）仅最后层的校准目标，且（4）附带显式校准证书——证书半径 ρ 可控制保守性-性能权衡。

## Skeleton Path
Step 1: 域偏移下标准 post-hoc 校准退化且缺乏保证（现状问题）
→ 若跳过：审稿人不理解为何需要新方法

Step 2: 将校准问题形式化为围绕源域 head 的 DRO 问题——ambiguity set 定义在 q(y|z) 上
→ 若跳过：formulation 无来源，审稿人不知道为什么要用 DRO

Step 3: 证明 strong duality，给出 dual 形式的闭式结构：margin regularizer + KL(head||source)
→ 若跳过：方法不可计算，无法实现

Step 4: 证明 dual 目标的凸性和唯一解，给出计算算法
→ 若跳过：无法确认方法可行性和计算效率

Step 5: 从 DRO 框架推导校准证书——radius ρ 下的 target proper loss upper bound
→ 若跳过：与 UTS 等方法的本质区别消失，论文降级为"又一个校准方法"
