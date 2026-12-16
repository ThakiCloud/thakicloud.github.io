---
title: "How Microsoft Freehand lets an agent manage its own notes"
seo_title: "How Microsoft Freehand lets an agent manage its own notes | ThakiCloud"
seo_description: "Freehand gives the model a shell and a running budget. The model decides which details to write down before the conversation gets long."
excerpt: "Freehand gives the model a shell and a running budget. The model decides which details to write down before the conversation gets long."
date: 2026-12-07
tags:
  - freehand
  - agent-harness
  - minimal-harness
  - bitter-lesson
  - microsoft-agentopt
  - context-self-management
  - per-turn-metering
  - cost-optimization
  - terminal-bench
  - osworld
canonical_url: "https://thakicloud.com/tech-blog/en/research/freehand-minimal-agent-harness/"
categories: [research]
author_profile: true
toc: true
lang: en
---

A coding agent needs to remember why a test failed several steps ago. A scheduled summary might keep the error message but lose the command that produced it. Who should decide what survives?

## Let the model choose when to write

Microsoft’s Freehand supplies a short system prompt, a shell and updates on remaining time and usage. The model can write information to files and read it back when needed. That gives it a way to preserve a particular observation before the next long tool response.

![The model’s working files and remaining budget](/tech-blog/assets/images/freehand-minimal-agent-harness-fig-title-en.webp)

## Results in eleven configurations

The authors compared eleven configurations across five domains and three model families. They report that Freehand led each configuration and averaged 5.1 points higher scores at 49% lower cost than vendor harnesses.

![How the agent manages time and saved notes](/tech-blog/assets/images/freehand-minimal-agent-harness-fig-arch-en.webp)

A narrower comparison can isolate the value of note taking. Hold the model, tools and task budget fixed. Compare scheduled summaries with model-written notes, then count repeated commands and lost constraints alongside successful tasks. The paper’s overall result includes other differences between harnesses.

## Sources and further reading

- [microsoft/FreeHand (GitHub, MIT)](https://github.com/microsoft/FreeHand)
- [Download the paper from Google Drive](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view)
- [Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442)](https://arxiv.org/abs/2612.02442)
- [FreeHand project page (Microsoft)](https://microsoft.github.io/FreeHand/)
- [MLQ.ai: Microsoft's minimalist Freehand harness beats Claude Code and Codex at 49% lower cost](https://mlq.ai/news/microsofts-minimalist-freehand-harness-beats-claude-code-and-codex-at-49-lower-cost/)
