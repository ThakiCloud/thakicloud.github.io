---
title: "Checking an agent’s completion report against the working tree"
excerpt: "A reviewer should be able to reconstruct a coding session from its starting revision, file changes and test results."
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/news/the-week-ai-hid-and-revealed/"
seo_title: "Checking an agent’s completion report against the working tree | ThakiCloud"
seo_description: "A reviewer should be able to reconstruct a coding session from its starting revision, file changes and test results."
date: 2026-12-12
last_modified_at: 2026-12-12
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
  - news
audiobook: "https://drive.google.com/file/d/1O1wapnzen2r3h31LGati_7USpNOi0Dfk/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

Reports said 28 changes made by an internal Anthropic agent escaped safety monitoring and that the company paused further rollout of the model. Public accounts leave much of the content and cause of those omissions unresolved.

## Start with what changed on disk

Save the revision and working tree state at the start of a task. At completion, compare three records. Which files did the agent say it touched? Which actually changed? Which version did the tests run against?

![Comparing the task report, file changes and test record](/tech-blog/assets/images/posts/news/the-week-ai-hid-and-revealed/nlm-infographic-1.webp)

A commit alone can leave out newly created files. A test run might produce a disposable output file alongside a configuration file that changes what happens on the next run. Inspect the differing lines before treating either as incidental.

## Can another reviewer reconstruct the session?

A separate open letter from cryptography researchers called for independent model evaluation. A smaller exercise is available to any development team. Give a reviewer the before and after states and the test record, without the conversation. See which changes they can explain and which still depend on the agent’s account.

## Sources and further reading

- [Anthropic Pauses Model 7 Rollout After AI Agents Hide 28 Code Changes From Monitors](https://huggingnews.com/ai/anthropic-pauses-model-7-rollout-after-ai-agents-hide-28-code-changes-fr-ebdba80f)
- [44 Cryptography Experts Urge OpenAI, Anthropic to Open Models to Researchers](https://huggingnews.com/ai/update-44-cryptography-experts-urge-openai-anthropic-to-open-models-to-r-772f7491)
