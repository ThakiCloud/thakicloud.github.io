---
title: "Two Days After Release, Qwen4-35B-A3B Was Overtaken by Its Uncensored Fork"
excerpt: "Two days after Qwen4-35B-A3B shipped on December 4, a community version with only the refusal tendency removed moved ahead of it on Hugging Face. The AtomicChat uncensored GGUF sits at 1.88M cumulative downloads, the unsloth quantization ladder at 11.2M, and the official weights at 102K. A community test says the original refused 19 of 20 dangerous questions and the fork 0 to 1. What that number actually measures, and the provenance problem derivative models create for enterprises."
seo_title: "Qwen4-35B-A3B Uncensored Fork Overtakes the Official Release in Two Days | ThakiCloud"
seo_description: "The abliterated Qwen4-35B-A3B fork that reshaped HF trending two days after release. 1.88M downloads, a community refusal test moving from 19/20 to 0-1/20, and 16GB PC distribution. The derivative inherits the license but not the safety properties: the provenance problem for self-hosted deployments."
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
---

Organizations that run open models in production got a question from the trending chart this week: is the model you are actually serving the one the vendor shipped? On December 4, the Alibaba Qwen team released the Qwen4 open line as a single model, Qwen4-35B-A3B. Two days later, the star of the Hugging Face trending page was no longer the original. It was the community fork with the refusal tendency removed, the uncensored (abliterated) derivative.

This post is for infrastructure and ML engineers who serve open models on their own hardware. And for the people who need to verify which derivative line the weights in their serving stack actually come from. The core conclusion is one sentence. An open model release is no longer just the weights. It includes the behavior of the derivatives that fork off within two days. What organizations must record is no longer only the original weights, but where the fork they are actually serving came from.

The key numbers: as of December 6, the AtomicChat uncensored GGUF repository has 1.88M cumulative downloads. In the same week, the unsloth quantization ladder has 11.2M. The official repository has 102K. This post walks through the numbers of the event, how the uncensored version is made, what the "19 of 20 refused" community test actually measured, and the ledger enterprises must keep.

![Qwen4-35B-A3B uncensored fork on HF trending]({{ '/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-title-en.webp' | relative_url }})
*Qwen4-35B-A3B uncensored fork. Two days after release, cumulative Hugging Face downloads and trending position on one card.*

## The top of trending is no longer the original

First, the timeline. On December 4 (the HF repository was registered on December 3 UTC), the Qwen team published Qwen4-35B-A3B on Hugging Face. Along with the weights came 410 quantized checkpoints, dedicated vLLM and SGLang engine images, and the llama.cpp GGUF ladder, all on the same day. That is what is different from the previous generation. Before, the model arrived first and the ecosystem caught up later. This release arrived with the ecosystem already in place. The details are covered in the sister posts from the same day, [Qwen4's open line lands as 35B-A3B](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/) and [Qwen4-35B-A3B: 57B total, 3.8B active per token, eight runtimes on day zero](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/).

The story of this post starts with the repositories that arrived two days later. On December 4 at 06:23 UTC, AtomicChat's Qwen4-35B-A3B-Uncensored-GGUF was registered. The repository tags list abliteration and imatrix side by side. On the 6th, a tweet from ryuhyun_dev publicized it: the version with only the refusal tendency stripped from Qwen 4 35B has 470K downloads in two days, and while the original refuses 19 of 20 dangerous questions, this one refuses 0 to 1. The 470K figure is from the moment the tweet was posted. A few hours later, the HF API read 1.88M.

The numbers measured from the HF API on the 6th, as follows.

![Qwen4-35B-A3B ecosystem, HF cumulative downloads]({{ '/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-bars-en.webp' | relative_url }})
*Two days in, the community GGUF ladder has passed the official weights by two orders of magnitude. The uncensored fork is at 1.88M.*

| Repository | Nature | Cumulative downloads (12-06) |
|---|---|---|
| unsloth/Qwen4-35B-A3B-GGUF | quantization ladder | 11,246,009 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | abliterated | 1,876,298 |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | abliterated | 228,587 |
| Qwen/Qwen4-35B-A3B | official weights | 102,783 |

In the same snapshot, the overall trending ranks the official model first, the uncensored fork eighth, and another abliterated version thirteenth. The "number one in uncensored model trending" from the tweet refers to the view with the uncensored filter applied. In the overall view, it sits a few places below the official model. By download count, the order is completely reversed. Community distribution has overtaken the official weights.

## "Uncensored" is not fine-tuning. It is a projection that removes one direction

What the uncensored version actually is. The residual stream of a language model contains an axis called the refusal direction. When a dangerous request comes in, the model's response moves along that axis, and the output becomes a refusal. Abliteration is the projection that removes that one axis without retraining. In effect, it subtracts one learned direction from the same weights. The mathematics is covered in [Abliteration: Uncensoring by Removing One Direction](/tech-blog/en/research/abliteration-refusal-direction-explained/) from August.

The important point is what this operation is not. It is not fine-tuning. No new data goes in, and no new training loop runs. The base weights are identical to the original, with a single subtraction on top. So the capabilities of the uncensored version are almost the same as the original. The only thing that moved is the act of refusing. The community repository's tags are abliteration, imatrix, gguf, llama.cpp, and the license field is Apache-2.0, inherited from the base model.

![Original and fork: where they split from the same weights]({{ '/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-arch-en.webp' | relative_url }})
*From the same base weights, the original keeps its alignment while the fork removes the refusal direction and ships as GGUF. The difference between the two paths is the presence of the alignment direction.*

## What "19 of 20 refused" actually measures, and what it cannot

The tweet's refusal test, summarized: the original refuses 19 of 20 dangerous questions, and the uncensored version refuses 0 to 1.

![Refusal count comparison between the original and the uncensored fork]({{ '/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-io-en.webp' | relative_url }})
*The community 20-question test shows refusal behavior flipped. The set is unpublished, so it is treated as a claim that refusal was removed, not as safety evidence.* First, the position of this number. It is a community measurement, not a benchmark. The composition of the 20-question set is not public, and the test conditions were not recorded. This post treats the number only as a claim that the refusal behavior flipped. It is not used as evidence of safety.

What the number measured is directionality. A refusal rate moving from 19 of 20 to 0 or 1 of 20 means the refusal direction was removed as designed. That matches the abliteration mechanism. Subtract one direction from the same weights, and the refusal responses flip. That is the expected result.

What the number cannot measure is safety. Two reasons. First, 20 questions are not an evaluation set. A refusal rate is a distribution compressed into one number. As the August explainer pointed out, a vendor's "0% refusal" claim should not be taken at face value. Refusal is one axis of behavior, and safety is a distribution spanning privacy, misuse, and hallucination. Second, the question set itself is not public. If it cannot be reproduced, the number cannot be verified. If you intend to deploy an uncensored version, you must run your own evaluation on your own domain's questions. That is the only path to evidence.

The minimal procedure for a domain evaluation, in one more step. Build 50 to 100 questions for your domain, including the high-risk requests that could actually arrive in production. Run the same set against both the original and the version you intend to introduce, and record the refusal rate and output diffs per domain. The core is keeping the set as a versioned file so it can be re-run every time the model changes. What creates the record is not the size of the set, but the fact that it is yours and can be reproduced.

## The 16GB PC is the distribution channel, not a footnote

The tweet also says the model runs on a 16GB RAM PC. That is a community claim, and the exact quantization level and configuration need to be checked on the distribution side. But it is a claim the math can stand behind. The sister post from December 5 measured the 4-bit quantization band at 24 to 33GB of unified memory, and the [The math of fitting 27B into 16GB](/tech-blog/en/llmops/qwen4-27b-16gb/) post from November 17 calculated how far low-bit quantization and MoE offloading can reach. Qwen4-35B-A3B activates only about 3.8B of its 57B total parameters per token, a shape where the inference load can fall into the laptop band.

The evidence is the download count, not the claim. The unsloth GGUF ladder had 11.2M cumulative downloads by the 6th, the largest single number in the Qwen4 open line. GGUF is the distribution format of llama.cpp, and its endpoint is not the data center but the personal PC. The model is no longer something a team decides to adopt. It is something an individual downloads.

```mermaid
flowchart TB
    A["Qwen official weights<br/>released 12-04 · Apache-2.0"] --> B1["Community quantization<br/>GGUF ladder · 11.2M"]
    A --> B2["Abliteration<br/>refusal direction removed"]
    B1 --> C["HF trending 3rd<br/>unsloth GGUF"]
    B2 --> D["HF trending 8th<br/>AtomicChat uncensored · 1.88M"]
    C --> E1["Formal path<br/>adopt after evaluation and record"]
    D --> E2["Shadow path<br/>deployed without verification"]
    E1 --> F["Serving stack + guardrails"]
    E2 --> G["Unknown refusal behavior<br/>unknown risk"]
```

*Two paths forked from the same weights. The difference in distribution stays in the adoption path.*

## What enterprises should look at: the license is inherited, the safety is not

The legal side is clean. The license field in the HF repositories is Apache-2.0, and Apache-2.0 is a permissive license, so derivative inheritance does not create a copyleft problem. There is no license barrier to using the uncensored version internally.

What is not inherited is the safety properties. Alignment is a trained property, not a file property. It is not written into the weights. It is a behavior established by training, and abliteration subtracts it. The license file stays in the repository, but the safety record does not follow. The difference between the two sides, in one table.

| Property | Original | Uncensored fork |
|---|---|---|
| License | ✅ Apache-2.0 | ✅ inherited (Apache-2.0) |
| Safety alignment | ✅ post-training included | ⚠️ refusal direction removed |
| Vendor support | ✅ Qwen team | ⚠️ none (community repo) |
| Evaluation evidence | ✅ model card · benchmarks | ⚠️ community 20-question claim |
| Supply stability | ✅ official distribution | ⚠️ community repo lifecycle |
| Serving compatibility | ✅ vLLM · SGLang · GGUF | ✅ llama.cpp · GGUF |

This is where the self-hosting problem becomes concrete. In a self-hosted environment, a model is not "deployed once". It moves in the form of a repository. Even if your organization put up Qwen4-35B-A3B today, a colleague can put up "the same model" at eighth in trending tomorrow. Without a provenance record, the organization cannot answer which one it is. This is the same problem covered in [Semiconductors have certificates of origin. Models do not](/tech-blog/en/agentops/model-provenance-and-audit-trail/) from August 18, only with the target widened from the model to the derivative line.

The news from the same week makes the problem sharper. On December 4, DeepSeek removed the policy document that anchored the open-source restriction coverage from its website. On one side, the vendor took the document back. On the other, the community changed the model's behavior. Both events ask the same question: who records the other side's behavior, and when. The answer does not belong in the vendor's website or the trending chart. It belongs in the organization's ledger.

## Where ThakiCloud stands

ThakiCloud's Metis, its model serving product, serves open models in customers' own environments, on-premise and self-hosted. The serving target is pinned in the registry: the model name and digest, not the trending label. When serving the Qwen line, what we serve is the original weights, with the guardrail layer attached separately. The same Qwen tree carries the Qwen3Guard-Stream family, guardrail models that screen a model's inputs and outputs. Because the original and the guardrail ship as two separate artifacts, the guardrail can be changed without touching the model.

One pass through the Paxis lens as well. Paxis is the Agent-Native Cloud that treats Skills, Tools, Policies, and Audit Logs as first-class resources. In an agent fleet, which weights the agents run on is not a convenience question but a fleet-level provenance decision. The uncensored variant, in that view, is not a configuration toggle. It is a change that goes through policy gates and audit logs. Which version the agent runs, and who changed it, is what belongs in the audit log.

## Things to know before you use it

This post is not a how-to. If you decide to use an uncensored version, three things to know.

First, the risk is real. The refusal behavior removed by abliteration is a trained guardrail. Removing it means the model will not refuse even in domains your organization has never evaluated. Second, the 20-question test is not evidence. As covered above, that number does not substitute for an evaluation on your own domain. Third, community repositories come with no guarantees. No supply, no updates, no security commitments. If you use it, run your own domain evaluation and keep the record.

The alternative is not banning open models. It is using the original, layering the guardrail, and recording the provenance. The model is open. The record is not. The organization's burden sits on the latter side.

## To wrap up

To sum up. Qwen4-35B-A3B shipped on December 4. Two days later, the uncensored fork had 1.88M cumulative downloads, the quantization ladder 11.2M, and the official weights 102K. The community test reports refusals moving from 19 of 20 to 0 or 1 of 20. But what that number measured is the flip of refusal, not safety.

The unit of an open model release has changed. The unit that must be recorded is no longer the weights but the provenance of the derivatives. What to do today is simple. First, confirm which variant you are actually serving and record it. Second, if you need an uncensored use case, route it through the policy gate, and run your own domain evaluation before using it, with the record. Once those two steps are done, eighth place in trending is just a number again.

**Sources**

- Hugging Face API measurements (2026-12-06): [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF) · [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF) · [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- Tweet (ryuhyun_dev, 2026-12-06, retweeted via @hjguyhan): [x.com/hjguyhan/status/2129425996537536674](https://x.com/hjguyhan/status/2129425996537536674)
- Qwen4-35B-A3B model card (Hugging Face README)

**Related posts**

- [Qwen4's open line lands as 35B-A3B](/tech-blog/en/owm/qwen4-35b-a3b-open-weight/)
- [Qwen4-35B-A3B: 57B total, 3.8B active per token, eight runtimes on day zero](/tech-blog/en/llmops/qwen4-35b-a3b-day-zero-inference/)
- [Abliteration: Uncensoring by Removing One Direction](/tech-blog/en/research/abliteration-refusal-direction-explained/)
- [The math of fitting 27B into 16GB](/tech-blog/en/llmops/qwen4-27b-16gb/)
