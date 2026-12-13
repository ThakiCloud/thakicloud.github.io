---
title: "Stopping the Vote Early Cuts Tokens by 40%: The adaptive_vote Mode of ThakiEdu-ExamMath-1.7B"
seo_title: "ThakiEdu-ExamMath-1.7B-v0.1 inference modes: accuracy, tokens and latency of full_vote (default) vs adaptive_vote"
seo_description: "We added an adaptive_vote mode to ThakiEdu-ExamMath-1.7B, a Korean math exam item adapter. Generations −40.6%, tokens −39.7%, accuracy drop 0.13 pp (95% CI 0.03 to 0.26 pp), and single-request latency grows to 1.38x. The default stays full_vote."
excerpt: "We added an adaptive_vote mode to ThakiEdu-ExamMath-1.7B, a Korean math exam item adapter. Generations −40.6%, tokens −39.7%, accuracy drop 0.13 pp (95% CI 0.03 to 0.26 pp), and single-request latency grows to 1.38x. The default stays full_vote."
date: 2026-12-13
tags:
  - self-consistency
  - majority-voting
  - inference-efficiency
  - exam-item-generation
  - math
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /en/research/thakiedu-exammath-1p7b-adaptive-vote/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiedu-exammath-1p7b-adaptive-vote/"
---

*This post is part of the **Building AI for Korean Education and Public Services** series. Earlier posts include [ThakiEdu-1.7B distillation](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/) and [ThakiEdu-Tutor-1.7B](/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/).*

**ThakiEdu-ExamMath-1.7B-v0.1** is a Qwen3-1.7B LoRA adapter that writes Korean math exam items for fixed problem templates. It produces multiple-choice and short-answer items with an answer key and a worked solution. A single generation does not clear the bar we set in advance. The adapter clears it only when we sample eight times and take a majority vote, and that costs about 2,441 generated tokens per item on average.

This release adds a second inference mode. `adaptive_vote` stops as soon as the first three votes agree. On 1,008 new items it cut the number of generations by 40.6% and generated tokens by 39.7%. Accuracy dropped by 0.13 percentage points. The latency of a single request, however, grows to 1.38x. So the default remains `full_vote`, and `adaptive_vote` is an option for bulk generation.

Model: [ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1)

## The adapter passes only with voting

ExamMath was trained on solutions that a bf16 Qwen3.8-27B Base teacher wrote for synthetic problems. All training data is synthetic, built from templates and our in-house 27B outputs. No AI Hub data was used.

We evaluated it against seven gates, pass criteria preregistered before training. They cover multiple-choice and short-answer format, distinct options in multiple-choice items, answer-key accuracy, and agreement with a judge model. The evaluation set E2 has 480 items (240 multiple-choice, 240 short-answer), new instances of six problem templates. Students trained on data from teacher seeds 28, 29 and 30 all passed the seven gates, and the verdict was ARM_PASS. The released checkpoint is teacher seed 28.

That pass is with voting. On the same E2, a single greedy generation reaches 87.5% multiple-choice answer-key accuracy and 85.8% short-answer, both below the 90% bar. The vote draws eight samples (temperature 0.7, top-p 0.95) and takes a majority over the final value. On a tie, or with fewer than four valid votes, the model abstains, and an abstention counts as a failure. With voting, multiple-choice answer-key accuracy is 98.8% and short-answer is 95.4%.

The catch is cost, because every item needs eight generations. Easy items, though, are often settled by the first few votes. This measurement asks what happens if we skip the rest in those cases.

## adaptive_vote stops when the first three votes agree

Both modes use the same weights and differ only in how they vote. `full_vote` draws eight votes at once and votes. `adaptive_vote` draws three first. If all three are valid and carry the same value, it stops there. If any differs or cannot be read, it draws five more and applies the `full_vote` rules to all eight.

```mermaid
flowchart TB
    A[Item prompt] --> M{Mode}
    M -->|full_vote default| F[Draw 8 votes at once]
    F --> V[Apply majority rules<br/>abstain on tie or fewer than 4 valid votes]
    M -->|adaptive_vote| K[Draw 3 votes first]
    K --> C{All 3 valid<br/>and same value?}
    C -->|Yes| E[Stop with that value<br/>1 round]
    C -->|No| P[Draw 5 more votes<br/>2 rounds]
    P --> V
    V --> O[Item output or abstain]
    E --> O
```

On an early stop, multiple-choice items still prefer a sample whose options are consistent with the key. The voting, validity and option-check rules are imported from the existing `vote_example.py` rather than reimplemented, so the two modes cannot drift apart in how they judge a vote.

## Results on 1,008 items

The measurement had its own preregistration (`prereg-exam-adaptive-1212`). The items are 1,008 new ones drawn from the same six-template distribution, with three sampling (decode) seeds. The adapter comes from a single training seed, the released checkpoint. We measured with vLLM on one GPU.

| `adaptive_vote` vs `full_vote` | Value |
|---|---|
| Accuracy drop (full − adaptive) | 0.13 pp (95% CI 0.03 to 0.26 pp) |
| Generations per item | 8.0 → 4.751 (−40.6%) |
| Generated tokens per item | 2,446.5 → 1,476.4 (−39.7%) |
| Batch wall time (vLLM offline batch) | about 0.49x to 0.58x |
| Mean single-request latency (48 items) | 0.75 s → 1.03 s (1.38x) |

Accuracy is scored against a deterministic answer key, with abstentions counted as wrong. The verdict is `ADAPT_NI_PASS`. Four items were right under full and wrong under adaptive; none went the other way. 65.0% of items finished after the first three votes.

The confidence interval is for the **difference** in accuracy between the two modes, not for the accuracy of either mode. Its lower bound of 0.03 pp is above zero, so in this measurement adaptive is clearly a little less accurate. The upper bound of 0.26 pp sits inside the 0.5 pp non-inferiority margin. That margin, however, is an exploratory value set on E2 and has not been independently validated.

Read the seed coverage too. There are three sampling seeds but only one training seed. We did not measure whether an adapter trained with a different seed shows the same difference.

## Batches get faster, single requests get slower

Tokens fall by 40% and yet a single request gets slower, and the reason is the round structure. `full_vote` draws all eight votes at once, so there is only one generation round. When the first three votes split, `adaptive_vote` has to draw five more. That second round can start only after the first one finishes. Over 48 items the mean number of rounds was 1.29, and mean latency rose from 0.75 s to 1.03 s.

In batch the result goes the other way. Running all 1,008 items as a vLLM offline batch took about 66.0 to 66.9 s with full and 32.9 to 38.7 s with adaptive across the three sampling seeds. Per seed, adaptive took about 0.49x to 0.58x the time of full. When items are processed together, the 40% cut in generations shows up as shorter wall time.

The choice is simple. When a teacher requests one item and waits on screen, `full_vote` is better. When you are generating thousands of items overnight to fill an item bank, `adaptive_vote` saves tokens and GPU time. In exchange, you have to accept giving up about 0.13 pp of accuracy.

## Usage

Pick the mode with `--mode` in the repository's `examples/adaptive_vote_example.py`. The default is `full_vote`.

```bash
# Default: full_vote
python examples/adaptive_vote_example.py --adapter <repo dir> --kind mcq

# Bulk generation: adaptive_vote
python examples/adaptive_vote_example.py --adapter <repo dir> --mode adaptive_vote --kind short

# Check the voting logic without a model
python examples/adaptive_vote_example.py --selftest
```

`--selftest` runs seven cases against a stub generator. It checks that the default is `full_vote`, that a unanimous first round stops at three votes, that a split or an unreadable vote goes to eight, and that a tie abstains. The problem in the example is a single made-up problem written for illustration.

The example runs on transformers and peft. The numbers in the table above were measured with vLLM offline batching, not with this example. Latency and throughput will differ across serving setups.

## What happens if you just add voting to the base model

We also checked what happens when the same vote is put on the Qwen3-1.7B base model without the adapter. Under the original protocol, Base+Voting scores 0.0. That number does not measure generation quality.

The vote value is read from a calculation in the solution format the adapter learned. The base model does not write in that format, so no value could be read from any of the 8,064 base samples, and every item abstained. It is a structural result of a format mismatch.

So we ran one more analysis, outside the preregistration and after the fact. We switched the vote to a majority over the answer value instead of the calculation. It uses one sampling seed, and we do not use it for performance claims. Even then, the base model's multiple-choice answer-key agreement was 17.5% (single sample 16.2%, format pass 90.6%). Short-answer was 7.9%, with 48.8% abstentions. The same adapter scored 98.8% multiple-choice answer-key accuracy on E2 with `full_vote`. The evaluation sets and procedures differ, so the two numbers are not directly comparable. What this post-hoc analysis establishes is only that the 0.0 for Base+Voting was a format problem, and that even with the format sidestepped the base model's answer agreement stayed low.

## Why ThakiCloud keeps this option

ThakiCloud is evaluating on-premises serving setups that run ThakiEdu models inside schools and education offices. Where GPUs are limited, how you call the same model drives the cost. A teacher waiting on screen for one item and a batch job that fills an item bank at the start of a term want different things. The first needs response time; the second needs throughput and low token cost.

Handling that difference with an inference mode, rather than separate weights, keeps operations simple. On vLLM serving in ThakiCloud's ai-platform, one adapter can stay loaded while only the mode changes per request type. If an item-generation workflow is built on Paxis, the setup we have in mind attaches `adaptive_vote` to the overnight batch step and `full_vote` to interactive requests. This is a plan, and we have not yet measured its throughput in production.

## Before you use it

- All numbers come from in-house synthetic evaluation sets, judged by our in-house 27B model rather than by people. The judge is from the same family as the teacher.
- Evaluation items are new instances of the same six templates used in training. Generalization to new sentence frames, consecutive-number and ratio templates, or real exam writing was not measured. The non-inferiority of adaptive_vote holds only within the same scope.
- Teacher-seed and student-seed variance are not separated.
- It is not a grader or a tutor. Do not use generated items in a real exam without human review.
- It is a different adapter and a different task from the `exam/` adapter (Korean reading-passage multiple choice) in `ThakiCloud/ThakiEdu-1.7B-v0.2`.

## Closing

ExamMath is a 1.7B adapter that needs voting to pass. `adaptive_vote` cuts the cost of that vote by about 40% and gives up 0.13 pp of accuracy. Single-request latency actually rises, so the default stays `full_vote`. If you generate items in bulk, try `--mode adaptive_vote`, and run `--selftest` first to check the voting logic.

## Data sources and release scope

- Training data: synthetic, built from templates and in-house Qwen3.8-27B outputs. No AI Hub data was used.
- Training data, evaluation items, teacher outputs and prediction files are not released. This post also contains no evaluation item text or training samples.
- Adapter Apache-2.0. Base Qwen/Qwen3-1.7B (Apache-2.0), teacher Qwen3.8-27B (Apache-2.0). Copyright of the base model remains with its original authors.
- A copy of the numbers is in the repository at `benchmarks/exam_adaptive_vote.json`.
- Series: [Building the ThakiEdu ecosystem](/tech-blog/en/research/building-thakiedu-model-ecosystem/) · [1.7B distillation](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/) · [Task adapters v0.2](/tech-blog/en/research/thakiedu-1p7b-v02-task-adapters/) · [Tutor-1.7B](/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/)
