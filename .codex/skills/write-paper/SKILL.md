---
name: write-paper
description: Use when the user wants to write a NeurIPS-style paper from existing idea, theory, and experiment materials, with emphasis on mature paper structure, detailed theory sections, and ready-to-replace figures.
---

# Write Paper

NeurIPS 正文写作任务要求：

当前任务是写 NeurIPS 风格的论文，要求以成熟的顶会论文规格作为标准去撰写。

额外要求：

- `Abstract`、`Introduction`、`Conclusion` 不要太长
- 本文重点在 `Theory / Analysis`
- 理论部分篇幅应最多，约 `2-3` 页
- 全文预定约 `9` 页

## 正文结构

- Title
- Abstract，一段话即可
- Introduction，约 `0.5` 页
- Related Work / Background，约 `0.5` 页
- Problem Formulation / Preliminaries，约 `0.5` 页
- Method / Approach / Model，约 `1` 页
- Theory / Analysis，约 `2-3` 页
- Experiments / Experimental Setup，约 `1` 页
- Results / Ablation / Discussion，约 `1` 页
- Conclusion，约 `0.5` 页

## 写作要求

- 运用第一性原理思考，拒绝经验主义和路径依赖，不要假设用户已经完全想清楚目标，要从原始需求和问题本身出发
- 理论公式部分加大篇幅描述
- 实验如果尚未最终完成，可以先自行设计图表和图像占位，但论文正文不要出现“实验尚未完成”之类表述，应达到后期直接替换图表即可的成熟程度
- 论文核心框架图是必要的
- 理论推导部分尽可能详细，体现真实思考深度，而不是简单堆公式
- 理论、方法、实验、叙事之间必须形成闭环，服务于同一条主线
- 论文格式是latex，在目标文件夹下面的`paper`文件夹中编写

## 执行原则

- 优先根据用户给出的文件、论文草稿、理论文件、实验图表和相关参考材料组织论文
- 若材料不足，先补齐论文叙事和理论主线，再组织实验与图表位置
- 不要输出零散笔记，要直接写成论文正文风格
- 如有需要，可以结合其他skill共同使用

