---
title: "Why Qwen4-35B-A3B has about 57 billion parameters in total"
excerpt: "The model name, full weight count and active parameters per token describe three different parts of a hardware estimate."
seo_title: "Why Qwen4-35B-A3B has about 57 billion parameters in total | ThakiCloud"
seo_description: "The model name, full weight count and active parameters per token describe three different parts of a hardware estimate."
date: 2026-12-05
last_modified_at: 2026-12-05
author_profile: true
toc: true
toc_label: "Table of Contents"
toc_icon: "robot"
tags:
  - qwen4
  - open-weight
  - moe
  - hybrid-attention
  - 1m-context
  - speculative-decoding
  - self-hosting
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/en/owm/qwen4-35b-a3b-open-weight/"
header:
  teaser: /assets/images/qwen4-35b-a3b-open-weight-hero.webp
lang: en
---

A hardware plan for Qwen4-35B-A3B might start with any of three figures on the model card. The name says 35B, the complete model has about 57B parameters and each token activates about 3.8B.

## What the name leaves out

The mixture-of-experts backbone uses additional embedding tables at individual layers. Counting those tables brings the total to roughly 57 billion. Some distributions package the tables separately from the main weights.

![The expert backbone and per-layer embeddings](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-title-en.webp)

## Why 3.8B cannot size the whole machine

Only selected experts participate in a given token. The next token can take a different route, so the runtime still needs access to the remaining weights.

At two bytes per BF16 parameter, 57 billion parameters require roughly **114 GB** for weights alone. Cache space for a long conversation and memory for image or video processing come on top.

![Text, image and video inputs to Qwen4](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-io-en.webp)

The advertised one-million-token input limit describes the model’s capacity. Test peak memory at the input length and concurrency the machine will actually serve.

## Sources and further reading

- [Fitting Qwen4 27B into 16 GB](/tech-blog/en/llmops/qwen4-27b-16gb/)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [qwen4](https://huggingface.co/blog/qwen4)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [Qwen4-35B-A3B-oQ4e](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e)
