# SuperLLM — 本地 LLM 推理使用指南

本服务部署在实验室 GPU 服务器上。通过 SSH 连接服务器，直接用 Python 调用推理，**不需要启动任何服务**。

## 连接服务器

```bash
ssh yingzeli@xtra3090.ddns.comp.nus.edu.sg -p 22
# 密码: 20260228Great!
```

## 快速开始

```python
import sys; sys.path.insert(0, "/home/yingzeli/SuperLLMInfer")
from superllm import SuperLLM

# 加载模型（首次约 2 分钟，自动检测空闲 GPU）
with SuperLLM("qwen3.5-27b") as llm:
    # 单条推理
    print(llm.chat("解释什么是 attention 机制"))

    # 批量推理（推荐，吞吐远高于逐条调用）
    results = llm.batch_chat(["问题1", "问题2", "问题3"])
    for r in results:
        print(r)
# with 块结束自动释放 GPU
```

## 可用模型

| model 参数 | 实际模型 | 特点 | GPU 需求 |
|------------|----------|------|----------|
| `qwen3.5-27b` | Qwen3.5-27B-GPTQ-Int4 | 质量最高，复杂推理/编程/分析 | 2-4 张 |
| `qwen3.5-9b` | Qwen3.5-9B (FP16) | 轻量快速，简单任务 | 1 张 |
| `qwen3.5-35b-a3b` | Qwen3.5-35B-A3B-GPTQ-Int4 | MoE，知识广推理快 | 2-4 张 |

### 别名

| 别名 | 指向 | 用途 |
|------|------|------|
| `default` / `quality` | qwen3.5-27b | 高质量任务 |
| `fast` | qwen3.5-9b | 快速任务 |
| `moe` | qwen3.5-35b-a3b | MoE 模型 |

### 如何选模型

- **需要高质量输出（编程、推理、分析）** → `qwen3.5-27b`
- **简单任务、追求速度** → `qwen3.5-9b`（单卡即跑，加载快）
- **需要广泛知识、速度也要快** → `qwen3.5-35b-a3b`（MoE，每个 token 只激活 3B 参数）

## API 说明

### 初始化

```python
llm = SuperLLM(
    model="qwen3.5-27b",       # 模型名或别名
    max_model_len=4096,         # 最大上下文长度
    gpu_memory_utilization=0.9, # GPU 显存利用率
    reserve_gpus=1,             # 为他人保留的 GPU 数量
    think=False,                # 是否开启思考模式
)
```

### 单条对话

```python
answer = llm.chat("你的问题")

# 带 system prompt
answer = llm.chat("分析这段代码", system="你是一个资深程序员")

# 调整参数
answer = llm.chat("写一首诗", temperature=1.0, max_tokens=2048)
```

### 批量对话（推荐）

```python
prompts = ["问题1", "问题2", "问题3", ...]
results = llm.batch_chat(prompts, max_tokens=4096)
# results[i] 对应 prompts[i] 的回复
```

vLLM 内部自动批处理优化，**批量调用的吞吐量远高于逐条调用**。请尽量用批量方式。

### 自定义 messages

```python
# 传入完整的 messages 列表
messages = [
    {"role": "system", "content": "你是一个翻译专家"},
    {"role": "user", "content": "翻译：Hello World"},
]
answer = llm.chat(messages)

# 批量自定义
conversations = [
    [{"role": "user", "content": "Q1"}],
    [{"role": "user", "content": "Q2"}],
]
results = llm.batch_chat(conversations)
```

### 开启思考模式（按需）

默认不输出思考过程。如需推理链（复杂数学/逻辑题）：

```python
llm = SuperLLM("qwen3.5-27b", think=True)
answer = llm.chat("证明根号2是无理数")
```

### 释放 GPU

```python
# 方式 1: context manager（推荐）
with SuperLLM("qwen3.5-27b") as llm:
    results = llm.batch_chat(prompts)
# 自动释放

# 方式 2: 手动释放
llm = SuperLLM("qwen3.5-27b")
results = llm.batch_chat(prompts)
llm.cleanup()
```

### 查看可用模型和 GPU 状态

```python
from superllm import list_models
list_models()
```

## 服务器资源约束（必须遵守）

**这是一台共享实验室服务器，我们是客人。必须严格遵守以下规则。**

### 内存限制
- **你的所有进程总 CPU 内存不得超过 50GB**
- 处理完数据及时释放：`del` + `gc.collect()`
- **禁止自己加载模型权重到内存** — 一律通过 SuperLLM 调用

### GPU 规则
- **不要直接操作 GPU** — SuperLLM 会自动检测空闲卡并保留 1 张给他人
- 不要设置 `CUDA_VISIBLE_DEVICES`（SuperLLM 内部自动处理）
- 不要 `import torch` 后调 `.cuda()`
- **用完必须释放**：用 `with` 语句或调 `llm.cleanup()`

### 进程管理
- 不要留后台僵尸进程，任务跑完确认进程退出
- 长时间任务用 `nohup` 或 `screen`，完成后清理

### 磁盘
- 不要存大文件（>1GB），用完即删
- 临时文件放 `/tmp`

## 注意事项

1. **模型加载约 2 分钟** — 首次创建 SuperLLM 时会加载模型到 GPU，请耐心等待
2. **一个进程一个模型** — 每个 Python 进程只能加载一个模型。需要换模型请重新创建 SuperLLM
3. **批量优于逐条** — 请尽量用 `batch_chat()` 而非循环调用 `chat()`
4. **用完必须释放 GPU** — 使用 `with` 语句确保自动释放，或手动调 `cleanup()`
5. **thinking 模式默认关闭** — 默认注入 `/no_think`，需要思考链时显式开启
