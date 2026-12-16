---
title: "How Ora’s two Qwen4 GGUF builds compare on math and tool use"
excerpt: "The 3.5-bit and 2.6-bit builds finished five points apart on AIME25. Their relative performance changed on multi-turn tool calls."
seo_title: "How Ora’s two Qwen4 GGUF builds compare on math and tool use | ThakiCloud"
seo_description: "The 3.5-bit and 2.6-bit builds finished five points apart on AIME25. Their relative performance changed on multi-turn tool calls."
date: 2026-12-10
lang: en
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - llm-serving
  - self-hosting
permalink: /en/llmops/qwen4-35b-a3b-ora-gguf/
categories: [llmops]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-ora-gguf/"
audiobook: "https://drive.google.com/file/d/1MUHGR_42-kvAkqFwlFK6M5GfVQTC47pz/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

Ora’s 3.5 bpw build retained 99.7% of the original Qwen4-35B-A3B average score. The 2.6 bpw version retained 97.9%. Here 100% means matching the baseline, even on a test where the baseline misses questions.

## A closer look at AIME25

The original scored 94.2, the 3.5 bpw build 92.9 and the 2.6 bpw build 87.9. That five-point spread between the smaller files matters for a math service. Multi-turn tool calling changes the ordering, a detail that disappears when both jobs share one average.

| Benchmark | Original | Unsloth 2.5 | Ora 2.6 | GSQ-RCO 3.5 | Ora 3.5 |
|---|---:|---:|---:|---:|---:|
| IFEval | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL single turn | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL multi-turn | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| Score retained | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

![Score retention by task and weight format](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-bars-en.webp)

## Compare speeds on the same machine

Read across a single device row before comparing different hardware. Prompt processing matters most when each request starts with a large document. A long generated answer puts more weight on decode speed.

| Build | Device | MTP off | MTP on | Prompt processing | Max context |
|---|---|---:|---:|---:|---:|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s | 224K |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s | 768K |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s | 448K |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s | 640K |

## Allow space for the shared table

Both versions use roughly 11.5 GB of n-gram data. Check that the common file is present alongside the chosen weights before timing the first run.

```bash
llama-server -hf oracomputing/Qwen4-35B-A3B-Ora-GGUF:2.6bpw -ngl 999 -fa on -c 65536 -ctk q8_0 -ctv q8_0 \
  --spec-type draft-mtp --lazy-mode off --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0
```

## Sources and further reading

- [Why Qwen4-35B-A3B has about 57 billion parameters in total](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/)
- [Which Qwen4 build fits 12 GB, and which retained 99.6%?](/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [Ora release announcement](https://x.com/oracomputing/status/2130718145732280438)
- [@hjguyhan](https://x.com/hjguyhan/status/2130899007107129782)
- [Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen4 multi-token prediction helped long JSON more than code](/tech-blog/en/llmops/qwen4-35b-a3b-mtp-refresh/)
- [Choosing Qwen4-35B-A3B weights for your inference runtime](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
