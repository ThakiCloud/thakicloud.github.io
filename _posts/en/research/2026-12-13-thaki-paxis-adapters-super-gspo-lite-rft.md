---
title: "+11.2 pp on Dev, +4.0 pp Sealed: Two Paxis Coding-Agent Adapters Released"
seo_title: "Thaki-Paxis-Super-27B-GSPO-v0.1 and Thaki-Paxis-Lite-27B-RFT-v0.1: sealed evaluation of Qwen3.8-27B coding-agent LoRA adapters"
seo_description: "We released two coding-agent LoRA adapters on Qwen3.8-27B. The GSPO reinforcement-learning adapter gained +11.2 pp on the dev set but only +4.0 pp on the pre-registered sealed evaluation, missing the superiority bar and passing non-inferiority only. The rank-32 Lite adapter lifts the base model from 37.0% to 72.7% but stays below its starting point, HF Super."
excerpt: "We released two coding-agent LoRA adapters on Qwen3.8-27B. The GSPO reinforcement-learning adapter gained +11.2 pp on the dev set but only +4.0 pp on the pre-registered sealed evaluation, missing the superiority bar and passing non-inferiority only. The rank-32 Lite adapter lifts the base model from 37.0% to 72.7% but stays below its starting point, HF Super."
date: 2026-12-13
tags:
  - coding-agent
  - tool-calling
  - lora
  - reinforcement-learning
  - gspo
  - rejection-sampling-fine-tuning
  - pre-registration
  - vllm
  - qwen
  - paxis
permalink: /en/research/thaki-paxis-adapters-super-gspo-lite-rft/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thaki-paxis-adapters-super-gspo-lite-rft/"
---

This post is for three readers: people planning to add reinforcement learning to a coding agent, people about to load a public LoRA adapter into vLLM, and people deciding how much to trust a number that "looked great on the dev set".

The short version: the reinforcement-learning gain that measured +11.2 pp on our dev set shrank to +4.0 pp on a sealed evaluation of 100 tasks that we had registered in advance, and it did not clear the bar we set for claiming superiority. What we can claim is that the model is not worse than its starting point (non-inferiority).

On 2026-12-13 ThakiCloud released two LoRA adapters for Qwen3.8-27B on Hugging Face. One is a rank-96 model that adds GSPO reinforcement learning on top of the public HF Super adapter. The other is a rank-32 lightweight model trained by supervised fine-tuning on trajectories where HF Super succeeded. Both are for agents that call tools inside an isolated sandbox to fix bugs in Python libraries.

Below we cover what the two models are, what the sealed evaluation showed, why that number is smaller than the dev number, and a vLLM pitfall that silently serves the base model instead of your adapter.

- Collection: [Thaki Paxis Adapters](https://huggingface.co/collections/ThakiCloud/thaki-paxis-adapters-6b1df7761be747ba0bffaa0b)
- [ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)

![Thaki-Paxis-Super-27B-GSPO-v0.1 · Thaki-Paxis-Lite-27B-RFT-v0.1](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-title-en.webp)
*Thaki-Paxis-Super-27B-GSPO-v0.1 · Thaki-Paxis-Lite-27B-RFT-v0.1*

## The two adapters learned the same task in different ways

There is one task. A bug is injected into a Python library, and the agent finds and fixes it with four tools: `bash`, `read_file`, `write_file` and `claim`. `claim` is the tool the agent uses to declare "I fixed it".

Success is decided by hidden tests the agent cannot see. The training and evaluation tasks were built from public Python libraries under MIT, BSD and Apache-2.0 licenses. No proprietary or customer data was used.

![The agent calls tools to fix the bug and declares completion with claim. Hidden tests decide success; claiming completion on a failed episode counts as a false completion.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-io-en.webp)
*The agent calls tools to fix the bug and declares completion with claim. Hidden tests decide success; claiming completion on a failed episode counts as a false completion. The message is the one in the repository's example client; the verdict flow is illustrative.*

The starting point is the public adapter [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter) (we call it HF Super here; revision `3358a715`, Apache-2.0). From there the two models went separate ways.

```mermaid
flowchart TB
  B["Qwen3.8-27B base<br/>sealed eval 37.0%"]
  S["HF Super adapter<br/>rank 96 · 77.3%"]
  G["GSPO reinforcement learning<br/>24 iterations · 4 tasks × 8 rollouts"]
  T["485 HF Super successful trajectories<br/>30 held out for validation"]
  SG["Super-27B-GSPO-v0.1<br/>rank 96 · 81.3%"]
  LR["Lite-27B-RFT-v0.1<br/>rank 32 · 72.7%"]
  B --> S
  S --> G --> SG
  S --> T
  B --> LR
  T -. supervised training data .-> LR
```

**Super-27B-GSPO-v0.1** inherits HF Super as is and continues training with reinforcement learning on real execution environments. GSPO (Group Sequence Policy Optimization) groups several rollouts of the same task, compares them against each other, and updates the policy at the sequence level rather than per token. The settings on the model card:

- 24 iterations, each with 4 tasks × 8 rollouts, learning rate 2e-5, clip range [0.8, 1.28], episode weighting
- Reward: success when the hidden tests pass. If the tests fail but the agent claims completion with `claim`, 0.25 is subtracted.
- 256 target modules (`q/k/v/o/gate/up/down_proj`), rank 96, alpha 192

**Lite-27B-RFT-v0.1** follows rejection sampling fine-tuning, which is what RFT in the name refers to: run a teacher many times, keep only the successful trajectories, and train on them with supervised learning. It has had no reinforcement learning yet.

- Trained directly from the base model on 485 successful trajectories produced by HF Super (30 more held out for validation)
- Loss on assistant turns only
- LoRA on all 496 linear modules including the Mamba projections, rank 32, alpha 64, dropout 0.05, learning rate 1e-4
- We kept the checkpoint with the lowest validation NLL, which was epoch 1 of 3.

The Lite adapter file is about half the size of Super.

## On the sealed evaluation GSPO gained +4.0 pp, short of the superiority bar

A sealed evaluation fixes the task list, the decision criteria and the decision code before training starts. It is "sealed" because nobody can move the bar after seeing results. This time we ran 100 tasks drawn from 30 repositories, 4 times per model, for 400 episodes each. Shared conditions: BF16 base + LoRA, thinking off, temperature 0.8, at most 20 tool turns, vLLM 0.29.0.

![Super-GSPO scores highest, but its +4.0 pp over HF Super falls short of the pre-registered superiority bar (+5 pp with CI lower bound > 0). Lite nearly doubles the base model but stays below HF Super.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-bars-en.webp)
*Super-GSPO scores highest, but its +4.0 pp over HF Super falls short of the pre-registered superiority bar (+5 pp with CI lower bound > 0). Lite nearly doubles the base model but stays below HF Super.*

Super-GSPO solved 325/400 (81.3%) and its starting point HF Super solved 309/400 (77.3%). The paired difference by task is +4.0 pp. The 95% confidence interval is [−1.0, +9.0] with a task-level bootstrap and [−1.2, +9.0] when resampling by repository clusters.

The pre-registered superiority bar was "a mean difference of at least +5 pp, with both confidence-interval lower bounds above 0". The mean falls short and the lower bounds are below 0, so neither condition was met.

The two other pre-set conditions, a non-inferiority test with a −5 pp margin and a behaviour check, both passed. So what we can say about this model is "not worse than HF Super", not "better than HF Super".

Three episodes where the sandbox failed to start were re-run with the same evaluator and the same seeds. The re-runs used lower request concurrency, and we kept the original results and wrote a merged file separately.

## The +11.2 pp dev gain did not reproduce on the sealed set

During training we watched a 40-task dev set (160 episodes). There Super-GSPO reached 88.1% against 76.9% for HF Super, a gap of +11.2 pp. That is close to three times the sealed gap of +4.0 pp.

We cannot pin this on a single cause, but it is the result you would expect from the setup. The dev set is the data we looked at every time we picked a checkpoint or changed a setting. A number chosen after many looks contains a share that is fitted to those 40 tasks. That is why the model card labels the dev numbers "exploratory, looked at repeatedly" and tells readers to use the sealed numbers.

We also checked whether overlap between evaluation repositories and the training side drove the gap. In the sensitivity analysis recorded in our ledger, removing the 6 repositories that may overlap left 78 tasks, and the gap there was +3.8 pp, close to the full-set +4.0 pp.

The overlapping repositories do not appear to have inflated the difference. This analysis is supplementary and does not change the verdict.

The lesson for us is simple. Use dev numbers to choose a direction, and put only sealed numbers in public claims. We have now seen the results on these 100 tasks too, so any superiority claim for the next model will need a new sealed set.

## False completions went down and tokens per success went up 11%

Success rate alone hides things, so we measured behaviour as well. A false completion is an episode where the agent claimed completion with `claim` but the hidden tests failed. In operation that is the agent telling a person "done" when nothing was fixed, so it matters as much as the success rate.

| Metric | Qwen3.8-27B base | Lite-RFT v0.1 | HF Super | Super-GSPO v0.1 |
|---|---|---|---|---|
| Success | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| False completion | 39.0% | 22.3% | 17.3% | 13.0% |
| Tool calls per episode | 19.1 | 9.8 | 9.8 | 10.7 |
| Total tokens per success | 232k | 54k | 54k | 60k |

Super-GSPO cut false completions from 17.3% to 13.0%, which matches the direction of the 0.25 false-completion penalty in the reward. In exchange, tool calls per episode rose from 9.8 to 10.7, and the tokens needed for one success rose from 54k to 60k, about 11% more.

One reading is that the model checks longer before finishing, but in token terms that is not free. Whether +4.0 pp of success outweighs +11% tokens depends on the cost structure of whoever runs it.

## The rank-32 model is far above the base but below HF Super

Lite-RFT lifts the base model from 37.0% to 72.7%. False completions fall from 39.0% to 22.3%, and tokens per success fall from 232k to 54k. Trained only on its teacher's trajectories, it matches HF Super on tool calls (9.8) and tokens per success (54k).

It does not beat the teacher, though. The paired difference against HF Super is −4.6 pp, with a 95% confidence interval of [−9.1, −0.5] by task and [−8.3, −1.1] by repository clusters. Both intervals are below 0, so on this evaluation set it is fair to call it worse than HF Super. Its false-completion rate of 22.3% is also higher than the teacher's 17.3%.

This comparison was a secondary arm of the pre-registered study, with no multiple-comparison correction. One episode lost to an infrastructure failure was not re-run, which is why the denominator is 399.

We released Lite separately because of its size. The adapter file is about half of Super's, which makes it lighter to keep several adapters on one base model. The model card also states that this version has not been through reinforcement learning.

## In vLLM a wrong key name silently gives you the base model

The public repository holds two copies of the same tensors that differ only in key names.

| Path | Key layout | Use with |
|---|---|---|
| `adapter_model.safetensors` (root) | `...model.language_model.layers...` | vLLM, `Qwen3_5ForConditionalGeneration`. This is the layout that was evaluated. |
| `peft-causal-lm/` | no `language_model` | `AutoModelForCausalLM` + PEFT |
| `serve/` | | vLLM launch script and a client example |
| `checksums.sha256` | | file checksums |

vLLM loads Qwen3.8-27B as `Qwen3_5ForConditionalGeneration`, and in that class the module names carry a `language_model` prefix. Hand it an adapter whose names do not match and vLLM skips those LoRA weights.

The server starts normally, and requests that name the adapter still get answers. Those answers come from the base model. There is no error and no warning, so you usually notice only after the scores come out oddly low.

![The adapter can look loaded while the base model writes every reply. Use the root language_model layout for vLLM and peft-causal-lm/ for PEFT.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-arch-en.webp)
*The adapter can look loaded while the base model writes every reply. Use the root language_model layout for vLLM and peft-causal-lm/ for PEFT.*

This is not specific to these adapters. When you put a LoRA on a hybrid or multimodal model, two habits help:

1. Before serving, print the key names in the adapter file and check that their prefix matches the module names of the model class vLLM loads.
2. After serving, send the same prompt at temperature 0 to the base name and to the adapter name, and confirm the replies actually differ.

You can print the key names like this:

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys))
print(keys[:3])  # for vLLM the keys should contain 'model.language_model.layers'
```

## Run it with the scripts in the repository

To serve under the same conditions as the evaluation, use the scripts that ship in the repository. They target vLLM 0.29.0.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

`serve_vllm.sh` serves the base model as `base` and the adapter as `paxis`. It turns LoRA on with `--enable-lora --max-loras 4 --max-lora-rank 128` and uses the `qwen3_coder` tool-call parser.

The example client matches the evaluation, with thinking off (`enable_thinking: False`) and temperature 0.8, and passes a single `bash` tool. For Lite, change the repository name to `ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1`.

## In Paxis a false completion matters as much as the success rate

Paxis is ThakiCloud's agent platform. It treats skills, tools, policies and audit logs as first-class resources and runs agent work isolated in sandboxes. The task shape of these adapters (an isolated sandbox, tool calls, a verdict from hidden tests) resembles the way Paxis runs agent work.

In that setting a false completion costs more than a plain wrong answer, because the next step trusts the agent's "done" and acts on it.

That is why this training put a false-completion penalty in the reward and why the sealed evaluation reports it separately from success. The success gap missed the superiority bar, but false completions falling from 17.3% to 13.0% is the direction this design aimed for.

The LoRA format also helps in operation. Keep one base model running and swap adapters by task, and you do not need a separate GPU per model. That is why the launch script accepts several adapters with `--max-loras 4`.

## Five things to know before you use them

- **The evaluation scope is narrow.** We measured only Python bug-repair tasks. Nothing is claimed for other languages, long-horizon tasks, chat quality or safety.
- **Only a BF16 base was evaluated.** NVFP4 and other quantized serving have not been evaluated. Neither has thinking on.
- **Contamination remains possible.** HF Super was trained on public agent task sets, so it may have seen some evaluation repositories. Lite was trained on HF Super's trajectories and inherits the same issue.
- **Outputs can differ under concurrent requests.** With LoRA on this hybrid architecture in vLLM, we have observed concurrent requests producing outputs that differ from sequential ones. Lite puts LoRA on the Mamba layers too. The 3 re-run episodes used lower concurrency, so we cannot guarantee they match the original conditions exactly.
- **The reload check on the published files is still in progress.** Downloading the public files fresh and loading them again on a GPU has not finished yet. The model-card numbers were measured with the adapters at evaluation time.

## Closing

The number that matters in this release is +4.0 pp, not +11.2 pp. On the pre-registered sealed evaluation, the GSPO adapter passed non-inferiority against HF Super but did not show superiority, and it trades fewer false completions for 11% more tokens per success. The rank-32 Lite adapter is far above the base model but below its teacher, HF Super.

If you try them, start by serving with `serve_vllm.sh` and then send the same prompt at temperature 0 to `base` and to `paxis` to check that the replies differ. That one check keeps you from evaluating the base model while believing it is the adapter.

If you are interested in how coding-agent harnesses are built, see our [Harness Engineering paper review](/tech-blog/en/research/harness-engineering-coding-agents/) as well.

## Sources and license

- Model cards: [Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1) · [Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)
- Both adapters are Apache-2.0. They derive from [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) (Apache-2.0) and [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter) (Apache-2.0). See `NOTICE` in each repository for details.
- Training and evaluation tasks were built from public Python libraries under MIT, BSD and Apache-2.0. No proprietary or customer data was used.
