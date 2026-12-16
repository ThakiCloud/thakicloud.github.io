---
title: "Why one Qwen4 GGUF repository logged 11.25 million downloads"
excerpt: "Two days after release, a community repository’s count dwarfed the official figure. The counters track repositories, making user preferences hard to infer."
seo_title: "Why one Qwen4 GGUF repository logged 11.25 million downloads | ThakiCloud"
seo_description: "Two days after release, a community repository’s count dwarfed the official figure. The counters track repositories, making user preferences hard to infer."
date: 2026-12-06
last_modified_at: 2026-12-06
author_profile: true
toc: true
toc_label: "Table of Contents"
toc_icon: "robot"
tags:
  - qwen4
  - uncensored
  - abliteration
  - open-weight
  - huggingface
  - gguf
  - self-hosting
  - model-provenance
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/en/news/qwen4-35b-a3b-uncensored-takeover/"
lang: en
---

About two days after Qwen4 appeared on Hugging Face, the official repository showed roughly 100,000 downloads. One community GGUF repository showed about 11.25 million. Did a hundred times as many people choose that conversion?

## Inspect what each repository contains

| Repository | Contents | Total downloads (Dec 6) |
|---|---|---|
| unsloth/Qwen4-35B-A3B-GGUF | Quantization variants | 11,246,009 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | abliterated | 1,876,298 |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | abliterated | 228,587 |
| Qwen/Qwen4-35B-A3B | Official weights | 102,783 |

A single repository can host a range of quantizations. A download count cannot tell us which file each person kept, how many people tried multiple builds or how often the resulting model served requests.

![What changes when a model is converted for distribution](/tech-blog/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-arch-en.webp)

## Which Qwen4 answered the request?

Two files carrying the same family name can differ in precision, conversion settings and runtime support. A change in output may come from any of those choices.

Keep the owner, repository, revision, filename and hash in the deployment record. If a response changes after an upgrade, those details let a developer recover the previous artifact and compare it with the new one. A popularity ranking cannot reconstruct that comparison.

## Sources and further reading

- [Why Qwen4-35B-A3B has about 57 billion parameters in total](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/)
- [Choosing Qwen4-35B-A3B weights for your inference runtime](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
- [How abliteration changes refusal behavior](/tech-blog/en/research/abliteration-refusal-direction-explained/)
- [Fitting Qwen4 27B into 16 GB](/tech-blog/en/llmops/qwen4-27b-16gb/)
- [Model provenance and audit trail](/tech-blog/en/agentops/model-provenance-and-audit-trail/)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- [Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [x.com/hjguyhan/status/2129425996537536674](https://x.com/hjguyhan/status/2129425996537536674)
