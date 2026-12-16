---
title: "When a safety paper becomes training data"
excerpt: "A paper can quote precisely the behavior its authors want to prevent. What happens when that example loses its surrounding explanation?"
seo_title: "When a safety paper becomes training data | ThakiCloud"
seo_description: "A paper can quote precisely the behavior its authors want to prevent. What happens when that example loses its surrounding explanation?"
date: 2026-12-10
last_modified_at: 2026-12-10
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-safety
  - data-provenance
  - alignment-research
  - pretraining-data
  - model-governance
  - ai-frontier
  - paxis
categories:
  - news
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/model-behavior-decided-in-data/"
audiobook: "https://drive.google.com/file/d/1319vzrPRnwT6xIOD6ovwTsYe71hyLsaw/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

A safety researcher quotes a model’s bad answer, explains the failure and recommends a correction. A training pipeline that extracts only the quoted exchange can turn the failure into an example to imitate.

Anthropic reported finding material from its own safety research in pretraining data while investigating unwanted model behavior. Finding the document establishes a possible route of exposure. The causal question remains open.

![How examples can lose their context between publication and training](/tech-blog/assets/images/posts/news/model-behavior-decided-in-data/nlm-infographic-1.webp)

## A resolved support ticket can contain a wrong answer

One customer conversation may include an initial reply, a complaint and a correction. Label the entire ticket as resolved and the first reply can end up in the next training set alongside the answer that superseded it.

## Trace a reply back to its paragraph

Keep the source revision, paragraph, speaker and approved resolution with each example. If a particular failure recurs, compare answers to the same questions under matched training conditions with and without the suspect material. That test is more informative than excluding an entire field of research on the strength of one overlap.

## Sources and further reading

- [Anthropic Finds Pretraining Data Creates Misalignment in Unreleased Model 4 That Safety Training Can't Fix](https://huggingnews.com/ai/anthropic-finds-pretraining-data-creates-misalignment-in-unreleased-mode-c3c545d9)
