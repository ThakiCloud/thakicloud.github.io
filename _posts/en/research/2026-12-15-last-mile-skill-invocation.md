---
title: "Finding the right skill is only the first step"
seo_title: "Finding the right skill is only the first step | ThakiCloud"
seo_description: "A worked example with 2,029 skills shows how a search hit can turn into a failed task when the agent has to pick one tool and supply its arguments."
excerpt: "A worked example with 2,029 skills shows how a search hit can turn into a failed task when the agent has to pick one tool and supply its arguments."
date: 2026-12-15
tags:
  - skill-invocation-correctness
  - end-to-end-success-decomposition
  - routing-invocation-execution-factors
  - invocation-context-policy
  - skill-documentation-handoff
  - tool-argument-filling
  - cost-quality-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/last-mile-skill-invocation/"
categories: [research]
author_profile: true
toc: true
lang: en
---

An agent finds the rollback tool, calls it with the wrong cluster, and reports success. A search benchmark might give full credit. The deployment the user wanted to undo is still running.

## Where the candidates go

Consider a catalog of 2,029 skills. Suppose the correct skill appears in the first five results 86.7% of the time but ranks first on just 48.9% of requests. An agent that always takes the first result loses 37.8 percentage points before it even reads the instructions.

![Top-five retrieval and first-choice accuracy](/tech-blog/assets/images/posts/research/last-mile-skill-invocation/fig-pipeline.webp)

Now give the agent the full skill document. Assume that after a correct choice it supplies valid arguments and finishes the task in 58.62% of cases. Across all requests, that leaves **48.9% × 58.62% ≈ 28.7%** complete.

## What could another 160 tokens buy?

If reviewing the shortlist raised first-choice accuracy to 67.8%, the same calculation would yield about 39.7% completion. The 160-token allowance is a proposed budget. We still need to measure how often a second look changes the choice for the better.

![Estimated completion under alternative selection rules](/tech-blog/assets/images/posts/research/last-mile-skill-invocation/fig-ceiling.webp)

For rollback requests, log the candidate list, the actual call and the deployed version afterward. A reranker can help when the right skill finished second. It has little to offer when the agent already picked rollback and misread the version.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-15-last-mile-skill-invocation)
