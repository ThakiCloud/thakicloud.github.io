---
title: "Why ThakiEdu 1.7B ships three adapters"
seo_title: "Why ThakiEdu 1.7B ships three adapters | ThakiCloud"
seo_description: "A change to the grading rubric can ship independently of the hint generator. The evaluation also shows how much grading varied between runs."
excerpt: "A change to the grading rubric can ship independently of the hint generator. The evaluation also shows how much grading varied between runs."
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
audiobook: "https://drive.google.com/file/d/1zu5cMnSW4rD6TiCVkD0s7ELR04cGPXL2/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

Changing the way a tutor gives hints could force a team to review previously graded work if both functions share the same weights. ThakiEdu 1.7B v0.2 gives hinting, grading and question writing separate adapters on one base model.

![Three task adapters sharing a base model](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-io-en.webp)

## Grading varied most

Each task had 120 held-out questions. Across three training runs the grader agreed with synthetic rubric labels on 76 to 86 questions. The question writer passed validation on at least 119 in every run.

| Adapter | Metric (/120) | s28 · s29 · s30 | Mean ± SD | Release criterion |
|---|---|---|---|---|
| tutor | Hints passing validation | 102 · 100 · 102 | 101.33 · 1.155 | ≥ 94.3 |
| assessment | Matches to synthetic rubric labels | 86 · 76 · 85 | 82.33 · 5.508 | ≥ 79.7 |
| exam | Questions passing validation | 120 · 119 · 119 | 119.33 · 0.577 | ≥ 113.7 |
| Combined (three adapters / 360) | Pass rate | 0.8556 · 0.8194 · 0.85 | 0.8417 (minimum 0.8194) | Mean ≥ 0.81, minimum ≥ 0.70 |

![Validation rates for separate adapters and a joint adapter](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-arch-en.webp)

## Could one adapter do all three?

A joint adapter trained on the same data also met the release criteria. In a comparison of representative runs, the separate adapters passed 306 of 360 items and the joint adapter passed 297.

Given the variation across seeds, those nine items leave the effect of splitting the tasks uncertain. A team that revises its grading rubric every term has a more immediate reason to separate them. It can replace the grader while keeping the other two sets of weights fixed.

## Sources and further reading

- [Structured distillation for ThakiEdu 1.7B](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/)
- [ThakiEdu-1.7B-v0.2](https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2)
- [How much of a ThakiEdu math hint should a student see?](/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/)
- [ThakiEdu Admin for school workflows](/tech-blog/en/research/thakiedu-admin-1p7b-school-tool-calling/)
- [School forms with ThakiEdu Document](/tech-blog/en/research/thakiedu-document-1p7b-school-forms/)
