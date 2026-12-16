---
title: "What two cloud regions might still share during an outage"
excerpt: "An application can run in two regions and still depend on one login or storage service. Follow a real request to see what recovery requires."
seo_title: "What two cloud regions might still share during an outage | ThakiCloud"
seo_description: "An application can run in two regions and still depend on one login or storage service. Follow a real request to see what recovery requires."
date: 2026-12-07
last_modified_at: 2026-12-07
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
canonical_url: "https://thakicloud.com/tech-blog/en/agentops/what-broke-was-not-the-app/"
audiobook: "https://drive.google.com/file/d/1_uhfqxPdahrN12G6CxqyeuPNHLHiXtYr/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

A backup server is answering health checks, but staff cannot sign in to retrieve their work. A regional failover can leave that outcome unchanged if both deployments rely on the same identity service.

## Keep the incident timelines separate

Coverage of NHN Cloud described a breach in Gwangju and a denial-of-service incident affecting public-sector cloud services in Pyeongchon. Their appearance in the same reports establishes neither a common cause nor an identical impact.

![Dependencies shared by applications in separate regions](/tech-blog/assets/images/posts/news/what-broke-was-not-the-app/en/nlm-infographic-1.webp)

## Trace one job from sign-in to storage

For each affected workflow, identify where the user signs in, where the application reads its inputs and where the result is written. Compare those dependencies with the services and times listed in each notice.

When recovery is announced, use a normal account to complete a representative job and reopen the saved result. A successful health check covers the server. Reopening the result also exercises the permissions and storage path the user needs.

## Sources and further reading

- [Daily Secu on NHN Cloud incidents](https://www.dailysecu.com/news/articleView.html?idxno=210011)
