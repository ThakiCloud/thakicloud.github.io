---
title: "Will Strata read a long Qwen4 prompt faster?"
excerpt: "A fast decode rate can coexist with a slower first token. Two GPU reports illustrate the difference for long documents and short patches."
seo_title: "Will Strata read a long Qwen4 prompt faster? | ThakiCloud"
seo_description: "A fast decode rate can coexist with a slower first token. Two GPU reports illustrate the difference for long documents and short patches."
date: 2026-12-09
last_modified_at: 2026-12-09
author_profile: true
toc: true
toc_label: "Table of contents"
toc_icon: "rocket"
tags:
  - strata
  - llama-cpp
  - qwen4
  - moe
  - local-inference
  - quantization
  - self-hosting
categories:
  - dev
permalink: /en/dev/strata-qwen4-35b-a3b-12gb/
canonical_url: "https://thakicloud.com/tech-blog/en/dev/strata-qwen4-35b-a3b-12gb/"
header:
  teaser: /assets/images/strata-qwen4-35b-a3b-12gb-hero.webp
lang: en
---

A community report put Qwen4-35B-A3B generation on a 12 GB RTX 3080 Ti at up to 282.7 tokens per second, up from 60–70. A developer feeding in a large repository and asking for a tiny patch might spend most of the wait elsewhere.

## Reading the repository comes first

The next comparison uses different hardware, a 32 GB RTX 5090 running the Ultra pack. At 176K input tokens, Strata decoded about 2.3 times as fast but processed the prompt at about 55% of llama.cpp’s rate.

| Stage | llama.c pp | Strata | Ratio |
|---|---|---|---|
| prefill · 44K | 3,520 tok/s | About 3,120 tok/s | 0.89× |
| prefill · 176K | 3,488 tok/s | About 1,920 tok/s | 0.55× |
| decode · 44K | 62.8 tok/s | About 157 tok/s | 2.5× |
| decode · 176K | 57.7 tok/s | About 133 tok/s | 2.3× |

![Prefill and decode rates at two input lengths](/tech-blog/assets/images/strata-qwen4-35b-a3b-12gb-fig-bars-en.webp)

## What fits on a 12 GB card?

Strata keeps some expert weights on the GPU, prefetches others and verifies groups of proposed tokens. Pack choice affects memory use and how often the next token agrees with the reference.

| Pack | Suggested GPU | Size |
|---|---|---|
| Compact | 12GB | 11.49GB |
| Balanced | 24GB | 22.64GB |
| Ultra | 32GB | 28.08GB |

| Metric | Ultra | Balanced | Compact |
|---|---|---|---|
| Top-1 token agreement | 97.6% | 96.8% | 89.3% |
| Top-5 agreement | 100.0% | 99.98% | 99.51% |
| KL drift | 0.013 | 0.027 | 0.213 |

Replay a long summary request and a long code generation request separately. Match the weight file, context length and MTP setting. Record time to first token and time to the final token for each. The faster engine can depend on which interval dominates.

## Sources and further reading

- [Which Qwen4 build fits 12 GB, and which retained 99.6%?](https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- [Niko1221/Strata](https://github.com/Niko1221/Strata)
- [mykolaaleksandrov.dev](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4/)
- [xinhi6716/strata-qwen4-12gb-tuning](https://github.com/xinhi6716/strata-qwen4-12gb-tuning)
- [arXiv 2604.18556](https://arxiv.org/abs/2604.18556)
- [IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ)
