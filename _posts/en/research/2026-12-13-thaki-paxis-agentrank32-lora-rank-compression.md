---
title: "99.9% of the Weights Kept, 3.1 pp of Success Lost: Compressing a Paxis Adapter from Rank 96 to 32"
seo_title: "Thaki-Paxis-Super-27B-AgentRank32-v0.1: a coding-agent LoRA compressed from rank 96 to rank 32 by truncated SVD"
seo_description: "We compressed a rank-96 coding-agent LoRA to rank 32 with a truncated SVD and no further training. The update keeps 99.9% of its squared Frobenius norm, yet dev-set success fell from 88.1% to 84.9% (−3.1 pp, 95% CI −7.5 to +1.3) and false completion rose from 5.6% to 8.2%. No sealed evaluation was run."
excerpt: "We compressed a rank-96 coding-agent LoRA to rank 32 with a truncated SVD and no further training. The update keeps 99.9% of its squared Frobenius norm, yet dev-set success fell from 88.1% to 84.9% (−3.1 pp, 95% CI −7.5 to +1.3) and false completion rose from 5.6% to 8.2%. No sealed evaluation was run."
date: 2026-12-13
tags:
  - lora
  - lora-compression
  - svd
  - coding-agent
  - tool-calling
  - vllm
  - qwen
  - paxis
  - research-preview
permalink: /en/research/thaki-paxis-agentrank32-lora-rank-compression/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thaki-paxis-agentrank32-lora-rank-compression/"
---

This post is for people who want to shrink a LoRA adapter's rank without retraining, and for anyone wondering whether "the weights barely changed, so the behaviour won't either" is a safe assumption. The short answer: a 99.9% weight-space metric did not guarantee that the agent's behaviour was preserved to the same degree, so we had to measure it separately.

On a 40-task development set the source adapter scored 88.1% and the compressed one 84.9% (−3.1 pp), and false completion rose from 5.6% to 8.2%.

First, the scope of these numbers. **This model was evaluated on the development set only; we did not run a sealed evaluation.** The development set is 40 tasks we looked at many times during development, so the numbers are exploratory. The source adapter also scored 88.1% on this development set but 81.3% on a sealed set fixed in advance.

Expect the compressed adapter to score below the 84.9% reported here on tasks it has not seen.

On December 13, 2026, ThakiCloud released [ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1).

It takes the rank-96 adapter released the same day, [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1), and refactors each module to rank 32 with a truncated SVD. There was no further training.

The task setup, how the source was trained and the sealed evaluation design are covered in the [earlier post](/tech-blog/en/research/thaki-paxis-adapters-super-gspo-lite-rft/). Here we cover only the compression method and the difference it made to behaviour.

![A rank-32 compression that keeps 99.9% of the weights, measured on behaviour](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-title-en.webp)
*Thaki-Paxis-Super-27B-AgentRank32-v0.1*

## Each module was replaced by its best rank-32 approximation, without training

LoRA leaves the original weight W untouched and adds an update ΔW built from the product of two small matrices, B·A. The rank is the inner width between the two. The source adapter has rank 96, and each module's update is `ΔW = (alpha/r)·B·A`.

Compression means replacing that ΔW with the rank-32 matrix that approximates it best. If you keep only the 32 largest singular values of its singular value decomposition (SVD), you get the rank-32 matrix with the smallest error in squared Frobenius norm.

The squared Frobenius norm is the sum of the squares of all entries, and the share of the squared singular values you keep can be read as an "energy kept" ratio.

![Each module's update ΔW was replaced by its best rank-32 approximation. The weight-space metric was 99.9%, but behaviour has to be measured separately.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-arch-en.webp)
*Each module's update ΔW was replaced by its best rank-32 approximation. The weight-space metric was 99.9%, but behaviour has to be measured separately.*

The computation never builds the large ΔW. After a QR decomposition of B and of Aᵀ, the singular values of ΔW equal those of the small square matrix (96×96) formed by multiplying the two R factors. Only this small matrix goes through SVD, and the square roots of the top 32 singular values are split evenly between the new B and the new A.

The source scale `alpha/r` is folded into B beforehand, so the new adapter is saved with `r = alpha = 32`. The core of the compression script:

```python
def compress(b, a, rank):
    qb, rb = torch.linalg.qr(b.float(), mode='reduced')
    qa, ra = torch.linalg.qr(a.float().T, mode='reduced')
    u, s, vh = torch.linalg.svd(rb @ ra.T, full_matrices=False)
    k = min(rank, len(s)); root = s[:k].sqrt()
    return (qb @ u[:, :k]) * root[:, None].T, root[:, None] * (vh[:k] @ qa.T)
```

For each module the script computes the squared Frobenius norm before and after compression and writes a report:

| Item | Value |
|---|---|
| LoRA modules compressed | 256 |
| Target rank | 32 (source 96) |
| Squared Frobenius norm kept, overall | 99.9% (0.99918) |
| Lowest module | 99.7% (0.99662) |

In weight space there is almost no loss. The question of this post is whether that 0.1% is also 0.1% in the agent's behaviour.

![The same compression measured with two rulers. The weight-space metric was 99.9%; on the dev set, success fell 3.1 pp and false completion rose 2.6 pp.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-io-en.webp)
*The same compression measured with two rulers. The weight-space metric was 99.9%; on the dev set, success fell 3.1 pp and false completion rose 2.6 pp.*

## On the dev set: 3.1 pp below the source, 8.1 pp above HF Super

The evaluation conditions match the source. In an isolated sandbox the agent fixes a bug injected into a Python library using four tools, `bash`, `read_file`, `write_file` and `claim`. Hidden tests decide success. BF16 base + LoRA, thinking off, temperature 0.8, up to 20 tool turns, 4 attempts per task, vLLM 0.29.0.

Of 40 tasks × 4 = 160 episodes, the compressed adapter lost one to an infrastructure failure, so its denominator is 159.

![The compressed adapter is 3.1 pp below the source (95% CI −7.5 to +1.3) and 8.1 pp above HF Super (95% CI +2.5 to +14.4). The dev set was looked at repeatedly, so these numbers are exploratory.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-bars-en.webp)
*The compressed adapter is 3.1 pp below the source (95% CI −7.5 to +1.3) and 8.1 pp above HF Super (95% CI +2.5 to +14.4). The dev set was looked at repeatedly, so these numbers are exploratory.*

| | HF Super (rank 96) | Super GSPO (rank 96, source) | AgentRank32 (rank 32) |
|---|---|---|---|
| Success | 76.9% (123/160) | 88.1% (141/160) | 84.9% (135/159) |
| False completion | not on card | 5.6% | 8.2% |
| Tool calls per episode | not on card | 9.3 | 9.4 |
| Total tokens per success | not on card | 46k | 49k |

Paired by task, with 95% confidence intervals from a task-level bootstrap:

- vs the source (rank 96): **−3.1 pp**, CI [−7.5, +1.3]
- vs HF Super: **+8.1 pp**, CI [+2.5, +14.4]

The interval against the source includes zero. That does not let us say "it is the same as the source" either. The lower bound is −7.5 pp, and we did not pre-register a non-inferiority margin, that is, how large a drop we would still accept as equivalent. The honest statement is: the point estimate is 3.1 pp lower, and these 40 tasks cannot tell whether a difference exists.

Against HF Super the lower bound is above zero, so on this development set the compressed adapter scored higher. The same development-set caveat still applies.

## False completion rose from 5.6% to 8.2%

![False completion rose from 5.6% on the rank-96 source to 8.2% after compression to rank 32. Development set only.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-fc-en.webp)
*False completion rose from 5.6% on the rank-96 source to 8.2% after compression to rank 32. Development set only.*

A false completion is an episode where the agent declares "done" with `claim` but fails the hidden tests. For the compressed adapter this rate went from 5.6% to 8.2%. We think this change deserves more attention than the success gap. It means more episodes failed, and in addition a share of them leaned toward claiming completion despite failing.

Tool calls (9.3 → 9.4) and tokens per success (46k → 49k) rose slightly. One reading is that tokens per success went up because successes went down; it does not look like a large change in how the agent works.

This evaluation does not tell us why 99.9% turns into this much difference in behaviour. There are possible explanations. The agent feeds its own previous output back in as the next input for up to 20 turns. If a small probability shift makes it pick a different tool on one turn, the whole trajectory after that can change.

Also, the Frobenius norm counts every direction equally. If the discarded 0.1% is concentrated in directions that govern particular behaviours, such as whether to declare completion or check once more, its effect could be larger than its share. Neither explanation was confirmed by these results; both are hypotheses.

## Run it with the repository scripts, and check the key layout

The compressed adapter ships with the same file layout as the source.

The root `adapter_model.safetensors` uses keys for `Qwen3_5ForConditionalGeneration` (`...model.language_model.layers...`), the class vLLM uses to load Qwen3.8-27B, and contains the exact bytes that were evaluated. `peft-causal-lm/` holds the same tensors with the `language_model` part removed from the keys, for use with `AutoModelForCausalLM` + PEFT.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

With the wrong key layout, vLLM silently skips the adapter and the base model answers. The pitfall and how to check for it are covered in detail in the [corresponding section of the earlier post](/tech-blog/en/research/thaki-paxis-adapters-super-gspo-lite-rft/).

## In Paxis we judge a compressed adapter on success and false completion together

Paxis is ThakiCloud's agent platform. It treats skills, tools, policies and audit logs as first-class resources and runs agent work in isolated sandboxes. The evaluation task here (isolated sandbox, tool calls, judged by hidden tests) resembles how Paxis runs agent work.

What this release confirmed is that a weight-space metric alone is not enough to decide whether to accept a lightweight variant such as a compressed adapter. When an agent reports "done", the next step acts on that report, so in operation a rise in false completion can cost more than a few points of success.

That is why we run compressed or quantized adapters on the same tasks as the original, paired, and judge them with success, false completion and tool calls in one table.

A lower rank might be expected to save serving memory or speed things up, but we did not measure any of that for this release. This post makes no claim about efficiency.

## Four things to know before using it

- **No sealed evaluation.** Only development-set numbers on 40 tasks exist. The source scored 88.1% on this development set and 81.3% on the sealed set, so the compressed adapter may also score lower on unseen tasks.
- **Narrow evaluation scope.** Evaluated only on Python bug-repair missions of the kind described above, with thinking off and a BF16 base. NVFP4 or other quantized serving has not been evaluated.
- **Possible contamination.** HF Super, the starting point of the source model, was trained on public agent task sets, so some evaluation repositories may have been seen before.
- **Outputs can differ under concurrent requests.** With LoRA on this hybrid architecture in vLLM, we have observed outputs under concurrent requests differing from sequential ones.

## Wrapping up

A rank-32 compression that keeps 99.9% of the update's squared Frobenius norm scored 3.1 pp below the source on the development set (CI −7.5 to +1.3), and false completion rose from 5.6% to 8.2%. It was 8.1 pp above HF Super. Closeness in weight space is a reason to try compression, but it was not evidence that behaviour stays the same.

And every one of these numbers comes from a development set we looked at repeatedly.

If you try LoRA compression yourself, check the norm kept first, then run the original and the compressed adapter on the same tasks, paired, and compare behavioural metrics such as false completion alongside success. The compression itself is the few lines shown above.

Our script only accepts adapters without rsLoRA or per-module rank and alpha settings, so if your adapter uses those, get the scale computation right first.

## Sources and license

- Model card: [Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1)
- Source adapter and evaluation design: [Two Paxis coding-agent adapters released](/tech-blog/en/research/thaki-paxis-adapters-super-gspo-lite-rft/)
- Apache-2.0. Derived from [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) (Apache-2.0) and [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter) (Apache-2.0) via Thaki-Paxis-Super-27B-GSPO-v0.1. See `NOTICE` in the repository for details.
