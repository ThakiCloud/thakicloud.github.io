---
title: "Qwen3-8B with 4-Bit Weights and Activations: Releasing the MaxPTQ Checkpoint"
seo_title: "Qwen3-8B NVFP4 W4A4 MaxPTQ Checkpoint Release"
seo_description: "ThakiCloud quantized Qwen3-8B to NVFP4 W4A4 with the official NVIDIA ModelOpt max-calibration recipe and released it on Hugging Face. On one B200 it ran at 0.67x decode TPOT, 1.33x throughput at 32 concurrent requests and 0.39x size, and it cleared four gates on a sealed held-out set. We also cover where it lost accuracy and what was not measured."
excerpt: "We released a Qwen3-8B checkpoint with both weights and activations in 4 bits. On B200 it decodes each token faster than BF16 at 0.39x the size. In exchange it lost accuracy on Chinese and English knowledge questions, and the first token arrives later."
date: 2026-11-30
lang: en
tags:
  - quantization
  - nvfp4
  - w4a4
  - modelopt
  - qwen3
  - b200
  - vllm
  - llm-serving
permalink: /en/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/
categories: [llmops, product]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/"
---

![Release summary of the MaxPTQ checkpoint, which quantizes both the weights and activations of Qwen3-8B to NVFP4.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-title-en.webp)
*Release summary of the MaxPTQ checkpoint, which quantizes both the weights and activations of Qwen3-8B to NVFP4.*

If your team just got Blackwell GPUs such as the B200 and wants to serve an 8B model, you have probably hit the same question. Serve it in BF16 and the FP4 tensor cores sit unused. Quantize it to 4 bits and it is hard to find trustworthy numbers on how much quality you lose. There are plenty of public quantized checkpoints, but it is often unclear whether they were scored on the same items used during development.

ThakiCloud quantized Qwen/Qwen3-8B with the official max-calibration recipe from NVIDIA ModelOpt 0.48.0, unchanged, and released it on Hugging Face as `ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ` under Apache-2.0, following the base model. On one B200 with vLLM 0.32.0, the time per output token (TPOT) was 0.67x that of BF16, throughput at 32 concurrent requests was 1.33x, and the checkpoint is 0.39x the size.

This post walks through what we quantized and how, where the model held up against BF16 on sealed items never used in development and where it lost ground, and what we have not measured yet.

## We used the official recipe and put both weights and activations in 4 bits

NVFP4 is a 4-bit floating point format that NVIDIA Blackwell GPUs support in hardware. It treats 16 values as one group and attaches one FP8 (E4M3) scale per group to fit the range of the 4-bit values. W4A4 means both weights (W) and activations (A) are computed in 4 bits. Unlike weight-only 4-bit schemes, the matrix multiplications themselves run on FP4 tensor cores, so you can aim for faster compute as well as lower memory.

The quantization method is ModelOpt 0.48.0 `NVFP4_DEFAULT_CFG`. Calibration is the step where representative text is passed through the model before quantization to measure the value range of each layer, and max calibration sets that range to the observed maximum. The starting point of this checkpoint is that we did not invent a new algorithm; we used the official recipe as is.

What we changed is the calibration data. NVIDIA's default is 512 cnn_dailymail samples. We used 192 sequences of 512 tokens from Wikipedia 20231101, 64 each from English, Chinese and Japanese. The output layer (`lm_head`) and the KV cache stay in BF16.

![MaxPTQ runs all 144 linear units with 4-bit (NVFP4) weights and activations, and keeps the output layer (lm_head) and KV cache in BF16.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-arch-en.webp)
*MaxPTQ runs all 144 linear units with 4-bit (NVFP4) weights and activations, and keeps the output layer (lm_head) and KV cache in BF16.*

Whether a quantized checkpoint actually computes in 4 bits needs to be checked separately. If the serving engine does not recognize the format, it can quietly fall back to 16 bits. This checkpoint ships with `hf_quant_config.json`, so stock vLLM 0.32.0 picks the W4A4 path with no plugin. All 144 linear units loaded as W4A4, and zero fell back to 16 bits.

## Per-token decode time was 0.67x and throughput was 1.33x

We measured speed on one B200 with vLLM 0.32.0, using the same measurement script as for BF16. The time to produce one output token (TPOT) was 2.50 ms for MaxPTQ and 3.71 ms for BF16. This is the number closest to how fast a user sees the answer appear.

![MaxPTQ took 2.50 ms per output token and BF16 took 3.71 ms (0.67x).](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-tpot-en.webp)
*MaxPTQ took 2.50 ms per output token and BF16 took 3.71 ms (0.67x).*

Here is the same gap replayed at real speed. Each tick is one output token, not one request.

<figure class="fig-video"><video src="/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-race-en.mp4" poster="/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-race-en.webp" autoplay muted loop playsinline preload="metadata" aria-label="Output tokens for a single request, replayed at the measured TPOT (2.50 ms, 3.71 ms). Each counted unit is one output token, not one request. Time to first token (TTFT) is longer for MaxPTQ than for BF16."></video><figcaption>Output tokens for a single request, replayed at the measured TPOT (2.50 ms, 3.71 ms). Each counted unit is one output token, not one request. Time to first token (TTFT) is longer for MaxPTQ than for BF16.</figcaption></figure>

With 32 concurrent requests, output throughput was 10,267 tokens per second, 1.33x the 7,707 tokens per second of BF16. This is the number to use when estimating how many users one GPU can serve.

![At 32 concurrent requests MaxPTQ produced 10,267 tokens/s and BF16 7,707 tokens/s (1.33x).](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-tput-en.webp)
*At 32 concurrent requests MaxPTQ produced 10,267 tokens/s and BF16 7,707 tokens/s (1.33x).*

The checkpoint is 6.42 GB, 0.39x the size of BF16. On the same GPU memory that leaves room for a larger KV cache or another model alongside it.

![The MaxPTQ checkpoint is 6.42 GB, 0.39x the BF16 checkpoint.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-size-en.webp)
*The MaxPTQ checkpoint is 6.42 GB, 0.39x the BF16 checkpoint.*

Some numbers got worse. Time to first token (TTFT) was higher than BF16. The model card reports it and states that it was not optimized. For a chat service that returns many short answers, the TTFT penalty may outweigh the TPOT gain, so measure it again with your real request length distribution.

## We fixed four gates on items never used in development

The accuracy of a quantized model can easily look better than it is depending on how the evaluation items were chosen. Rescoring on items used for calibration or candidate selection gives results tuned to those items. So before scoring any model, we sealed a subset of items that were never used anywhere in development (candidate selection, calibration, training). The item list and selection seed are not published; only the SHA-256 of the manifest is in the model card.

The items come from the public benchmarks Global-MMLU and GSM8K. MMLU has 1,200 items each in English, Chinese and Japanese plus 500 in Korean, with different source questions per language. Math is 564 English items: the GSM8K test set minus the 250 items MGSM translates, the 500 items we used in development, and 5 near-duplicates.

The decision rule was also fixed before seeing results. The lower bound of the 95% confidence interval of the difference against BF16 had to stay above −4 pp for MMLU overall, −5 pp for Korean, −5 pp for Japanese and −3 pp for English math, and the model had to clear all four to become a release candidate. Confidence intervals come from an item-level paired bootstrap with 10,000 resamples.

```mermaid
flowchart TB
    A["Select only items never used in development<br/>publish only the manifest SHA-256"] --> B["Pre-register 4 gates<br/>MMLU overall −4 · Korean −5 · Japanese −5 · English math −3 (pp)"]
    B --> C["Score BF16 and MaxPTQ<br/>B200×1 · vLLM 0.32.0 · greedy · thinking off"]
    C --> D{"Is the 95% CI lower bound<br/>above every gate"}
    D -->|"Yes"| E["Release candidate<br/>published on Hugging Face"]
    D -->|"No"| F["Not released"]
```

All four gates passed.

| Axis | Items | BF16 | MaxPTQ | Δ pp [95% CI] | Gate |
|---|---|---|---|---|---|
| MMLU overall | 4,100 | 65.63 | 62.93 | −2.71 [−3.83, −1.61] | −4.0 ✅ |
| MMLU Korean | 500 | 54.60 | 53.80 | −0.80 [−3.80, +2.20] | −5.0 ✅ |
| MMLU Japanese | 1,200 | 59.75 | 58.50 | −1.25 [−3.33, +0.83] | −5.0 ✅ |
| English math (semantic) | 564 | 92.38 | 92.91 | +0.53 [−1.42, +2.48] | −3.0 ✅ |
| MMLU English (reported) | 1,200 | 72.75 | 69.58 | −3.17 [−5.08, −1.25] | ⚠️ not gated |
| MMLU Chinese (reported) | 1,200 | 69.00 | 64.50 | −4.50 [−6.50, −2.42] | ⚠️ not gated |

On the same sealed items we also scored NVIDIA's public `nvidia/Qwen3-8B-NVFP4` (@ccd10a8). MaxPTQ was 0.29 pp higher on MMLU overall, but the confidence interval [−0.81, +1.34] includes zero, so no difference was demonstrated. The two checkpoints differ in calibration data, KV cache precision and ModelOpt version. Read this as a checkpoint comparison, not an algorithm comparison.

![MaxPTQ was 2.71 pp below BF16 (95% CI −3.83 to −1.61) and cleared the pre-registered −4 pp gate. No difference from NVIDIA's official checkpoint was demonstrated.](/assets/images/posts/llmops/qwen3-8b-nvfp4-w4a4-maxptq-release/qwen3-8b-nvfp4-w4a4-maxptq-release-fig-bars-mmlu-en.webp)
*MaxPTQ was 2.71 pp below BF16 (95% CI −3.83 to −1.61) and cleared the pre-registered −4 pp gate. No difference from NVIDIA's official checkpoint was demonstrated.*

## The biggest losses were on Chinese and English knowledge questions

Clearing the gates does not mean nothing was lost. On the sealed set, the largest drops were on the two axes we left outside the gates: Chinese MMLU (−4.5 pp) and English MMLU (−3.2 pp). Neither confidence interval includes zero, so treat both as real degradation. If Chinese or English knowledge QA is your main use case, weigh these losses first.

Korean and Japanese dropped less on the sealed set than on our development set, where Korean was −4.6 pp and Japanese −3.2 pp. Korean has only 500 items, so its confidence interval is about ±3 pp wide. Do not read this as "no Korean degradation."

Format adherence also slipped a little. The rate of failing to write the answer in the final-line `Answer:` format rose from 3.55% for BF16 to 6.56%, an increase of 3.01 pp. On the other hand, under semantic scoring, which accepts equivalent number notations, math accuracy showed no difference from the original within the confidence interval. If your pipeline parses a fixed output format, add format validation and retries.

The remaining checks matched the original. The rate of responses truncated at the maximum length was the same as BF16 (Δ 0.0 pp), and no non-finite log probabilities appeared.

## You can run it right away on stock vLLM

With a Blackwell GPU and vLLM you can use it without any conversion. Below is the quick start code from the model card. To match the evaluation setting, turn thinking mode off and use greedy decoding (temperature 0).

```python
from vllm import LLM, SamplingParams

llm = LLM("ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ", max_model_len=8192)
msgs = [{"role": "user", "content": "What is the capital of France?"}]
out = llm.chat(msgs, SamplingParams(temperature=0, max_tokens=256),
               chat_template_kwargs={"enable_thinking": False})
print(out[0].outputs[0].text)
```

The checkpoint carries the ModelOpt NVFP4 config, so vLLM selects the W4A4 path automatically on Blackwell. It does not run as W4A4 on pre-Blackwell GPUs. The repository includes `SHA256SUMS`, with a SHA-256 for every file, and `eval_results.json`, which holds aggregates only, so you can first confirm that your download matches the published files.

## Five things to know before you use it

First, the validated setting is narrow. We checked it only on one B200 with vLLM 0.32.0, thinking mode off and greedy decoding. Results may differ with more GPUs, other vLLM versions or sampled decoding.

Second, many capabilities were not measured. Instruction following (IFEval), long context, tool calling, safety, Korean math, free-form generation quality and thinking mode were not evaluated. A preserved 4-way MMLU score does not mean free-form generation quality was preserved.

Third, the math result covers English only. All 564 items are English GSM8K items, so do not cite it as a multilingual math result.

Fourth, even the sealed set is not free of contamination. The items come from public benchmarks, so we cannot rule out that the base model saw them during pre-training. We prevented leakage from our own development, but this is not a private benchmark that also rules out pre-training exposure.

Fifth, first-token latency is worse than BF16. The TPOT and throughput gains show up most with long outputs and many concurrent requests. For workloads with long prompts and short answers, measure it yourself before choosing.

## We see it as a Blackwell serving candidate for Metis

ThakiCloud's Metis is our inference product for model serving, quantization and routing. If a customer brings Blackwell GPUs into an on-premises or sovereign environment, serving more requests on the same cards requires checkpoints that actually use the FP4 tensor cores. Stock vLLM reads MaxPTQ as W4A4 with no plugin, so the serving image does not need to be modified.

What we cared about more in this release was the release process. We sealed the gates before the results, scored only on items never used in development, and put the degraded axes and the unmeasured axes near the top of the model card. If you show only the axes where the numbers look good, the people using the model lose the evidence they need to judge whether it fits their own work.

Work automation agents running on Paxis call a model many times per task. Per-token decode time and per-GPU throughput turn directly into the cost of one agent run. That said, this checkpoint has not yet been evaluated on tool calling or instruction following, so those two axes need to be measured before it goes into an agent path.

## Closing

`ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ` is a research release of Qwen3-8B quantized to W4A4 with the official ModelOpt max-calibration recipe. On one B200 it reached 0.67x TPOT, 1.33x throughput at 32 concurrent requests and 0.39x size, and it cleared all four gates against BF16 on sealed items never used in development. In exchange it lost accuracy on Chinese and English knowledge questions, and the first token arrives later.

If you have a Blackwell GPU, start it with the code above and run a few hundred of your real service requests side by side with BF16, comparing TTFT and format failure rate first. If those two numbers are acceptable for your workload, you can take the TPOT and throughput gains as they are.

- Model: [ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ](https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ) (Apache-2.0, base model [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B))
- Source of numbers: the model card (README.md, MODEL_CARD.ko.md) and `eval_results.json` in the repository above
