---
title: "Which Qwen4 build fits 12 GB, and which retained 99.6%?"
excerpt: "Two results from the GSQ-RCO model card belong to different files. IQ2_S used 11.88 GB on the GPU, while IQ3_XXS led the average score."
seo_title: "Which Qwen4 build fits 12 GB, and which retained 99.6%? | ThakiCloud"
seo_description: "Two results from the GSQ-RCO model card belong to different files. IQ2_S used 11.88 GB on the GPU, while IQ3_XXS led the average score."
date: 2026-12-07
lang: en
tags:
  - qwen4
  - quantization
  - gsq-rco
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - self-hosting
categories: [llmops]
permalink: /en/llmops/qwen4-35b-a3b-gsq-rco-quant/
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-gsq-rco-quant-hero.webp
---

Can one Qwen4-35B-A3B file fit on a 12 GB GPU and preserve nearly all the baseline score? The two most attractive figures on the GSQ-RCO card come from different rows.

## Start with the filename

IQ2_S occupies 13.39 GB on disk. The GPU-resident portion measured 11.88 GB, leaving little headroom on a 12 GB card for longer inputs or another program using graphics memory.

| Build | bpw | File size | on-GPU | task avg | Relative to BF16 | AIME25 | GPQA-D | LCB v6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_S | 2.75 | 13.39GB | 11.88GB | 82.25 | 96.8% | 92.33 | 86.03 | 68.38 |
| Q2_K_XL | 3.00 | 14.46GB | 12.96GB | 83.05 | 97.7% | 92.67 | 87.54 | 68.95 |
| IQ3_XXS | 3.25 | 15.54GB | 14.03GB | 84.59 | 99.6% | 95.00 | 87.54 | 71.24 |
| IQ3_S | 3.50 | 16.61GB | 15.11GB | 84.24 | 99.1% | 94.33 | 86.20 | 72.19 |
| Base (BF16) | 16 | n/a | 69.06GB | 84.97 | 100.0% | 95.33 | 88.72 | 70.86 |

![File size, GPU residency and benchmark scores by build](/tech-blog/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-bars-en.webp)

## A larger file can win on a particular task

IQ3_XXS averaged 84.59, or 99.6% of the BF16 reference. The larger IQ3_S averaged 84.24 but scored higher on LCB v6, the coding evaluation.

Start with the file that fits your target context and measure peak allocation during a real request. Then run the tasks you care about on the builds that survived. For a coding assistant, the LCB ordering is a reason to keep both candidates in the comparison.

## Sources and further reading

- [Why Qwen4-35B-A3B has about 57 billion parameters in total](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/)
- [Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Michael Helcig @mhelcig](https://x.com/mhelcig/status/2129493071955972108)
- [GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling](https://arxiv.org/abs/2604.18556)
- [Model Compression with Exact Budget Constraints via Riemannian Manifolds](https://arxiv.org/abs/2605.00649)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
