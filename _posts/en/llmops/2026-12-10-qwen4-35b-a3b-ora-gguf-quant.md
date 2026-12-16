---
title: "Why a 15.49 GB Qwen4 file needs a 27 GB download"
seo_title: "Why a 15.49 GB Qwen4 file needs a 27 GB download | ThakiCloud"
seo_description: "Ora’s 3.5 bpw package includes a separate n-gram table. Disk, host RAM and GPU memory each cover a different part of the workload."
excerpt: "Ora’s 3.5 bpw package includes a separate n-gram table. Disk, host RAM and GPU memory each cover a different part of the workload."
date: 2026-12-10
lang: en
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - mtp
  - self-hosting
categories: [llmops]
permalink: /en/llmops/qwen4-35b-a3b-ora-gguf-quant/
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-ora-gguf-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-ora-gguf-quant-hero.webp
audiobook: "https://drive.google.com/file/d/1d9KZuj1FX7ZVHYV5F0p8XHwPvXkimOPB/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

The first file you see for the 3.5 bpw Qwen4-35B-A3B build weighs 15.49 GB. Add roughly 11.5 GB for the n-gram table and the download approaches 27 GB. How much of that lands on the GPU?

## Follow the files into memory

| Resource | 3.5bpw | 2.6bpw |
|---|---|---|
| Download (weights + tables) | 27.0 GB | 23.4 GB |
| Weights (first GGUF) | 15.49 GB | 11.87 GB |
| GPU resident | 14.0 GB | 11.1 GB |
| System RAM (tables + embeddings) | 12.6 GB | 11.8 GB |
| Additional memory per context token | ~14 kB | ~14 kB |

The layout keeps the table and some embeddings in host memory. Even a smaller build on a 16 GB card can slow down when the host repeatedly fetches pages from disk.

![Placement of weights, embeddings and n-gram data](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-io-en.webp)

## Add the context you actually use

At roughly 14 kB per token, a 32,000-token request adds about 448 MB. Concurrent requests add their own cache requirements, and the runtime needs temporary buffers.

| Model | Hardware | Without MTP | With MTP | Prompt processing |
|---|---|---|---|---|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s |

Record free host memory and GPU memory after loading, then repeat with a typical long prompt and the intended concurrency. A jump in disk reads during the second run helps explain a slow first token even when the GPU still reports space.

## Sources and further reading

- [Why Qwen4-35B-A3B has about 57 billion parameters in total](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/)
- [Choosing Qwen4-35B-A3B weights for your inference runtime](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
- [Qwen4 multi-token prediction helped long JSON more than code](/tech-blog/en/llmops/qwen4-35b-a3b-mtp-refresh/)
- [Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Which Qwen4 build fits 12 GB, and which retained 99.6%?](/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/)
