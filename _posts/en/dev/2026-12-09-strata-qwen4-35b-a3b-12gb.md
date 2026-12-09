---
title: "One Engine Swap, 4x Decode on a 12 GB Card"
excerpt: "Same 3080 Ti 12 GB, same Qwen4-35B-A3B, same GSQ-RCO quant. Swapping only the engine, from llama.cpp to Strata, took community-measured decode up 3-4x (282.7 tok/s peak). The structure behind it: expert residency, prefetch, and MTP draft verification, plus the prefill limit, all from published benchmarks."
seo_title: "Strata vs llama.cpp: 2.3-4x decode on a 12 GB card, measured"
seo_description: "Strata, a MoE-tuned local inference engine, takes decode 2.3-4x ahead of llama.cpp. Expert residency, a 0.16 GiB prefetch guide, and MTP draft verification explain the structure; a published 5090 benchmark (0.55x prefill) and 3080 Ti tuning numbers (66.3 to 239.85 tok/s) set the limits."
date: 2026-12-09
last_modified_at: 2026-12-09
author_profile: true
toc: true
toc_label: "Table of contents"
toc_icon: "rocket"
tags:
  - strata
  - llama-cpp
  - qwen4
  - moe
  - local-inference
  - quantization
  - self-hosting
categories:
  - dev
permalink: /en/dev/strata-qwen4-35b-a3b-12gb/
canonical_url: "https://thakicloud.com/tech-blog/en/dev/strata-qwen4-35b-a3b-12gb/"
header:
  teaser: /assets/images/strata-qwen4-35b-a3b-12gb-hero.webp
---

A developer was running Qwen4-35B-A3B on a used RTX 3080 Ti 12 GB PC. Same machine, same model, same GSQ-RCO quant. One thing changed: the inference engine, from llama.cpp to Strata. Answers started coming 3-4x faster, with peak decode at 282.7 tok/s.

This post is for developers who run local LLMs on consumer GPUs and are deciding whether to replace llama.cpp, and for infrastructure engineers weighing the economics of on-premises and edge serving. The conclusion up front: swapping the engine does not make the model faster. It changes where the MoE experts live and how many tokens get verified per pass. Decode gets 3-4x faster, and prefill drops to 0.55x. Both are measured.

The post started on December 8, when @parkgo_dev in the local-LLM community reported that their local Qwen4-35B-A3B "took off completely" after switching from llama.cpp to Strata. The machine was an aging RTX 3080 Ti 12 GB plus Ryzen 5 5600 plus 16 GB of RAM, the quant was unchanged, and decode climbed to 282.7 tok/s. This post traces the structure behind that number: what Strata is, what it does differently from llama.cpp, and where it wins and where it loses, using published benchmarks and the official pack documentation.

![One Engine Swap, 4x Decode on a 12 GB Card](/assets/images/strata-qwen4-35b-a3b-12gb-fig-title-en.webp)
*The value of changing only the engine, on the same machine with the same model. 282.7 tok/s is peak decode.*

![Abstract view of layered expert slabs](/assets/images/strata-qwen4-35b-a3b-12gb-hero.webp)
*A library of expert slabs: a few glow bright, the rest stay in reserve.*

## In plain terms

The structure is a library.

Qwen4-35B-A3B is a library with 10,240 shelves of specialist books (experts). Each reader (token) actually checks out only an active-3B-scale subset. llama.cpp is a single monolithic collection: every reader fetches what they need from the stacks, when they need it. Strata reorganizes the library. Frequently used books are placed on the desk near the circulation counter (VRAM). A 0.16 GiB checkout list (the prefetch guide) pulls the next likely book before it is requested. And a scribal assistant (the MTP draft) pre-writes the next few lines, so the head librarian (the main model) can stamp-approve the parts that check out in one pass.

This is different from quantization, which lowers the fidelity of the books themselves. Strata keeps the books; it changes where they sit, how they are fetched, and how often approval happens. In this post, experts are "books," VRAM residency is "desk-side books," and the MTP draft is "the assistant's draft."

## Putting a 35B MoE on a 400-dollar card: the pack structure

Strata is an MIT-licensed C++/CUDA local inference engine. It runs on Windows, Linux, and Mac without an account, and the official model packs are distributed from the strata-engine organization on Hugging Face. The Qwen4-35B-A3B pack comes in three tiers.

| Pack | Recommended card | Size |
|---|---|---|
| Compact | 12 GB | 11.49 GB |
| Balanced | 24 GB | 22.64 GB |
| Ultra | 32 GB | 28.08 GB |

It is not just one download. The model also needs its "lookup table" (the PLE table): the Q4 version (11.52 GB) lives on the card, and the Q8_0 version (21.76 GB) lives in RAM. A machine with plenty of RAM queries experts against the more precise Q8 table without touching VRAM at all. An optional MTP draft file (0.38 GB) adds speculative decoding, and there is a Loop add-on (0.15 GB) for re-checking reasoning plus a Vision pack (0.89 GB). The official docs say, in their words, that it "starts" on a 6 GB graphics card or a 16 GB Mac.

The precision story is per-expert bit allocation. The Compact pack averages 2.13 bits per weight per expert, Balanced 4.85, Ultra 6.21, against the original 16 bits. And it is not simple rounding: the packs are trained with quantization-aware training, described in the docs as "trained, not only rounded." Quality measurements from the pack page (36 prompts by 160 tokens = 5,760 tokens, against BF16):

| Metric | Ultra | Balanced | Compact |
|---|---|---|---|
| Top-1 next-word match | 97.6% | 96.8% | 89.3% |
| Top-5 match | 100.0% | 99.98% | 99.51% |
| KL drift | 0.013 | 0.027 | 0.213 |

One caveat, stated by the pack page itself: "one test set." Those 36 prompts do not show how the packs behave on every kind of task.

The GSQ-RCO quant is not the protagonist of this post. The quant used in the tweet, and the structure that holds 99.6% of BF16 at 3.25 bits per weight, was covered in our December 7 [GSQ-RCO post](https://thakicloud.com/tech-blog/en/llmops/qwen4-35b-a3b-gsq-rco-quant/). It is a low-bit compression method from ISTA's DASLab (the team behind GPTQ), and Strata is one of the engines that can run it.

## The two things the engine changed: where experts live, and how many tokens get verified

Where the difference from llama.cpp shows up in numbers is how MoE experts are handled. On a 3080 Ti 12 GB, the full 4-bit expert set (16.25 GB) physically does not fit on the card. Community tuning work measures about 33% of experts, 3,424 slots, resident in VRAM, with the rest in RAM and on the drive.

Three Strata-specific mechanisms do the work there.

1. **Expert residency (resident routing)**: `STRATA_ROUTE_RESIDENT`-family environment variables decide which experts stay in VRAM. The tuning repo carries a measured warning: evicting the rank-0 (most-called) experts collapses quality (next section).
2. **The prefetch guide**: a 0.16 GiB map of which experts are likely to be needed next, so they are pulled from RAM or the drive before they are requested.
3. **MTP draft verification**: the model's own MTP head drafts several next tokens, and the main model verifies them in a single forward pass. On a 96 GB Blackwell, measured MTP acceptance is 50-59%, with 2.56 tokens per round.

KV memory is thin too: 10,560 bytes per token, so a 32K context of chat memory is about 0.32 GiB. That is the stamina behind "512K on a 12 GB card."

![The Path to One Token, Two Engines](/assets/images/strata-qwen4-35b-a3b-12gb-fig-arch-en.webp)
*llama.cpp is a single-precision full forward per token; Strata is resident experts plus prefetch plus MTP draft verification.*

The decode path, step by step, looks like this.

```mermaid
flowchart TB
    P["Prompt tokens"] --> R["MoE routing<br/>each token activates only 3B-scale experts"]
    R --> C{"Is the expert<br/>resident in VRAM?"}
    C -->|"Yes, ~33% of slots"| F["Compute active experts"]
    C -->|"No"| G["Prefetch guide, 0.16 GiB<br/>pulled early from RAM or drive"]
    G --> F
    F --> M["MTP draft<br/>several next tokens generated ahead"]
    M --> V["Main model verifies in one forward<br/>accepted count is emitted"]
    V --> O["Output tokens<br/>282.7 tok/s measured on 3080 Ti"]
```

One clarification on "the model's own MTP head": the MTP draft is a separate 0.38 GB file, not part of the base weights. A pack carrying the Qwen4-35B-A3B MTP head is downloaded separately, and without it, decode runs on residency and prefetch alone.

## Decode 2.3-2.5x, prefill 0.55x: both measured on the same 5090

![Input-output of two cards](/assets/images/strata-qwen4-35b-a3b-12gb-fig-io-en.webp)
*Same model, engine swapped: decode jumps 3-4x on 12 GB, while prefill drops to 0.55x on the 5090.*

The 3080 Ti number alone cannot separate "the engine is better" from "the conditions matched." A published benchmark puts both engines on one machine and measures prefill and decode separately. RTX 5090 32 GB, Qwen4-35B-A3B, llama.cpp b12977 (UD-Q4_K_XL) versus Strata 0.2.26 (Ultra pack plus Q8_0 table).

| Phase | llama.cpp | Strata | Multiple |
|---|---|---|---|
| prefill, 44K | 3,520 tok/s | ~3,120 tok/s | 0.89x |
| prefill, 176K | 3,488 tok/s | ~1,920 tok/s | 0.55x |
| decode, 44K | 62.8 tok/s | ~157 tok/s | 2.5x |
| decode, 176K | 57.7 tok/s | ~133 tok/s | 2.3x |

![RTX 5090 32 GB, Decode Head-to-Head](/assets/images/strata-qwen4-35b-a3b-12gb-fig-bars-en.webp)
*Decode only. As context grows, the multiple eases from 2.5x to 2.3x.*

One condition to keep in view: the quants differ, so the benchmark's author asks for this to be read as an "engine experience" comparison, not a "quant bake-off." Same model, same card, is the fact.

End-to-end, the picture flips. A 44K prompt plus 256 output tokens: 17.2 seconds for llama.cpp, 16.0 for Strata, a near-tie with Strata slightly ahead. At 176K plus 256, it is 55.0 seconds against 94, a clear llama.cpp win. That is the price of 0.55x prefill, paid in full.

<figure class="fig-video"><video src="/assets/images/strata-qwen4-35b-a3b-12gb-fig-race-en.mp4" poster="/assets/images/strata-qwen4-35b-a3b-12gb-fig-race-en.webp" autoplay muted loop playsinline preload="metadata" aria-label="256 tokens of decode replayed at real speed. Strata leads 2.3x on the decode body of a long-response coding agent loop."></video><figcaption>llama.cpp prefill is 1.8x faster, but decode is the body of a long-response coding agent loop, where Strata leads 2.3x.</figcaption></figure>

Where does a coding agent loop sit? If the shape is short question, long answer, it is decode. Diff review, bug fixing, and test writing are all "short prompt plus long output," and in that range Strata leads 2.3-2.5x. The opposite shape, reading in a huge codebase once and emitting a short judgment, is prefill-bound, where llama.cpp has the edge.

## 600 tok/s is an illusion

Behind "swap the engine, 4x" sits a more important measured result: community tuning work on the 3080 Ti 12 GB (xinhi6716's repo). With UD-IQ4_XS quant, the stock baseline is 66.3 tok/s. With expert residency settings (`RANKS=2-7`) plus MTP draft cleanup, 512K context reaches 196.95 tok/s and 64K reaches 239.85 tok/s, a 3.62x baseline.

The "toy" configuration in the same repo is the lesson. Evict 67% of experts to push the spec further, and the headline number jumps to 627.7-684.6 tok/s, with a beautiful 97-99% MTP acceptance. But uniq4 (repetition diversity) collapses to 0.02-0.23, and real JSON extraction, bug review, and `ast.parse` verification all fail. The repo's explanation: with experts evicted, the model enters repetition loops, and MTP "correctly predicts" those loops, so acceptance is inflated.

The essence of the speed is not the engine. It is drawing the line of how far you can evict experts. The same repo concludes that keeping the rank-0 experts exactly resident in VRAM is the floor for coherent code generation, around 225-240 tok/s. On a 96 GB Blackwell, one MTP draft tail trim (`MTP_DROP_TAIL`) alone takes 385.56 to 405.52 tok/s, with acceptance up 9.2 points.

## ThakiCloud's view: the desk end and the datacenter end

The models Metis serves now fit on a consumer card. Qwen4-35B-A3B is a MoE model that ThakiCloud serves on datacenter GPUs, and these measurements show the same model producing coding-agent-viable decode speeds (225-282 tok/s) on a 12 GB card. One end of the on-premises and self-hosting spectrum is the datacenter; the other end is this 3080 Ti. The model in between is the same thing; only the structure of where the experts live changes.

The Paxis view is more direct. The community tuning repo ships a zero-dependency MCP sub-agent server on top of Strata. A local 12 GB card where a coding agent accepts several draft tokens per pass moves the cost of one agent-loop step from "API call units" to "your own card's electricity units." At 282.7 tok/s decode, an agent loop of short prompts and long outputs can push close to a million tokens an hour, and the hardware is a used card already paid off. Attach a local engine to Paxis's sandbox and skill-execution path, and the execution economics of an agent stop being a GPU-rate question and become a serving-structure question.

In one line: cheap serving creates agent economics, and that boundary is widening from the datacenter end to the consumer-card end.

## Three things to know before using it

1. **Prefill is still llama.cpp's game.** 0.55x at 176K context; end-to-end, 94 seconds against 55. For workloads that read in a huge document once and answer briefly, the engine swap has a negative effect.
2. **The numbers differ in condition, so they differ in kind.** The tweet's 282.7 tok/s is GSQ-RCO quant; the 5090 benchmark is the Ultra pack; the 3080 Ti tuning is UD-IQ4_XS. "Strata is always 4x" is not the claim. The claim is 2.3-4x in the regime of thin MoE experts plus MTP draft.
3. **The ecosystem is still young.** Engine versions sit around 0.2.26-0.2.27, and the `STRATA_*` environment variables (residency ranks, MTP drop-tail) move between releases. An M5 Max measurement shows the Loop add-on slowing things by about a third. On a 12 GB card, only 33% of experts are resident, so the swap behavior of a 16 GB RAM machine is a hidden variable in decode speed.

The licenses are worry-free: MIT engine, Apache 2.0 model, packs downloadable without an account.

## In closing

On the developer's 3080 Ti, swapping llama.cpp for Strata took decode from the 60-70 tok/s range to 282.7 tok/s. What produces that number is not the model. It is where the experts live (33% resident plus a 0.16 GiB prefetch guide) and how verification is batched (the MTP draft). And on the other side of 2.3x decode sits 0.55x prefill.

The first experiment you can do today is small. On a PC with a 12-16 GB card, install Strata (`strata launch`), download the Compact pack and the MTP draft file, and re-time the same prompts you run under llama.cpp today, decode only. If the two numbers split by about 2x, the gap is not the engine. It is the structure of where the experts live.

- Model packs: [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- Engine: [Niko1221/Strata](https://github.com/Niko1221/Strata)
- 5090 benchmark: [mykolaaleksandrov.dev](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4/)
- 3080 Ti tuning: [xinhi6716/strata-qwen4-12gb-tuning](https://github.com/xinhi6716/strata-qwen4-12gb-tuning)
- GSQ-RCO original: [arXiv 2604.18556](https://arxiv.org/abs/2604.18556) · [IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ)
