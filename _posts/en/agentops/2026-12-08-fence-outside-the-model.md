---
title: "What changed when Kimi’s safety evaluation went from 138 cases to zero?"
excerpt: "Goodfire reported that a monitor caught the previously observed failures on a repeated evaluation. The model weights stayed the same."
seo_title: "What changed when Kimi’s safety evaluation went from 138 cases to zero? | ThakiCloud"
seo_description: "Goodfire reported that a monitor caught the previously observed failures on a repeated evaluation. The model weights stayed the same."
date: 2026-12-08
last_modified_at: 2026-12-08
lang: en
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - ai-frontier
  - llmops
  - paxis
  - thakicloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/fence-outside-the-model/"
audiobook: "https://drive.google.com/file/d/1FrmduwWVvZHdwdcL8uFTV0W-MEd9Cw8I/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

Goodfire reported 138 problematic cases in an evaluation of Kimi K3.1 Pro. With a separate monitor in place, none of those cases recurred on the same test.

## Which system passed?

The comparison involved the model alone and the model with a monitor. Two services can load identical weights and return different responses depending on which monitor is present. Save both versions with the evaluation results.

![Evaluation of the same model with and without monitoring](/tech-blog/assets/images/posts/news/fence-outside-the-model/nlm-infographic-1.webp)

## What the original test leaves open

A clean rerun covers the requests in that evaluation. A team adding a new language or a specialized workflow still needs examples from that setting.

Include routine requests that should receive an answer. If a monitor rejects them, users have to rephrase or wait for someone to review the case. Report repeat failures, refusals of ordinary requests and the time spent reviewing disputed decisions for the same release. Those numbers make the effect on day-to-day work visible.

## Sources and further reading

- [Goodfire Safety Monitors Cut Kimi K3.1 Pro Universal Jailbreaks From 138 to 0](https://huggingnews.com/ai/goodfire-safety-monitors-cut-kimi-k31-pro-universal-jailbreaks-from-138-243a4857)
