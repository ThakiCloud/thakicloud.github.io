---
title: "Can a new agent resume a flight booking from chat history?"
excerpt: "A conversation can identify the flight the traveler chose. A booking reference tells the next agent whether a reservation already exists."
seo_title: "Can a new agent resume a flight booking from chat history? | ThakiCloud"
seo_description: "A conversation can identify the flight the traveler chose. A booking reference tells the next agent whether a reservation already exists."
date: 2026-12-08
last_modified_at: 2026-12-08
lang: en
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - agentops
  - paxis
  - enterprise-ai
  - thakicloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/interoperability-is-new-lockin/"
audiobook: "https://drive.google.com/file/d/1EuB_dsKa-HsqraBJTHzeVj4M6Bvdby9w/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

A traveler switches services midway through a business trip request. The new agent finds the flight in the old conversation. Was it a suggestion, an approved purchase or a ticket already paid for?

## What a common format can carry

NVIDIA, Microsoft, OpenAI and Notion are among the companies reportedly discussing ways to exchange agent data. A shared format could spare each service the work of translating messages and attachments. A transcript can still end just before the airline responds.

![Conversation history and external booking state](/tech-blog/assets/images/posts/news/interoperability-is-new-lockin/en/nlm-infographic-1.webp)

## Move a task that is still open

Keep the flight number, provider transaction ID, approved amount and approval time with the task. A payment that timed out needs a reference the receiving service can use to check the outcome before trying again.

Test two migrations. Move one request awaiting approval and another awaiting a response from the booking service. The first should preserve the pause. The second should reconcile the transaction under the destination’s own permissions. Importing completed conversations would reveal neither failure.

## Sources and further reading

- [SBS Biz on agent data portability](https://biz.sbs.co.kr/article_hub/20000351318?division=NAVER)
