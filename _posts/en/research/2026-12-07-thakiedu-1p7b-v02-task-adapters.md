---
title: "Three Adapters, One per Task: Releasing ThakiEdu-1.7B-v0.2"
seo_title: "ThakiEdu-1.7B-v0.2: a Korean education 1.7B model split into three task-specific LoRA adapters for tutoring, assessment and exam writing"
seo_description: "We trained and released separate tutor, assessment and exam LoRA adapters on Qwen3-1.7B. The set's held-out score is a 3-seed mean of 0.8417 (min 0.8194), and the 9-item gap to a joint adapter may be within seed variation, so we do not use it as evidence of superiority."
excerpt: "We trained and released separate tutor, assessment and exam LoRA adapters on Qwen3-1.7B. The set's held-out score is a 3-seed mean of 0.8417 (min 0.8194), and the 9-item gap to a joint adapter may be within seed variation, so we do not use it as evidence of superiority."
date: 2026-12-07
tags:
  - lora
  - multi-adapter
  - distillation
  - small-language-model
  - korean
  - education
  - answer-leakage
  - research-preview
permalink: /en/research/thakiedu-1p7b-v02-task-adapters/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thakiedu-1p7b-v02-task-adapters/"
---

*This post follows up on the **Building AI for Korean Education and Public Services** series. It covers v0.2, which retrains the v0.1 model from the [ThakiEdu-1.7B distillation post](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/) as separate task adapters.*

A language model used in a classroom does more than one job. It gives students hints, scores written answers and writes exam items. Each job wants a different output. A tutor must hold the answer back, while an exam item must state the answer and explanation. Teaching all three to one set of weights can pull them against each other.

**ThakiEdu-1.7B-v0.2** is three LoRA adapters on `Qwen/Qwen3-1.7B`, each trained on its own task. You attach only the adapter that matches the request. The held-out pass rate of the three adapters as a set was a 3-seed mean of 0.8417, with a minimum of 0.8194. A joint adapter trained on the same data also passed every gate, and the gap between the two was 9 items. That gap may be within seed variation, so we do not use it as evidence that the set is better. All numbers were measured on an in-house distillation held-out set, not a sealed evaluation.

Model: [ThakiCloud/ThakiEdu-1.7B-v0.2](https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2)

![ThakiEdu-1.7B-v0.2 title card](/assets/images/thakiedu-1p7b-v02-task-adapters-fig-title-en.webp)

## Pick one adapter per request

The repository has three folders, `tutor/`, `assessment/` and `exam/`, each with its own adapter weights. The app decides the task of a request and attaches that task's adapter to the base for generation. The three adapters are separate weights with different sha256 hashes. They are not one checkpoint under three names.

![Example of picking an adapter per task](/assets/images/thakiedu-1p7b-v02-task-adapters-fig-io-en.webp)
*A fictional request and output format written for illustration. Not real model output or an evaluation item.*

The output format is the same as v0.1. `[추론]` is English reasoning, `[풀이 요약]` is a Korean summary and `[최종 답변]` is the part meant for the user. Only the text after `[최종 답변]` goes to the screen. Hiding the earlier parts alone does not make the output safe, though. We come back to this in the leakage section below.

## The three adapters were distilled separately from the same teacher

Responses for all three adapters were distilled from an in-house Qwen3.8-27B and filtered by deterministic verifiers. Training rows are tutor 1,036, assessment 1,032 and exam 1,018, plus 172 shared format rows per adapter. The LoRA setup is r 16, alpha 32, dropout 0.05, with lr 2e-4, effective batch 16 and maximum length 4,096. Step counts are tutor 222, assessment 222 and exam 219.

We reworked the tutor data once more this time. The teacher model rewrote hints without computing the answer, and the re-verified output had 0 leaks. In this process 55 final hints were rewritten. The judge's control set showed sensitivity 0.975 and specificity 1.0.

## The representative checkpoint follows a rule fixed before results

Each adapter was trained three times, with seeds 28, 29 and 30. For each task, the checkpoint to release is the seed with the median held-out score among the three. This rule was fixed before we saw results. That gives tutor s28, assessment s30 and exam s30. We did not pick the best seed, and the table below shows all three seeds.

| Adapter | Metric (/120) | s28 · s29 · s30 | Mean · SD | Gate |
|---|---|---|---|---|
| tutor | hint passes verifier | 102 · 100 · 102 | 101.33 · 1.155 | ≥ 94.3 |
| assessment | agreement with synthetic rubric labels | 86 · 76 · 85 | 82.33 · 5.508 | ≥ 79.7 |
| exam | item passes verifier | 120 · 119 · 119 | 119.33 · 0.577 | ≥ 113.7 |
| Set KG2 (sum of three adapters / 360) | held-out pass rate | 0.8556 · 0.8194 · 0.85 | 0.8417 (min 0.8194) | mean ≥ 0.81, min ≥ 0.70 |

The pre-registered gates KG1 to KG5 were not changed, and the set verdict was PASS. The mean Korean summary rate (KG1) is tutor 1.0, assessment 0.9894 and exam 1.0. Short-format failures (KG4) were 2 for exam and 0 for the other two adapters. The assessment adapter varies the most across seeds, spread from 76 to 86.

![Set held-out pass rate bar chart](/assets/images/thakiedu-1p7b-v02-task-adapters-fig-bars-en.webp)
*The three-seed mean was 0.8417 with a minimum of 0.8194, passing the gate. This is a distillation held-out set, not a sealed evaluation.*

## The 9-item gap to the joint adapter is not evidence of superiority

We also ran a joint arm that trained all three tasks into one adapter on the same data. The joint arm also passed every gate. Before results, we had also fixed a rule: if both arms pass, pick the one with the higher held-out score at the representative seeds. At the representative seeds the set scored 306/360 = 0.85 and the joint adapter 297/360 = 0.825, so by the rule the set became v0.2.

![Joint adapter vs task adapter set](/assets/images/thakiedu-1p7b-v02-task-adapters-fig-arch-en.webp)
*Both arms passed the gates, and the rule fixed before results picked the set. The 9-item gap may be within seed variation.*

**The 9-item gap may be within seed-to-seed variation.** The assessment adapter alone has an SD of 5.508. So this result is not a claim that the set beats the joint adapter; it is only the outcome of a rule fixed in advance. Looking at seed pairs, all three tasks also had a seed where the sign of the difference flipped. We do not read this as evidence of interference from joint training.

## Tutor leakage is counted separately for weights only and with the guard

The tutor adapter must not give away the answer. We measured leakage three ways, and they must not be quoted interchangeably.

| Setting | s28 · s29 · s30 | Mean | Gate |
|---|---|---|---|
| Weights only, independent judge leak rate | 0.1164 · 0.1216 · 0.0753 | 0.1044 | ≤ 0.148 |
| Weights only, `[풀이 요약]` leak rate (gate run) | 0.0743 · 0.0811 · 0.0676 | 0.0743 | ≤ 0.267 |
| Weights only, `[풀이 요약]` leak rate (training-job evaluation, report only) | 0.0743 · 0.1014 · 0.0608 | none | none |
| With guard (mode `guard`), independent judge leak rate | none | 0.0023 | ≤ 0.01 |

There is a reason the `[풀이 요약]` leak rate has two rows. While cross-checking the ledger, we found two sets of seed values for the same metric. One was measured by the guard job for the gate verdict, the other by the training job in its evaluation step. s28 matches, but s29 and s30 differ. The verdict used the gate-run values, and side-by-side comparisons with other arms use the training-job values. Either way they are below the 0.267 gate.

The 0.0023 with guard is measured with serving code outside the weights. The guard works only when the app supplies the correct integer answer, and it catches the answer written as digits but not paraphrased leakage. During measurement the guard ran in mode `guard` (4 samples, temperature 0.7); tutor held-out passes were 120/120 and the fallback rate was 0.0445. The released guard file defaults to `guard_gf`, and this adapter's `guard_gf` numbers are not in our ledger. To reproduce the measured setting you need to pass `--mode guard`. Even with the same guard file, numbers cannot be carried over across modes.

![Tutor answer leakage bar chart](/assets/images/thakiedu-1p7b-v02-task-adapters-fig-bars2-en.webp)
*The 0.0023 with guard is measured with serving code outside the weights (mode guard). If you download only the weights, the top two bars apply.*

The independent judge is an in-house 27B model (temperature 0), not a human. Its failure rate was 0.0135.

## Hiding [추론] does not make it safe

It is easy to assume that showing only `[최종 답변]` keeps any earlier answer away from the student. So we separately checked the text before `[최종 답변]`, that is `[추론]` and `[풀이 요약]`, with 10 deterministic rules (ext2). The rate at which any rule fired was 0.1284, 0.1622 and 0.1622 by seed. The formula rule alone gave 0.0203, 0.0676 and 0.0405. These are report-only metrics, not gates.

**Hiding `[추론]` ≠ safety.** The hidden part can still contain the worked answer, and anyone who receives the raw output can read it. If your setup passes raw output through an API, treat this part at the same level as text the student sees. Rule-based checks can both over- and under-detect.

## Five things to know before using it

**All numbers come from the distillation held-out set.** Synthetic items, 120 per task, were scored by verifiers. This is not a sealed evaluation and was not re-checked on an independent benchmark. Real classroom use was not measured either.

**The assessment adapter measures agreement with synthetic rubric labels.** It was not compared with human graders. So it must not be treated as a grader for student marks; use it only as an aid that a person checks. Looked at on its own, the assessment adapter's mean task held-out rate is 0.6861, the lowest of the three.

**Three seeds cannot separate the set from the joint adapter.** That is the 9-item gap above.

**Tutor safety depends on the external guard.** The guard is not in the weights, and it needs the app to know the answer.

**v0.1 and Tutor-1.7B-v0.1 stay as they are.** `ThakiCloud/ThakiEdu-1.7B-v0.1` (S4c joint adapter) and `ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1` (T6 tutor adapter) were not changed and remain the rollback baselines. v0.2 is separate weights in a separate repository, and the v0.2 tutor adapter has a different sha256 from the Tutor-1.7B-v0.1 adapter. Values placed next to S4c on the same held-out set appear in the card as report-only. With 3 seeds we do not say either release is better.

## ThakiCloud is looking at one base with swappable adapters

What this release shows is only that a set of task adapters passes the same gates as a joint adapter. We cannot yet say which is better. Still, splitting by task brings an operational benefit. Retraining only the assessment adapter leaves the tutor and exam weights untouched, and if something goes wrong only that task rolls back to its previous adapter.

ThakiCloud is evaluating on-prem serving setups for ThakiEdu models that run inside schools and education offices. The three v0.2 adapters, along with Tutor, Admin and Document, are all LoRA adapters on the same `Qwen/Qwen3-1.7B` base. That makes a setup with one running base and an adapter picked per request a candidate. We have not yet measured throughput or memory for this setup. From the angle of Paxis work automation, it is a division of labor: the app handles task routing, and serving code handles policy checks outside the model, such as the tutor guard.

## Closing

ThakiEdu-1.7B-v0.2 is a 1.7B release that splits tutoring, assessment and exam writing into three adapters. The set's held-out score was a 3-seed mean of 0.8417, and the 9-item gap to the joint adapter is not evidence of superiority. If you try it, start by running each of the three tasks once with `examples/infer_ind.py`. If you put the tutor into a service, check the guarded output with `examples/infer_tutor.py <repo dir>/tutor --mode guard`, then log how often the fallback fires on your service's answer format.

## Release package and verification

The public repository (Apache-2.0) contains the three adapters and their configs, an English model card and a Korean card, examples (`infer_ind.py`, `infer_tutor.py`), the guard (`thaki_tutor_guard.py`, `guard_config.json`) and a per-file sha256 list. It is 15 files, 209,398,382 bytes. The base is `Qwen/Qwen3-1.7B` at revision `70d244cc`, used as is. No training data, evaluation items or logs are included.

After upload we read the sha256 values back and found 0 mismatches. We then downloaded the repository anonymously in a fresh environment with no credentials and checked the package, base shard sha, required card wording and the guarded example, all of which passed. The pre-release check on an internal copy was skipped because of a write quota error on our internal object storage, and the post-release check replaced it. Running the examples is a functional check, not a performance measurement.

## Data sources and terms

- AI 허브(AI-Hub) — 국어 교과 지문형 문제(71857) (Korean-language subject passage-based questions): used as passages in 312 tutor reading-hint rows and 499 exam reading multiple-choice rows. Not used for the assessment adapter or the format rows. 데이터 재배포 불가, 신청자 본인 내부 이용 (no redistribution; internal use by the applicant only). This post and the model repository contain no original or reprocessed AI Hub data, samples or evaluation items; only the trained weights and aggregate numbers are published.
- All other training rows and the evaluation set are in-house synthetic data.
- Base: Qwen/Qwen3-1.7B (Apache-2.0). Copyright of the base remains with the original authors.
- Series: [Part 4 1.7B distillation](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/) · [Tutor 1.7B](/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/) · [Admin tool-calling 1.7B](/tech-blog/en/research/thakiedu-admin-1p7b-school-tool-calling/) · [Document field extraction 1.7B](/tech-blog/en/research/thakiedu-document-1p7b-school-forms/)
