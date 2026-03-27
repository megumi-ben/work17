# Skeleton: Active RLHF Can Hurt Small Models

## State A
审稿人认为主动偏好学习（如 APO、ADPO、Active Reward Modeling）总是比随机采样更好——标注效率更高，下游性能更好。

## State B
审稿人理解：(1) 主动采样在 1-3B 小模型上有隐藏代价——选择性标注引入的覆盖偏移导致 OOD 性能退化；(2) 这一效应在小模型上比大模型更严重（容量限制放大外推失败）；(3) 轻量的密度比校正可缓解这一问题，恢复大部分泛化能力。

## Skeleton Path

### Step 1: 展示 degradation 现象
为何不可跳过：如果读者看不到"主动采样可以伤害小模型"的清晰证据，后续所有论证都没有动机。

### Step 2: 归因于分布偏移（排除混淆变量）
为何不可跳过：退化可能来自 label noise、optimization instability 等。必须通过控制实验排除，证明是分布偏移。

### Step 3: 密度比校正方法
为何不可跳过：仅诊断不够；必须提供可操作的修复方案。

### Step 4: 校正恢复泛化的实验验证
为何不可跳过：证明方法有效，闭合论证。
