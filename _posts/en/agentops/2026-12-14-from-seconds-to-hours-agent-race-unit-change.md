---
title: "Where the time goes in a 24-hour GPT-6.3 Astra task"
excerpt: "A 25% increase in generation speed saves two minutes on a half-hour coding job if twenty minutes go to tests."
seo_title: "Where the time goes in a 24-hour GPT-6.3 Astra task | ThakiCloud"
seo_description: "A 25% increase in generation speed saves two minutes on a half-hour coding job if twenty minutes go to tests."
date: 2026-12-14
last_modified_at: 2026-12-14
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/from-seconds-to-hours-agent-race-unit-change/"
tags:
  - ai-agent
  - autonomous-agent
  - agent-orchestration
  - inference-cost
  - gpt-6-3-astra
  - enterprise-ai
  - agent-governance
  - model-routing
categories:
  - agentops
audiobook: "https://drive.google.com/file/d/1rBo_q_VBueIXMFRgfDR6CnRF29PT35zC/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

OpenAI describes GPT-6.3 Astra as serving output 25% faster and supporting tasks that run for up to 24 hours. How much sooner could a developer get a tested patch?

## The test runner keeps its own clock

Take a job that spends ten minutes generating code and twenty running tests. At 1.25 times the output rate, generation takes eight minutes. The same tests still take twenty. In this example the patch arrives in 28 minutes.

![Generation time and time spent waiting for external jobs](/tech-blog/assets/images/posts/news/from-seconds-to-hours-agent-race-unit-change/en/nlm-infographic-1.webp)

## A slow build can be cheap to wait for

An agent that suspends calls until the build finishes can spend a long time idle. An agent that repeatedly reads the repository and reruns a failing command consumes input and output tokens on each attempt.

For an overnight job, keep the build ID, last failing test and current diff with the checkpoint. In the morning, a developer can tell whether the next step is to fetch a result, fix a regression or stop a retry loop. Compare the bill per accepted patch across runs with similar test times.

## Sources and further reading

- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
