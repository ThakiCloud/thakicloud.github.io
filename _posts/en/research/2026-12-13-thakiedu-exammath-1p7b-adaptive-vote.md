---
title: "When three matching answers save a math question generator work"
seo_title: "When three matching answers save a math question generator work | ThakiCloud"
seo_description: "Stopping early cut generated tokens by 39.7% across 1,008 questions. A teacher waiting for a single result saw a different tradeoff."
excerpt: "Stopping early cut generated tokens by 39.7% across 1,008 questions. A teacher waiting for a single result saw a different tradeoff."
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

ThakiEdu-ExamMath generates Korean exam questions, answers and worked solutions. For a worksheet prepared overnight, the cost of producing the whole set matters. For a teacher revising one question in class, the delay before the next answer matters more.

## Eight votes now or three to start?

The default `full_vote` draws eight answers together. With `adaptive_vote`, the generator accepts three identical valid answers immediately. Otherwise it draws five more and applies the usual voting rule.

```mermaid
flowchart TB
    A[Question prompt] --> M{Mode}
    M -->|full_vote by default| F[Draw eight answers together]
    F --> V[Vote and abstain on ties or fewer than four valid votes]
    M -->|adaptive_vote| K[Draw three answers]
    K --> C{All three valid and identical?}
    C -->|Yes| E[Accept the answer]
    C -->|No| P[Draw five more]
    P --> V
    V --> O[Return question or abstain]
    E --> O
```

Three samples can repeat the same mistake. Across 1,008 new questions, early stopping reduced generations by 40.6% and tokens by 39.7%, with an accuracy loss of 0.13 percentage points.

| `adaptive_vote` vs. `full_vote` | Value |
|---|---|
| Accuracy loss (full − adaptive) | 0.13 pp (95% CI 0.03~0.26 pp) |
| Generations per question | 8.0 → 4.751 (−40.6%) |
| Generated tokens per question | 2,446.5 → 1,476.4 (−39.7%) |
| Elapsed time (vLLM offline batch) | About 0.49–0.58× |
| Mean latency per request (48 questions) | 0.75 s → 1.03 s (1.38×) |

## The cost of a second round

In a 48-question latency sample, mean time per request rose from 0.75 to 1.03 seconds. Parallel sampling lets all eight votes start immediately. A disagreement in the adaptive run makes the next five wait.

For large batches that will go through review, the token savings favor adaptive voting. For interactive drafting, start with the default.

```bash
# Default mode
python examples/adaptive_vote_example.py --adapter "$ADAPTER_DIR" --kind mcq

# Adaptive mode for batches
python examples/adaptive_vote_example.py --adapter "$ADAPTER_DIR" --mode adaptive_vote --kind short

# Test the voting rules without loading a model
python examples/adaptive_vote_example.py --selftest
```

## Sources and further reading

- [Structured distillation for ThakiEdu 1.7B](/tech-blog/en/research/thakiedu-1p7b-structured-distillation/)
- [How much of a ThakiEdu math hint should a student see?](/tech-blog/en/research/thakiedu-tutor-1p7b-hint-without-answer-leak/)
- [ThakiEdu-ExamMath-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1)
- [The ThakiEdu model family](/tech-blog/en/research/building-thakiedu-model-ecosystem/)
- [Why ThakiEdu 1.7B ships three adapters](/tech-blog/en/research/thakiedu-1p7b-v02-task-adapters/)
