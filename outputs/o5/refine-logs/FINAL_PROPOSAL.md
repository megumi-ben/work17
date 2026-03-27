# Research Proposal: Pre-Verbal Tool-Error Recognition in Language Model Agents: A Causal Representation Study

## Problem Anchor
- **核心问题**: LLM agent 的工具输出验证依赖文本批评循环（CRITIC, Reflexion），计算昂贵且 Huang et al. 已证明其不可靠。**在批评文本生成前，模型隐状态是否已编码"工具输出有误"这一信号？**
- **Must-solve bottleneck**: 缺少因果严格的诊断框架。ToolScan 只看输出文本错误模式；Self-Verification 只看推理正确性。
- **Non-goals**: 不提出新 agent 架构、不训练验证器模型、不追求 SOTA agent 性能。
- **Constraints**: 开放权重模型 (7B-32B)，单/多 GPU，无需 fine-tuning 基础模型，ICML 投稿。
- **Success condition**: (1) 隐状态探针 AUC 显著高于随机且优于表面基线 (2) 因果消融证明信号与 accept/retry 行为有因果关系 (3) 负面结果同样有价值。

## Skeleton
- **State A**: 审稿人认为工具输出验证 = 文本批评阶段的事
- **State B**: 审稿人接受证据表明 (1) 隐状态中存在线性的 error-handling direction (2) 该方向因果地调节 accept/retry 决策 (3) 该方向编码的不仅仅是泛化异常/策略信号
- **Path**: 文本瓶颈 → 其他领域的隐状态先验证据 → 匹配流畅损坏方法论 → 方向识别 + decoupling → 因果中介 + in-domain 控制 → 边界条件

## Method Thesis
我们提供证据表明，LLM 隐状态中的一个线性方向编码了工具错误处理信号——在批评文本之前出现，因果地调节 accept-vs-retry 决策，且可与泛化异常检测分离。该方向通过匹配流畅损坏（matched fluent corruptions）在可控工具上识别。

## Contribution Focus
- **Dominant**: 对 pre-verbal error-handling direction 的因果识别——包含行为级中介证据和排除伪影的控制实验。
- **Supporting**: 匹配流畅损坏协议作为可复用的诊断方法论。
- **Non-contributions**: 不提出新 agent 架构，不训练验证器，benchmark 是基础设施而非标题贡献。

## Proposed Method

### 实验范围
- **Primary model**: LLaMA-3.1-8B-Instruct
- **Primary tools**: Calculator (完全确定性) + Code Runner (半确定性)
- **Primary errors**: Near-Miss (语义接近但错) + Truncation (输出不完整)
- **Scale**: ~800 matched pairs (200/cell × 4 cells)
- **Replication** (appendix): Qwen-2.5-32B-Instruct, Web Search 迁移测试

### 数据划分 (query-level, 无泄漏)
- Train: 60% queries (方向识别 + 探针训练)
- Validation: 20% (层选择 + intervention magnitude 冻结)
- Test: 20% (所有报告数字)

### 匹配流畅损坏协议
对每个 (query, correct_tool_output):
1. 生成 corrupted_output 满足: 格式相同, 长度 ±10%, 语法流畅, 语义非显然错误
2. Calculator near-miss: 程序化 off-by-one (e.g., 127×34=4319 instead of 4318)
3. Code truncation: 在自然边界处截断 (e.g., 循环第 N-1 次而非第 N 次)
4. Truncation safeguard: 验证 EOS token 使用和尾部格式匹配
5. 验证: 自动化格式/长度检查 + 10% 人工抽检

### Trace 收集 + Action 解析
1. 运行 frozen ReAct agent，提取 residual stream activation (最后工具输出 token, 所有层)
2. **预定义 action parser** (regex on ReAct format):
   - ACCEPT = 下一行以 "Action:" 调用不同工具 或 "Final Answer:" 开头
   - RETRY = 下一行包含 "seems wrong/incorrect/let me verify" 或重新调用同一工具
   - AMBIGUOUS = 两者都不匹配 → 从因果分析中排除
3. 报告: parser coverage rate + 人工审计排除样本

### 方向识别 (仅在 train split 上)
1. 在每层 l 计算 d_l = mean(h_corrupted) - mean(h_correct)
2. 在每层训练 linear probe，在 validation 上选择 AUC 最高的层 l*
3. **冻结**: 层 l*, 方向 d = d_{l*}, intervention magnitude α = 1.0 × ||d||

### 因果中介 (test split, 冻结超参)

**行为端点**: accept vs retry (如上解析)

- **必要性测试**: 在 corrupted+retry traces 上，从层 l* 的 activation 中 project out d。测量: flip rate → accept。95% bootstrap CI + McNemar's test vs control。
- **充分性测试**: 在 correct+accept traces 上，在层 l* 注入 +αd。测量: flip rate → retry。同样统计。
- 两种 flip rate 均显著高于 control → 方向因果地中介 accept/retry。

### Decoupling 测试 (识别强化)

方向 d 可能只是 policy/anomaly axis。测试:
- 在 **固定行为子集**内: 计算探针精度
  - corrupted-but-accepted traces (模型没检测到的错误)
  - correct-but-retried traces (模型误判的正确输出)
- 若探针仍能区分 correctness → d 编码的超过 agent 策略倾向
- 若探针在固定行为子集内失败 → d 更准确地描述为 "error-handling disposition"
- 两种结果均诚实报告，claim 相应调整
- 报告每个子集的样本量，如过小则标注统计效力不足

### 控制实验 (全部 in-domain)

| 控制 | 测试目标 | 实现方式 | 方向构建 |
|------|---------|---------|---------|
| Hard-correct | d 是否只是"困难/不寻常"? | 困难但正确的计算器/代码输出 | d_hard = mean(h_hard_correct) - mean(h_easy_correct) |
| Ambiguous-correct | d 是否只是"不确定"? | 歧义 query + 技术上正确的输出 | d_ambig = mean(h_ambig_correct) - mean(h_clear_correct) |
| Surface baseline | d 是否只是表面统计? | Token surprisal + bag-of-tokens LR | N/A (特征而非方向) |
| Length/EOS-only | 截断是否泄漏长度? | 仅用长度和 EOS token 位置分类 | N/A (特征) |
| Random direction | Null baseline | 同 norm 随机单位向量 × α | Random |

报告: 每个控制的 (1) probe AUC (2) causal flip rate。若我们的 d 显著优于所有控制 → 特异性证据。

### 主论文结果 (3 core + 1 identification)
1. **Layerwise probe curve**: 每层 AUC，展示信号出现和峰值
2. **因果中介**: Necessity + sufficiency flip rates，全部控制，bootstrap CIs
3. **伪影排除**: Surface baseline 比较 + 匹配损坏验证
4. **Decoupling 测试**: 固定行为子集内的探针精度

Appendix: MLP 比较, temporal onset, per-error breakdown, Qwen 复现, search 迁移

## Evaluation Sketch
- **成功**: Probe AUC > 0.8, 两种 flip rate > 控制, decoupling 显示 d 编码超过 policy
- **部分成功**: AUC > 0.8 但 decoupling 失败 → d = "error-handling disposition" (仍可发表, claim 更窄)
- **失败**: AUC ≈ 0.5 → pre-verbal 工具错误信号不存在 (强负面结果)

## Resource Estimate
- **Scale**: SMALL-MEDIUM (3-4 person-weeks core; +1-2 复现/迁移)
- **Compute**: MEDIUM (8B 快速迭代; 32B 复现需多 GPU)
- **Data**: ~1000 matched pairs, 主要程序化生成
