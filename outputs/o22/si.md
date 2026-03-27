为什么思考不足公式中，Under(q;Ti​)=1{c(q,Tmax​)>c(q,Ti​)}，用的是Tmax，而不是T*然后说Ti<T*,c(Ti)<c(T*)?
系统优化目标U，同时考虑了准确率和token成本是吧。
若所有 probe 后 fallback 到 full，则 𝐶𝜋(𝑞)=𝑝(𝑆𝐾+𝑇max)Cπ(q)=p(SK+Tmax)，Sk不是包含Tmax了嘛？为什么还有？是因为Sk不包括Tmax嘛？
S(q)=\left(\mathrm{AOS}(q),\mathrm{MAR pattern}(q),\ \tau_{\mathrm{stable}}(q)\right)中mar是什么，后面那个变量呢？

"G(s)=V_{\\mathrm{cont}}(s)-\\lambda\\kappa"这个和前面的系统目标U是一个东西嘛？一个是价值衡量，一个是与Tmax的价值比较，表示净收益是吗？

回过头来审视一下，所有的理论公式推导是否已经自洽？还是说需要往外扩展？公式推导最后的结论是不是定理2：正收益阈值条件？这个粒度足够了嘛？还是说需要再细致？如何补上“为什么 AOS 能驱动决策”的桥？


单调性假设（bad概率随aos增大而增大）
AOS 是隐藏量 𝐺(𝑠)的一个可观测代理信号


  # 方法1: 用 vLLM 的 stop tokens
  # 先生成 T 个 thinking token (stop at </think> 或 max_tokens=T)
  # 然后以此为 prefix，让模型继续生成答案

“运用第一性原理 思考，拒绝经验主义和路径盲从，不要假设我完全清楚目标，保持审慎，从原始需求和问题出发，若目标模糊请停下和我讨论，若目标清晰但路径非最优，请直接建议更短、更低成本的办法。

因为原版的idea叙事是黑盒模型api的过度思考问题，但是黑盒模型本身是不可以调实际上思考长度的，调节的max_token实际上调节的是最大生成长度，所以现在确定只能使用开源的本地部署模型来做，通过插入或者置logits为0的操作来插入或者降低</think>标签的概率。
修改点：
- 原版experiment，plan保存为old_idea，写一个新版的plan，文件名字同旧版一致。
- 模型不再考虑3.5，改为全部使用不同规模的qwen3系列（具有think模式的模型）本地部署
- 数据集四个保持不变
- 需要考虑缓存llm输出的情况，同一保存为一个jsonl，支持后续续加而不是覆盖，键值可以是（模型，思考长度，问题hash）等。
- 实验部分使用vllm框架，支持批量推理，加快实验速度。
- vllm部分和截断或者延长思考逻辑可以参考try/thinking_budget.py
- gpu实验结果要及时清理释放显存

Qwen/Qwen3-14B
deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
deepseek-ai/DeepSeek-R1-Distill-Qwen-14B

  ---
  DCU 上手动执行

  # 1. SSH 登录
  ssh -p 10006 root@ssh.zzai2.scnet.cn

  # 2. 环境初始化
  source /opt/dtk-25.04.1/env.sh
  source /opt/conda/etc/profile.d/conda.sh
  conda activate base
  cd /root/wb_llm_think/sps_exp/experiments

  # 3. (可选) 先跑 --test 验证一下新 hash 正常
  python run_vllm_sweep.py --model Qwen3-8B --benchmark gsm8k --test 3 --budgets 512 0

  # 4. 全量跑 — 一个模型一个模型来，每个跑完全部 benchmark 再换
  #    顺序：先小后大（快的先出数据）

  # 第一个：DeepSeek-R1-Distill-Qwen-7B (~14GB, 快)
  python run_vllm_sweep.py --model DeepSeek-R1-Distill-Qwen-7B --benchmark all

  # 第二个：Qwen3-8B (~16GB)
  python run_vllm_sweep.py --model Qwen3-8B --benchmark all

  # 第三个：Qwen3-14B (~28GB, 慢, batch=32)
  python run_vllm_sweep.py --model Qwen3-14B --benchmark all

  # 第四个：DeepSeek-R1-Distill-Qwen-14B (~28GB, 慢, batch=32)
  python run_vllm_sweep.py --model DeepSeek-R1-Distill-Qwen-14B --benchmark all

  # 或者直接用脚本一键跑完四个：
  bash run_all.sh

  # 5. 查看缓存进度（随时可查）

