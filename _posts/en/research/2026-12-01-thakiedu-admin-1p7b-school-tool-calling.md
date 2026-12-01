---
title: "A 1.7B Adapter That Turns School Admin Requests into Tool Calls: Releasing ThakiEdu-Admin"
seo_title: "ThakiEdu-Admin-1.7B: a Korean 1.7B LoRA that turns school admin requests into tool-call JSON"
seo_description: "A Qwen3-1.7B LoRA adapter reaches 0.82 strict accuracy on a sealed holdout (3-seed mean 0.8108), above the 27B baseline at 0.685. It stays below a 27B LoRA trained on the same data (0.9075), and the independent set mostly measures format and argument copying."
excerpt: "A Qwen3-1.7B LoRA adapter reaches 0.82 strict accuracy on a sealed holdout (3-seed mean 0.8108), above the 27B baseline at 0.685. It stays below a 27B LoRA trained on the same data (0.9075), and the independent set mostly measures format and argument copying."
date: 2026-12-01
tags:
  - tool-calling
  - function-calling
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /en/research/thakiedu-admin-1p7b-school-tool-calling/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiedu-admin-1p7b-school-tool-calling/"
---

**Summary.** We are releasing **ThakiEdu-Admin-1.7B-v0.1**, a Qwen3-1.7B LoRA adapter that reads a one-sentence school administration request and returns a single line of tool-call JSON in the form `{"tool": ..., "args": {...}}`. The headline metric is strict accuracy on a sealed 400-item holdout: the tool name, the argument keys and the normalized argument values must all match. The released checkpoint scores **0.820** and the 3-seed mean is 0.8108. The 27B baseline, given the same items and the same prompt, scores 0.685.

A 27B LoRA trained on the same data family scores higher, at 0.9075. We are not releasing that 27B adapter; it stays an internal research asset. On an independent set built from deterministic templates the 1.7B adapter reaches about 0.98 strict, but that set mostly tests format compliance and copying argument values, so it should not be read as evidence of task understanding.

Model: [ThakiCloud/ThakiEdu-Admin-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1) · Collection: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

---

## 1. Why admin tool calling

Much of the work in a school office is entering known values into known systems. Staff route official letters to the right department, look up attendance, send notices to parents and check budget spending. When a teacher says "please send the field-trip notice for grade 3, class 2 to the parents", the system does not need the sentence. It needs to know which tool to call with which arguments.

That conversion carries student and staff information, so sending it to an external API is hard to justify. Running a 27B model at every school is also a burden. We therefore measured how accurately a 1.7B model can do this job, how far it keeps up with 27B and where it falls behind.

## 2. What we built

The input is a request sentence plus a tool list. Each tool entry has a name, a one-line description and its argument keys. The output is one line of JSON.

```text
다음 요청을 처리하는 tool call을 JSON 한 줄로 출력하라.
[요청] 도서관 대출 현황을 조회한다. 학번: 20240517, 도서명: 어린 왕자
[도구 목록]
- library_loan_query: 도서관 대출 현황을 조회한다 (args: student_id, book_title)
- club_register: 동아리 가입을 등록한다 (args: student_id, club_name, semester)
- lost_item_report: 분실물을 신고한다 (args: place, item, date)
```

The model works in Korean, so the example stays in Korean. It asks for a library loan lookup for student ID 20240517 and the book "The Little Prince". We wrote it for this post; it is not an evaluation item.

The training data comes from answers produced by a 27B teacher model served in-house, keeping only answers that passed deterministic checks. An answer survives only if the tool name, argument keys and argument values exactly match the reference. That left 2,405 training rows. For 505 of them, the request context came from the AI Hub administrative-document machine reading comprehension dataset (569). We checked overlap between training prompts and evaluation items with normalized hashes and found zero.

The training setup matches the earlier ThakiEdu-1.7B release: LoRA r=16, α=32, all linear modules, 600 steps, effective batch 16, `enable_thinking=False`. We trained three seeds separately.

## 3. How we evaluated

We pre-registered the evaluation criteria and the rule for picking the released checkpoint before training. Thresholds and sets were not changed after seeing results. There are two sets.

- **Sealed holdout, 400 items**: eight school-admin task families. Two of them (66 items) never appear in the training data.
- **Independent set, 480 items**: generated from deterministic templates without an LLM. Of its 18 families, six tools never seen in training account for 240 items. School, person and vendor names were chosen so they do not overlap with the training vocabulary.

There are two metrics. Tool-call accuracy checks only the tool name and the required argument keys. Strict accuracy also requires the same key set and the same normalized values. Strict accuracy says more about whether the output can actually be used, so it is the headline metric.

## 4. Results

First, sealed-holdout strict accuracy. All four models were scored on the same 400 items with the same scorer.

| Model | Sealed strict |
|---|---|
| **ThakiEdu-Admin-1.7B, released checkpoint (seed 20261128)** | **0.820** |
| ThakiEdu-Admin-1.7B, 3-seed mean | 0.8108 (0.820 / 0.7875 / 0.825) |
| 27B baseline A0 (no adapter, same prompt) | 0.685 |
| 27B Admin LoRA A3 (not released) | 0.9075 |

![Bar chart of sealed-holdout strict accuracy: 27B LoRA 0.9075, released 1.7B 0.82, 3-seed mean 0.8108, 27B baseline 0.685](/assets/images/thakiedu-admin-1p7b-school-tool-calling-fig-bars-en.webp)
*The released 1.7B checkpoint (0.820) beats the 27B baseline (0.685) and trails a 27B LoRA trained on the same data (0.9075, not released).*

The 1.7B adapter is about 0.13 above the 27B baseline on strict accuracy. It is still about 0.09 below the 27B LoRA trained on the same data family. Shrinking the model clearly costs something.

The remaining metrics are below.

| Metric | Released checkpoint | 3-seed mean | 27B A0 | 27B A3 |
|---|---|---|---|---|
| Sealed tool-call accuracy (400) | 0.9975 | 0.9958 | 0.9125 | 1.0 |
| Sealed, families unseen in training (66) | 1.0 | 1.0 | 0.7727 | 1.0 |
| Sealed, unseen families, strict (66) | 0.7879 | — | 0.7424 | 0.7879 |
| Independent, tools unseen in training (240) | 1.0 | 1.0 | 0.5583 | 1.0 |
| Independent strict (480) | 0.9792 | 0.9834 | 0.5667 | 1.0 |

On sealed tool-call accuracy, the lower bound of the paired bootstrap 95% confidence interval for the released checkpoint minus the 27B baseline is +0.0568, above zero. All three seeds showed the same. All six pre-registered pass criteria were met.

Following the pre-registered rule, the released checkpoint is the seed with the highest sealed tool-call accuracy. We quote that checkpoint's numbers as the headline and report the 3-seed mean separately as a reproducibility measure.

## 5. How far to trust these numbers

**The independent-set numbers are not evidence of task understanding.** Most independent-set requests spell out the argument values in the sentence. The set therefore mainly measures whether the model keeps the format and copies values without dropping any. Reading the gap between 0.98 for 1.7B and 0.57 for the 27B baseline as "1.7B understands the work better" would be wrong. The items the 27B baseline missed on the independent set coincide exactly with outputs that broke the `{tool, args}` schema: its schema compliance of 0.5708 equals its tool-call accuracy of 0.5708. The 1.7B adapter was trained on this format and the 27B baseline was not. We think that difference explains much of the gap.

**Sealed strict at 0.82 shows the remaining weakness.** The adapter still gets argument normalization wrong, such as date order and code formatting. Strict accuracy on unseen families is 0.7879, the same value as the 27B LoRA. Outputs must pass JSON parsing and schema validation before anything is executed. The caller is responsible for the actual system call and for permission checks.

Evaluation used an internal sealed set and an internal deterministic set. These are not measurements taken from real user requests against a live school system. Free-form conversation and summarization were not evaluated.

## 6. What is released and how we verified it

The public repository contains only the LoRA adapter (about 70MB), the adapter config, the model card (English original plus a Korean version), the license, an inference example and a per-file sha256 list. The base is `Qwen/Qwen3-1.7B` as-is. No training data, evaluation items, or AI Hub originals or derivatives are included. This checkpoint is published under this name only.

After publishing, we downloaded the repository anonymously in a fresh environment with no credentials or cache, then ran inference. The downloaded adapter's sha256 matched the value recorded before release, and the base weights used were byte-identical to the public Hugging Face revision. We ran three new illustrative requests on CPU. All three parsed as JSON and matched the reference tool and argument values. These three are a smoke check, not a performance metric.

## 7. What ThakiCloud does with this

ThakiCloud builds a platform that lets education and public-sector customers use AI without sending data outside. This result confirms, on a sealed set, that teaching a small model a task format makes its tool calls more accurate than those of a large model without an adapter. It also shows that a large model trained on the same data is still more accurate. We therefore weigh the two separately: the 27B adapter for tasks where accuracy matters most, and the 1.7B adapter for lightweight per-school deployment. The 1.7B adapter's strict weakness, value normalization, is the target of more training data in the next round.

## Data sources and terms of use

- AI Hub (AI-Hub) — Administrative document machine reading comprehension data (569): used as request context for part of the training rows. No redistribution; internal use by the applicant only. Neither this post nor the model repository contains original or derived data, samples or evaluation items; only the trained weights and aggregate numbers are published.
- Teacher outputs were produced with Qwen3.8-27B (Apache-2.0). The base model is Qwen/Qwen3-1.7B (Apache-2.0).
