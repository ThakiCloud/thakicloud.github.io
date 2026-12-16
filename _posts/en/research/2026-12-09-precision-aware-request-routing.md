---
title: "Would per-request precision routing improve tool calls?"
seo_title: "Would per-request precision routing improve tool calls? | ThakiCloud"
seo_description: "An 800-request evaluation shows where one NVFP4 model struggles. Estimating the value of routing requires paired answers at higher precision."
excerpt: "An 800-request evaluation shows where one NVFP4 model struggles. Estimating the value of routing requires paired answers at higher precision."
date: 2026-12-09
tags:
  - precision-aware-routing
  - request-level-quantization
  - bf16-fp8-nvfp4
  - tool-call-category-tolerance
  - cost-accuracy-frontier
  - model-tier-routing
  - multi-step-agent-loops
  - bfcl-tool-calling
  - h200-serving
  - unattended-agent-loops
  - verifier-fallback
  - token-factory
canonical_url: "https://thakicloud.com/tech-blog/en/research/precision-aware-request-routing/"
categories: [research]
author_profile: true
toc: true
lang: en
---

Should a router send a request for several parallel calls to a more expensive model? First find out whether that model fixes the mistakes the cheaper one makes.

## What the 800 requests establish

The 27B NVFP4 model achieved 89.6% overall tool-call accuracy. The spread across single calls, selection among candidates and parallel calls was 2.8 percentage points. All three scores came from the same four-bit model.

![Differences between tasks at a single precision](/tech-blog/assets/images/posts/research/precision-aware-request-routing/fig1-anchor-tolerance-band.webp)

## Ten chances to make a mistake

If every step succeeds independently with probability 98%, a ten-step job that requires all ten succeeds about 82% of the time. Real calls often consume the previous result, so one bad argument can affect several later steps.

![Estimated end-to-end success as a chain grows](/tech-blog/assets/images/posts/research/precision-aware-request-routing/fig3-loop-compounding-threshold.webp)

Run the same requests at NVFP4, FP8 and BF16. Count cases that higher precision fixes and those it breaks. Then include retries and switching overhead in the cost per completed job. The missing number for the router is how often sending a particular request elsewhere changes the outcome.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-09-precision-aware-request-routing)
