# Research Proposal: HARMBENCH-Train — 训练时有害样本在线抑制的因子化 Benchmark 与诊断工具

## Problem Anchor
- **Bottom-line problem**: 缺少统一的可分解 benchmark 来系统评测在线有害样本抑制方法。现有方法在不同 harm 类型上以不同原因失败，但没有诊断工具来揭示差异化失败模式。
- **Must-solve bottleneck**: 无法公平对比不同在线抑制方法。缺少标准化有害样本类型学、可控数据生成器、统一评测协议。
- **Non-goals**: 不提出新抑制方法；不做 LLM 安全/红队评测；不做离线数据集质量评估。
- **Constraints**: 基于公开数据集；无需大规模计算；3-4 person-weeks 首版可用；目标 ICML。
- **Success condition**: (1) 显著重排现有方法排名；(2) 揭示 ≥2 个隐藏失败模式；(3) 社区低门槛复用。

## Skeleton
- State A: 在线抑制方法可用标准噪声标签实验评测，排名大致稳定
- State B: (1) 有害样本含 ≥5 种不同类型；(2) 排名在不同类型下剧烈翻转；(3) 需因子化 benchmark 诊断能力谱
- Path: 类型异质性论证 → 现有评测不足 → 因子化生成器 → 统一协议 → 实证翻转

## Technical Gap

当前文献中在线有害样本抑制方法的评测几乎全部限于两种设置：(1) symmetric/asymmetric label noise on CIFAR-10/100；(2) 少量 web-noise 数据集如 Clothing1M/WebVision。这导致三个严重问题：

1. **评测范围偏狭**: 标签噪声只是有害样本的一种类型。分布偏移样本、冗余但误导性重复样本、弱对抗/投毒样本、以及 batch 内交互产生的"组合有害"样本均未被覆盖。
2. **因子不可分解**: 现有评测中，harm type、severity、出现时机（训练早期 vs 晚期）、阶段翻转（样本在训练中从有害变为有益）等维度被混在一起，无法诊断方法失败的根因。
3. **指标不统一**: 不同论文使用不同的精度指标、不同的训练 epoch 数、不同的 baseline 配置，缺乏可比较的评测协议。

**为什么更大的数据集不能解决问题**: WebVision/Clothing1M 包含真实噪声但不可控、不可分解——研究者无法知道哪些样本因何种原因有害。

## Method Thesis
- **One-sentence thesis**: HARMBENCH-Train 通过因子化数据生成器和统一评测协议，首次系统揭示在线有害样本抑制方法在不同 harm 类型下的差异化失败模式和排名翻转现象。
- **Why smallest adequate intervention**: 不需要新方法——缺的是诊断基础设施。因子化生成器 + 统一协议就是最小充分干预。
- **Why timely**: 随着 LLM 预训练数据质量研究爆发增长（2024-2026），在线数据选择方法快速涌现但缺乏公平对比平台。

## Contribution Focus
- **Dominant contribution**: 训练时有害样本的因子化类型学 + 可控数据生成器 + 统一评测协议
- **Supporting contribution**: 在 benchmark 上的首批系统实验结果，揭示现有方法的隐藏失败模式
- **Explicit non-contributions**: 不提出新的抑制方法；不做理论分析；不处理推理阶段安全

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 标准训练 pipeline（ResNet-18/50, ViT-S, BERT-base）; 公开数据集（CIFAR-10/100, TinyImageNet, SST-2/AG News）
- **New components**: (1) 有害样本类型学定义；(2) 因子化数据生成器（一套 Python API）；(3) 统一评测协议
- **Intentionally excluded**: 新的抑制方法；大规模预训练实验；多模态数据

### System Overview

```
Clean Dataset → HarmGenerator(type, severity, timing, phase_flip, interaction) → Corrupted Dataset
                                                                                      ↓
                                                                              Standard Trainer + [Method Under Test]
                                                                                      ↓
                                                                              Unified Evaluation Protocol
                                                                                      ↓
                                                                              Factored Performance Report
```

### Core Mechanism: 有害样本类型学与因子化数据生成器

#### 5 种有害样本类型（Harm Taxonomy）

| 类型 | 定义 | 生成方式 | 为什么不同于标签噪声 |
|------|------|----------|---------------------|
| H1: Intrinsic Noise | 标签错误或特征损坏 | Label flip (sym/asym); Gaussian blur; occlusion | 经典设置的扩展 |
| H2: Distribution Shift | 来自不同分布的样本混入训练集 | 从相关但不同的数据集采样注入 | 样本本身"正确"但不属于目标分布 |
| H3: Misleading Redundancy | 冗余样本偏向特定模式，导致 shortcut learning | 复制特定子集并微扰；注入 spurious correlation | 每个样本单独看无害，但集体产生偏差 |
| H4: Weak Poisoning | 弱对抗扰动，不足以改变标签但足以影响学习 | 小幅 adversarial perturbation; backdoor trigger | 有对抗性结构但程度弱 |
| H5: Interaction-Induced Harm | 单独无害但在 batch 内组合时有害 | 构造特定 batch 组合使梯度对冲 | 有害性依赖于其他样本存在 |

#### 因子化维度

| 维度 | 取值 | 说明 |
|------|------|------|
| harm_type | H1-H5 | 5 种类型，可单独或组合 |
| severity | low (5%) / medium (15%) / high (30%) | 有害样本占比 |
| timing | early (前 1/3) / uniform / late (后 1/3) | 有害样本注入时机 |
| phase_flip | off / on | 开启时样本在训练中途从有害翻转为有益（或反向） |
| batch_interaction | off / on | 开启时构造特定 batch 组合 |

**API 设计**:
```python
generator = HarmGenerator(
    base_dataset="cifar10",
    harm_type="H2",
    severity=0.15,
    timing="late",
    phase_flip=True,
    batch_interaction=False,
    seed=42
)
train_loader = generator.get_dataloader(batch_size=128)
```

#### 统一评测协议

**4 个标准化指标**:
1. **Final Accuracy** (FA): 训练结束后在干净测试集上的准确率
2. **Wall-Clock Efficiency** (WCE): 达到 baseline FA 的 90% 所需的 wall-clock 时间（归一化为无抑制 baseline 的比率）
3. **False Suppression Rate** (FSR): 被抑制但实际无害的样本比例（需要 ground truth harm label）
4. **Phase Recovery** (PR): 当 phase_flip=on 时，方法能否在翻转后恢复利用原先有害现在有益的样本（翻转后 10 epoch 内精度恢复程度）

**评测流程**:
- 每个 (harm_type × severity × timing × phase_flip × interaction) 组合跑 3 seeds
- 所有方法使用相同超参搜索预算（N=20 random search）
- 报告 mean ± std

### Baseline 方法套件

| 方法 | 类别 | 来源 |
|------|------|------|
| No Suppression | baseline | — |
| Random Drop (matched rate) | baseline | — |
| EL2N Score Pruning | 静态修剪 | Paul et al., NeurIPS 2021 |
| Loss-Based Reweighting | 在线重加权 | Sow et al., 2025 |
| Learning to Reweight | 元学习重加权 | Ren et al., ICML 2018 |
| OGA | 梯度异常检测 | Chhabra et al., ICML 2025 |
| Co-teaching | 噪声标签专用 | Han et al., NeurIPS 2018 |

### Failure Modes and Diagnostics
- **Realism gap**: 合成损害可能不够像真实训练病灶 → 用 Clothing1M 做交叉验证校准
- **Taxonomy rigidity**: 5 类可能不够或不恰当 → 设计为可扩展 API，用户可添加自定义 harm type
- **Benchmark overfitting**: 方法可能针对 benchmark 调参 → 隐藏 held-out harm 组合作为 surprise test set

### Novelty and Elegance Argument
- **与 HarmBench 的区别**: HarmBench 面向推理阶段 LLM 安全（jailbreak/red-teaming），HARMBENCH-Train 面向训练阶段数据质量
- **与 AGT 的区别**: AGT 是认证框架（证明训练过程对数据扰动鲁棒），不是评测 benchmark
- **核心新颖性**: 首个系统化的训练时有害样本在线抑制 benchmark，具有因子化类型学和可控生成器

## Evaluation Sketch
- **验证方式**: 在 benchmark 上运行 7 个 baseline 方法 × 主要因子组合，展示排名翻转现象
- **关键指标**: 方法排名在不同因子组合下的 Kendall's τ 相关系数（τ < 0.5 即为显著翻转）
- **成功标志**: 至少 2 对方法在不同 harm type 下排名完全反转
- **失败标志**: 所有因子组合下排名一致 → 说明现有评测已足够（强负结果，同样可发表）

## Resource Estimate
- Scale: SMALL-MEDIUM (3-4 person-weeks)
- Compute: LOW-MEDIUM (单 GPU 即可跑大部分实验，多 GPU 加速)
- Data: Available (公开数据集)
