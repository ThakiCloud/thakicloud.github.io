---
title: "How much of a ThakiEdu math hint should a student see?"
seo_title: "How much of a ThakiEdu math hint should a student see? | ThakiCloud"
seo_description: "The tutor’s solution summary can contain the answer. Even the final hint needs a separate check before it reaches the student."
excerpt: "The tutor’s solution summary can contain the answer. Even the final hint needs a separate check before it reaches the student."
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
audiobook: "https://drive.google.com/file/d/1YJcArWPGg6mDL6AFSNFVTNESBPdPY63K/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

“Where do I start?” is a request for a first step. A student who sees the complete answer above the hint has already lost the chance to work it out.

## Render only the final section

ThakiEdu-Tutor returns a solution summary followed by a final response. The summary can include the solution. Parse the final section before rendering anything in the student view. If the boundary is missing, hold the output for another attempt.

![Illustrative math problem and student hint](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-io-en.webp)

## How often did the hint give away the answer?

A separate 27B judge evaluated final responses on held-out synthetic problems with known answers. Across three training runs it flagged an average of 4.36% as disclosing the answer. That estimate depends on the judge’s decisions.

| Release criterion | Threshold | seed 28 · 29 · 30 | Aggregation |
|---|---|---|---|
| Mean across 360 questions | ≥ 0.793 | 0.8667 · 0.8917 · 0.8639 | 0.8741 |
| Minimum evaluation score | ≥ 0.70 | Lowest of three seeds | 0.8639 |
| Mean tutor score (/120, no guard) | ≥ 99.0 | 112 · 112 · 113 | 112.33 |
| Mean assessment score (/120) | ≥ 83.3 | 81 · 89 · 80 | 83.33 |
| Answer disclosure rate without guard | ≤ 0.1179 | 0.0414 · 0.0414 · 0.0479 | **0.0436** |

## What the student actually received

An application can filter the first hint and request another. Record the initial disclosure rate, retry count and final disclosure rate separately. To assess whether a hint helped with a calculation error, look at the student’s next attempt as well.

## Sources and further reading

- [Structured distillation for ThakiEdu 1.7B](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/)
- [ThakiEdu-Tutor-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1)
- [Retrieving Korean statutes with ThakiEdu Embedding](/tech-blog/en/research/thakiedu-embedding-korean-statute-retrieval/)
- [ThakiEdu Reranker for Korean legal documents](/tech-blog/en/research/thakiedu-reranker-korean-legal-rag/)
- [ThakiEdu Safety 568M for education](/tech-blog/en/research/thakiedu-safety-568m-education-guardrail/)
- [ThakiEdu Admin for school workflows](/tech-blog/en/research/thakiedu-admin-1p7b-school-tool-calling/)
- [School forms with ThakiEdu Document](/tech-blog/en/research/thakiedu-document-1p7b-school-forms/)
