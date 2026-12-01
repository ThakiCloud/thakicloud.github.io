---
title: "Qwen-Audio-Jev: Audio Judgement Without Transcription or Parsing"
seo_title: "Qwen-Audio-Jev: Audio Judgement Without Transcription or Parsing"
seo_description: "Qwen released Qwen-Audio-Jev, an open-weight audio decision model. Instead of generating free text and parsing it, a dedicated decision head returns choice/noul/score probabilities in a single forward pass. We measured the 0.9B Jev-Tiny on one H100 across 31 task templates, including 160ms streaming decisions."
excerpt: "The ASR-transcribe, LLM-answer, parse-the-sentence pipeline collapses into a single probability vector. Qwen-Audio-Jev-Tiny (0.9B, 1.9GB bf16) took 12-14 seconds per decision on one H100 (including process start and model load), and streaming SNR converged to level 9 over 160ms x 73 steps."
date: 2026-12-01
last_modified_at: 2026-12-01
author_profile: true
toc: true
toc_label: "Table of Contents"
toc_icon: "flask"
tags:
  - qwen-audio
  - jev
  - audio-decision
  - open-weight
  - huggingface
  - metis
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/en/owm/qwen-audio-jev/"
---

There is an engineer who has to re-score call-center recordings at every moment, one who wants to classify a voice assistant's intent token by token, and one who needs to detect speaker turns in meeting recordings. This post is for them. All three share the same pipeline today. Transcribe with ASR, ask an LLM, and parse the free-text answer with rules. Transcription error leaks into the decision, and when parsing fails, the decision disappears with it.

On November 30, 2026, Qwen released Qwen-Audio-Jev as open weights. Jev (Latin judicāre, 'to judge') takes audio, a question, and an answer space, and a **dedicated decision head** returns probabilities or scores directly. No autoregressive text generation, no free-text parsing.

This post is a hands-on report: we took Jev's small variant, Jev-Tiny (0.9B parameters, 1,884MB in bf16), put it on a single H100, and ran 8 of the 31 bundled task templates. The headline result: 12-14 seconds per decision (including process start and model load), and the streaming SNR decision converged to level 9 (p=0.999999) over 73 steps of 160ms each. Keep in mind that 0.9B is a size that fits on one card.

![Abstract: an audio waveform turning into a probability bar](/assets/images/qwen-audio-jev-hero.webp)

## Where sentence parsing dies, a probability vector moves in

Jev defines "audio decision" differently from the incumbent stack. Given a question and audio, the output is not a sentence but a **structured probability**.

```mermaid
flowchart TB
  A["Audio input"] --> B["Audio encoder<br/>160M (Jev-Tiny)"]
  B --> C["Audio-to-language adaptor"]
  C --> D["Language backbone<br/>Qwen3.5-0.8B"]
  D --> E["Decision Head<br/>dedicated judge"]
  E --> F["choice: candidate probability vector<br/>noul: single yes/no probability<br/>score: level probabilities + expectation"]
```

The architecture is an audio encoder, an audio-to-language adaptor, a language backbone, and a decision head. The decisive difference is that both Jev and Jev-Tiny **omit the autoregressive text output head**. A model that produces no text has no sentence to parse and no drift-as-the-answer-grows problem. There are four decision types: choice (per-candidate probabilities), noul (a single yes/no probability for a proposition), score (level probabilities and their expectation), and streaming (a rolling decision updated every 160ms).

Put the two structures side by side and the gap is visible.

![Conventional ASR+LLM pipeline vs Jev single-forward structure](/assets/images/qwen-audio-jev-fig-arch-en.webp)

## A 35B MoE, and a 0.9B that fits on one card

Jev ships in two variants.

| | Qwen-Audio-3.1-Jev | Qwen-Audio-3.1-Jev-Tiny |
|---|---|---|
| Audio encoder | ~636M | ~160M |
| Language backbone | Qwen3.5-35B-A3B MoE (~35B total, ~3B active per token) | Qwen3.5-0.8B dense |
| Total parameters | ~35B | ~0.9B |
| Weights size | tens of GB (bf16) | 1,884MB (bf16, measured) |
| Minimum GPU | several cards | one 16-24GB card |
| Streaming decisions | yes | yes (speech activity + rolling SNR, 160ms) |

Running the full Jev needs an MoE serving stack, but validating the **shape** of the decision and prototyping is enough with Tiny. The two variants share the decision head's output contract: the same probability-vector format, so a pipeline validated on Tiny can keep its code and swap the backbone for Jev later.

The repo bundles 31 task templates: 13 choice, 8 noul, 10 score. Instrument family, dialect, emotion, language ID, sarcasm, synthetic-speech detection, speaker verification, conversational turn completion, quality/noisiness/discontinuity and other score-family audio-quality templates, plus two streaming cases (streaming_vad, streaming_snr).

## Three output shapes, one model

The same model returns different shapes depending on the template. Three measured cases, as cards:

![Three measured decision outputs: choice (bass 0.9973), noul (0.9963), score (quality 4.18/5)](/assets/images/qwen-audio-jev-fig-io-en.webp)

Choice returns a distribution over the whole candidate list. For instrument classification, bass got 0.9973 and the next candidate guitar 0.0020, effectively a point mass. Noul is a single probability for one proposition; the speaker-verification template returned 0.9963. Score returns the expectation over level probabilities plus a value mapped to a 1-5 scale; quality landed at 4.18/5 (Good 33.8% + Excellent 47.0%).

The important point: all three outputs are **just numbers**. A workflow connects as `if noul > 0.9 then ...`. The problem of an LLM answer wobbling between "yes, same person" and "it looks like the same person to me" disappears at the code level.

## Install and run: editable install and ffmpeg, that's it

The install path that actually worked on our H100 job (pytorch 2.11.0-cuda13.0 image):

```bash
git clone https://github.com/QwenAudio/Qwen-Audio-Jev
cd Qwen-Audio-Jev
pip install -e .                 # editable is required; plain pip install . fails
pip install soundfile einops psutil
pip install imageio-ffmpeg        # for environments without an ffmpeg binary
```

```python
from huggingface_hub import snapshot_download
snapshot_download("FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny",
                  local_dir="./jev-tiny", max_workers=1)
```

```bash
JEV_CHECKPOINT=./jev-tiny python examples/task_demo.py --task instrument
JEV_CHECKPOINT=./jev-tiny python examples/task_demo.py --list
```

Seven resubmissions distilled into three pitfalls. First, `pip install -e .` (editable), not `pip install .`: the processor's frontend (mel filters, audio code) resolves paths against the checkout, and a non-editable install copies the package out and is refused with "Keep the code checkout and install it with pip install -e .". Second, `ffmpeg` must be on PATH. FunASR's load_audio shells out to the binary, and the pytorch image lacks it; the imageio-ffmpeg wheel bundles one, symlinked to `~/.local/bin/ffmpeg`. Third, do not force the repo's pinned `transformers==5.3.0`: the image's transformers 5.16.1 and kernels 0.16.1 work together, and downgrading to 5.3.0 breaks the kernels API.

The 1,884MB model download took 552 seconds (about 9.2 minutes) under a 24Mbps network cap.

## One H100, 12-14 seconds per decision

Measured times across 8 templates. Conditions first, stated plainly: each task ran `task_demo.py` as a fresh process, so the wall time below includes process start, model loading (1.9GB bf16 onto the GPU), and the single forward decision. It is not pure inference latency, and it is a single run.

![Jev-Tiny wall time per task (H100 NVL, incl. process start + model load, single run)](/assets/images/qwen-audio-jev-fig-bars-en.webp)

| Task | Type | Decision | wall (s) |
|---|---|---|---|
| instrument | choice | bass, p=0.9973 | 12.7 |
| speaker_verification | noul | 0.9963 | 13.7 |
| quality | score | 3.18 → mapped 4.18/5 | 12.5 |
| noisiness | score | 2.56 → mapped 3.56/5 | 12.7 |
| audio_qa | choice | (B) She has decided..., p=0.9995 | 12.2 |
| speech_understanding | choice | (C) benefits for everyone, p=0.9994 | 12.6 |
| intent | choice | address, p=0.3363 (top-1) | 12.4 |
| streaming_snr | streaming | 73 steps, level 8→9 convergence | 13.3 |

Two shapes in the decision values are worth noting. One is intent (banking-service intent recognition). Top-1 stayed at 0.3363, with card issues at 0.184 and latest transactions at 0.077: the confidence is spread. Unlike the point-mass audio_qa, an intent task can carry divided confidence. One demo case is not generalizable, but it shows that choice outputs are distributions, not labels.

The other is audio_qa and speech_understanding. Both are four-choice questions, and the correct candidate pressed the rest below 0.0002 at 0.9994-0.9995. Tiny (0.9B) produced a point mass on both.

## 73 updates at 160ms each, while the sound plays

The streaming_snr template splits 185,760 samples of 16kHz audio (11.61 seconds) into 2,560-sample (160ms) chunks and refreshes the SNR-level decision at every step. The first step reported level 8 and the last converged to level 9 (p=0.999999). All 73 steps finished in 13.3 seconds wall clock, model load included, as noted above.

This is where the "decisive" architecture pays off. Streaming decisions do not **regenerate the whole sentence** every 160ms; they recompute the level probability over the audio-so-far, once per step. The rolling-SNR and speech-activity (streaming_vad) templates cover this mode, and per the README, Tiny's streaming output is exactly "speech-activity probability + rolling SNR level, updated every 160ms." Real-time monitoring, turn detection, and recording-quality guardrails all consume a time-series of probabilities rather than sentence-level judgments, and that is the shape Jev returns.

## On Metis Serve it is a small serving endpoint, not a job

From the ThakiCloud perspective, Tiny's signature is "a size that gets served." 1,884MB in bf16 puts it on a 16GB card for Metis Serve, and the decision head has no token-level decode loop, so per-request GPU occupancy ends in one forward. Compared to serving the ASR+LLM pipeline as three pieces (transcription endpoint + inference endpoint + parsing code), it converges to one small endpoint that returns decision probabilities.

In Paxis workflows, the probability lands directly as an agent tool output. Instead of "ask the LLM how good this recording is," the rule reads "call the quality score decision head and create a re-recording task when mapped_score is below 3.0." The decision condition moves onto the workflow code. Because the probability is a number, the decision logic is deterministic and the test is one threshold line. Caveat: this post measures Tiny only; whether the same serving economics hold for the 35B Jev is a separate measurement.

## Four things to know before you use it

1. **The timing figures are a single run and are wall time that includes process start + model load.** They must not be cited as serving latency; a resident-endpoint re-measurement is needed.
2. **There is no baseline.** This post cannot claim "faster than ASR+LLM"; no measured cost/latency of the comparison pipeline exists.
3. **Decision quality is unverified.** The audio run was the repo's bundled demo (clean single samples), not a benchmark score. Real deployment audio will show a different probability shape, like the spread intent case.
4. **The measured variant is Tiny only.** Jev (35B MoE) performance and serving characteristics are out of scope. The MIT license covers the repo code; the weights live on Hugging Face (FunAudioLLM).

## In closing

Where the design placed an LLM's free sentence for every audio judgment, an open-weight model now removes the sentence step entirely. Qwen-Audio-Jev's decision head returns probability vectors, so the parsing code disappears and the decision condition moves onto the workflow. The first experiment you can do today is one: if you have a 16GB-plus GPU, run `snapshot_download("FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny")` and `task_demo.py --task instrument`, and receive a probability vector with your own hands. On a single card, you can feel how 0.9B changes the **shape** of a decision.

- Repo: [QwenAudio/Qwen-Audio-Jev](https://github.com/QwenAudio/Qwen-Audio-Jev)
- Models: [FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) · [FunAudioLLM/Qwen-Audio-3.1-Jev](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev)
- News: [@wokalski's tweet (2026-11-30)](https://x.com/wokalski/status/2127364697682755676)
