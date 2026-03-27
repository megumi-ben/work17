  1. LLM 响应缓存（最大价值）： 用 (model, prompt_hash, max_tokens) 作为 key，缓存 LLM 完整输出。这样：                                      
  - 同一个问题在不同实验中不需要重复调 API（省钱省时间）
  - truncation sweep 中，如果 256 tokens 就拿到了完整答案，更长的 truncation 理论上可以直接复用                                              
  - 重跑分析时零 API 开销                                                                      
                                                                                                                                             
  2. 问题采样缓存： 用固定 seed 做随机采样，并把 (seed, benchmark, n_questions) → [question_ids] 的映射存下来。好处是：                      
  - 不同 model 跑完全相同的题目子集，公平对比                                                                                                
  - 实验可精确复现

流式早停