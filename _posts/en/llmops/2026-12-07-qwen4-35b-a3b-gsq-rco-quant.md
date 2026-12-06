---
title: "GSQ-RCO: a 57B MoE under 12GB, keeping 99.6% of its score"
excerpt: "IST Austria's GSQ-RCO applies a 3.25-bit non-uniform GGUF quantization to Qwen4-35B-A3B. We set the release headline ('under 12GB', '99%') next to the model-card numbers."
seo_title: "Qwen4-35B-A3B GSQ-RCO, 99.6% recovery at 3.25bpw | ThakiCloud"
seo_description: "GSQ-RCO non-uniform GGUF quantization of Qwen4-35B-A3B under 12GB. 99.6% recovery at 3.25bpw, imatrix plus Gumbel-Softmax plus Riemannian-manifold budget, per-build on-GPU and recovery numbers, and ThakiCloud serving-layer implications."
date: 2026-12-07
lang: en
tags:
  - qwen4
  - quantization
  - gsq-rco
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - self-hosting
categories: [llmops]
permalink: /en/llmops/qwen4-35b-a3b-gsq-rco-quant/
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-gsq-rco-quant-hero.webp
---

The infrastructure or ML engineer who has to run a flagship model on their own hardware faces one question this week. To run Qwen4-35B-A3B on a single 12GB VRAM card, they need to know how far they can quantize before quality falls apart. At BF16, the core weights alone take 69GB on-GPU. Standard 2.5-to-3.5-bit quantization left two things open: how much quality survives, and which build the phrase "under 12GB" actually points to.

GSQ-RCO is a public quantization that answers with numbers. Michael Helcig and Alireza Dadgarnia at IST Austria applied it to Qwen4-35B-A3B, shipped it as GGUF, and got 99.6% recovery versus the BF16 base at 3.25bpw. The key conclusion is one sentence: "under 12GB" and "99%" are not the same build. This post splits the two phrases with the model-card numbers, then reads why 3.25bpw holds up, through the two methods it is built from, GSQ and RCO.

The base model architecture (57B MoE, hybrid attention, 1M context) and the H200 serving numbers are covered in [the Qwen4 open-weight line, arrived as 35B-A3B](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/). This post follows only the quantization path: where the headline and the card disagree, the difference between on-GPU and file size, and how this quantization lands in ThakiCloud's serving layer.

![Qwen4-35B-A3B GSQ-RCO GGUF. The claim that a 57B MoE fits in 12GB while keeping 99.6% of its score, set next to the measured 99.6% recovery at 3.25bpw versus BF16.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-title-en.webp)
*Qwen4-35B-A3B GSQ-RCO GGUF (ISTA-DASLab). The claim that a 57B MoE fits in 12GB while keeping 99.6% of its score, set next to the measured 99.6% recovery at 3.25bpw versus BF16.*

## GSQ and RCO: two methods have to meet for 3.25bpw to hold

GSQ-RCO is, as the name says, two papers' methods chained together. GSQ is "GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling" (arXiv 2604.18556); it jointly learns the per-coordinate grid assignments and the per-group scales using a Gumbel-Softmax relaxation. RCO is "Model Compression with Exact Budget Constraints via Riemannian Manifolds" (arXiv 2605.00649); it keeps the spending level (the bit budget) exact through curvature-aware updates while reducing the genuine performance error. The reason the two land in the same quantization is visible here. GSQ learns *where to spend which precision*; RCO keeps *the total sum at exactly 3.25bpw*.

This release differs from a standard GGUF quantizer in three ways. First, it is **non-uniform, per-tensor**. Instead of giving every tensor the same bits, it distributes bits by per-tensor sensitivity measured with an imatrix, fed in 1,000 chunks of 4,096 tokens to estimate which tensors are more sensitive. Second, it keeps **15 MTP tensors** set apart, adding +0.35GB, bringing the base model's multi-token-prediction heads into the quantization range. Third, this is a MoE with 256 routed experts per layer, so the decision space of "which expert gets how many bits" is far larger than in a dense model.

```mermaid
flowchart TB
  A["BF16 weights<br/>core 34.53B + embeddings"] --> B["imatrix<br/>per-tensor sensitivity, 1000x4096 tokens"]
  B --> C["GSQ<br/>Gumbel-Softmax learns grid + scale"]
  C --> D["RCO<br/>exact 3.25bpw on a Riemannian manifold"]
  D --> E["non-uniform GGUF<br/>per-tensor bits + 15 MTP tensors"]
  E --> F["output<br/>99.6% recovery · 14.03GB on-GPU"]
```

![The two paths that both land at 3.25bpw. A standard UD quantizer rounds every tensor on a fixed grid; GSQ-RCO measures sensitivity with an imatrix, then GSQ learns the grid and scales and RCO keeps the exact bit budget.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-arch-en.webp)
*The two paths that both land at 3.25bpw. A standard UD quantizer rounds every tensor on a fixed grid; GSQ-RCO measures sensitivity with an imatrix, then GSQ learns the grid and scales and RCO keeps the exact bit budget.*

## 12GB is the 2.75bpw build; 99.6% is the 3.25bpw build

The release headline reads "under 12GB, over 99% of the base at 3.25bpw." Open the model card and the two numbers come from **different builds**. The card provides four builds.

| Build | bpw | File size | On-GPU | Task avg | vs BF16 | AIME25 | GPQA-D | LCB v6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_S | 2.75 | 13.39GB | 11.88GB | 82.25 | 96.8% | 92.33 | 86.03 | 68.38 |
| Q2_K_XL | 3.00 | 14.46GB | 12.96GB | 83.05 | 97.7% | 92.67 | 87.54 | 68.95 |
| IQ3_XXS | 3.25 | 15.54GB | 14.03GB | 84.59 | 99.6% | 95.00 | 87.54 | 71.24 |
| IQ3_S | 3.50 | 16.61GB | 15.11GB | 84.24 | 99.1% | 94.33 | 86.20 | 72.19 |
| Base (BF16) | 16 | n/a | 69.06GB | 84.97 | 100.0% | 95.33 | 88.72 | 70.86 |

The build where "under 12GB" holds is **IQ2_S (2.75bpw)**. It is 11.88GB on-GPU, below 12GB, but recovery is 96.8% and AIME25 is 92.33, three points under the base (95.33). The build where "99.6%" holds is **IQ3_XXS (3.25bpw)**. Recovery is 99.6% and AIME25 is 95.00, within 0.33 of the base, but on-GPU is 14.03GB. Read as one sentence, then, "99.6% under 12GB" is a combination this card does not have. To get under 12GB you must drop recovery to 96.8%; to hold 99.6% you need 14GB on-GPU.

![Recovery versus BF16 per build. The 3.25bpw build (IQ3_XXS) is the highest at 99.6%; the 2.75bpw build (IQ2_S) that fits under 12GB is 96.8%. The x-axis starts at 90%.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-bars-en.webp)
*Recovery versus BF16 per build. The 3.25bpw build (IQ3_XXS) is the highest at 99.6%; the 2.75bpw build (IQ2_S) that fits under 12GB is 96.8%.*

![What each build returns. The same BF16 input at different bit budgets yields the 12GB build (96.8% recovery) and the 99.6% build (14.03GB on-GPU). AIME25 shows how much of coding reasoning is kept.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-io-en.webp)
*What each build returns. The same BF16 input at different bit budgets yields the 12GB build (96.8% recovery) and the 99.6% build (14.03GB on-GPU).*

The 69.06GB base figure reads as separate arithmetic. It is not all 57B parameters. It is the core weights, roughly 34.53B with the token embedding excluded, held in BF16 (2 bytes per weight) (34.53 × 2 = 69.06). The PLE and embedding tables sit outside this number, and the oMLX path moves that table to SSD. So "12GB" is the **core-weight footprint, not the whole-serving footprint**.

## In plain terms

GSQ-RCO is like turning a 16-bit audio CD into MP3. Shrink the file naively and you cut the parts you barely hear. GSQ-RCO first measures **which band matters** (the imatrix), then applies a different compression rate per band (GSQ), and finally tunes the whole thing to keep the original as intact as possible inside a **fixed file size** (3.25bpw) (RCO). "99.6% recovery" means that file sounds almost indistinguishable from the original.

I keep the analogy to the end. "Under 12GB" is the **smaller file** (2.75bpw) of the same track, and that file's preservation rate is 96.8%. "99.6%" is the measurement of how much of the original the **larger file** (3.25bpw) kept. File size and preservation rate are not the same axis; they are the axis of a trade-off.

## Where this quantization lands in ThakiCloud

Through the ai-platform lens, the card hands us the shape of serving metadata. First, a **quantization ladder can be registered per tier**. If the model registry keeps "how many bpw, how many GB on-GPU, what percent of BF16" as first-class fields, it can present the right build the moment a customer picks hardware. This card is already a table of exactly that shape.

Second, **separating on-GPU from file size** is practical for capacity planning. The file is 15.54GB but on-GPU is 14.03GB, and both are core-weight figures. If embeddings stay resident in memory, the real serving footprint is larger; if you take the oMLX-style path that pushes them to SSD, it changes again. A serving platform's sizing should run on on-GPU and on where the embeddings live (memory vs SSD), not on file size.

Third, the **12GB tier** is the on-prem/edge boundary. Once the core weights go under 12GB, a flagship MoE at 96.8% can be served on an existing workstation card instead of a data-center GPU. That is one more row in the "which card serves what" choices for self-hosting.

Through the Paxis lens it is execution economics. With core weights at 12~14GB, the model tier for an agent workload can live in a sandbox or on the edge. Paxis is ThakiCloud's Agent-Native Cloud; it runs skills and tools in isolated sandboxes and pushes every action through a policy gate and audit log. What this quantization changes is the **hardware floor** of the model that goes into that sandbox. When the floor drops, the same workflow runs on a cheaper node, which is the execution economics of the automation.

## Three things to know before you run it

First, **recovery is the card's self-reported metric**. It is an aggregate of task-averaged score as a percent of BF16; the per-task numbers (AIME25, GPQA-D, LCB v6) matter more than the aggregate. At IQ3_XXS, AIME25 is within 0.33 of the base, but GPQA-D is 87.54, 1.18 under the base (88.72), and LCB v6 is 71.24, actually 0.38 above it. There is spread hiding behind the 99.6% average.

Second, **"12GB" is the core-weight footprint**. The on-GPU numbers exclude the token embedding and the PLE table. If those tables stay resident, the whole-serving footprint is larger; if you take the oMLX-style path that moves them to SSD, it changes. When you cite "runs on a 12GB card," state first what that 12GB includes and what it excludes.

Third, **these are llama.cpp GGUF numbers**. The GSQ-RCO GGUF is a format tuned for local and edge inference; the data-center path that serves on H200 with vLLM and SGLang uses a different quantization (FP8, BF16). The data-center serving numbers of the base model were covered in the earlier post; the 99.6% here is not the 99.6% of that path.

## To close

What GSQ-RCO shows is not "99% at 12GB." It is a number-for-number account of how the preservation rate changes as you change the file size of the same track, produced by two methods (GSQ learns the grid, RCO holds the budget). Under 12GB means 96.8%; holding 99.6% means 14GB on-GPU. Only once you see that trade-off in numbers can you pick the build that fits your own card.

The first experiment you can run today is one. Pull the IQ3_XXS (3.25bpw) GGUF, serve it on a 12~16GB card with llama.cpp, and measure the task average and time-to-first-token yourself. Once that number sits inside your capacity plan, whether to serve the next flagship MoE on your own hardware no longer needs to rest on a headline.

- Model card: [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) (Apache-2.0)
- Release: [Michael Helcig @mhelcig](https://x.com/mhelcig/status/2129493071955972108)
- GSQ: [GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling](https://arxiv.org/abs/2604.18556)
- RCO: [Model Compression with Exact Budget Constraints via Riemannian Manifolds](https://arxiv.org/abs/2605.00649)
- Base model: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)