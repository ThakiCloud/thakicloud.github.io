---
title: "Cohere Transcribe 2.0: Open ASR leadership moves to a 2B Apache 2.0 model"
seo_title: "Cohere Transcribe 2.0 (2B) review: top open weight on the Open ASR Leaderboard, Apache 2.0, day-0 vLLM serving"
seo_description: "Cohere released Transcribe 2.0 (2B) and Transcribe 2 Nano (450M) under Apache 2.0 on December 7. It leads open weights with a 4.39 average WER on the English sets of the Hugging Face Open ASR Leaderboard, supports 14 languages, and ships day-0 vLLM serving."
excerpt: "Cohere released Transcribe 2.0 (2B) and Transcribe 2 Nano (450M) under Apache 2.0 on December 7. It leads open weights on the Open ASR Leaderboard (4.39 average English WER), supports 14 languages, and ships day-0 vLLM serving."
date: 2026-12-08
tags:
  - asr
  - speech
  - cohere
  - vllm
  - open-weight
  - multilingual
  - word-timestamp
  - self-hosting
permalink: /en/llmops/cohere-transcribe-2/
categories: [llmops]
author_profile: true
toc: true
toc_label: "Table of contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/llmops/cohere-transcribe-2/"
header:
  teaser: /assets/images/cohere-transcribe-2-hero.webp
---

*This post follows [Nemotron 3.5 Transcribe: day-0 serving in vLLM](/tech-blog/en/dev/nemotron-3-5-transcribe/) from October 30, the second release since ASR became a workload on the LLM serving stack.*

Teams choosing the base model for a speech-to-text (STT) pipeline had three options. A commercial API, a 30B-class open model, and a small open model with API-grade accuracy. Platform engineers running STT serving on a K8s-based AI platform, teams that must self-host ASR for sovereign customers, and developers who want word timestamps on meeting or call recordings had been stuck deciding among the three for a long time. The core conclusion first: on December 7, 2026, Cohere released **Transcribe 2.0 (2B)** and **Transcribe 2 Nano (450M)** under an Apache 2.0 license. It is the first open ASR to combine all three at once: the highest accuracy among open weights, a fully commercial license, and day-0 serving on the vLLM stack.

The key numbers. On the December 4, 2026 snapshot of the Hugging Face Open ASR Leaderboard, it averages 4.39 WER on the seven public English sets (4.97 across nine sets including two hidden sets), first among open weights and third overall behind two commercial APIs (yoob ASR Pro 4.47, Zoom Scribe 4.87). Its average WER/CER over 14 FLEURS languages is 2.99, of which Korean CER is 2.28. On a single H100 its throughput is 4,310x real time (RTFx). This post tears down the architecture, verifies the serving stack with real commands, and lists what to re-measure before running it on Korean data.

![Title card for Cohere Transcribe 2.0: Open ASR Leaderboard average English WER 4.39, first among open weights](/assets/images/cohere-transcribe-2-fig-title-en.webp)

## The open-weight #1 is a 2B Apache 2.0 model

In the vendor's own words (official blog) it is "the world's best open speech recognition model." The place that claim holds up is the Open ASR Leaderboard. On the December 4, 2026 snapshot, Transcribe 2.0 posts the lowest average WER among open weights on the nine English sets (seven public + two hidden) at 4.97.

![Open ASR Leaderboard nine-set average English WER comparison: Transcribe 2.0 (4.97) leads open weights](/assets/images/cohere-transcribe-2-fig-bars-en.webp)

Within the same leading group, ishiki-asr-1.0 (5.02) trails by 0.05 points, followed by whisper-large-v3-turbo (5.65), Musci-ASR (5.70), Nemotron-3.5-Transcribe-30B (6.13), Qwen3-ASR-1.7B (6.15), and whisper-large-v3 (8.24). Excluding the two commercial APIs, it is first among open weights. The same shape holds on the 14-language FLEURS average: Transcribe 2.0 leads open weights at 2.99, while the 1B+ open models Musci-ASR (7.74), Nemotron-3.5-Transcribe-30B (5.75), Qwen3-ASR-1.7B (6.83), and whisper-large-v3 (5.31) all sit above it.

It also clearly beats the prior release under the three hard conditions: long speech, far-field, and long-form. On the far-field meeting benchmark CHiME-6 the average WER is 13.26 (versus 16.02 for the prior release), and on the Far-field ASR Leaderboard it is 8.13 WER, a 2.21-point lead over second place. The six English long-form sets average 7.77 WER, less than half of the prior release (14.07). On HushBench, which handles background noise and low signal-to-noise conditions, it drops from 48.71 to 0.00, and on 8-language code-switching (SwitchLingua) it falls from 17.31 to 7.05. Human evaluation also favors it: a 70.8% pairwise preference over the prior release in English, and it wins against nine of the eleven systems evaluated.

## Two timing heads: from transcription to forced alignment

The architecture is encoder-decoder. It is a conformer-style audio encoder plus a transformer decoder, with two small timing heads (a 10 ms boundary head and an 80 ms CTC head). It takes 16 kHz mono audio and automatically splits clips longer than 35 seconds at quiet points, rejoining them via `audio_chunk_index`.

```mermaid
flowchart TB
    A[Audio input<br/>16 kHz mono, auto-split above 35 s] --> B[conformer-style audio encoder]
    B --> C[transformer decoder<br/>2B / Nano 450M]
    C --> D[Transcript text<br/>verbatim / clean mode]
    B --> E[Two timing heads<br/>10 ms boundary / 80 ms CTC]
    E --> F[Word timestamps<br/>forced alignment]
    C -. automatic language detection .-> G[Beware clips under 4 s<br/>+0.90 pp under 3 s]
```

There are two transcript modes. The default `verbatim` keeps fillers and repetitions as spoken, while `clean` removes disfluencies for a dictation-like result. Forced alignment runs the encoder alone over audio that already has a transcript and returns word positions; words it cannot align are reported in `unaligned_words` with a reason.

The prior release and the competitors in one table:

| | Transcribe 03-2026 (Mar) | Transcribe 2.0 (Dec) | Nemotron 3.5 (Oct) |
|---|---|---|---|
| Parameters | 2B | 2B (Nano 450M) | 30B-A4B MoE |
| Languages | 14 | 14 | 40 |
| Open ASR LB, 9-set English avg | 6.72 | 4.97 | 6.13 |
| FLEURS 14-language avg | 5.33 | 2.99 | 5.75 |
| Instruction control | ❌ | ❌ | ✅ |
| Speaker diarization | ❌ | ❌ | ✅ (frozen model built in) |
| License | Apache 2.0 | Apache 2.0 | OpenMDW-1.1 |

![Three open ASR paths compared: prior 2B, Transcribe 2.0 (two timing heads), Nemotron 3.5 30B-A4B](/assets/images/cohere-transcribe-2-fig-arch-en.webp)

Nano (450M) is the small sibling that keeps the same core capabilities at one quarter the size. The official model card states it "outperforms the previous 2B release on average across all 14 languages," with FLEURS 4.51, a nine-set leaderboard average of 5.77, and RTFx 8,120.

![Three output shapes for one Korean recording: verbatim transcript, clean mode, word timestamps (80 ms)](/assets/images/cohere-transcribe-2-fig-io-en.webp)
*A newly made, illustrative input and output format example for explanation. It is not actual model output or an evaluation item.*

## Serving is day-0 on the LLM stack

The serving path is the same vLLM stack used by LLMs. A separate repository, `CohereLabs/cohere-transcribe-2.0-vllm`, carries the weights repackaged in the vLLM layout, and the Docker image is `vllm/vllm-openai:cohere-asr-v2`.

```bash
docker run -d --name cohere-asr --gpus all --ipc host -p 8000:8000 \
  -v ~/.cache/huggingface:/root/.cache/huggingface \
  -e VLLM_USE_V2_MODEL_RUNNER=1 \
  -e VLLM_MAX_AUDIO_PREPROCESS_WORKERS=3 \
  -e VLLM_MAX_AUDIO_DECODE_DURATION_S=4000 \
  -e VLLM_MAX_AUDIO_CLIP_FILESIZE_MB=700 \
  -e VLLM_MAX_AUDIO_DECODE_BYTES=536870912 \
  vllm/vllm-openai:cohere-asr-v2 \
  CohereLabs/cohere-transcribe-2.0-vllm \
  --served-model-name cohere --trust-remote-code \
  --max-num-seqs 1024 --max-num-batched-tokens 16384 \
  --gpu-memory-utilization 0.9
```

The API is the OpenAI-compatible `/v1/audio/transcriptions`. A client already pointed at an LLM server can call ASR by changing only the `model` field. The vLLM path uses the 80 ms CTC timing head, so word-timestamp resolution is 80 ms, and the batch limits are 1,024 sequences and 16,384 tokens per step.

Throughput (RTFx) on a single H100 for long audio is comparable from the same official table.

![Single-H100 long-audio throughput (RTFx): Nano 8,120, Transcribe 2.0 4,310, with word timestamps 3,969 / 6,115](/assets/images/cohere-transcribe-2-fig-bars-rtf-en.webp)

RTFx 4,310 means processing 4,310 seconds of audio in one wall-clock second. A one-minute recording is handled in roughly 14 ms, and turning on word timestamps still leaves 3,969, an 8 percent drop. An NVIDIA path via `fast-gpu-asr` (continuous batching + FP8 encoder GEMMs + CUDA graphs) is also provided, and the official model card reports 0.14 s small-batch latency for 60 seconds of audio on one B200. For edge and local use there is `mlx-audio` (Apple silicon), CrispASR GGUF builds (local CPU/GPU), and a Rust port (`cohere_transcribe_rs`). Dictation apps such as Superwhisper, Handy, and Spokenly were connected at release.

The transformers path requires a main-branch install only.

```bash
pip install "transformers[torch,audio] @ git+https://github.com/huggingface/transformers.git"
```

## What I verified by hand, and what I could not

On December 8, 2026, I ran three verifications that were possible in an isolated sandbox.

First, I confirmed via the Hugging Face API that the three repositories (2B, Nano, and the vLLM layout) exist and inspected the file layout. The 2B repository has 47 files; `model.safetensors` is 4.29 GB (BF16) and `fp8_scales.safetensors` is 37 KB (the scale for the fast-gpu-asr FP8 path). An `alignment_tokenizer` and `tests/samples.json` ship alongside.

Second, I loaded the model config with the installed transformers 5.12.0. It raised `ValueError: model type cohere_asr_v2 but Transformers does not recognize this architecture`. In other words, the stable transformers release does not know this model, and a main-branch install or the vLLM image is required. This confirms at the code level the model card's "main branch only" note.

Third, I state explicitly the path that failed. I could not download the 4.3 GB weights to a local Mac and run inference, because of this environment's model-staging constraints. So all benchmark figures in this post are vendor-reported values verified against the official model card and the official blog. The two sources agreed on each item.

## ThakiCloud view: ASR is now a workload on the LLM queue

From the ai-platform lens, the meaning of this release is not "a better ASR" but a change in where the workload sits. ASR is now a first-class workload that runs on the same vLLM runtime, the same GPU queue (Kueue), and the same OpenAI-compatible API surface as LLMs, instead of a separate serving infrastructure. The `cohere-asr-v2` image drops straight into the serving stack.

The cost structure changes too. With BF16 weights at 4.3 GB (measured), a single mid-size GPU is enough, with no multi-GPU or 80 GB memory requirement. At 4,310x real time on one H100, the per-minute-audio GPU cost undercuts API billing over a wide band. If the October Nemotron 3.5 (30B-A4B) opened the door to "ASR on the LLM serving stack," this 2B release lowers that door to "it is economic on a single mid-size GPU."

On license, it steps outside the prior competitive frame for self-hosting. Apache 2.0 imposes no conditions on commercial use or redistribution, so deployments for on-premises and sovereign customers need no license review. Nemotron 3.5's OpenMDW-1.1 required checking terms before product integration.

Korean has a FLEURS CER of 2.28 as its baseline. But FLEURS is studio read speech, so it should not be treated as generalizing to calls, meetings, and interviews. CER must be re-measured on a real-data set and compared under the same conditions against the published Thaki-ASR-KO-1.7B and Nemotron 3.5 (Korean CER 2.78). Fine-tuning is open through the native transformers path (per the official docs).

One line from the Paxis lens as well. Speech is one input channel to agents, and STT cost has been the largest variable in the execution economics of voice-driven agents. With a 2B open model inside the serving stack, that variable shifts from "API billing" to "GPU time."

## Four things to know before using it

First, it is offline only. There is no native streaming. VAD-segmented streaming over WebSockets on vLLM is a separate build item. If real-time conversation is the goal, it is out of the candidate set.

Second, there is no custom vocabulary. It does not support free-form prompting or custom vocabulary lists. It also lacks Nemotron 3.5's instruction control (summarization, speaker attribution), so data heavy in domain proper nouns or technical terms needs fine-tuning or post-processing.

Third, there is no diarization. Recordings with multiple speakers need a separate diarization model.

Fourth, short utterances are weak under automatic language detection. Performance degrades under 4 seconds (a +0.90 pp WER on Common Voice clips under 3 seconds; +2.29 pp for Nano), and detection does not return a language label. For apps dominated by short utterances, set the language explicitly and merge VAD segments under 4 seconds. Word-timestamp evaluation covers only English, French, and Dutch.

## In the end

On December 7, 2026, the bar for open ASR moved. It is the first open model to bring accuracy (leaderboard English 4.39, FLEURS 2.99), license (Apache 2.0), and serving (day-0 vLLM, 4,310x on one H100) together as a set. Self-hosting is now faster and cheaper than an API in a real band for ASR, and Korean is one of the 14 languages in that band.

The first experiment you can run today is three steps. Pull the `cohere-asr-v2` image and measure CER and RTFx on your own Korean set. Build a same-conditions comparison table against the second candidates (Nemotron 3.5, Qwen3-ASR). That table becomes the basis for choosing the voice pipeline's base model.

- Model: [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- vLLM repo: [CohereLabs/cohere-transcribe-2.0-vllm](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- Official release: [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2)

**Sources**

- Cohere, "Transcribe 2: Open-Weight Speech Recognition," cohere.com/blog/transcribe-2 (2026-12-07)
- CohereLabs, "cohere-transcribe-2.0" model card, Hugging Face (Open ASR Leaderboard snapshot v1.18.0, 2026-12-04)
- @cohere release tweet (RT via @hjguyhan, 2026-12-08)
