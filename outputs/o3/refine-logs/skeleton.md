# Skeleton: When Entropy Minimization Must Miscalibrate

## Problem Anchor

- **底层问题**: 熵最小化是 TTA 的主流自监督目标，但它本质上鼓励过度自信——这与校准（置信度应匹配真实准确率）的目标根本矛盾。当前缺乏理论分析来量化这种矛盾。
- **必须解决的瓶颈**: 缺少一个形式化结果证明"在什么条件下，任何单调的熵下降必然恶化校准"——即不可能定理或相变边界。
- **非目标**: (1) 不是设计新的 TTA 损失函数（那是 corollary）；(2) 不是做 benchmark 比较；(3) 不是证明 entropy min 对 accuracy 的影响（Entropy Enigma 已做）。
- **约束**: 单 GPU 即可做实验验证；目标会议 ICML；理论结果需在合理假设下成立。
- **成功条件**: 给出一个 theorem，量化"不可约数据不确定性"阈值 τ，使得当 Bayes 最优分类器的条件熵 > τ 时，任何基于熵最小化的 TTA 更新必然增加校准误差（以 proper scoring rule 衡量）。实验在 synthetic + ImageNet-C 上验证 phase boundary。

## Skeleton

**State A**: 审稿人知道 entropy minimization 在 TTA 中有效但不稳定（SAR/EATA 已知），也知道过度自信是个问题（CETA/EATA-C 启发式修补）。但审稿人认为这是一个**工程问题**——选好损失/正则化就行。

**State B**: 审稿人理解这是一个**根本性理论限制**——在数据固有模糊区域，熵最小化与校准在数学上不兼容。这不是调参能解决的。作为 corollary，任何 TTA 方法如果以任何形式最小化熵，都需要一个校准安全阀。

**Skeleton Path**:
1. **Step 1: 分解熵梯度** — 证明 entropy loss 对模型参数的梯度可以分解为两个正交项：(a) 将概率质量向正确类别移动的"分辨项" (b) 在任何方向上压缩概率分布的"收缩项"。→ 若省略则读者不理解为什么低熵≠高校准。
2. **Step 2: 量化收缩项与校准的关系** — 在 proper scoring rule 框架下，证明收缩项在 Bayes 后验已经足够集中时改善校准，但在 Bayes 后验模糊（条件熵高于阈值 τ）时恶化校准。→ 若省略则读者无法区分"何时有害何时无害"。
3. **Step 3: 相变定理** — 给出精确的相变边界 τ 的表达式（依赖于类间重叠度和模型容量），并证明这是 tight bound。→ 若省略则结论停留在定性层面，无 ICML 级理论贡献。
4. **Step 4: 实验验证** — 在可控 synthetic（overlap 可调的 Gaussian mixture）和 ImageNet-C（corruption severity 对应不同重叠度）上验证 phase boundary，展示理论与实验的对齐。→ 若省略则 Reviewer 2 (实验主义者) 不信。
5. **Step 5: 可操作推论** — 从定理直接导出一个实用 stop-rule 或 safe-zone monitor：当在线估计的模型置信度分布特征超过阈值时停止适应。→ 若省略则 Reviewer 1 (应用者) 认为"只是理论，没用"。
