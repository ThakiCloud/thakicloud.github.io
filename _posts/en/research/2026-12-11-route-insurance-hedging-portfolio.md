---
title: "When is a second opinion worth another tool call?"
seo_title: "When is a second opinion worth another tool call? | ThakiCloud"
seo_description: "A check that costs one unit must prevent five failures per hundred requests if each recovery costs twenty."
excerpt: "A check that costs one unit must prevent five failures per hundred requests if each recovery costs twenty."
date: 2026-12-11
tags:
  - routing-risk-hedging
  - dual-router-agreement
  - deterministic-pre-verification
  - ambiguity-gated-tier-escalation
  - stop-loss-abstention
  - fault-injection-miss-cost
  - expected-value-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/en/research/route-insurance-hedging-portfolio/"
categories: [research]
author_profile: true
toc: true
lang: en
---

A wrong choice on the first step can invalidate a dozen later steps. A wrong choice on the last step might cost a single retry. Charging both requests for the same review needs some justification.

## Price the recovery

Suppose each review costs one unit and undoing an error costs twenty. Reviewing 100 requests costs 100 units, so five prevented errors break even. Count any new errors the reviewer introduces against the ones it catches.

![Break-even cost of a second check](/tech-blog/assets/images/posts/research/route-insurance-hedging-portfolio/fig2.webp)

## Which requests deserve another model?

Code can catch an empty required argument. Choosing between two tools with nearly identical descriptions may justify another judgment. The study considers comparing two choices and escalating only ambiguous requests to a stronger model.

![Alternative ways to review ambiguous tool choices](/tech-blog/assets/images/posts/research/route-insurance-hedging-portfolio/fig1.webp)

Both models may agree on the wrong answer when they share a stale catalog. The paper assumes one mistake can waste twelve later steps. To adapt that calculation, count joint failures in your logs and trace how many steps actually elapsed between the first wrong choice and recovery.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-11-route-insurance-hedging-portfolio)
