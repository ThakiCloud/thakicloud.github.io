---
title: "Where expert pruning hurt Qwen3-Coder’s test pass rate"
excerpt: "Removing 3.1% of experts saved 0.46 GB. Further pruning exposed a sharp drop between two nearby checkpoints."
seo_title: "Where expert pruning hurt Qwen3-Coder’s test pass rate | ThakiCloud"
seo_description: "Removing 3.1% of experts saved 0.46 GB. Further pruning exposed a sharp drop between two nearby checkpoints."
date: 2026-12-13
tags:
  - Quantization
  - NVFP4
  - W4A16
  - MoE
  - Expert Pruning
  - Qwen3
  - modelopt
author_profile: true
toc: true
toc_label: "Contents"
lang: en
permalink: /en/llmops/moe-30b-extra-step-payoff/
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/moe-30b-extra-step-payoff/"
categories:
  - llmops
  - product
---

Half a gigabyte can determine whether Qwen3-Coder-30B-A3B fits on a card. If the model already fits, the case for removing experts depends on what happens to code quality and serving speed.

## A small change in pruning, a large change in tests

HumanEval pass rates fell from 70% to 45% as pruning rose from 7.8% to 8.6%. This boundary belongs to the checkpoint and questions tested here. Another mix of programming tasks could move it.

| Experts removed | HumanEval pass@1 |
|---|---|
| 0% (original) | 0.9267 |
| 3.1% | 0.9400 |
| 6.25% | 0.7733 |
| 7.8% | 0.7000 |
| 8.6% | 0.4467 |
| 10.16% | 0.3667 |

![HumanEval results as the share of removed experts increased](/tech-blog/assets/images/moe-30b-extra-step-payoff-fig-cliff-en.webp)

## How much work does a token still require?

A smaller pool of experts can leave the number activated per token unchanged. The throughput measurements show why disk savings alone make a poor speed estimate.

| Concurrency | 3.1% pruned | 6.25% pruned | FP8 baseline (29 GB) |
|---|---|---|---|
| 1 | 206.97 tok/s | 206.99 tok/s | 284.66 tok/s |
| 10 | 1,346.8 tok/s | 1,368.17 tok/s | 1,704.2 tok/s |
| 50 | 4,169.99 tok/s | 4,401.59 tok/s | 5,974.8 tok/s |

## A separate test on general Qwen3

On Qwen3-30B-A3B, the standard NVFP4 conversion scored close to GPTQ on MMLU. That comparison changes the representation of weights in a different model. The coding checkpoint still needs its own regression tests at each pruning level.

| Build | Conversion | MMLU | GSM8K (strict) |
|---|---|---|---|
| Qwen3-30B-A3B (original BF16) | Unquantized | 0.7779 | 0.8757 |
| ThakiCloud GPTQ NVFP4 | llm-compressor, GPTQ | 0.7643 | 0.8946 |
| **ModelOpt NVFP4 (this model)** | modelopt 0.43.0 | **0.7624** | **0.8734** |
| ThakiCloud RTN NVFP4 | llm-compressor, RTN | 0.7619 | 0.8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | llm-compressor, RTN | 0.7611 | 0.8954 |

## Sources and further reading

- [NVFP4 calibration for vision-language models](/tech-blog/en/llmops/nvfp4-vlm-calibration/)
- [Comparing NVFP4 and FP8](/tech-blog/en/llmops/nvfp4-vs-fp8-two-four-bits/)
- [Quantization easy guide](/tech-blog/en/llmops/quantization-easy-guide/)
- [Running a pruned 30B MoE on a single GPU](/tech-blog/en/research/moe-w4a16-pruned-30b-single-gpu/)
- [Qwen3-30B-A3B-NVFP4](https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4)
- [Qwen3-Coder-30B-A3B-Prune3-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16)
- [Qwen3-Coder-30B-A3B-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16)
