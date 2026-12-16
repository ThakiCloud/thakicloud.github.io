---
title: "What would a usable 45-second HappyWan shot cost?"
excerpt: "A longer take could save editing time, but a mistake in the last few seconds may force a full retake."
seo_title: "What would a usable 45-second HappyWan shot cost? | ThakiCloud"
seo_description: "A longer take could save editing time, but a mistake in the last few seconds may force a full retake."
date: 2026-12-09
last_modified_at: 2026-12-09
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - happywan
  - wan
  - video-generation
  - alibaba
  - fal
  - ai-video
  - text-to-video
  - gpu-scheduling
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/en/news/happywan-wan4-fal-launch/"
lang: en
---

An actor crosses a room, opens a window and looks outside. Cut that action into short generated clips and the hand on the latch may switch sides between shots. A single continuous take could save an editor the trouble of matching them.

## Watch what happens when a prop returns

The December 7 listing on fal describes HappyWan generating a single shot of up to 45 seconds with audio. Try following the latch after the actor briefly blocks it. Does it reappear in the same place, with the same shape?

![Continuity across a long generated shot](/tech-blog/assets/images/happywan-wan4-fal-launch-hero.webp)

The service accepts up to 70 references. Product photos, views of the actor and background images each give the model different information. Check which details survive to the final frame.

![Reference inputs for a scene](/tech-blog/assets/images/happywan-wan4-fal-launch-fig-io-en.webp)

## Count the discarded takes

Compare two versions of the same script, one continuous and one assembled from clips. Charge each version for discarded generations and editing time. A defect near the end may make the shorter clips cheaper to replace.

At release, the available demonstrations and service description left self-hosted throughput and memory requirements unresolved. Neither weights nor a technical report were available for that comparison.

## Sources and further reading

- [fal.ai · happy wan](https://fal.ai/models/fal-ai/happy-wan)
- [Alibaba's HappyWan generates 45 seconds of video with native dialogue and sound, now live on fal](https://dev.to/paullovelace/alibabas-happywan-generates-45-seconds-of-video-with-native-dialogue-and-sound-now-live-on-fal-53g)
- [HappyWan launch announcement](https://x.com/hjguyhan/status/2130259281534656875)
