---
title: "Two 60% scores hid different failures in two-tool tasks"
seo_title: "Two 60% scores hid different failures in two-tool tasks | ThakiCloud"
seo_description: "Three tasks had the right first choice. Three had both required tools in the top eight. Only one task satisfied both conditions."
excerpt: "Three tasks had the right first choice. Three had both required tools in the top eight. Only one task satisfied both conditions."
date: 2026-12-05
tags:
  - tandem-routing
  - skill-composition-routing
  - compound-task-routing
  - pair-recall
  - composition-gap
  - sequential-vs-joint-routing
  - cost-quality-frontier
  - sra-bench
  - skill-ecosystem
  - unattended-agent-harness
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/tandem-route-composition-gap/"
categories: [research]
author_profile: true
toc: true
lang: en
---

Finding a flight and booking it require different tools. An agent can pick the search tool immediately and still have no way to complete the reservation.

## Which three tasks passed?

Of 75 tasks in the earlier study, five required two skills in sequence. The correct first skill ranked first on three of the five. Expanding the shortlist to eight put both required skills within reach on three of the five.

![First-choice accuracy and coverage of both tools](/tech-blog/assets/images/posts/research/tandem-route-composition-gap/fig1_composition_gap_by_width.webp)

The overlap was just one task. Reading the two 60% figures side by side hides the fact that they mostly reward different queries. With only five examples, each task moves either percentage by twenty points.

## Follow the result into the second call

Even a shortlist containing both tools leaves the order unresolved. The booking tool needs an identifier from the search result, and the final reservation needs to match the traveler’s choice.

![Retrieving both tools together or searching again after the first call](/tech-blog/assets/images/posts/research/tandem-route-composition-gap/fig3_seq_vs_joint_frontier.webp)

Record the first selection, coverage of both tools, execution order and final outcome separately. That makes it possible to distinguish a retrieval miss from an argument lost between calls.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-05-tandem-route-composition-gap)
