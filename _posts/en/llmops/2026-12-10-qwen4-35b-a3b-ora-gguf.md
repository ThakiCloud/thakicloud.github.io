---
title: "Qwen4-35B-A3B, Two GGUF Builds: 99.7% on a 24 GB Card, 97.9% on a 16 GB One"
excerpt: "Ora Computing's two quantized builds of Qwen4-35B-A3B (3.5bpw / 2.6bpw). Same-harness retention by benchmark, a four-quantization head-to-head against GSQ-RCO and Unsloth, and the total-download and RAM numbers once the shared n-gram table is counted."
seo_title: "Qwen4-35B-A3B Ora GGUF, 99.7% on 24 GB, 97.9% on 16 GB | ThakiCloud"
seo_description: "Ora Computing's two GGUF builds of Qwen4-35B-A3B: 3.5bpw for 24 GB cards (99.7% retention) and 2.6bpw for 16 GB cards (97.9%), a same-harness comparison against GSQ-RCO and Unsloth, plus serving numbers, total download size, and RAM requirements from the model card."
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
---

If you are trying to run Qwen4-35B-A3B on a single 24 GB or 16 GB card and have to decide which build to download, the missing piece is not the file size. It is the retention by benchmark. Ora Computing released two GGUF builds of this model on December 9. The headline is 99.7% for the 3.5bpw build and 97.9% for the 2.6bpw build, but the model card's per-benchmark table shows where that 1.8pp gap actually sits: math. AIME25 is 92.9 on the 3.5 build and 87.9 on the 2.6 build.

To state the conclusion first: if your workload is math-heavy, the 3.5bpw build is the right pick even on a 24 GB card. The 2.6bpw build is the one that trades 6.3pp of math for a 16 GB card, and for tool-calling agent workloads that price is acceptable. BFCL multi-turn is 54.2, within 2.3pp of the original (56.5).

The base model architecture (roughly 57B MoE, 3B active, 1M context, multimodal) was covered in [Qwen4 open-weight line, arriving as 35B-A3B](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/), and the GSQ-RCO quantization in [GSQ-RCO: a 57B MoE in 12 GB with 99.6% kept](/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/). This post follows only this release: the two builds, the shared n-gram table, and the per-benchmark head-to-head across four quantizations measured on one harness.

## Two builds, one shared table

![Both builds share the same n-gram embedding table (11.5 GB, IQ4_NL). The 3.5bpw build targets 24 GB cards; the 2.6bpw build targets 16 GB cards, and with --lazy-mode off the table stays in system RAM, needing about 12 GB of free RAM.](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-arch-en.webp)
*Two builds, one shared table. The 3.5bpw build goes to a 24 GB card (measured on A10G) and the 2.6bpw build to a 16 GB card (measured on T4), with total downloads of 27.0 GB and 23.4 GB respectively.*

Each build ships as a weights GGUF (15.49 GB / 11.87 GB) plus a shared n-gram embedding table (11.5 GB, IQ4_NL). The base model's 20B n-gram embeddings cannot fit on a consumer card at full precision, so both builds share the same file, taken unchanged from Unsloth's original. With `--lazy-mode off`, the table stays in system RAM while the GPU holds only the weights (11.1 GB / 14.0 GB) and the context (about 14 kB per token). That is what makes the 16 GB card work at all.

The build process has four steps: measuring per-layer quantization sensitivity (imatrix), assigning a GGUF format to each layer within a fixed size budget, post-training quantization on calibration data, and scale tuning for output consistency. That last step was done only for the 3.5bpw build. The base files are Unsloth's GGUFs, and "Ora" is the name of the organization (Ora Computing), not of a quantization method.

Below is the flow from build to serving.

```mermaid
flowchart TB
  A["BF16 original<br/>71.79 GB"] --> B["Per-layer sensitivity<br/>imatrix"]
  B --> C["Format assignment<br/>within budget + PTQ"]
  C --> D["3.5bpw build<br/>15.49 GB"]
  C --> E["2.6bpw build<br/>11.87 GB"]
  D --> F["Shared n-gram table<br/>11.5 GB, IQ4_NL"]
  E --> F
  F --> G["Kept in system RAM<br/>--lazy-mode off"]
  G --> H["T4 16 GB, A10G 24 GB, M6 32 GB<br/>50 to 128 tok/s (MTP on)"]
```

## In plain terms

Picture a large library that does not fit in one room. The 71.8 GB original library is the BF16. Quantization is the act of re-shelving it according to how often each book is used: frequently used books keep detailed shelf labels, rarely used ones get abbreviated ones.

Two editions then come out of that: the full edition (3.5bpw) for 24 GB cards and the economy edition (2.6bpw) for 16 GB cards. Both editions share one card catalog, the n-gram table (11.5 GB). The catalog lives in the storage room (system RAM) while only the books go on the shelves (GPU). That is why the 15.5 GB and 11.9 GB in the tweet are weights files only. Add the catalog and the total downloads are 27.0 GB and 23.4 GB.

## 99.7 vs 97.9, where the 1.8pp sits

![Accuracy retention on the same harness. Every GGUF is dequantized to BF16 with the same layout and evaluated on vLLM nightly 0.35.0rc1 (self-reported by the card).](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-bars-en.webp)
*Four quantizations, one harness. Accuracy retention versus the original (BF16). Ora 3.5bpw leads at 99.7%; the 2.6bpw build follows at 97.9%.*

The card evaluates four quantizations on the same harness: the original BF16, Unsloth UD-IQ2_XXS, ISTA GSQ-RCO IQ3_XXS, and the two Ora builds. Every GGUF is dequantized to BF16 with the same layout, and the evaluation engine is vLLM nightly (0.35.0rc1). Differences between models are recorded as paired differences, with 95% intervals.

| Benchmark | Original | Unsloth 2.5 | Ora 2.6 | GSQ-RCO 3.5 | Ora 3.5 |
|---|---:|---:|---:|---:|---:|
| IFEval | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL single-turn | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL multi-turn | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| Retention | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

Three things to read out of it.

First, no build wins everywhere. IFEval (instruction following) is led by the Unsloth 2.5 build at 80.4, and MBPP+ (code) by GSQ-RCO at 88.9. Retention is a composite whose aggregation method the card does not publish, so the per-benchmark table is what actually decides.

Second, the head-to-head between the two 3.5-class builds. Math (AIME25) is a tie at 92.9, and on tool calling (BFCL multi-turn) Ora 3.5 leads with 56.1 against GSQ-RCO's 49.2, a 6.9pp gap. This is the part that updates the December 7 GSQ-RCO post with numbers. That post compared the GSQ-RCO headline against its own card; this is the first same-harness cross-comparison.

Third, where the 2.6 build sits. It drops 6.3pp on AIME25, but it is 1.9pp above the original on IFEval (79.7 vs 77.8), and within 0.1pp on BFCL single-turn (79.2 vs 79.3). The 2.6 build is not "the weaker model". It is a build that trades math for size.

## Download size, free RAM, and the command

![Three numbers to settle before clicking download: total download size, free system RAM, and the MTP speedup (self-reported by the card).](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-io-en.webp)
*Three numbers before the download. 27.0 GB total for the 3.5bpw build, about 12 GB of free system RAM for the 2.6bpw build, and 18~36% speedup from MTP for 0.49 GB on GPU.*

The 15.5 GB and 11.9 GB in the tweet are the weights files only. With the shared table, total downloads are 27.0 GB and 23.4 GB. On a 16 GB card, the GPU holds 11.1 GB of weights, the n-gram table stays in system RAM, and you need about 12 GB of free RAM (token embeddings plus table, 11.8 GB for the 2.6 build). Long-context workloads add roughly 14 kB per token, so keep headroom beyond that.

Latency, from the card's measurements, single request, whole model on GPU:

| Build | Device | MTP off | MTP on | Prompt processing | Max context |
|---|---|---:|---:|---:|---:|
| 2.6bpw | T4 16 GB | 50 tok/s | 59 tok/s | 975 tok/s | 224K |
| 2.6bpw | M6 32 GB | 54 tok/s | 67 tok/s | 959 tok/s | 768K |
| 3.5bpw | A10G 24 GB | 94 tok/s | 128 tok/s | 3,304 tok/s | 448K |
| 3.5bpw | M6 32 GB | 49 tok/s | 64 tok/s | 852 tok/s | 640K |

MTP (multi-token prediction) costs 0.49 GB on GPU and buys an 18~36% generation speedup (at 4K context). The T4 and A10G rows use the card's sampling settings; the M6 rows are greedy. That MTP pays more on the 3.5 build (94 to 128, +36%) than on the 2.6 build (50 to 59, +18%) is a number worth re-checking for your own context lengths and workloads.

Serving command (llama.cpp b13045+, verbatim from the card):

```bash
llama-server -hf oracomputing/Qwen4-35B-A3B-Ora-GGUF:2.6bpw -ngl 999 -fa on -c 65536 -ctk q8_0 -ctv q8_0 \
  --spec-type draft-mtp --lazy-mode off --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0
```

Swap the tag to `:3.5bpw` for the 3.5 build. Add `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` for image input. The card also lists vLLM, Ollama, and Docker model run examples (BF16 tag).

## In Metis serving, in Paxis execution economics

For Metis, this release adds a "single consumer card" tier to the Qwen4-35B-A3B serving catalog. A 57B-class MoE served at 50 to 128 tok/s on T4/A10G-class hardware, and a 97.9% build on 16 GB-class cards for lighter workload nodes. If the catalog carries both builds, the numbers point to 3.5bpw as the default for 24 GB class, 2.6bpw for 16 GB class, and benchmark-profile routing between them as the next step.

For Paxis, it is execution economics. Agent steps concentrate on tool calling and structured output. On those benchmarks, both Ora builds stay within 0.1 to 2.3pp of the original (BFCL single-turn 79.2/79.9 vs 79.3, multi-turn 54.2/56.1 vs 56.5). The place where the 2.6 build gives up 6.3pp is math-heavy reasoning steps. Paxis can point tool-centric steps at a 2.6 build on 16 GB card nodes and math-centric reasoning at a 3.5 build, gaining a hardware-cost option without materially lowering agent step quality. Execution economics, the ability to run more steps for the same inference cost, is where cheaper serving shows up.

All of these numbers are self-reported by the card. We have not re-measured them on ThakiCloud hardware, so any real serving decision should re-run our own workloads with our own sampling settings first. The December 10 MTP post carries the same caveat.

## Three things to know before running

First, **the retention figures are self-reported by the releasing party**. The benchmarks use one harness and paired differences, but the aggregation method behind the retention number is not published, and there is no independent third-party replication yet. The 2.6 build's 6.3pp AIME25 drop is the largest deviation in the table, so if your workload is math-centric, re-measuring with your own prompts is a requirement, not an option.

Second, **this release is part 1 of a 4-part thread**. The tweet is (1/4), and the remaining parts may add detail. This post is based on the model card content only.

Third, **the artifact is HF-only**. There is no public GitHub repository, and inference runs through llama.cpp (b13045+). The n-gram table and vision projector are Unsloth's original files, with third-party components listed in the NOTICE. The license is Apache-2.0, the same as the base model.

## Bottom line

Two builds, one yardstick. The 3.5bpw build for 24 GB cards gives up 0.3% of the original (99.7%, a math tie). The 2.6bpw build for 16 GB cards trades 6.3pp of math for size (97.9%), and even there it keeps its edge over the 2.5-class on tool calling. The decision variable is not the size, and not the bpw. It is which benchmark your workload actually lives on.

The first experiment you can run today is one: pull the build that matches your card, serve it with the card's command, and re-run the one benchmark your workload depends on most. When that number fits inside your capacity plan, the question of which build serves the next flagship MoE stops being a question of headlines.

- Tweet: [@oracomputing release (1/4)](https://x.com/oracomputing/status/2130718145732280438) (RT [@hjguyhan](https://x.com/hjguyhan/status/2130899007107129782))
- Model card: [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF) (Apache-2.0)
- Base model: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- GSQ-RCO post: [GSQ-RCO: a 57B MoE in 12 GB with 99.6% kept](/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- MTP post: [Qwen4-35B-A3B: the December 7 MTP-only update](/tech-blog/en/llmops/qwen4-35b-a3b-mtp-refresh/)
- Day-zero serving post: [Qwen4-35B-A3B day-zero inference](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
