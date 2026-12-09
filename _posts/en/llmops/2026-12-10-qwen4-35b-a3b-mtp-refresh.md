---
title: "Qwen4-35B-A3B: The December 7 MTP-Only Update"
seo_title: "Qwen4-35B-A3B MTP Speculative Decoding: the December 7 Weight Update, Measured On/Off"
seo_description: "On December 7, Qwen refreshed only the MTP module of Qwen4-35B-A3B while leaving the main model unchanged. Why a GGUF you already downloaded may be slower, how MTP speculative decoding splits into +4% for coding and 1.35x for long JSON (measured on/off), and how that maps to ThakiCloud's Metis serving and Paxis execution economics."
excerpt: "The main model stayed the same; only the MTP sidecar changed. Why a GGUF you already have may be slower, and how MTP speculative decoding actually pays, by workload."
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

If you serve models or run local inference through llama.cpp, you are at the point where you have to decide whether to turn on MTP speculative decoding, and how much speedup to expect from the same hardware. Qwen4-35B-A3B is a model that forces that decision. It is roughly a 57B mixture-of-experts (MoE) that uses only about 3B active parameters per token, and it carries an MTP module that predicts the next tokens ahead to speed up inference.

To state the conclusion first: on December 7, the Qwen team refreshed only the MTP module, leaving the main model weights unchanged, to improve the quality of speculative decoding. The effect splits by workload. Coding generation gains +4%; long structured JSON generation gains up to 1.35x (27 seconds down to 20). A team that pulled the GGUF between December 4 and 6 may not be getting the full speedup.

This post covers where MTP enters token generation, what the December 7 update actually is, how the speedup splits by measured on/off, and how it reaches ThakiCloud's Metis serving and Paxis execution economics.

## Where MTP enters token generation

MTP is Multi-Token Prediction, a predictive decoder that guesses several upcoming tokens at once. In Qwen4-35B-A3B the MTP is a single layer, trained over multiple steps, and it drafts up to 3 tokens ahead.

![The MTP head drafts up to 3 tokens ahead, the main model verifies them in one pass, and only the kept tokens advance generation.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-arch-en.webp)
*The MTP head drafts up to 3 tokens ahead, the main model verifies them in one pass, and only the kept tokens advance generation.*

It works in two stages. The MTP head looks at the context and throws out the next 3 tokens as candidates, and the main model verifies all of them in a single forward pass. Tokens that pass verification are kept as they are; at the first token that fails, generation falls back to the normal path. This is what lets one step produce several tokens instead of one, so in stretches where the output is easy to predict, the same hardware emits more tokens. The drafts MTP produces are not guaranteed correct, and the structure is that you only benefit by the amount the main model keeps.

Below is that verification loop, drawn top to bottom.

```mermaid
flowchart TB
    A["context"] --> B["MTP head<br/>draft up to 3 tokens"]
    B --> C["main model, 1 forward<br/>verify all drafts"]
    C --> D{"verification result"}
    D -->|"drafts kept"| E["advance by kept tokens<br/>2.76 tok/pass avg"]
    D -->|"all rejected"| F["generate 1 token, as usual"]
    E --> A
    F --> A
```

## December 7: the main model stayed, only MTP changed

The official Qwen model card has an "Update (2026/12/07)" entry, and its content is that the MTP module was improved to speed up generation. The important part is that the main model weights did not change. The model's own knowledge and capability stay as they were; what changed is only the MTP sidecar weights that handle speculative decoding. A sidecar is a separate file that rides alongside the main model, and in this model it holds the MTP head weights.

The GGUF repo (ggml-org) bundles this MTP sidecar at three precisions, BF16, Q8_0, and Q4_0. When you run it in llama.cpp and load the main model together with this sidecar, speculative decoding turns on. A GGUF pulled between December 4 and 6 carries the pre-December-7 sidecar, so even the same model can sit a step behind in speculative-decoding quality. You have to re-pull the repo to use the latest sidecar.

## The same prompt, MTP on and off

The speedup is always a measurement. The results below are MindStudio's on/off run with a 3-bit GGUF on a 48GB card at a 64K window.

![The speedup depends on how predictable the output is. Coding gains +4%; long structured JSON gains 1.35x. Draft acceptance is about 59%.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-io-en.webp)
*The speedup depends on how predictable the output is. Coding gains +4%; long structured JSON gains 1.35x. Draft acceptance is about 59%.*

For a coding-style prompt it goes from 112 to 116 tok/s, +4%. For a long structured JSON prompt it goes from 110 to 149 tok/s, 1.35x (27 seconds down to 20). Same hardware, same model, so why does it split this way? The answer is in the draft acceptance rate. About 59% of the drafts MTP throws out are actually kept, and on average 2.76 tokens are produced per pass.

![On the same hardware, MTP off vs on: coding gains +4%, long structured JSON gains 1.35x.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-bars-en.webp)
*On the same hardware, MTP off vs on: coding gains +4%, long structured JSON gains 1.35x.*

The reason is simple. MTP only pays when it hits the next 3, and the more predictable the output, the more likely the drafts are right. Long JSON repeats its keys and structure and follows a fixed pattern, so the next token is easy to guess ahead. Coding changes context quickly, so drafts fail often and the gain is small.

<figure class="fig-video"><video src="/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-race-en.mp4" poster="/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-race-en.webp" autoplay muted loop playsinline preload="metadata" aria-label="Generating the long JSON at 110 vs 149 tok/s, the MTP-on lane emits about 35% more tokens in 8 seconds (right number = tokens generated)."></video><figcaption>Generating the long JSON at 110 vs 149 tok/s, the MTP-on lane emits about 35% more tokens in 8 seconds (right number = tokens generated).</figcaption></figure>

Generating the same long JSON at 110 versus 149 tokens per second, the MTP-on lane emits about 35% more tokens in 8 seconds. The speedup is not free, though: the extra compute the MTP head spends is wasted when a draft is wrong. But because the main model already verifies several tokens in one forward pass, in stretches where drafts are likely to be right, that cost is smaller than the gain.

## If you already have the GGUF, should you re-pull?

If you pulled the GGUF before December 7, you have to re-pull the repo to get the latest sidecar. The main model weights are unchanged, so what you re-download is only the small MTP sidecar file. You do not have to re-pull the full 35B.

```bash
# The GGUF (ggml-org) that bundles the MTP sidecar. Re-pull to pick up the Dec 7 update.
huggingface-cli download ggml-org/Qwen4-35B-A3B-GGUF

# In llama.cpp, load the main model + the MTP sidecar together to turn on speculative decoding.
# (Specific flags follow llama.cpp's MTP docs and the repo README.)
```

Whether the repo's sidecar was actually rebuilt after December 7 depends on checking each build's date. In the community, the discussion about whether to re-quantize this sidecar to match the newest MTP is ongoing. So the answer to "should you re-pull" starts with whether your GGUF's MTP sidecar is a pre-December-7 build.

## In Metis serving, and in Paxis execution economics

ThakiCloud's Metis is the inference product that serves models on Kubernetes. From Metis's view, MTP speculative decoding is a lever for taking more requests on the same GPU. But what this measurement says is that the lever is not unconditionally 1.35x. Workloads whose output is structured and predictable gain a lot; free generation gains +4%. So the criterion for turning MTP on in Metis serving is not "on for every request" but "how predictable is this workload's output."

Paxis is the agent-native cloud that runs on top of that. Among the agent steps Paxis runs, the steps with a fixed pattern, like tool calls or structured output, are the stretches where MTP speculative decoding can pay up to 1.35x. Steps as free as coding are +4%. From Paxis's execution economics, i.e. running more agent steps for the same inference cost, it is reasonable to route predictable steps through MTP-enabled serving and keep free steps on the base decoder. Low-cost serving is what lowers the cost of running agent work.

Both of these applications rest on MindStudio's 3-bit GGUF, 48GB, 64K measurement and the model-card numbers, though. ThakiCloud did not re-measure on its own hardware, so before putting it into a real workload you have to measure on/off yourself, as below.

## Before you use it

First, these on/off numbers are MindStudio's measurement. They are a 3-bit GGUF on a 48GB card at a 64K window, so they can differ on your hardware and context.

Second, the speedup depends on how predictable the output is. You should not conclude MTP is useless from the +4% coding number, and you should not assume every workload is 1.35x from the JSON number.

Third, the December 7 update is the MTP sidecar weights. The main model weights did not change. The whole model's quality did not rise; the quality of speculative decoding rose.

Fourth, the MTP 22% in the December 5 day-zero serving post is the Apple M5, 4-bit condition. This 1.35x is the 3-bit GGUF, 48GB condition, so they are not the same number.

## In closing

MTP speculative decoding is a serving lever that produces more tokens on the same hardware, raising speed while holding quality. Qwen4-35B-A3B quietly raised that lever's quality with only the MTP sidecar on December 7, and the effect splits by how predictable the output is, from +4% for coding to 1.35x for long JSON.

The first experiment you can run right away is this. Pull a GGUF rebuilt after December 7, load the MTP sidecar, and directly measure on/off tok/s on two prompts, one coding-style and one JSON-style, from your own workload. Those two numbers decide when to turn MTP on in your serving.

- Model: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache-2.0)
- GGUF: [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) (includes the MTP sidecar)
- On/off numbers: [MindStudio Qwen4 35B-A3B MTP speedup](https://www.mindstudio.ai/blog/qwen4-35b-a3b-mtp-speedup-gguf)
- Day-zero serving post: [Qwen4-35B-A3B day-zero inference](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
