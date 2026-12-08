---
title: "Transcribe 2: the day open speech recognition caught up with commercial APIs"
seo_title: "Cohere Transcribe 2 (2B, Apache 2.0) open ASR verification · #1 open model on the Open ASR Leaderboard, 4,310× realtime on vLLM, FLEURS Korean measured check"
seo_description: "Cohere's 2B open-weight speech recognition model Transcribe 2, released under Apache 2.0 on Dec 7, 2026. Lowest WER among open models at 4.39 (Open ASR Leaderboard 7-set mean) and 4,310× realtime transcription on a single H100 under vLLM. ThakiCloud verified it with a full measured run of the FLEURS test set (382 Korean · 647 English clips)."
excerpt: "The choice for speech recognition (ASR) has long been two options: a commercial API that is accurate but billed per minute and sends your audio off-site, or an open model you can run for free that trails badly on accuracy and throughput. Cohere's Transcribe 2 (2B), released under Apache 2.0 on December 7, closed that gap in one move. It is the most accurate open model on the Open ASR Leaderboard, and on a single H100 under vLLM it transcribes 4,310 seconds of audio per second. ThakiCloud verified it with a full measured run of the FLEURS test set (382 Korean · 647 English clips), and covers what the 10 ms word timestamps mean for serving economics."
date: 2026-12-08
tags:
  - speech-recognition
  - asr
  - cohere
  - transcribe-2
  - open-weight
  - word-timestamps
  - vllm-serving
  - forced-alignment
  - fleurs
canonical_url: "https://thakicloud.com/tech-blog/en/research/cohere-transcribe-2-open-asr/"
categories: [research]
author_profile: true
toc: true
---
Picture a court stenographer. While listening to the speaker, she writes down what is said and records the time at which each word was spoken.

Later, when asked "where did that word occur," she answers from the time record without replaying the recording. Automatic speech recognition (ASR) models do the same three jobs, but until now the transcription belonged to the model and the time record belonged to a separate tool (a forced aligner).

Two passes, and two layers of accumulated error, was the price.

Cohere's Transcribe 2, released on December 7, 2026, collapses that stenographer into a single 2B-parameter model.

Apache 2.0, 14 languages, word timestamps at 10 ms resolution from the same encoder pass as the transcription, and the same head also works as a standalone forced aligner.

At release it is the #1 open model on the Hugging Face Open ASR Leaderboard (4.39 WER, 7-set English mean), and under vLLM on a single H100 it transcribes 4,310 seconds of audio per second (4,310× realtime).

This post is a verification report for AI infrastructure engineers who run on-prem voice pipelines, and for developers deciding between "keep paying per-minute for a commercial API" and "switch to an open model." 

The headline conclusion, up front: open ASR has closed the accuracy gap to commercial APIs to single-digit percentage points while leading on serving throughput, so the default for on-prem voice pipelines changes this week.

One caveat travels with it: the benchmarks are clean read speech, and real-world Korean performance is measured separately in this post.

![Cohere Transcribe 2 (2B) · the first open ASR at commercial-API level on both accuracy and throughput](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-title-en.webp)
*Cohere Transcribe 2 (2B) · the first open ASR to reach commercial-API level on both accuracy and throughput*

## In plain terms

Transcribe 2 is a "stenographer who writes while keeping an eye on the clock." Existing open models (the Whisper family) only write. Commercial APIs write well, but the clock (timestamps) is either proprietary or separately priced.

Transcribe 2 writes well (lowest WER among open models), reads the clock with the same eye (10 ms timestamps in the same pass), and can also answer in reverse: "where in the recording did this text occur" (forced alignment), with that same eye.

All three come out of one encoder pass, so serving costs less than a two-pass setup.

![Audio in: transcription, 10 ms word timestamps, and forced alignment out](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-io-en.webp)
*What goes in, what comes out: an audio clip in; the transcript, per-word timing, and text-to-recording alignment out — from the same model pass.*

## One pass for transcription and time record

The model comes in two sizes: 2B-parameter Transcribe 2 and 450M Transcribe 2 Nano. The Nano keeps the full feature set (14 languages, word timestamps, language detection, verbatim/clean modes). The 14 supported languages are English, French, German, Italian, Spanish, Portuguese, Greek, Dutch, Polish, Chinese (Mandarin), Japanese, Korean, Vietnamese, and Arabic.

The architecture is a Conformer-family encoder-decoder. A FastConformer encoder (rotary position embeddings, QK normalization, SwiGLU, RMSNorm) extracts the acoustic representation, and a lightweight Transformer decoder with grouped-query attention (GQA) generates the tokens.

Two small heads on the encoder set the word timings at 10 ms resolution, so timestamps are a by-product of the transcription rather than a second pass.

![Transcription, timestamps, and forced alignment from one pass](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-arch-en.webp)
*The old way ran a separate forced-alignment pass after transcription. Transcribe 2 reads 10 ms word timestamps from the same encoder pass that transcribes, and the same head also works as a standalone forced aligner.*

There are two output modes. Verbatim keeps the speech as spoken (fillers and repetitions included); clean tidies the sentence. The language is detected automatically or fixed to one of the 14 codes (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).

The serving path is OpenAI-compatible. A vLLM-specific model repo (`CohereLabs/cohere-transcribe-2.0-vllm`) exposes the `/v1/audio/transcriptions` endpoint.

```mermaid
flowchart TB
    A[Speech audio 16 kHz] --> B[vLLM serving<br/>packed-frame encoder]
    B --> C["/v1/audio/transcriptions<br/>(OpenAI-compatible)"]
    C --> D[Transcript text]
    C --> E[Word timestamps 10 ms]
    B -.aligner mode.-> F[Reuse as forced aligner<br/>text + audio → timing]
```

## Lowest WER among open models on clean speech, and close to commercial in the noise

The accuracy numbers are vendor-published (Cohere). Independent re-runs are still scarce in this space, so that point first.

On the Open ASR Leaderboard English 7-set mean WER (lower is better), Transcribe 2 posts 4.39%, the lowest among open models. That is 1.87 pp below its predecessor (03-2026, 6.26%) and 3.45 pp below Whisper large-v3 (7.84%). The Nano (5.22%) also beats Whisper large-v3. Two commercial APIs (yoob ASR Pro, Zoom Scribe) sit above all open models, making Transcribe 2 third overall.

![Open ASR Leaderboard, English 7-set mean WER](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-bars-en.webp)
*The 2B Transcribe 2 posts the lowest WER among open models (4.39), and the 450M Nano still beats Whisper large-v3.*

Multilingual (FLEURS, 14-language mean) is 2.99%, within 0.3 pp of Microsoft MAI-Transcribe-2 and ElevenLabs Scribe v3. The per-language Korean figure is 2.28% CER on FLEURS, upper tier among the 14. Whether that holds is checked in the measured run below.

Where the gap is widest is noise and far-field. On CHiME-6 (far-field conversation with noise) it posts 13.26%, 38% fewer errors than ElevenLabs Scribe v3 (21.50%) and 35% fewer than Whisper large-v3 (20.29%). It leads the Far-field ASR Leaderboard (8.13%, 2.21 pp ahead of second-place Ishiki-ASR-1.0). On code-switching (SwitchLingua) it posts 7.05%, a 64% reduction versus Nemotron 3.5 (19.77%).

The hallucination rate on non-speech audio (HushBench) is 0.00%. The previous release was 48.71%. That matters for long recordings with silence, like phone calls or interviews.

In pairwise human preference evaluations on English audio, raters preferred Transcribe 2 over the previous release in 70.8% of comparisons. That is the "sounds natural to a human ear" difference that WER does not show.

| Property | Transcribe 2 (2B) | Transcribe 2 Nano (450M) | Whisper large-v3 |
|---|---|---|---|
| License | ✅ Apache 2.0 | ✅ Apache 2.0 | ✅ MIT |
| Language count | ✅ 14 (incl. Korean) | ✅ 14 (incl. Korean) | ⚠️ 90+ |
| Word timestamps | ✅ 10 ms · same pass | ✅ 10 ms · same pass | ⚠️ separate tool needed |
| Standalone aligner | ✅ yes | ✅ yes | ❌ |
| Verbatim/clean modes | ✅ | ✅ | ❌ |
| CHiME-6 WER (vendor-reported) | ✅ 13.26 | ⚠️ 14.92 | ⚠️ 20.29 |
| Hallucination rate (HushBench) | ✅ 0.00% | ⚠️ 0.61% | n/a |

## The full FLEURS test set, run by us (382 Korean · 647 English clips)

A post that only copies vendor numbers is not a report. We ran the entire FLEURS test set on a single H100: 382 Korean and 647 English clips, 80 to 106 minutes of audio.

- Measured Korean CER: **3.49%** (vendor-published 2.28%)
- Measured English WER: **3.67%** (vendor-published 2.98%)
- Realtime factor: 11.8× / 11.0× (single stream, sequential)
- Word timestamps: emitted correctly at 10 ms resolution (the first word, "다리", timestamped at 1.2 to 1.44 s)

The measured numbers sit 1.2 pp (Korean) and 0.7 pp (English) above the vendor-published ones. Same performance tier; we read the gap as a difference in decoding conditions and normalization. What matters is the direction. The model runs in the real world, Korean is top-tier on clean read speech, and the errors cluster where you would expect them.

Where the errors cluster: first, code-switching and loanwords. "솅겐 zone" comes out as "셰인겐조", "great yarmouth" as "야머스", "rossby number" as "로스비 수". Second, English number rendering. "11:35 pm" gets spelled out as "eleven thirty-five pm". One clip was truncated mid-sentence.

The measured 11.8× comes from running ~12 s clips one at a time, sequentially. It is under different conditions than the vendor's vLLM 4,310× (long audio, continuous batching), so the two are not comparable. It is the number that says "it runs, and it lands where it should."

## 4,310× per second: why the serving economics changed

Accuracy is half the story; serving throughput is what decides on-prem adoption. Under vLLM on a single H100 for long audio, Transcribe 2 runs at 4,310× and the Nano at 8,120×. With word timestamps included it is 3,969× (an 8% drop), which the vendor calls 4.3× faster than the fastest competing open timestamp pipeline.

<figure class="fig-video"><video src="/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-race-en.mp4" poster="/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-race-en.webp" autoplay muted loop playsinline preload="metadata" aria-label="Replaying the published vLLM 1×H100 realtime factors (RTFx) at actual speed"></video><figcaption>Published RTFx from the model card (time per 10 s of audio = 10 s ÷ RTFx), replayed at actual speed. Transcribe 2 is 4.3× faster than the fastest competing open timestamp pipeline.</figcaption></figure>

Do the arithmetic once. One hour (3,600 s) of audio on a single H100 takes 3,600 ÷ 4,310 ≈ 0.83 seconds. Under a second even with word timestamps.

On-prem, "serving cost" stops being about accuracy and becomes about GPU bandwidth and batch management. For batch offline (Fast-GPU-ASR on H200) the published figures are 8,700× for the 2B and 20,000× for the Nano.

The repo ships FP8 scales (`fp8_scales.safetensors`), so the FP8 path is open.

Practically, the 2B (about 4.3 GB of weights) occupies a few percent of a single 80 GB card. One model and one endpoint serve all 14 languages, so there is no per-language endpoint fan-out.

## What this means for ThakiCloud products

**ai-platform (infrastructure) lens.** ThakiCloud's ai-platform business is serving models on Kubernetes. Transcribe 2 raises a few questions for it. First, the vLLM image (`CohereLabs/cohere-transcribe-2.0-vllm`) arrives with an OpenAI-compatible contract, so 14-language voice transcription can be exposed as one endpoint without adding a serving stack. Second, Apache 2.0 means no license friction for customer on-prem (Aegis) deployments. Third, the 4.3 GB footprint is the cheapest tier of workload from a GPU scheduling (Kueue) standpoint. At a moment when voice is gaining weight in products, "14-language ASR on-prem without a per-minute commercial bill" is a one-line addition to the ai-platform pitch.

**Paxis lens.** In Paxis agent workflows, this model slots into the voice-to-text points. Clean mode for dictation, word timestamps for subtitles and timecodes, forced-alignment mode for searching recorded archives. One model covers three use cases of the agent voice entry.

ThakiCloud released its own Korean ASR (Thaki-ASR-KO-1.7B) in October ([related post](/tech-blog/en/agentops/thaki-asr-paxis-voice-to-mission/)).

The two are layers, not rivals.

Thaki-ASR-KO-1.7B is a Korean-specialized small model; Transcribe 2 is the 14-language general-purpose layer. Where Korean-only quality is the top priority, the house model; where multilingual, noisy, far-field, or timestamps are needed, Transcribe 2.

It is a new routing candidate for the Paxis voice pipeline.

## What to check before deploying

- **FLEURS is clean read speech.** Real-world Korean (dialects, noisy settings, domain vocabulary) is not what this benchmark measures. Re-measure on your own domain audio before production adoption.
- **The measured (3.49%) and vendor-published (2.28%) figures differ by 1.2 pp.** We suspect decoding or normalization differences, but the measured run is a single condition, run once. Pinning the condition and repeating is what will settle the gap.
- **The accuracy figures are vendor-reported.** Unlike the Open ASR Leaderboard, independent re-runs are still scarce.
- **14 languages is a limit.** It does not reach Whisper's 90+ coverage. Pipelines that need low-resource languages are not served.
- **Word timestamps cost 8 to 20% of throughput.** For the Nano it is 20%. Design endpoints that separate the use cases where timestamps are mandatory from those where they are not.
- **FP8 is a separate path.** The published weights are bf16; the FP8 scales ship in the repo but need a separate serving stack (Fast-GPU-ASR and the like).

## To close

The on-prem versus commercial choice for speech recognition has been a single axis: accuracy against cost. Transcribe 2 moves both axes at once: single-digit percentage points from commercial APIs on accuracy, and open-model-leading throughput on cost. The source is the 2B model that folds word timestamps and forced alignment into one pass.

The first experiment you can run today is one: take ten recordings from your own domain (customer calls, meetings, dictation) and score them with CER the way we did on FLEURS. Put the 2B model on a single H100, run ten clips, and place the vendor figure next to your domain figure side by side. That gap is the real variable in the on-prem decision.

**Links**
- [Model (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Nano (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [vLLM serving repo](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere official blog](https://cohere.com/blog/transcribe-2)
- [Technical report](https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07)
- [Thaki-ASR-KO-1.7B (related post)](/tech-blog/en/agentops/thaki-asr-paxis-voice-to-mission/)
