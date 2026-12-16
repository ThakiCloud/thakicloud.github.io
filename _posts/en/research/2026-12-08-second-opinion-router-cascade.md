---
title: "When the top two tools nearly tie, should an LLM choose?"
seo_title: "When the top two tools nearly tie, should an LLM choose? | ThakiCloud"
seo_description: "A second pass can fix an ambiguous ranking or overturn a correct result. Counting both tells you what each extra call buys."
excerpt: "A second pass can fix an ambiguous ranking or overturn a correct result. Counting both tells you what each extra call buys."
date: 2026-12-08
tags:
  - router-cascade
  - hybrid-skill-routing
  - direct-llm-tool-calling
  - uncertainty-gated-escalation
  - router-agreement
  - cost-quality-frontier
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/second-opinion-router-cascade/"
categories: [research]
author_profile: true
toc: true
lang: en
---

A search returns two plausible tools with almost identical scores. That looks like a better place to spend an extra model call than a query with one clear winner.

## Two ways to flag a difficult choice

Send the shortlist to a language model when the gap between first and second is small, or when even the leading score falls below a minimum. Otherwise keep the original result.

![Score gap and minimum score as review triggers](/tech-blog/assets/images/posts/research/second-opinion-router-cascade/fig1-cascade-flow.webp)

## Count the good answers that got worse

Suppose a reviewer fixes twelve mistakes in 100 calls and overturns nine correct answers. The net gain is three. Each additional correct answer costs about 33 calls.

![Cases where the two selectors agree or disagree](/tech-blog/assets/images/posts/research/second-opinion-router-cascade/fig3-block-accuracies.webp)

The study proposes 18 settings, pairing nine gap thresholds with the minimum-score check on or off. Its costs and gains are simulated. To choose a threshold, replay the same labeled queries at each setting and record both directions of change. A threshold that sends almost everything for review can look impressive if the only number reported is mistakes fixed.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-08-second-opinion-router-cascade)
