---
title: "Qwen4 multi-token prediction helped long JSON more than code"
seo_title: "Qwen4 multi-token prediction helped long JSON more than code | ThakiCloud"
seo_description: "One GGUF comparison showed a gain of 39 tokens per second for long JSON and four for code. Measuring the December 7 update takes a different test."
excerpt: "One GGUF comparison showed a gain of 39 tokens per second for long JSON and four for code. Measuring the December 7 update takes a different test."
date: 2026-12-10
lang: en
tags:
  - qwen4
  - mtp
  - speculative-decoding
  - llm-serving
  - gguf
  - llama.cpp
  - inference-optimization
permalink: /en/llmops/qwen4-35b-a3b-mtp-refresh/
categories: [llmops]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-mtp-refresh/"
---

The December 7 Qwen4-35B-A3B update changed the multi-token prediction module and left the main weights intact. If your runtime never loads the auxiliary module, start by checking whether the changed file is even in use.

## Why output format matters

MTP proposes several tokens for the main model to verify together. A predictable sequence of keys and delimiters can offer more reusable guesses than a new block of code.

![How the main model checks proposed tokens](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-arch-en.webp)

MindStudio compared a three-bit GGUF on a 48 GB card with a 64K context setting. Enabling MTP took code from 112 to 116 tokens per second and long JSON from 110 to 149.

![Decode speed with MTP disabled and enabled](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-bars-en.webp)

## Isolate the module revision

An on/off comparison includes the benefit of MTP itself. To measure the update, leave MTP enabled and swap only the old and new modules. Keep the prompts, main weights and runtime fixed, and compare accepted tokens as well as elapsed time.

```bash
# Download the GGUF repository containing the updated MTP module.
huggingface-cli download ggml-org/Qwen4-35B-A3B-GGUF

# Load the main model and the MTP module together for speculative decoding.
# See the llama.cpp MTP documentation and repository README for flags.
```

## Sources and further reading

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [MindStudio Qwen4 35B-A3B MTP speedup](https://www.mindstudio.ai/blog/qwen4-35b-a3b-mtp-speedup-gguf)
- [Choosing Qwen4-35B-A3B weights for your inference runtime](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
