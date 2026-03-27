# Round 2 Refinement (Final)

## Problem Anchor
[与round-0完全一致 — 省略重复]

## Anchor Check
- 修订后方法仍聚焦"为什么LC像检索"的因果机制发现
- 审稿人建议的唯一词语修正已采纳: "functionally matched"替代"equivalent"

## Final Fix Applied
- 将GPT-2 Medium替换为Pythia-410M (RoPE-native, 已有8K上下文变体)
- 这消除了Round 3审稿人标记的唯一CRITICAL issue

## Changes from Round 2→Final
1. Base model: GPT-2 Medium → Pythia-410M (EleutherAI, RoPE-native)
2. 词语: "retrieval-like evidence selection, functionally matched to retrieve-then-inject"
3. Path patching移至附录
