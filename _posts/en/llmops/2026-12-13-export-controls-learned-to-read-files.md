---
title: "What GPU identifiers in a model checkpoint can tell us"
excerpt: "Reports linked 121 Blackwell identifiers and nine B200 board serials to eight organizations. Adding the counts risks counting the same hardware twice."
seo_title: "What GPU identifiers in a model checkpoint can tell us | ThakiCloud"
seo_description: "Reports linked 121 Blackwell identifiers and nine B200 board serials to eight organizations. Adding the counts risks counting the same hardware twice."
date: 2026-12-13
last_modified_at: 2026-12-13
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - export-controls
  - gpu-provenance
  - checkpoint-forensics
  - model-distribution
  - ai-compute-regulation
  - open-weight
categories:
  - llmops
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/export-controls-learned-to-read-files/"
audiobook: "https://drive.google.com/file/d/1mI5yjeuPERbWS-rR4QVOT_YyCUendWFW/view"
audiobook_label: "Listen to the earlier edition"
audiobook_note: "AI-generated audio based on the earlier edition"
---

A report on checkpoints and logs associated with eight Chinese organizations described 121 NVIDIA Blackwell GPU identifiers and nine B200 board serial numbers. How many physical boards does that make?

## One board can leave several records

A GPU identifier and a board serial describe different objects. Without a mapping between them, the nine serials could overlap with devices already represented in the first count. Repeated training runs can also leave traces of the same device in several files.

![Device records and the separate question of physical ownership](/tech-blog/assets/images/posts/news/export-controls-learned-to-read-files/nlm-infographic-1.webp)

## Where was the training job?

An organization can run a job on rented hardware. A checkpoint associated with that organization alone cannot establish the location of the machine, who owned it or how it changed hands. Larger fleet estimates in the coverage come from a separate inference.

For a provenance review, put the distributor’s model version, original file hash and dated description of the training environment side by side. A missing link between those records is a specific question to send the supplier.

## Sources and further reading

- [Logs Confirm Barred Nvidia Blackwell GPUs Inside China With 27,000 to 40,000 Estimated on Mainland](https://huggingnews.com/ai/logs-confirm-barred-nvidia-blackwell-gpus-inside-china-with-27000-to-400-53b30a8e)
- [Up to 40,000 Barred Nvidia Blackwell GPUs Are in Mainland China, Researcher Says](https://huggingnews.com/ai/up-to-40000-barred-nvidia-blackwell-gpus-are-in-mainland-china-researche-bf75ffbb)
