---
title: "What happens after Qwen4’s first reply on an 8 GB iPhone?"
excerpt: "Atomic Chat showed a two-bit Qwen4 running on an iPhone 16 Pro. A longer session would tell us more about memory pressure and sustained speed."
seo_title: "What happens after Qwen4’s first reply on an 8 GB iPhone? | ThakiCloud"
seo_description: "Atomic Chat showed a two-bit Qwen4 running on an iPhone 16 Pro. A longer session would tell us more about memory pressure and sustained speed."
date: 2026-12-07
last_modified_at: 2026-12-07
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
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/gate-as-distribution-channel/"
audiobook: "https://drive.google.com/file/d/1ZGFUATGTYk891S54-SxRvzG3-uDh3Aqd/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

Atomic Chat demonstrated Qwen4-35B-A3B on an iPhone 16 Pro with 8 GB of memory. Would the tenth reply arrive as quickly as the first after a trip to another app?

## Which data has to stay in memory?

A file on storage and the working set needed for the current token can differ considerably. A two-bit model still shares memory with the operating system, the app and a cache that grows as the conversation continues.

![Local inference and remote services on a phone](/tech-blog/assets/images/posts/news/gate-as-distribution-channel/nlm-infographic-1.webp)

## Repeat the same request later

Record startup time and generation speed for a short prompt. Repeat it after a long conversation and again after switching apps. A reload, lost context or sustained slowdown changes the experience even if a fresh session runs smoothly.

For a workflow that needs local processing, check which features work offline after the files are installed. Test attachments and conversation history separately from text generation. The demonstration alone cannot establish where every feature processes its data.

## Sources and further reading

- [Alibaba's Qwen4-35B Runs on iPhone 16 Pro as New Quantizations Hit 1,004 Tokens a Second on RTX 3090](https://huggingnews.com/ai/alibabas-qwen4-35b-runs-on-iphone-16-pro-as-new-quantizations-hit-1004-t-61c73bac)
