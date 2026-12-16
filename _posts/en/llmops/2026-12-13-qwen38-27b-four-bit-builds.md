---
title: "Two Qwen3.8 GPTQ builds gave very different unsupported answers"
excerpt: "On 240 questions with missing evidence, one build invented 22 answers. A second build with the same settings invented 87."
seo_title: "Two Qwen3.8 GPTQ builds gave very different unsupported answers | ThakiCloud"
seo_description: "On 240 questions with missing evidence, one build invented 22 answers. A second build with the same settings invented 87."
date: 2026-12-13
tags:
  - Quantization
  - W4A16
  - GPTQ
  - AWQ
  - NVFP4
  - Qwen3.8
  - Reproducibility
author_profile: true
toc: true
toc_label: "Contents"
lang: en
permalink: /en/llmops/qwen38-27b-four-bit-builds/
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen38-27b-four-bit-builds/"
categories:
  - llmops
  - product
---

Imagine asking when a procurement bid closes. The retrieved document lists eligibility requirements but gives no deadline. A plausible date is worse than a clear statement that the date is missing.

## Repeating the same conversion

We applied the same four-bit GPTQ settings twice to Qwen3.8-27B. Across 240 missing-evidence questions, the fabrication rates differed by about 27 percentage points.

| Task | Metric | Difference between builds |
|---|---|---|
| GSM8K English | strict | 3.56 pp |
| GSM8K English | flexible | 2.27 pp |
| GSM8K Korean | strict / flexible | 2.13pp / 1.37 pp |
| Missing evidence in RAG | Fabrication rate | 27.08 pp |

![Differences between two builds produced with the same settings](/tech-blog/assets/images/qwen38-27b-four-bit-builds-fig-io-en.webp)

Comparing a single GPTQ file with a single AWQ file would make it hard to separate the conversion method from variation between builds.

## Could the caller parse the answer?

A math answer can be numerically right yet unusable by a strict parser. Flexible scoring helps identify that gap in both languages.

| | English strict | English flexible | Korean strict | Korean flexible |
|---|---|---|---|---|
| bf16 | 0.5542 | 0.5550 | 0.6149 | 0.6315 |
| W4A16 GPTQ | 0.5133 | 0.5641 | 0.5686 | 0.6505 |
| W4A16 AWQ | 0.4147 | 0.5299 | 0.5921 | 0.6156 |

## Pin the file that passed

On one B200 the smaller W4A16 GPTQ build also took longer to return its first token.

| Build | Peak throughput (tok/s) | Time to first token | Size |
|---|---|---|---|
| NVFP4 (`-NVFP4-GPTQ-txt`) | 3,597.9 | 2.09 s | 30.14GB |
| W4A16 GPTQ | 1,022.8 | 10.66 s | 18.59GB |

Keep the checkpoint hash alongside the inference settings and test questions. When a service starts giving dates for documents that contain none, those records let you replay the request against the exact file that passed review.

## Sources and further reading

- [quantization-rebuild-noise-floor](https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor)
- [Qwen3.8-27B-W4A16-GPTQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ)
- [Qwen3.8-27B-W4A16-AWQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-AWQ)
- [Qwen3.8-27B-Human-KO-Safety-W4A16](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16)
- [Qwen3.8-27B-Human-KO-Safety-NVFP4](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4)
- [Korean safety alignment with HumanKO](/tech-blog/en/research/humanko-korean-safety-alignment-beats-exaone/)
- [Qwen3.8 with NVFP4 weights and FP8 attention](/tech-blog/en/research/qwen38-nvfp4-fp8attn/)
