# Skeleton: Behavioral Prefix Probes for Black-Box Overthinking Control

## Problem Anchor
- **核心问题**: 黑盒 LLM API（如 GPT-5、Claude）用户无法访问 logits、hidden states 或权重，因此无法使用现有的过度思考检测方法（DEER、NEAT、EAT、Path Deviation Monitoring 等），但他们同样面临"更多推理 token 反而降低准确率"的过度思考失效问题。
- **必须解决的瓶颈**: 现有方法依赖模型内部信息（logits、激活值、proxy model），对 closed API 用户完全不可用。EAT 是唯一尝试黑盒的方法，但它仍需要一个 proxy model 来计算 entropy。
- **非目标**: (1) 不是要训练更好的推理模型；(2) 不是要替代 white-box 方法——当内部信息可用时，白盒方法应该更优；(3) 不追求最高检测精度，而是追求"仅用外部行为信号时的最佳可能性能"。
- **约束**: 仅使用 API 返回的信息（生成文本、token 计数、延迟）；不使用任何 proxy model 或 logits；额外 API 调用成本必须低于过度思考浪费的成本（净收益为正）。
- **成功条件**: (1) 在至少 3 个不同 provider/模型上证明检测 AUROC > 0.75；(2) 证明基于检测的自适应 max_tokens 控制的净 token 节省 > 20%（精度损失 < 1%）；(3) 在 API 版本更新后仍保持有效（temporal stability）。

## State A → State B

**State A** (审稿人当前认知):
- 过度思考是已知问题，但检测/缓解方法都需要模型内部信息
- 黑盒场景下"只能盲目设置 max_tokens"，没有自适应方案
- EAT 声称支持黑盒但仍需 proxy model
- API 用户对过度思考无能为力

**State B** (阅读后必须相信):
- 过度思考在外部行为上有可检测的特征签名（answer oscillation、marginal agreement decay）
- 仅通过多次截断 API 调用即可构建有效的过度思考检测器
- 基于此检测器的自适应 max_tokens 控制在净成本上是有利的（probe 成本 < 节省成本）
- 这些行为特征在不同 provider 间具有一定的不变性

## Skeleton Path

**Step 1**: 过度思考在外部行为上留下可观测痕迹（answer oscillation 随 token 增加而加剧）
→ 不可跳过：如果行为上无痕迹，整个方法就不成立

**Step 2**: 多截断点 prefix probing 可以低成本地采集这些痕迹
→ 不可跳过：如果采集成本太高，净收益为负

**Step 3**: 这些行为特征可以被组合成可靠的过度思考预测器
→ 不可跳过：如果预测不可靠，自适应控制无意义

**Step 4**: 基于预测器的自适应 max_tokens 控制实现净正收益
→ 不可跳过：这是最终价值主张

**Step 5**: 行为特征在不同 provider/时间窗口上具有迁移性
→ 不可跳过：否则方法仅对特定 API 版本有效，实用价值有限
