# note

帮我提几个研究方向，我有一套成熟的工作流去调研和挖掘idea。但是研究方向的要求是，整体是ai大方向，然后目标是发NeurIPS、ICML、ICLR这种机器学习顶会。还有一点，我们没有这么多机器资源，尽可能提出的方向是gpu资源消耗小，实验量不大的。


请帮我提出一批值得深入挖掘的研究方向，要求如下：

1. 研究大方向属于 AI / Machine Learning；
2. 目标投稿会议是 NeurIPS、ICML、ICLR 这类机器学习顶会，因此方向需要具备一定的新颖性、研究深度和学术价值；
3. 我已经有一套成熟的工作流来做文献调研、问题拆解和 idea 挖掘，所以你不需要泛泛而谈，而是尽量给出“值得继续推演成论文课题”的方向；
4. 由于计算资源有限，希望优先考虑 GPU 资源消耗小、训练成本低、实验量不大、可以在中小规模 setting 下验证核心 hypothesis 的方向；
5. 尽量避免那种必须依赖超大模型训练、大规模集群、海量数据清洗或超长实验周期的题目；
6. 方向最好兼具：
   - 明确的研究问题；
   - 潜在的方法创新空间；
   - 相对可控的实验设计；
   - 能支撑顶会论文叙事的 novelty。

请按下面格式输出：
- 研究方向名称
- 核心问题是什么
- 为什么这个问题重要、有哪些潜在学术贡献
- 为什么它适合低资源条件下开展
- 可能的技术切入点
- 可行的初步实验方案
- 风险点与规避建议

请优先提出 10 个方向，并尽量覆盖不同子领域
cp -r ./outputs ../../wb/outputs/o38/
cp -r ./refine-logs ../../wb/outputs/o38/


/idea-pipeline "Final-Layer-Only Test-Time Calibration（模型部署到新环境后，分布变了，但不重训整个模型，只动最后一层，让它的预测概率重新靠谱。）要求：几个小时出结果，一天半就能跑完，极低资源利用，没有大规模api调用，极小的gpu显存开销，理论密集容易堆公式" -- venue: ICML

mv outputs old_outputs1

cp -r /home/ubuntu/AutoVibeIdea .


方向：
训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）

评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）

小模型偏好学习中的主动数据选择：主动偏好学习与奖励建模的数据效率（Active Preference Learning for Small-scale Alignment）

不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）

面向分布漂移的“可校准 Test-Time Adaptation”：校准驱动的 Test-Time Adaptation（Calibration-aware TTA under Shift）

Agent/Tool-Use (代理与工具调用)：通过大语言模型内部隐状态进行零样本“反思”（Zero-shot Reflection）

机器遗忘中的“低成本遗忘质量评估”：机器遗忘的代理评测与快速诊断（Cheap Diagnostics for Machine Unlearning）




长上下文与 RAG 的认知重叠区：参数化先验对检索证据的动态排斥机制，证据冲突感知的 RAG 推理（Conflict-Aware Retrieval-Augmented Reasoning）

长上下文中的证据位置偏置与引用失真建模（Position-Bias-Aware Evidence Aggregation）

基于知识影响边界的局部模型编辑（Influence-Boundary Model Editing）

安全防御降维机制：基于低资源语言与字符加密的越狱表征探测



上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏

偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）

多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）

通过中间层激活探针检测 Chain-of-Thought 推理的忠实性



检索-推理干扰效应：RAG 在多跳推理中何时帮助、何时伤害

模型知识编辑的涟漪效应：单点修改对关联知识的级联影响

推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应



Phase 1 文献调研（/lit-survey）
outputs/LANDSCAPE.md
文献景观叙述版（主题、gap、分析表格）
outputs/LANDSCAPE.json
结构化景观数据（给后续阶段机器读取）
Phase 2 想法生成与过滤（/idea-gen）
outputs/IDEAS_RAW.md
8-12 个原始 ideas（含初步评估）
outputs/IDEAS_FILTERED.md
过滤后 4-6 个 ideas（可行性/新颖性/He 评分后存活）
Phase 3 多维筛选（/idea-screen）
outputs/SCREENING_REPORT.md
完整评审细节（新颖性、审稿人模拟、战略评估）
outputs/SCREENING_RANKED.md
排名版结果（综合分与建议）
Phase 4 深度精炼（/idea-refine，默认精炼 Top 2）
refine-logs/FINAL_PROPOSAL.md
精炼后的 proposal 成稿
refine-logs/REFINEMENT_REPORT.md
精炼过程与轮次记录（最多 5 轮）
Phase 5 最终汇总（pipeline 编排器生成）
outputs/IDEA_DISCOVERY_REPORT.md
全流程总报告（从景观到最终推荐）



分析总结一下方案中10个idea，一段话总结一下核心思想。并指出最优秀的两个。
  - 最终报告: outputs/IDEA_DISCOVERY_REPORT.md
  - 精炼提案: refine-logs/FINAL_PROPOSAL.md
  - 原始idea：IDEAS_RAW.md
回答含有：
- 课题主题/方向
- 课题背景
- 10个idea的核心思想介绍
- 2个最好idea的详细介绍
将总结写到该目录下的summ.md中去



通俗讲一下最佳idea解决了什么难题，核心创新是什么，实现的是什么？实验方面的资源要求高吗？工作量够顶会吗？有理论公式支持吗？通俗的完整故事线是什么样的？


把这个最佳 idea 整理成一份 “顶会论文摘要 + 引言故事线 + 方法节骨架”。

将整个故事线串起来，结合方法节骨架和实验设置，写一个论文初稿看看效果。
主要叙事：摘要-引言-背景和动机-理论分析-实验验证-扩展讨论-涉及知识点


请基于已有的 idea 故事框架，写一版 mini 论文初稿，用于快速检查整体叙事是否成立。要求把故事主线、方法节骨架、实验设置自然串联起来，形成一篇逻辑完整、可读性强的短论文。整体结构按以下顺序展开：摘要 → 引言 → 背景与动机 → 理论分析 → 实验验证 → 扩展讨论 → 涉及知识点。
写作时重点突出：研究问题是什么、为什么重要、核心方法如何解决问题、理论上为什么可行、实验如何支撑结论、还有哪些边界与扩展空间。语言尽量学术化但不要过度冗长，可以适当保留不成熟部分并明确标注为“待验证假设”或“可进一步补充”。输出应像一篇真实论文的 first draft，而不是提纲或要点罗列。



从“现象论文”到“机制论文”，从发现问题到解决问题。


给这个idea写一个摘要，要求包含背景与动机、核心思想，框架/方法实现/工作流程，核心创新和解决的难题、理论公式支撑。一段话回答即可。最好完整故事线串起来。

请将该 idea 概括为一段完整摘要，用连贯的叙事方式清晰回答以下内容：这一工作的背景和动机是什么、核心思想是什么、具体采用了怎样的框架/方法/实现流程、主要创新点在哪里、解决了哪些关键难题，以及有哪些理论公式或推导可以提供支撑。要求全文只有一段，但信息完整、逻辑闭环、故事线清晰，体现“问题提出—方法设计—难点突破—理论支撑—价值总结”的结构。



**请基于该 idea 进行简洁概括，要求逻辑清晰、表达通顺，不必强行写成一段话，但整体应紧凑完整。内容必须包含：**

1. **背景与动机**：说明问题背景、研究目标，以及为什么值得做；
2. **核心思想**：概括该 idea 的基本出发点与关键思路；
3. **实现流程 / 工作原理**：说明方法框架、主要模块、实现步骤或运行机制；
4. **创新点 / 实际价值**：指出相较已有方法的新意，以及潜在应用价值；
5. **解决的关键难题**：明确该方案主要针对哪些痛点或技术挑战。

**此外，请补充说明以下几点：**

* 是否有**理论公式、推导或数学分析**作为支撑；
* 实现该方案主要需要**GPU 资源**，还是通过 **API / 工程集成** 即可完成；
* 该工作更偏向于**发现性研究**，还是**创新型方法提出**；
* 预期结果是什么：例如达到什么效果，或在哪些**指标**上可能带来提升。

**输出要求：语言简洁、信息完整、层次分明，避免空泛表述和简单堆砌。**


参考我的项目idea和plan规划要求。规划plan。具体可以参考work.md（主要是idea总结和部分理论推导，仅供参考的初步的实验设想），ChatGPT-history.json是和gpt的对话历史，包含了完整的理论推导和故事线梳理。
其他参考文件：（不完全列出）
- 最终报告: outputs/IDEA_DISCOVERY_REPORT.md
- 精炼提案: refine-logs/FINAL_PROPOSAL.md
- 原始idea：IDEAS_RAW.md
实验规划要求：
- 设计一个非常solid的实验plan，冲刺NeurIPS best paper。


现在请通过ssh连接3090服务器，并在空闲gpu上面进行day0的实验，注意请不要在服务器上面乱删东西，不确定的先询问我的同意。这个过程中遇到的问题和解决方案，写在debug.md中作为记录，跑完后，实验的进展和记录写在实验进展.md中。3090的相应运行目录是wb_llm_think


实验相关依赖要写一个requirements.txt

“运用第一性原理 思考，拒绝经验主义和路径盲从，不要假设我完全清楚目标，保持审慎，从原始需求和问题出发，若目标模糊请停下和我讨论，若目标清晰但路径非最优，请直接建议更短、更低成本的办法。

理论公式部分，有没有不够完整、自洽的地方？检查纰漏之处。请用严苛的顶会审稿人的眼光，去检查：每一条公式的正确性，推导过程的准确性（是否准确、足够详细），以及各个命题、定义的合理性，各个假设的合理性（是否过于强的假设）。要求：所有理论结合起来后，一定要形成一条完整的故事线、而且具备可验证性而不是空有假设。不允许有过于明显的公式堆叠痕迹，中间逻辑缺失、理论不完善、支持能力不足等情况出现。不够完美的地方，请提出完善理论的建议。

WpLp2SF5G1JECj_UexYsM_C04NERqy-zJZh0NXqO1x4

Fey3Vryh1mn_EyxhfmmlvKsTptADntnC5xp7BVREI14

3CS2Pxv3NIUfEi20ocwjDFcXLU8cD3wNsKC5pHj3ME0

fgC_FOXrSC8xu5L1JXrP3gyL3Q31-WKS5eGjivIXMSs

YuW5dGCsNGnRwMNo5ussVL9uQdFUCVF0zxbCLQlCbjY

FWbMqNDc3pyvKJ8TUifKf9G5z8TXpmTxtgb_NLNYzNI


ssh -p 10596 root@ssh.zzai.scnet.cn
密码：FBDBZ1QELPA0H0E

矩阵乘法维度不匹配：(40960×4096) × (6144×4096)。问题在于 DCU 定制版 vLLM 的 linear.py 直接用 torch.matmul(x, weight)
  但期望权重是 (in, out) 转置格式，而 Qwen3-8B 的标准 HF 权重是 (out, in) 格式，两者不兼容。

Qwen/Qwen3-32B
deepseek-ai/DeepSeek-R1-Distill-Qwen-32B

用户名：ac6tqdqae4
密码：20260228Great!
skill位置：/home/ubuntu/wb/.claude/skills/connect-dcu/SKILL.md

WtBIVckUYAVk2aura1kMC5mfoasnO-TAGH3qa6RXkOI

8Ec2tEC5BaEGdXrc1Qm7qwfYGuU0OiJw9qT8yZ4YOs8

XMQmWfONeDGcgM3DqiEOudfKebM8sBmOz4-JQI-81zA

40YD94AJgZQ9-ZlhdPuqafjOyPeGT0BcbN658NJddhA

hfUOjT3Cnsg8HKKaYWcjV6RR_tXlIWTfRWdXyAi7FDw


我现在冲刺5月份的NeurIPS顶会oral，方向的ai的大方向。大模型本身、ai应用、ai+其他领域都可以接受。
但是，我的资源非常有限，只有两张卡，而且限时，做不了大模型训练，只能做一些资源消耗小的（做多支持7b-32b的模型），再大支持不了了；
我希望实验能很快出成果，时间紧迫，最好几个小时就能验证idea，1-2天就能搞完主实验，三天内能完成所有实验和论文初稿；
风险识别：对于一些理论假设过强，必须由实验证明，且证明周期长，沉没成本大的idea直接pass掉；
idea要make sense，适合包装、能包装成一个nice的故事，同时适合堆叠理论公式。实验成本低，容易开展。
一方面最好大方向是涉及热点方向的，但是点子要新颖，面向研究空白，对于热点方向中的热点研究点子，那种竞争激烈，特别看重基线内卷效果的，也pass。

能不能帮我整理一下需求，然后看看还有什么遗漏的地方。先帮我整理需求，我后面明确需求后会写相应的prompt。

nohup python -u dispatch.py 2>&1 | tee logs/dispatch.log &


为我规划实验plan，优先参考：核心思想 check_idea.md，理论证明 theory.md，论文初稿 main.tex

ac6tqdqae4
20260228Great!


ssh -p 10332 root@ssh.zzai2.scnet.cn
J3PGKDASXMPE9JX