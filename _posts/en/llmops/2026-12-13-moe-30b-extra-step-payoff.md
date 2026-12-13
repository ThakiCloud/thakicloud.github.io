---
title: "The Extra Step in Shrinking a 30B MoE Bought Less Than We Expected"
excerpt: "A Qwen3-30B-A3B checkpoint quantized to NVFP4 with the default modelopt path was indistinguishable from the GPTQ build on MMLU. On Qwen3-Coder-30B-A3B, 3.1% expert pruning saved 0.46 GB, and raising the pruning ratio from 7.8% to 8.6% cost 25 points of HumanEval."
seo_title: "Qwen3-30B-A3B NVFP4 modelopt and Coder 3.1% Pruned W4A16 Measured - Thaki Cloud"
seo_description: "Model-card measurements for ThakiCloud's Qwen3-30B-A3B-NVFP4 (modelopt) and Qwen3-Coder-30B-A3B-Prune3-W4A16: what GPTQ calibration buys, the HumanEval cliff in expert pruning, and the throughput picture."
date: 2026-12-13
tags:
  - Quantization
  - NVFP4
  - W4A16
  - MoE
  - Expert Pruning
  - Qwen3
  - modelopt
author_profile: true
toc: true
toc_label: "Contents"
lang: en
permalink: /en/llmops/moe-30b-extra-step-payoff/
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/moe-30b-extra-step-payoff/"
categories:
  - llmops
  - product
---

When you build a pipeline to shrink a 30B-class MoE model, it is tempting to keep adding steps. Use GPTQ to correct the error during quantization, then prune the experts nobody routes to, and surely the result gets better. Every step costs GPU time, though, so what each step actually buys has to be measured on its own.

Two checkpoints we published answer that question. One is Qwen3-30B-A3B quantized to NVFP4 through NVIDIA modelopt's default path. The other is Qwen3-Coder-30B-A3B with 3.1% expert pruning plus W4A16 quantization.

The default path turned out stronger than we expected, and pruning broke earlier than we expected. Raising the pruning ratio by 0.8 points, from 7.8% to 8.6%, dropped HumanEval pass@1 by 25 points.

We covered the other builds in this family before. The GPTQ and RTN builds of Qwen3-30B-A3B are in the [NVFP4 calibration post](/tech-blog/en/llmops/nvfp4-vlm-calibration/), the Coder NVFP4 versus W4A16 comparison is in the [two 4-bit formats post](/tech-blog/en/llmops/nvfp4-vs-fp8-two-four-bits/), and MXFP4 is in the [quantization primer](/tech-blog/en/llmops/quantization-easy-guide/).

This post covers the two checkpoints those posts left out, using the measurements on their model cards.

![Title card for the extra step in 30B MoE compression](/assets/images/moe-30b-extra-step-payoff-fig-title-en.webp)
*HumanEval pass@1 from a sweep that applied pruning alone, in bf16.*

## The default path we expected to be weakest matched GPTQ on MMLU

Qwen3-30B-A3B-NVFP4 was uploaded in May 2026 without a model card. We ran benchmarks in August and attached the card then; the table below is what we measured. It was built with NVIDIA modelopt 0.43.0, and it takes 18.1 GB on disk against 56.9 GB for the bf16 original.

We expected this build to be the weakest in the set. modelopt's default NVFP4 path observes activation ranges but does not correct weight error. GPTQ uses second-order statistics to redistribute rounding error layer by layer. We had even written down that a newer pipeline should replace this build.

The measurements did not back that expectation. On one B200 with vLLM 0.27.1 and lm-eval 0.4.12, we ran all 14,042 MMLU questions and all 1,319 GSM8K-CoT questions (8-shot). Every row was measured on the same GPU, the same engine and the same harness.

| Build | Recipe | MMLU | GSM8K (strict) |
|---|---|---|---|
| Qwen3-30B-A3B (bf16 original) | no quantization | 0.7779 | 0.8757 |
| ThakiCloud GPTQ NVFP4 | llm-compressor, GPTQ | 0.7643 | 0.8946 |
| **modelopt NVFP4 (this model)** | modelopt 0.43.0 | **0.7624** | **0.8734** |
| ThakiCloud RTN NVFP4 | llm-compressor, RTN | 0.7619 | 0.8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | llm-compressor, RTN | 0.7611 | 0.8954 |

The harness reported a standard error of ±0.34 points on MMLU and ±0.85 points on GSM8K. On MMLU this build sits 0.19 points below the GPTQ build, inside the standard error, and it is actually above our RTN build. On GSM8K it trails GPTQ by about 2 points, the only place where the expected order showed up.

So the honest, narrow conclusion is this. GPTQ made a measurable difference on a generation task that builds an answer over several steps, and it was indistinguishable from modelopt on knowledge recall. If you already run this checkpoint, MMLU gives you no reason to switch.

Read the GSM8K column with care. Our build and the RedHatAI build use the same RTN method, yet they landed at 0.8438 and 0.8954, more than 5 points apart. The ordering in this column is much weaker evidence than the MMLU ordering.

![MMLU by Qwen3-30B-A3B NVFP4 build](/assets/images/moe-30b-extra-step-payoff-fig-bars-en.webp)
*Same-run measurements from the modelopt card. The four 4-bit builds sit within 0.32 points of each other.*

## For NVFP4, which GPU you measured on is part of the spec

The numbers above come from a Blackwell B200. FP4 tensor cores arrived with Blackwell; Hopper (H100, H200) does not have them. An NVFP4 checkpoint still loads on Hopper, but the engine unpacks the weights and computes at higher precision. A different arithmetic path gives a different score.

When we measured the same file from a sibling build on both GPUs, the MMLU gap to bf16 moved by a full point just from changing the hardware. That story is in the correction paragraph of the [NVFP4 calibration post](/tech-blog/en/llmops/nvfp4-vlm-calibration/).

The model cards for the GPTQ and RTN builds carry MMLU numbers from a different run (0.7743 and 0.7676), so we kept them out of this table and used only the same-run measurements from the modelopt card.

This build has a weak spot too. It was uploaded straight from a smoke run in May 2026, and the calibration data was not recorded. The checkpoint's `quantization_config` confirms only the tool and version (modelopt 0.43.0, NVFP4).

## Cutting 3.1% of the experts bought 0.46 GB

Qwen3-Coder-30B-A3B-Prune3-W4A16 keeps 124 of the 128 experts in each layer (3.1% pruning) and is quantized with W4A16 GPTQ. 61.1 GB became 16.2 GB. The build with the same quantization and no pruning is 16.69 GB, so the extra size saved by 3.1% pruning is 0.46 GB, about 2.8%.

We measured 150 questions per task on one B200 with vLLM and lm-eval.

| Model | Size | HumanEval | IFEval (prompt strict) | GSM8K (strict) |
|---|---|---|---|---|
| bf16 original | 61.1 GB | 0.9267 | not measured | not measured |
| W4A16, no pruning | 16.69 GB | 0.9400 | not measured | not measured |
| **3.1% pruning + W4A16** | **16.2 GB** | **0.9467** | 0.84 | 0.8867 |

With 150 questions the standard error is around 2 points, so 0.9467 is not better than the original 0.9267. It means no loss was detected. GSM8K at 0.8867 is a little below the original's 0.93 to 0.94 range. That is near the noise band, but it falls consistently on the low side, so we kept it on the card.

## 0.8 points of pruning carried 25 points of HumanEval

The sweep below is why we stopped at 3.1%. It applies pruning alone in bf16, with no quantization, so it isolates the effect of pruning.

| Fraction of experts removed | HumanEval pass@1 |
|---|---|
| 0% (original) | 0.9267 |
| 3.1% | 0.9400 |
| 6.25% | 0.7733 |
| 7.8% | 0.7000 |
| 8.6% | 0.4467 |
| 10.16% | 0.3667 |

The steepest stretch is between 7.8% and 8.6%. Cutting 0.8 points more dropped pass@1 by 25 points. Below 6% the loss is gradual, and past 8.6% it collapses. 3.1% is the point that holds before the cliff.

![HumanEval by expert pruning ratio](/assets/images/moe-30b-extra-step-payoff-fig-cliff-en.webp)
*Sweep with pruning alone in bf16. 25 points fall away between 7.8% and 8.6%.*

One record deserves more attention. An earlier internal checkpoint pruned at 10.16% scored 0.28 on HumanEval. The same checkpoint scored 0.79 on IFEval and 0.93 on GSM8K, and looked fine.

Instruction following and grade-school math appear to route through expert groups with spare capacity, while code generation does not. If you prune an MoE and watch only general benchmarks, you will not see this failure.

![Benchmark scores for the 10.16% pruned checkpoint](/assets/images/moe-30b-extra-step-payoff-fig-io-en.webp)
*The same 10.16% pruned checkpoint. General benchmarks hold up and only code collapses.*

This result sends us back to our [July pruning post](/tech-blog/en/research/moe-w4a16-pruned-30b-single-gpu/). That post pruned the same Coder model from 10.16% to 37.50% and measured only WikiText-2 perplexity, treating the 10 to 20% range, where perplexity rose 3.9% at 10.16%, as defensible.

It also says that code benchmarks were not measured. The expert selection method and the quantization differ, so these are not the same checkpoint. Still, a record of HumanEval at 0.37 at the same 10.16% ratio is reason enough not to pick a coder model's pruning ratio from perplexity alone.

The card also notes that we tried router knowledge distillation to repair the damage. It did not apply to the damage from removed experts, so this recipe has no recovery step.

```mermaid
flowchart TB
    A["30B MoE compression candidate"] --> B{"Already fits the memory budget?"}
    B -- "yes" --> C["Quantize only, no extra steps"]
    B -- "no" --> D{"Fits with quantization alone?"}
    D -- "yes" --> C
    D -- "no" --> E["Sweep the pruning ratio"]
    E --> F{"Measured on the target task?"}
    F -- "no" --> G["Re-measure on code or the target task"]
    F -- "yes" --> H["Stop at the ratio before the cliff"]
```

*The order for adding extra steps when compressing an MoE. We do not pick a pruning ratio from perplexity or general benchmarks alone.*

## Pruning did not buy speed either

Pruning bought nothing on throughput. Conditions: one B200, vLLM, random dataset, 512 input tokens, 256 output tokens, `--ignore-eos`.

| Concurrency | 3.1% pruning | 6.25% pruning | FP8 baseline (29 GB) |
|---|---|---|---|
| 1 | 206.97 tok/s | 206.99 tok/s | 284.66 tok/s |
| 10 | 1,346.8 tok/s | 1,368.17 tok/s | 1,704.2 tok/s |
| 50 | 4,169.99 tok/s | 4,401.59 tok/s | 5,974.8 tok/s |

The two pruning ratios run at nearly the same throughput. Pruning did not contribute to serving speed; the W4A16 format set the pace. The 4-bit weights have to be unpacked on every computation, so FP8, which runs directly on Blackwell tensor cores, led by 1.27 to 1.43 times at every concurrency. At concurrency 50 the p99 latency was 322 ms for FP8 and 475 ms for this model.

The FP8 baseline size of 29 GB comes from the 2026-08-06 run record. The FP8 checkpoint in the registry today is 31.20 GB, and we could not confirm that it is the same build. This table uses 512 input tokens, so do not read it alongside the table in the [two 4-bit formats post](/tech-blog/en/llmops/nvfp4-vs-fp8-two-four-bits/), which used 1,746 input tokens.

In short, this checkpoint is a capacity tool, not a throughput tool. Use it when you want a 61 GB model on a smaller GPU or on fewer GPUs. If the model already fits and you need speed, FP8 is the better choice, or the NVFP4 build on Blackwell.

## When ThakiCloud shrinks a customer's model

When a customer brings their own MoE to Metis, ThakiCloud's inference product, these two results set the order. First pick the quantization format that fits the target GPU, and treat the build from that format's default path as the baseline.

Measure a calibration step such as GPTQ only when the customer's work needs multi-step generation. Reach for pruning only when quantization alone does not fit in memory, and set the ratio with a benchmark from the customer's target task.

If Paxis automates work that touches code or configuration files, the most dangerous case is one like the 10.16% checkpoint, where general benchmarks look fine and only code collapses. That is why a compressed model gets re-measured on the real task before it ships.

## What we did not measure

The modelopt NVFP4 build was measured on two benchmarks only, MMLU and GSM8K-CoT. We did not evaluate code, long context, multilingual ability or safety. There is a single build, and its calibration data was not recorded. Throughput and energy were not measured separately for this build.

Prune3-W4A16 was measured with 150 questions per task, with a standard error of 1.8 to 4 points. The throughput sweep covers one condition, 512 input tokens, and Hopper was measured only on the unpruned sibling build. We did not try kernel tuning on the W4A16 serving path. The card has no same-run comparison of IFEval and GSM8K between the 3.1% point and the bf16 original.

## Closing

The extra step bought little. GPTQ calibration was indistinguishable from the default path on MMLU and bought about 2 points on GSM8K. 3.1% pruning bought 0.46 GB and no speed. Cutting 0.8 points more past that costs 25 points of code score.

Here is a first experiment you can run today. Remove one step from your compression pipeline and re-measure with the same harness. If the difference is inside the standard error, you can save that step's GPU time. If you prune, run one ratio sweep on your target-task benchmark to find where the cliff is.

- [ThakiCloud/Qwen3-30B-A3B-NVFP4](https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4)
- [ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16)
- Unpruned sibling build: [ThakiCloud/Qwen3-Coder-30B-A3B-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16)

*All numbers in the body are measurements from the two model cards above. The modelopt table uses only same-run measurements, and the throughput table uses 512 input tokens, so it is not combined with tables from other posts.*
