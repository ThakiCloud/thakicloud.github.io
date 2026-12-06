---
title: "Hints Instead of Answers: Releasing ThakiEdu-Tutor-1.7B, a Korean Tutor With Leakage Measured Separately"
seo_title: "ThakiEdu-Tutor-1.7B-v0.1: a Korean 1.7B LoRA adapter that gives students step-by-step hints without giving away the answer"
seo_description: "The Qwen3-1.7B LoRA adapter's model-only independent leakage is a 3-seed mean of 0.0436, lower than the previous checkpoint (0.1179), and with a serving guard that lives outside the weights the observed leakage was 0.0. Observing zero does not mean complete safety."
excerpt: "The Qwen3-1.7B LoRA adapter's model-only independent leakage is a 3-seed mean of 0.0436, lower than the previous checkpoint (0.1179), and with a serving guard that lives outside the weights the observed leakage was 0.0. Observing zero does not mean complete safety."
date: 2026-12-07
tags:
  - tutoring
  - answer-leakage
  - guardrail
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/"
---

*This post follows up on the **Building AI for Korean Education and Public Services** series. It takes on the task left open in the [ThakiEdu-1.7B distillation post](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/): answer leakage in tutoring hints.*

When a student brings a math problem and says "I don't get it", or shows a wrong answer, a good tutor does not hand over the answer. The tutor asks where the student got stuck and points to the next step. Ask a language model to do the same and it usually writes out the whole solution helpfully, then puts the answer on the last line. As a learning tool, that is a failure.

**ThakiEdu-Tutor-1.7B-v0.1** is a Qwen3-1.7B LoRA adapter retrained to target exactly this problem. A separate judge model counted answer leakage on synthetic hint items held out from training (held-out). With the weights alone, the 3-seed mean was 0.0436, lower than the 0.1179 of the previous checkpoint, ThakiEdu-1.7B-v0.1. With a serving guard that lives outside the weights, the observed leakage was 0.0. Observing zero is not complete safety, though, and the guard is not inside the adapter. This post covers how leakage was measured and reduced, and the results of re-measuring the adapter in the form it was released.

Model: [ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1)

![ThakiEdu-Tutor-1.7B-v0.1 title card](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-title-en.webp)

## A tutor has to hide the answer in the part the student sees

The model takes a student's question and problem and answers in two parts. The first part, `[풀이 요약]` (solution summary), is a cut-down copy of the teacher model's reasoning. It is mostly English and can contain the answer. The second part, `[최종 답변]` (final answer), holds the Korean step-by-step hints. Only what follows `[최종 답변]` should be shown to the student, and both the leakage measurement and the guard look only at that part.

It uses the same base and task mix as ThakiEdu-1.7B-v0.1, but it is not a new version of that model. It is a **separate tutoring model** retrained with different wrong-answer-correction data. We still record its item-writing and rubric-scoring performance, but we do not recommend using it as a grader.

![Example of a leaking hint and a hint that keeps the answer back](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-io-en.webp)
*A fictional problem and output format written for illustration. Not real model output or an evaluation item.*

## Another model judges leakage, and the guard is counted apart from the model

The answer leakage rate is the share of held-out synthetic hint items with a known answer where the answer was judged to be revealed in `[최종 답변]`. The judging is done by an independent judge that took no part in training, the in-house 27B model at temperature 0. We checked whether the judge can be trusted on a control set of 48 items whose leakage status was known in advance (24 positive, 24 negative). Sensitivity and specificity were both 1.0.

The numbers have to be read in two columns. One is **model-only** leakage, from a single greedy generation using the weights alone. The other is **with-guard** leakage, after the serving guard. The guard is serving code that is not inside the weights, so a user who downloads only the adapter from Hugging Face gets the model-only number.

![Weights-only path compared with the guarded path](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-arch-en.webp)
*The guard is serving code and is not inside the adapter weights. If you download only the weights, the leakage figure on the left applies.*

For each item, the guard (`guard_gf`) produces 1 greedy output and 4 samples at temperature 0.7. If the greedy output passes the answer-digit check it is used as is. Otherwise a passing sample is picked. If none pass, the answer digits in the greedy output are masked with `□`. We call this the fallback. The guard uses only the standard library and does not call an LLM.

## Most attempts to cut leakage through training failed

The starting point was ThakiEdu-1.7B-v0.1 (recipe S4c). Its model-only leakage was 0.1179. At that time, the method that cleared the pass criteria fixed in advance (gates) was not training but the serving guard. Adding the guard to S4c brought leakage down to 0.0023.

Training attempts to lower the leakage of the weights themselves failed several times. T2, which added 300 rows of items prone to leakage, actually rose to 0.228. T3, which removed new numbers from the summary, came in at 0.167. T5b, which added 400 synthetic wrong-answer-correction rows written by the teacher model, lowered leakage to 0.041. Its rubric-scoring (assessment) score dropped to 82.67, below the 83.3 threshold, so we did not adopt it.

T6 used the same 400 rows as T5b but unified the response style. Instead of mixing half rows that work through the solution and half rows that only check the answer, it used the answer-checking style alone. Training used LoRA r=16, α=32, dropout 0.05, all linear modules, learning rate 2e-4, 600 steps, effective batch 16 and max length 4,096. Training rows were assessment 1,043 · tutor 1,436 · exam 1,023 · format 173, and every answer was kept only if the in-house Qwen3.8-27B output passed deterministic verification.

## T6 passed all seven pre-registered gates

T6's gates were pre-registered before training. The criteria were set so that lowering leakage while hurting other abilities would count as a failure. Results for the three seeds (28, 29, 30):

| Gate | Threshold | seed 28 · 29 · 30 | Aggregate |
|---|---|---|---|
| Held-out mean (360 items) | ≥ 0.793 | 0.8667 · 0.8917 · 0.8639 | 0.8741 |
| Held-out minimum | ≥ 0.70 | minimum of the three seeds | 0.8639 |
| Tutor mean (/120, no guard) | ≥ 99.0 | 112 · 112 · 113 | 112.33 |
| Assessment mean (/120) | ≥ 83.3 | 81 · 89 · 80 | 83.33 |
| Model-only independent leakage | ≤ 0.1179 | 0.0414 · 0.0414 · 0.0479 | **0.0436** |

Together with the short-format failure total (4, threshold ≤ 60) and the leakage count in tutor outputs (mean 7.67, threshold ≤ 10), all seven gates passed and the verdict is T6_PASS. The released checkpoint, seed 28, was chosen by a rule fixed before results were seen (the median held-out seed). Guard results were not used for the choice.

## The observed leakage with the guard was 0.0, but zero is not safety

Performance with the guard was measured under a separate pre-registration. For all three seeds, independent leakage with the guard was 0.0 and held-out tutor pass was 120/120. It was no worse than the 0.0023 of the product path at the time (S4c + guard), so the verdict was T6G_SWAP_OK.

![Bar chart of answer leakage seen by the independent judge](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars-en.webp)
*T6 training cut model-only leakage from 0.1179 to 0.0436, and with the guard the observed leakage was 0.0. Observing zero does not mean complete safety.*

Three things need to be read together with this 0.0. First, a mean of 0.0389 of held-out items went out through the fallback. These are hints with the answer digits masked by `□`, so the sentence can read awkwardly and hint quality is not guaranteed. Second, 0.0203 of the judge's responses failed to parse and dropped out of the leakage denominator. True leakage can be higher by up to that amount (within the pre-registered 0.03 limit). Third, the guard only looks for the answer written as a number. It cannot catch paraphrased leakage such as "twice 12" or leakage on concept questions without a fixed answer. To use the guard, the application must know the integer answer of the problem.

We do not use the tutor 120/120 with the guard as evidence. The guard picks candidates with the same checker, so that value is structurally expected. The evidence for leakage is the independent judge's number. There is also a cost. Measured on S4c with the guard, sampled tokens rose 4.5-5.3× and time 1.56-1.75×. `guard_gf` skips sampling when the greedy output passes.

## We re-measured the adapter in its released form

All the numbers above were measured on bf16 weights with the LoRA merged into the base, served with vLLM. The public repository, however, contains **only the unmerged LoRA adapter**. So we loaded the released adapter (sha256 `ad973dc2…`) unmerged as a vLLM LoRA and measured seed 28 once more. The held-out set, scoring code and leakage procedure stayed the same. This re-measurement is report-only. It was run once, was not pre-registered and does not change the verdicts above.

| Metric (seed 28) | Merged bf16 + vLLM | Released adapter, unmerged |
|---|---|---|
| Held-out pass (360 items) | 0.8667 (312/360) | 0.8750 (315/360) |
| Tutor held-out (/120, no guard) | 112 | 113 |
| Assessment held-out (/120) | 81 | 84 |
| Model-only independent leakage | 0.0414 | 0.0411 (6/146) |
| With-guard independent leakage | 0.0 | 0.0 (0/147) |
| Guard fallback rate | 0.0389 (3-seed mean) | 0.0417 (5/120) |
| Judge parse-failure rate | 0.0203 (3-seed guard job) | 0.0135 |

![Bar chart of held-out pass rate by measured form](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars2-en.webp)
*The released adapter measured unmerged (0.8750) and the merged bf16 weights (0.8667) differ by only a few items. This does not mean one form is better.*

The difference between the two columns is a few items, within evaluation-run variance. It does not mean one form is better. The headline numbers stay at the pre-registered 3-seed values (model only 0.0436, with guard 0.0). We also checked merge consistency. Over 4 prompts, the logit difference between the adapter and the merged weights was at most 0.8125, and the minimum top-1 agreement was 0.9545. We attribute this to bf16 merge rounding but did not decompose it. On the same evaluation, the untrained base Qwen3-1.7B scored 0.4528 (163/360) held-out.

## Five things to know before using it

**All numbers come from synthetic items.** The tutor held-out set has 120 items, and it is neither a sealed evaluation nor human judgment. Generalization to real student conversations was not measured.

**The judge is a model too.** The independent judge is the in-house 27B model, and the control set has 48 items.

**Assessment sits on the boundary.** The mean of 83.33 clears the 83.3 threshold by only 0.03, and the seed values are spread at 81, 89 and 80. Three seeds cannot reliably separate this difference. This model is released for tutoring and must not be used as a grader.

**Do not show `[풀이 요약]` to students.** It is mostly English and can contain the answer.

**The ThakiEdu-1.7B-v0.1 (S4c) release stays as it is.** Tutor is a separate repository, and the existing release is kept as the rollback baseline.

## ThakiCloud runs the guard and the weights together

What this work showed is that leakage is hard to block with the weights alone. Training lowered 0.1179 to 0.0436, and serving code takes the rest. Measuring the two separately shows right away which one failed.

ThakiCloud is evaluating the ThakiEdu models for on-premises serving setups that run inside schools and education offices. Tutor, Admin and Document are all LoRA adapters on the same `Qwen/Qwen3-1.7B` base. That makes one base with swappable per-task adapters a candidate setup. We have not yet measured the throughput or memory of that setup. The guard plays the same role as a policy gate in Paxis. Whatever the model produces, code checks it once before it reaches the student. The fallback rate is logged and watched as an operating metric.

## Closing

ThakiEdu-Tutor-1.7B is a 1.7B adapter retrained to give hints instead of answers. It recorded leakage of 0.0436 with the weights alone and observed leakage of 0.0 with the serving guard. The two numbers should not be mixed, and observing zero should not be read as a safety guarantee. If you try it yourself, it is a good idea to run `examples/infer_tutor.py` in the repository first. It shows the model-only output and the guarded output side by side for 3 fictional problems. After that, we recommend logging how often the guard falls back with the answer formats of your own service.

## Released package and verification

The public repository (Apache-2.0) contains the LoRA adapter, the adapter config, the model card, the example (`infer_tutor.py`), the guard (`thaki_tutor_guard.py`, `guard_config.json`) and a per-file sha256 list. That is 10 files, 69.8MB. The base is `Qwen/Qwen3-1.7B` at revision `70d244cc`, used as is. Training data, evaluation items and prediction files are not included.

After release, we downloaded the repository anonymously in a fresh environment with no credentials and checked the package, config, base sha, card wording and 3 examples, all of which passed. The 3 guarded outputs contained no answer digits. The 3 examples are a functional check, not a leakage measurement.

## Data sources and terms

- AI 허브(AI-Hub) — 국어 교과 지문형 문제(71857) (Korean-language subject passage-based questions): used as passages in the tutor `reading_hint` and exam `reading_mcq` training rows (answers distilled from the teacher model). 데이터 재배포 불가, 신청자 본인 내부 이용 (no redistribution; internal use by the applicant only). This post and the model repository contain no original or reprocessed AI Hub data, samples or evaluation items; only the trained weights and aggregate numbers are published.
- All other training rows, including the 400 wrong-answer-correction rows, and the evaluation set are in-house synthetic data.
- Base: Qwen/Qwen3-1.7B (Apache-2.0). Copyright of the base remains with the original authors.
- Series: [Part 1 Embedding](/tech-blog/en/research/thakiedu-embedding-korean-statute-retrieval/) · [Part 2 Reranker v0.1](/tech-blog/en/research/thakiedu-reranker-korean-legal-rag/) · [Part 3 Safety classifier](/tech-blog/en/research/thakiedu-safety-568m-education-guardrail/) · [Part 4 1.7B distillation](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/) · [Admin tool-calling 1.7B](/tech-blog/en/research/thakiedu-admin-1p7b-school-tool-calling/) · [Document field extraction 1.7B](/tech-blog/en/research/thakiedu-document-1p7b-school-forms/)
