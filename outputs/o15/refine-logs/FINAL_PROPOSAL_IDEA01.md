# Research Proposal: Permutation Orbit Topology of In-Context Learning

## Problem Anchor
- **底线问题**: 缺乏表示结构层面的工具来解释和预测ICL的逐查询排序敏感性。位置偏差理论和隐状态几何是平行线，尚未交叉。
- **必须解决**: 排列轨道的形状（拓扑结构）是否携带超越简单几何展布的敏感性信息？
- **非目标**: 不提出去偏方法（ONP负责）；不改架构。
- **成功条件**: 拓扑特征在几何baseline之上提供显著的增量解释R²（p<0.01）；或干净的阴性结果证明拓扑可还原为几何。

## 单一贡献
**Permutation Orbit Topology**: 一个诊断框架——计算ICL中per-(S,q)隐状态排列轨道的persistent homology，展示拓扑作为解释性诊断工具在预测逐查询排序敏感性方面超越几何展布指标。首次将TDA应用于ICL排序敏感性分析。

## 方法

### 排列轨道（per query）
对固定(S, q)，采样N=50随机排列：
  O(S, q, l) = {h^(l)(π(S), q) : π ∈ Π_N} ⊂ R^d
隐状态: answer-position token在层l的hidden state。

### 敏感性目标（per query，同级别）
σ(S, q) = 正确标签logit margin在N个排列中的标准差

### 拓扑特征（per orbit）
PCA降至d'=50维后，Vietoris-Rips persistent homology (Ripser):
- **H_1 total persistence** (主): 1-cycle总持续时间 → 非收缩性度量
- **Persistence entropy** (主): 归一化bar长度的Shannon熵 → 拓扑复杂度
- **H_0 total persistence** (辅): 连通分量度量

### 几何Baselines（待超越）
- Variance: 轨道点协方差的trace
- Diameter: 最大pairwise距离
- Spectral gap: σ_1/σ_2
- 近似凸包体积

### 主分析: 增量预测
1. 对每个(S,q)计算几何+拓扑特征
2. Ridge回归: σ(S,q) ~ 几何特征 → R²_geo
3. Ridge回归: σ(S,q) ~ 几何+拓扑特征 → R²_geo+topo
4. 增量R² = R²_geo+topo - R²_geo
5. **6-fold分组交叉验证（按demo集S分组）**——30个demo集分6折，每折5个demo集，确保同一S的query不跨train/test
6. 置换检验（1000次shuffle）检验增量R²显著性

### 零假设控制
- **协方差匹配高斯云**: 替换每个轨道为同协方差的高斯点云 → 拓扑特征应不预测敏感性
- **标签洗牌替代轨道**: 打乱demo标签 → PH特征应改变
- **收敛检查**: N=20,30,50,100验证PH稳定性
- **PCA维度鲁棒性**: d'=20,30,50

### 层分析（次要）
在4个层深度（25%, 50%, 75%, 100%）重复主分析。预期：拓扑在后层（alignment层）最具预测力。

### 评估
- 模型: LLaMA-3-8B (主), Pythia-6.9B (辅)
- 任务: SST-2, AGNews, TREC
- Per task: 30 demo集 × 20 query = 600 (S,q) 对, 50排列/对
- 总计: ~30,000次前向传播/task/model（单A100约8小时）
- 成功: 增量R² > 0.05, p<0.01
- 失败: 增量R² ≈ 0 → 拓扑可还原为几何（可发表的阴性结果）

### 新颖性
- 首次将persistent homology应用于ICL排序敏感性
- 新研究对象: permutation orbit作为激活空间中的点云
- vs Hidden Holes 2024: 训练轨迹 → 推理时排列轨道
- vs Yang 2025: 线性几何(separability/alignment) → 非线性拓扑(holes, fragmentation)

## 资源估计
- 规模: MEDIUM (4-5人周)
- 算力: MEDIUM (单A100, ~1天/model/task)
- 数据: 全部公开

## 声明说明
- 本框架是**诊断/解释性工具**，非廉价的事前预测器（需要构建轨道）
- 价值在于揭示几何指标遗漏的表示结构信息
- 正/负结果均有发表价值
