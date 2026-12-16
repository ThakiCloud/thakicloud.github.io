---
title: "Would FP8 make nightly skill cleanup cheaper?"
seo_title: "Would FP8 make nightly skill cleanup cheaper? | ThakiCloud"
seo_description: "Cleaning up a catalog gave BM25 eight more correct results in 90 searches. The price of automating that cleanup depends on which GPU can run the editor."
excerpt: "Cleaning up a catalog gave BM25 eight more correct results in 90 searches. The price of automating that cleanup depends on which GPU can run the editor."
date: 2026-12-13
tags:
  - overnight-skill-evolution
  - model-quantization
  - nvfp4
  - curator-precision-factorial
  - cost-quality-frontier
  - self-evolving-harness
  - sra-bench
  - evolution-roi
  - h200-serving
  - token-cost-optimization
canonical_url: "https://thakicloud.com/tech-blog/en/research/cheap-curator-quantized-overnight-evolution/"
categories: [research]
author_profile: true
toc: true
lang: en
---

Two skills do the same job under different names. A third still advertises a feature that disappeared last month. Each can push the right tool down the search results. How much would it be worth to have a small model tidy up the catalog every night?

## Eight more correct results

We added duplicates, obsolete skills and stale descriptions to a catalog, bringing it to 120 entries. Following a predefined answer key, we merged or removed entries until 100 remained. We ran the same 90 queries through BM25 both times.

| Catalog | Correct first results | Accuracy |
|---|---:|---:|
| Before cleanup | 78/90 | 86.7% |
| After reference cleanup | 86/90 | 95.6% |

![Correct first results before and after reference edits](/tech-blog/assets/images/posts/research/cheap-curator-quantized-overnight-evolution/fig1-anchor-endpoints.webp)

The second row gives an automated editor a target. We have yet to measure how many of those eight extra hits an FP8 model can recover.

## Where 34 cents comes from

At one second per call, a nightly pass over 2,029 skills takes about 34 minutes. At $0.60 per GPU-hour that costs **$0.34**. At $2.50 it costs **$1.41**.

The 8B model’s BF16 weights alone occupy 16.4 GB. If FP8 leaves enough space on a 12 GB card for both weights and working memory, the cheaper rental may be feasible.

![Estimated cost at different GPU rates and weight sizes](/tech-blog/assets/images/posts/research/cheap-curator-quantized-overnight-evolution/fig3-tier-ranks.webp)

Keep the same card and runtime and the bill stays flat. On the cheaper card the saving disappears if each call takes more than about 4.2 times as long.

## Why the paper quotes a 1,315× return

The paper assigns an arbitrary $50 to each percentage point of accuracy. Eight more hits in 90 searches then count as roughly $444. Divide by the unrounded nightly cost and the ratio reaches about 1,315. Both the dollar value and the assumption that the model reproduces every reference edit are hypothetical.

The six combinations of 8B and 27B models with BF16, FP8 and NVFP4 still need timed runs. Give them the same catalog, inspect what each deletes or merges, then score fresh questions. One mistaken deletion could erase the savings on a whole night of GPU time.

## Sources and further reading

- [Paper and supporting materials](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-13-cheap-curator-quantized-overnight-evolution)
- [Earlier study on reranker size and precision](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-11-12-quantized-reranker-size-precision-factorial)
