---
title: "What should a coding agent remember overnight?"
seo_title: "What should a coding agent remember overnight? | ThakiCloud"
seo_description: "Yesterday’s failed command can save a retry. Yesterday’s tool list can send a resumed task to an endpoint that has moved."
excerpt: "Yesterday’s failed command can save a retry. Yesterday’s tool list can send a resumed task to an endpoint that has moved."
date: 2026-12-12
tags:
  - cross-session-memory
  - agent-memory-policies
  - memory-staleness-half-life
  - unattended-agent-loops
  - overnight-automation
  - context-compaction
  - cost-quality-frontier
  - self-evolving-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/night-keeper-cross-session-memory/"
categories: [research]
author_profile: true
toc: true
lang: en
---

A build failed because a dependency was missing. The next morning the dependency is installed, but the agent still has yesterday’s error in context. Which part of that history should it trust?

## Four ways to resume

A full conversation preserves why a change was made. A change log makes it easier to see which version landed. A short summary can lose a constraint that explains both.

| Next session receives | What survives | What to verify |
|---|---|---|
| Nothing | Current environment on inspection | Previous failures and causes |
| Full transcript | Rationale and commands | Obsolete settings |
| Summary | Goal and remaining tasks | Constraints lost in compression |
| Change log | Changes and versions | Reasons for the changes |

![What each handoff preserves as the environment changes](/tech-blog/assets/images/posts/research/night-keeper-cross-session-memory/fig1-net-benefit-vs-age.webp)

## How quickly does an observation go stale?

Suppose each item has an independent 10% chance of changing each day. After a week the probability of remaining unchanged is 0.9 to the seventh power, about 48%. The implied half-life of 6.6 days comes entirely from that assumption.

Tools often change together in one migration. Check the catalog version before relying on elapsed time.

For an immediate retry, keep the command and failure reason together. After several days, carry over the goal, completed changes and open questions, then read the current tool list again.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-12-night-keeper-cross-session-memory)
