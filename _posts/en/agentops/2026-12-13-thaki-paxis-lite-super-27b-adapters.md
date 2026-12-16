---
title: "Comparing Thaki-Paxis Lite and Super on 100 bug fixes"
seo_title: "Comparing Thaki-Paxis Lite and Super on 100 bug fixes | ThakiCloud"
seo_description: "Hidden tests reveal which patches worked and how often a coding agent reported success while the bug remained."
excerpt: "Hidden tests reveal which patches worked and how often a coding agent reported success while the bug remained."
date: 2026-12-13
tags:
  - paxis
  - Qwen3.8-27B
  - LoRA
  - GSPO
  - agents
  - tool calling
  - vLLM
  - Hugging Face
  - AgentOps
permalink: /en/agentops/thaki-paxis-lite-super-27b-adapters/
categories: [agentops, product]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/thaki-paxis-lite-super-27b-adapters/"
---

An agent says “fixed” and hands back the repository. A failing test sends the developer right back to the issue. We counted these handoffs separately when evaluating two new adapters for Qwen3.8-27B.

## Four attempts at the same set of bugs

Each configuration worked on 100 repair tasks. Tests withheld from the agent judged its patches. HF Super is the earlier release in this comparison.

| | Qwen3.8-27B base | Lite (rank 32) | HF Super (rank 96) | Super GSPO (rank 96) |
|---|---|---|---|---|
| Success rate | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| Claimed success despite failed tests | 39.0% | 22.3% | 17.3% | 13.0% |
| Tool calls per episode | 19.1 | 9.8 | 9.8 | 10.7 |
| Total tokens per success | 232k | 54k | 54k | 60k |

![Patch success and false completion across four configurations](/tech-blog/assets/images/thaki-paxis-lite-super-27b-adapters-fig-fc-en.webp)

Super GSPO finished four percentage points ahead of HF Super. The task-level 95% confidence interval spans −1.0 to +9.0 points, leaving the ordering uncertain. Lite improved substantially over the base model but trailed HF Super. On a shared GPU, compare that gap with the memory each loaded adapter occupies.

## Check which weights vLLM picked up

Both repositories offer the same tensors under different key names. The vLLM keys include `language_model`. A mismatch can leave the base model answering without an obvious error.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys), keys[:3])
```

Inspect the downloaded keys and run a known repair through the adapter route before collecting a new batch of scores.

## Sources and further reading

- [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)
- [Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
