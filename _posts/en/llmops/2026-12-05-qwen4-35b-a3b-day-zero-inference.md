---
title: "Choosing Qwen4-35B-A3B weights for your inference runtime"
seo_title: "Choosing Qwen4-35B-A3B weights for your inference runtime | ThakiCloud"
seo_description: "Start with the runtime and hardware, then check image input, context length and memory under concurrent requests."
excerpt: "Start with the runtime and hardware, then check image input, context length and memory under concurrent requests."
date: 2026-12-05
lang: en
tags:
  - qwen4
  - moe
  - quantization
  - gguf
  - mlx
  - vllm
  - sglang
  - local-inference
  - llm-serving
permalink: /en/llmops/qwen4-35b-a3b-day-zero-inference/
categories: [llmops]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/"
---

A four-bit file picked for a desktop GPU may be unreadable by the inference application on a Mac. Before downloading tens of gigabytes, identify the program that will open the weights and the features the service needs.

## Match the file to the runtime

| Format | Precision | Runtime | Target |
|---|---|---|---|
| BF16 | Fixed 16-bit | vLLM·SGLang·transformers | Data center GPUs, quality baseline |
| FP8 | 8-bit | vLLM·SGLang | Data center GPUs, lower memory use |
| GGUF | Q4_K_M(4)·Q6_K(6)·Q8_0(8) | llama.cpp·Llama App | Consumer and edge devices |
| OMLX | oQ (e.g. oQ4e) | oMLX·MLX | Apple Silicon with MTP support |

On a shared GPU server, save reference answers from the baseline first. Replay those requests with a supported lower-precision build and compare the outputs alongside peak memory.

## A text response proves only part of the setup

If the application accepts video or images, submit an example whose answer depends on the visual input. Check that the runtime loaded the matching components and processed the media. A fluent answer to the accompanying text can hide a missing input.

![Processing paths for different input types](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-day-zero-inference/qwen4-35b-a3b-day-zero-inference-fig-io-en.webp)

## Leave space for live requests

![Memory use as concurrent requests increase](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-day-zero-inference/qwen4-35b-a3b-day-zero-inference-fig-bars-en.webp)

Start with one request at the intended context length. Increase concurrency gradually and watch time to first token, peak allocation and failures. A build that just fits while idle may leave too little room for a second user’s cache.

## Sources and further reading

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [qwen4](https://huggingface.co/blog/qwen4)
