---
title: "Two Thaki-Paxis code-repair adapters: what the sealed evaluation confirmed, and what it did not"
seo_title: "Thaki-Paxis-Super-27B-GSPO-v0.1 and Thaki-Paxis-Lite-27B-RFT-v0.1: sealed results and limits"
seo_description: "We released two bug-repair agent LoRAs for Qwen3.8-27B. Super GSPO reached 81.3% sealed success, 4.0pp above its starting point HF Super at 77.3%, but did not meet the pre-registered superiority bar. The rank-32 Lite reached 72.7%, far above the 37.0% base, yet below HF Super."
excerpt: "For teams running bug-fixing agents on a self-hosted Qwen3.8-27B. The sealed numbers for our two released adapters, and the ground those numbers do not cover."
date: 2026-12-13
tags:
  - paxis
  - Qwen3.8-27B
  - LoRA
  - GSPO
  - agents
  - tool calling
  - vLLM
  - Hugging Face
  - AgentOps
permalink: /en/agentops/thaki-paxis-lite-super-27b-adapters/
categories: [agentops, product]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/thaki-paxis-lite-super-27b-adapters/"
---

![The two released adapters and Super GSPO's sealed success rate.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-title-en.webp)
*The two released adapters and Super GSPO's sealed success rate.*

If your team hands tools to a self-hosted Qwen3.8-27B and asks it to fix bugs in code repositories, the useful question about an adapter is not how many points it added but whether that gap can be trusted. [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1), which ThakiCloud released on Hugging Face, scored 81.3% on a sealed evaluation that was opened only once, 4.0pp above its starting point, the HF Super adapter (77.3%), yet it did not clear the superiority bar we set in advance.

The half-size [Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1) reached 72.7%, far ahead of the base model (37.0%) but below HF Super.

This post covers how the two adapters were evaluated, how far the numbers can be read, and what to watch for when serving them, using only what the model cards state.

## Two adapters, one task, different weights

Both adapters are LoRAs for Qwen3.8-27B with the same goal: in an isolated sandbox, find and fix a bug injected into a Python library using four tools, `bash`, `read_file`, `write_file` and `claim`. Hidden tests that the agent never sees decide success. If the agent `claim`s it is done and the tests fail, the episode counts as a failure.

![Sealed results when the four models get the same bug-repair task and hidden tests decide success. Each denominator is 400 episodes, except 399 for Lite.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-io-en.webp)
*Sealed results when the four models get the same bug-repair task and hidden tests decide success. Each denominator is 400 episodes, except 399 for Lite.*

They differ in size and starting point. Super starts from the rank-96 [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter) (HF Super from here on) and adds GSPO reinforcement learning in real execution environments. Lite is rank 32, and its adapter file is about half the size of Super's. Despite the RFT in its name, the card says it has had no reinforcement learning yet. It is supervised fine-tuning from the base model on 485 successful HF Super trajectories.

The table below puts the sealed results from both cards side by side. Both cards report the same setup (100 tasks from 30 repositories, 4 attempts per task), and both list HF Super at 309/400.

| | Qwen3.8-27B base | Lite (rank 32) | HF Super (rank 96) | Super GSPO (rank 96) |
|---|---|---|---|---|
| Success | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| False completion (claimed done, tests failed) | 39.0% | 22.3% | 17.3% | 13.0% |
| Tool calls per episode | 19.1 | 9.8 | 9.8 | 10.7 |
| Total tokens per success | 232k | 54k | 54k | 60k |

Evaluation used a BF16 base with the LoRA attached, thinking off, temperature 0.8, up to 20 tool turns, and vLLM 0.29.0. Neither card claims anything outside these conditions.

## Super led by 4.0pp but missed the superiority bar

![Sealed success rate: base 37.0%, Lite 72.7%, HF Super 77.3%, Super GSPO 81.3%. The +4.0pp gap between Super GSPO and HF Super has a 95% CI that includes 0, so superiority is not established.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-bars-en.webp)
*Sealed success rate: base 37.0%, Lite 72.7%, HF Super 77.3%, Super GSPO 81.3%. The +4.0pp gap between Super GSPO and HF Super has a 95% CI that includes 0, so superiority is not established.*

Super's sealed evaluation followed a pre-registered design. Each model ran 400 episodes over 100 tasks. The paired difference against HF Super was +4.0pp. The 95% confidence intervals are [-1.0, +9.0] with a task bootstrap and [-1.2, +9.0] with repository clusters. The pre-registered superiority bar was "a gap of at least +5pp with both lower bounds above 0", and it was not met. So we cannot say this model is better than HF Super.

Some checks did pass. The non-inferiority test with a -5pp margin and the behaviour checks passed. The false completion rate fell from 17.3% to 13.0%. In exchange, tokens per success rose about 11%, from 54k to 60k, and tool calls per episode went up slightly, from 9.8 to 10.7.

![Sealed false completion rate: base 39.0%, Lite 22.3%, HF Super 17.3%, Super GSPO 13.0%. In exchange Super GSPO uses about 11% more tokens per success, 60k versus 54k.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-fc-en.webp)
*Sealed false completion rate: base 39.0%, Lite 22.3%, HF Super 17.3%, Super GSPO 13.0%. In exchange Super GSPO uses about 11% more tokens per success, 60k versus 54k.*

On the development set (40 tasks, 160 episodes), which was looked at repeatedly, the gap was much wider: 88.1% versus 76.9%. The sealed set did not reproduce it. The card keeps the development numbers as exploratory only and says to use the sealed ones. This post does the same.

Training ran 24 GSPO iterations, each with 4 tasks and 8 rollouts per task, at a learning rate of 2e-5, a clip range of [0.8, 1.28] and episode weighting. The reward is whether the hidden tests pass, with a 0.25 penalty for false completion. The adapter covers 256 modules (`q/k/v/o/gate/up/down_proj`) at rank 96 and alpha 192. The card does not separately test whether the penalty caused the drop in false completion.

Three episodes whose sandboxes failed to start were re-run with the same evaluator and seeds, at lower request concurrency.

## Lite is far ahead of base but behind HF Super

Against the base model, Lite improves almost every metric. Success rises from 37.0% to 72.7%, and false completion falls from 39.0% to 22.3%. Tool calls per episode drop from 19.1 to 9.8, and tokens per success from 232k to 54k. Much of the calling and token use the base model spent wandering is gone.

Switch the comparison to HF Super and the conclusion changes. The paired difference is -4.6pp. The 95% intervals are [-9.1, -0.5] by task and [-8.3, -1.1] by repository cluster, both entirely below 0. The card states plainly that Lite is worse than HF Super on this set. This comparison was a secondary arm of the pre-registered study, with no multiple-comparison correction. One episode lost to an infrastructure failure was not re-run, which is why the denominator is 399.

Lite's training setup is as follows. The data is 485 trajectories that HF Super solved, with 30 more held out for validation. Loss applies to assistant turns only, and LoRA covers 496 linear-layer modules including the Mamba projections, at rank 32, alpha 64, dropout 0.05 and a learning rate of 1e-4. Of three epochs, the first had the lowest validation NLL and was kept.

So the reason to pick Lite is size, not performance. A rank-32 adapter gets close to HF Super's behaviour (9.8 tool calls, 54k tokens per success), but you accept a success rate 4.6pp lower.

## Easy things to miss when serving

![Both repositories ship a vLLM file and a Transformers+PEFT folder. The tensors are identical; only the key names differ. With the wrong layout vLLM skips the adapter without an error and runs the base model.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-arch-en.webp)
*Both repositories ship a vLLM file and a Transformers+PEFT folder. The tensors are identical; only the key names differ. With the wrong layout vLLM skips the adapter without an error and runs the base model.*

The quietest failure is the key names. Both repositories ship a vLLM file, `adapter_model.safetensors` (keys include `language_model`), and a Transformers folder, `peft-causal-lm/` (same tensors, renamed keys). Evaluation used the vLLM file, and for Super these are the exact bytes that were evaluated. With the wrong key layout, vLLM skips the adapter without an error. You are then running the base model. If your success rate lands near the base level (37.0%), check this first.

The evaluation conditions are also narrow. Both adapters were evaluated only on a BF16 base; NVFP4 or other quantized serving was not evaluated. Thinking-on was not evaluated either. With LoRA on this hybrid architecture in vLLM, outputs under concurrent requests were observed to differ from sequential ones. Lite's adapter includes the Mamba layers, and its card calls this out separately.

The cards also flag possible contamination. HF Super was trained on public agent task sets, so some evaluation repositories may have been seen before. Lite was trained on HF Super's trajectories and inherits the same caveat. The evaluation covers only Python bug repair of the kind above, and nothing is claimed for other languages, long-horizon tasks, chat quality or safety.

## Checking it yourself

To serve under the evaluation conditions, use the scripts in the repository as they are. For Lite, change only the repository name to `ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1`.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

Two checks confirm the adapter is really loaded. First, print the key names in the adapter file and look for `language_model`. After serving, send the same prompt at temperature 0 to the base model and to the adapter and compare whether the responses actually differ.

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys), keys[:3])
```

## Through the Paxis lens

When Paxis automates work, the most expensive failure is an agent that reports it is done when it is not, because people trust the result and move on to the next step. That makes the separate false completion rate in these cards practically useful. Super cut it to 13.0% but spent 11% more tokens per success. Lite cut tokens per success sharply versus the base model, but its false completion rate is still 22.3%.

Which trade is right depends on the job. Where checking the result is expensive, the lower false completion rate is worth a few more tokens. Where results can be checked mechanically, as with hidden tests, running a lighter adapter more often may be the better deal. The two adapters give you a place to measure that choice yourself.

## Closing

Both adapters are released under Apache-2.0, and each repository includes a vLLM launch script, a client example and checksums. Every number here is a sealed result written on the respective model card. This evaluation does not establish that Super is better than HF Super. If you use them, start by matching the evaluation conditions: the key layout, a BF16 base, and thinking off.
