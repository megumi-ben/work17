# Skeleton: IDEA-04

## State A (审稿人当前认知)
审稿人知道 LLM 工具选择可被对抗性元数据劫持（ToolHijacker/AMA 等攻击 ASR 80-97%），知道现有防御（paraphrasing, perplexity filtering）在自适应攻击下脆弱，知道 BiasBusters 提出了 subset filtering + uniform sampling 缓解偏差。但审稿人不知道：(1) 结构化 canonicalization 是否比 paraphrasing 更有效，(2) randomized shortlisting 是否能提供额外的鲁棒性，(3) 两种机制的组合是否产生超加性效果，(4) 不同扰动维度（name/description/schema/order）下各防御的效果差异。

## State B (审稿人读完后应得到的认知)
(1) 结构化 canonicalization（语义四元组提取+模板重生成）将 hijack rate 降低 60-80%，远超 paraphrasing 的 10-20%；(2) randomized shortlisting 主要消除 order 扰动的影响（降低 30-50%），但对 description 层攻击效果有限；(3) 两者组合实现超加性防御（hijack rate < 5%），因为它们各自防御正交的攻击维度；(4) 四维扰动的 hijack-regret 曲线揭示了攻击空间的可分解结构。

## Skeleton Path
Step 1 → Step 2 → Step 3 → Step 4 → Step 5

### Step 1: 工具元数据攻击的四维结构
**不可跳过原因**: 如果读者不理解 name/description/schema/order 是独立的攻击维度，就无法理解为什么需要组合防御而非单一防御。

### Step 2: 现有防御的维度盲区
**不可跳过原因**: 必须论证 paraphrasing 只处理 description 表面形式，randomization 只处理 order 偏差——两者都存在维度盲区。这是"为什么需要组合"的动机。

### Step 3: 结构化 Canonicalization 的机制——信息提取而非表面改写
**不可跳过原因**: 如果读者不理解 canonicalization 如何通过语义提取压缩对抗信号（而非简单改写），就无法相信它比 paraphrasing 更有效。

### Step 4: 随机 Shortlisting 的互补机制——概率稀释对抗性工具的出现
**不可跳过原因**: 必须解释 randomization 不是"再来一次随机化"，而是通过控制对抗性工具在决策子集中的出现概率来提供统计保护。

### Step 5: 正交性假说与超加性效果的实验验证
**不可跳过原因**: 核心论文贡献——通过全因子实验证明（或否定）两种防御的失效模式正交，组合效果超线性。
