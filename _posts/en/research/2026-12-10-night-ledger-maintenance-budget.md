---
title: "Should tonight’s token budget go to skill edits or more tests?"
seo_title: "Should tonight’s token budget go to skill edits or more tests? | ThakiCloud"
seo_description: "An even split led five simulated allocations on 63 queries. The result depended on having only seven items available to fix."
excerpt: "An even split led five simulated allocations on 63 queries. The result depended on having only seven items available to fix."
date: 2026-12-10
tags:
  - overnight-token-budget-allocation
  - harness-self-maintenance
  - marginal-return-frontier
  - skill-description-evolution
  - retrieval-index-rebuild
  - gold-case-refresh
  - prompt-self-editing
  - self-evolving-agent-harness
  - cost-quality-frontier
  - sra-bench
  - bm25-routing
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/night-ledger-maintenance-budget/"
categories: [research]
author_profile: true
toc: true
lang: en
---

Rebuild a BM25 index with identical documents and settings and yesterday’s query will return the same ranking. What could a nightly maintenance job do instead?

## Editing and testing solve different problems

Rewriting an ambiguous skill description can move a result up the list. Adding a question can reveal an overlooked failure, even though the question alone changes nothing in the index.

![How edits and new evaluation questions affect retrieval](/tech-blog/assets/images/posts/research/night-ledger-maintenance-budget/fig1.webp)

We held 2,229 skills and 63 queries fixed and compared five ways to spend 2,604 tokens. An even split produced the largest score gain, 18.89 percentage points. The BM25 searches were run on the catalogs. Predefined rules simulated the edits and updates. The cost estimate used character counts and assumed token prices.

![Scores across five allocations of the same token budget](/tech-blog/assets/images/posts/research/night-ledger-maintenance-budget/fig2.webp)

## What happens after the seventh fix?

Only seven items were eligible for repair. Once a simulated editor exhausted them, additional editing tokens had little to buy. An automated editor will also take time and occasionally make a bad change.

Count unexplained failures separately from descriptions already waiting for a rewrite. A growing queue on either side is a reason to revisit the split.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-10-night-ledger-maintenance-budget)
