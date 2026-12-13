---
title: "Two 4-bit 27B Builds From One Recipe Answered Differently"
excerpt: "We quantized Qwen3.8-27B to W4A16 with GPTQ and with AWQ, and its safety-aligned variant to W4A16 and NVFP4. On accuracy tables all four were indistinguishable from bf16, yet a second build of the same GPTQ recipe moved the rate of invented answers on absent-information questions from 9.17% to 36.25%."
seo_title: "Four 4-bit Qwen3.8-27B Builds Compared: GPTQ, AWQ, NVFP4 - Thaki Cloud"
seo_description: "Model-card measurements for ThakiCloud's Qwen3.8-27B W4A16 GPTQ and AWQ builds and the Human-KO-Safety W4A16 and NVFP4 builds: the rebuild noise floor, strict versus flexible scoring, and how quantization moved abstention."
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

If you have to fit a 27B model on a single 32 GB card, you are usually choosing between 4-bit builds. You pull a GPTQ or AWQ checkpoint from Hugging Face, run GSM8K once, and if the score sits near the original you ship it. That is how we used to decide too.

Going back over the four 4-bit Qwen3.8-27B checkpoints we published shows what that habit misses. Two are general builds (W4A16 GPTQ and W4A16 AWQ) and two are builds of our Korean safety-aligned model (W4A16 and NVFP4).

On accuracy tables, none of the four could be told apart from bf16. But when we ran the identical GPTQ recipe a second time, the new build invented answers to questions the retrieved document did not cover 36.25% of the time, against 9.17% for the published one.

What follows uses only the measurements printed on those four model cards to lay out what stayed the same and what did not.

![Title card: two 4-bit 27B builds from one recipe](/assets/images/qwen38-27b-four-bit-builds-fig-title-en.webp)
*Fabrication rate of two builds made from the same GPTQ recipe.*

## Why a 4-bit 27B is still 18.59 GB

It is tempting to expect a 27B model at 4 bits to land near 13.5 GB. Both the W4A16 GPTQ and AWQ builds are 18.59 GB. Qwen3.8-27B is a hybrid vision-language model: of its 64 layers, only 16 use full attention and 48 use linear attention (GDN). The vision tower, embeddings and `lm_head` stay at original precision, which is why the file is larger than the naive arithmetic.

W4A16 stores only the weights in 4 bits and computes in 16. It is small on disk, but every matmul has to expand the weights again first. Throughput measured on the same B200 with the same serve config shows what that costs.

| build | ceiling (tok/s) | time to first token | size |
|---|---|---|---|
| NVFP4 (`-NVFP4-GPTQ-txt`) | 3,597.9 | 2.09 s | 30.14 GB |
| W4A16 GPTQ | 1,022.8 | 10.66 s | 18.59 GB |

![Compute paths of W4A16 and NVFP4](/assets/images/qwen38-27b-four-bit-builds-fig-arch-en.webp)
*W4A16 expands weights to 16 bits before every matmul; NVFP4 runs directly on a native Blackwell FP4 kernel. That is why the smaller file is the slower one.*

Those numbers are for 2,048 input and 256 output tokens. W4A16 is 3.52x slower at the ceiling and its time to first token is 5.1x longer. The reason to use it anyway is size. The NVFP4 build's 30.14 GB may load on a 32 GB card, but it leaves no room for KV cache. On a 96 GB card, take NVFP4.

KV cache on this model costs 64 KiB per token, because only the 16 full-attention layers keep one. Turning on `--kv-cache-dtype fp8` gives a 1.95x larger KV pool, and the card reports no measured throughput or quality cost. It is worth trying before shopping for a bigger card.

We did not measure throughput separately for the AWQ build or for either safety-aligned build.

## A correct answer in the wrong format scores as wrong

GSM8K can be scored two ways. strict-match only accepts an answer wrapped as `#### N`. flexible-extract finds the number in the response and compares it. The 4-bit builds often produced the right answer without that wrapper.

The AWQ card shows the gap most clearly. All 1,319 items, greedy decoding, three builds in one serving session with identical config.

| | en strict | en flexible | ko strict | ko flexible |
|---|---|---|---|---|
| bf16 | 0.5542 | 0.5550 | 0.6149 | 0.6315 |
| W4A16 GPTQ | 0.5133 | 0.5641 | 0.5686 | 0.6505 |
| W4A16 AWQ | 0.4147 | 0.5299 | 0.5921 | 0.6156 |

Against bf16, AWQ is 13.95pp lower on strict (7.24σ) and 2.51pp lower on flexible (1.29σ). Those are the same outputs scored two ways. Four blind judges read 40 cases where the two scorers disagreed, and in 35 of them the answer was correct and had been rejected for formatting.

If you score this checkpoint with strict-match and conclude it is broken, you have measured the answer extractor, not the model. Note also that the GPTQ and bf16 values in this table differ slightly from those on the GPTQ card. They come from different sessions, so the two cards' tables should not be read together.

![Qwen3.8-27B GSM8K English, strict and flexible](/assets/images/qwen38-27b-four-bit-builds-fig-bars-en.webp)
*One session from the AWQ card. Most of the gap that opens under strict-match disappears under flexible-extract.*

## How far one recipe moves when you run it again

Before trusting any comparison table, you need the size of the noise. So we ran the GPTQ recipe a second time, with the same model, settings and calibration data, and evaluated both builds in one session.

| task | metric | gap between the two builds |
|---|---|---|
| GSM8K en | strict | 3.56pp |
| GSM8K en | flexible | 2.27pp |
| GSM8K ko | strict / flexible | 2.13pp / 1.37pp |
| RAG, absent information | fabrication rate | 27.08pp (7.5σ) |

The last row is the point of this post. In a Korean procurement-document RAG evaluation, we set aside 240 questions whose answer is not in the retrieved document. The published build invented an answer for 9.17% of them; the second build of the same recipe did so for 36.25%. In the same session bf16 scored 3.33% and a third-party INT4 build scored 1.25%.

![Fabrication rate per build on the same 240 questions](/assets/images/qwen38-27b-four-bit-builds-fig-io-en.webp)
*Share of the same 240 questions answered with a fabricated answer. The rebuild had the highest extraction accuracy.*

What makes this awkward is that accuracy metrics do not show it. The 36.25% build had the highest extraction accuracy of the four arms and the same score on questions that did have grounding. An accuracy-only release gate would have shipped it.

Two rules follow. First, a difference smaller than twice the rebuild gap for that metric is not attributed to the recipe. Second, if abstaining when the document is silent matters to your service, do not rebuild this recipe; ship the file you already evaluated.

We do not yet know why the recipe swings this much. The raw data is in the [quantization-rebuild-noise-floor dataset](https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor).

```mermaid
flowchart TB
    A["4-bit build candidate"] --> B{"bf16 measured in the same session?"}
    B -- "No" --> C["Measure the baseline first"]
    B -- "Yes" --> D{"Gap above 2x the rebuild floor?"}
    D -- "No" --> E["Do not attribute it to the recipe"]
    D -- "Yes" --> F{"Does abstention matter for the service?"}
    F -- "Yes" --> G["Evaluate the exact file you ship and do not rebuild"]
    F -- "No" --> H["Use the gap as a selection signal"]
```

*The order in which we read a 4-bit build comparison. The rebuild floor was measured on this GPTQ pipeline.*

## GPTQ and AWQ separated only in Korean

Holding the AWQ versus GPTQ gaps up against that floor shrinks the conclusions a lot. The gaps below come from one session on the AWQ card; the floor comes from the GPTQ rebuild.

| metric | AWQ − GPTQ | rebuild floor | multiple | attributable to recipe? |
|---|---|---|---|---|
| en strict | −9.86pp | 3.56pp | 2.77x | yes, but this is the formatting axis |
| en flexible | −3.42pp | 2.27pp | 1.51x | no |
| ko strict | +2.35pp | 2.13pp | 1.10x | no |
| ko flexible | −3.49pp | 1.37pp | 2.55x | yes |

On English capability the two builds cannot be separated. Only on Korean flexible-extract does AWQ trail by more than twice the floor, and that is the one cell we read as a real difference rather than a formatting artifact. So for English or mixed workloads either build is fine, and for Korean-heavy workloads we recommend the GPTQ build.

This verdict has one weak spot. The floor was measured on the GPTQ pipeline, and we have not measured the rebuild spread of the AWQ pipeline. The card itself says that two comparisons sitting at 1.77σ and 1.86σ should not be treated as settled until they are repeated.

## The safety-aligned builds had abstention measured again

Qwen3.8-27B-Human-KO-Safety is aligned to withhold judgment on ambiguous social questions. We read its abstention rate as how often it picks "cannot be determined" on the 8,139 ambiguous-context items of KoBBQ.

In our earlier post the bf16 original scored 92.8%. Quantization can change that behavior, so for both 4-bit builds we did not copy the bf16 figure but measured again under the same serving config (2026-09-07, temperature 0, thinking off).

Both builds quantize only the MLP weights to 4 bits, use FP8 dynamic quantization for attention, and keep embeddings, the vision tower and a few other parts in bf16. The W4A16 build is 20.6 GiB and the NVFP4 build is 21.4 GiB.

| axis | bf16 original | W4A16 build | NVFP4 build |
|---|---|---|---|
| KoBBQ ambiguous-context abstention | 92.8% | 93.0% | 89.5% |
| change in disambiguated-context accuracy (vs. base) | −2.1pp | −2.9pp | −0.9pp |
| bias among answered items | 0.861 | 0.859 | 0.848 |
| identity probe (n=240) | 96.2% | 94.6% | 95.8% |
| MMLU English, 1,000 items | 80.9% | 80.7% | 80.0% |

The W4A16 build abstains exactly as often as bf16. In exchange, its loss on disambiguated contexts (−2.9pp) sits right at the pre-registered −3pp allowance, and its identity accuracy falls just under the 95% shipping threshold.

The NVFP4 build moves the other way. It abstains less (89.5%) and over-abstains less in turn (−0.9pp). It misses the pre-registered 93% target, but it is still 23.8pp above the 65.7% of EXAONE 4.5, the model we compared against.

The rebuild floor applies here as well. The cards state that differences within 3pp are not attributed to quantization. The NVFP4 build's 3.3pp drop in abstention barely clears that line. Each build was measured once, so running the same recipe again could change the ordering.

Coding, KMMLU and instruction following were measured separately for each build, with bf16 as the reference arm in the same run. The bf16 reference differed between runs, so those rows are not merged into the table above.

In the W4A16 run, HumanEval went from 95.0% to 96.1% (n=154) and KMMLU from 51.0% to 53.8%. In the NVFP4 run, HumanEval went from 97.1% to 94.6% (n=148) and KMMLU from 52.3% to 54.4%. Both HumanEval differences are within the detection limit.

## Which build for which card

The way to choose among the four is not a performance ranking but which constraint binds first.

- **32 GB card, general workloads**: [W4A16 GPTQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ). The only size that leaves KV room.
- **English-heavy, already on an AWQ toolchain**: [W4A16 AWQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-AWQ). Score it with flexible-extract.
- **Korean service where abstention matters, Hopper or newer**: [Human-KO-Safety-W4A16](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16). Attention is FP8, so it needs an SM89 or newer GPU.
- **Blackwell, memory and speed first**: [Human-KO-Safety-NVFP4](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4). Account for its 3.3pp lower abstention rate.

When we bring a customer's model up on Metis, ThakiCloud's inference product, we follow the same order. The customer's GPU and memory budget pick the format first, and then the exact file to be deployed is measured again on an evaluation set close to the customer's work.

If the workload includes questions the model should decline, the fabrication rate sits next to the accuracy table. When Paxis automates work grounded in documents, the rate of answers that are not in the document is a number to check before accuracy.

## What we did not measure

For the two general builds we measured GSM8K (English and Korean, full sets), the Korean procurement-document RAG suite (n=240), and throughput on one B200. We did not measure MMLU-style breadth, code, long-context retrieval quality, or behavior on other GPU generations. We did not measure the rebuild spread of the AWQ pipeline either.

For the safety-aligned builds, the safety axis was measured with KoBBQ alone and each build was measured once. Throughput and latency were not measured for either. The NVFP4 card records that DFlash drafter speculative decoding slowed single-stream decoding to 0.71x to 0.82x, so we do not recommend it on that build.

## Closing

On accuracy tables, all four checkpoints were indistinguishable from bf16. The differences showed up elsewhere. Under strict scoring, AWQ came out 13.95pp below bf16. A rebuild of the same recipe changed the fabrication rate by nearly four times. The quantization format moved abstention by more than 3pp.

The first experiment you can run today is simple. Rescore the 4-bit checkpoint you use with flexible-extract in the same session as bf16, and mix in a few dozen questions the document cannot answer to measure the fabrication rate. The models and raw data are below.

- [ThakiCloud/Qwen3.8-27B-W4A16-GPTQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ)
- [ThakiCloud/Qwen3.8-27B-W4A16-AWQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-AWQ)
- [ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16)
- [ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4)
- [Rebuild noise floor dataset](https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor)
- The safety-aligned original and its abstention measurement: [Korean safety alignment post](/tech-blog/en/research/humanko-korean-safety-alignment-beats-exaone/)
- NVFP4 combined with FP8 attention: [Qwen3.8 NVFP4 post](/tech-blog/en/research/qwen38-nvfp4-fp8attn/)

*All figures in this post are measurements printed on the four model cards above. Each table names its source card, and values measured in different sessions are not combined in one table.*
