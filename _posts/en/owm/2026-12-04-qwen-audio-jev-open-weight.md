---
title: "Qwen-Audio-Jev Open-Weight: Audio Decisions That Return Probabilities, Not Sentences"
excerpt: "Qwen open-weighted two audio decision models. A dedicated decision head returns choice, noul, and score in a single forward pass, and the 0.9B Tiny refreshes streaming decisions every 160 ms."
seo_title: "Qwen-Audio-Jev Open-Weight, Audio Decisions by Probability"
seo_description: "Qwen-Audio-Jev and Jev-Tiny open-weight release. Decision head architecture, 32 dataset-task benchmarks, 160 ms streaming, CC BY-NC-SA 4.0 weights vs MIT inference code, and on-prem serving requirements."
date: 2026-12-04
last_modified_at: 2026-12-04
author_profile: true
toc: true
toc_label: "Table of Contents"
toc_icon: "robot"
tags:
  - qwen-audio
  - jev
  - audio-decision
  - open-weight
  - voice-agent
  - onprem
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/en/owm/qwen-audio-jev-open-weight/"
---

Some people have to grade call-center recordings by quality every hour, decide within a hundred milliseconds whether a customer has finished speaking, or verify that two calls came from the same voice. Today those decisions mostly take the same path. ASR transcribes the audio, an LLM answers the question in free text, and a parser extracts the label from that sentence. Transcription errors leak into the judgment, and when parsing fails, the judgment itself disappears.

On December 1, 2026, QwenAudio (FunAudioLLM) open-weighted two models that strip the last two stages of that pipeline: Qwen-Audio-3.1-Jev and Qwen-Audio-3.1-Jev-Tiny. A dedicated decision head takes the audio, the question, and the answer space, and returns probabilities and scores in a single forward pass. Instead of writing an answer and parsing it, it reads the value from a pre-printed slot. The paper is arXiv 2610.21614, third revision on December 1.

This post is for engineers designing audio decision pipelines, and for the people deciding whether to run open-weight models on-prem. The core conclusion in one line: if your decision can be defined as structured output, Jev removes generation cost and parsing risk from the architecture, but the weights carry a non-commercial license, so commercial use needs a check first.

![Qwen-Audio-Jev open-weight release. The headline number is the paper-reported MMAU Full choice accuracy.](/assets/images/qwen-audio-jev-open-weight-fig-title-en.webp)
*Qwen-Audio-Jev open-weight release. The headline number is the paper-reported MMAU Full choice accuracy.*

## An Exam With No Essay Questions

Jev's way of handling a decision starts with the shape of the question. The input order has four parts: the question, the answer space (candidate list, proposition, or scale), the audio, and the decision token. Once encoding is done, the model does not write an answer. It reads the decoder state at the decision token position and turns it into an output through three affine projections. The choice projection is 64-dimensional, noul is 1, and score is 10. With a hidden size of 2048, that is 64x2048, 1x2048, and 10x2048.

Three decision primitives cover everything. Choice picks one of 2 to 64 candidates and returns the per-candidate probability distribution (softmax) plus the argmax option. Noul judges one true/false proposition and returns a sigmoid probability in 0 to 1, with the threshold set outside the model. Score rates an ordered 2 to 10-level scale and returns the probability-weighted expectation. On a 1 to 5 scale, the expectation maps directly onto a 1 to 5 rating.

Output tokens: zero. There is no sentence to generate, nothing to parse, and the degradation that comes with longer autoregressive answers is gone by construction. The one contract to remember: multiple questions each require a separate forward pass. One question per pass, for now.

![What the three decision primitives (choice, noul, score) return. Task shapes from the repo examples; probability values are illustrative.](/assets/images/qwen-audio-jev-open-weight-fig-io-en.webp)
*What the three decision primitives (choice, noul, score) return. Task shapes from the repo examples; probability values are illustrative.*

## In Plain Terms

Jev is an exam with no essay questions. Only multiple choice (choice), true/false (noul), and scoring (score). The grader does not re-read a paragraph. It reads the value from a slot printed on the answer sheet. If the old pipeline is an exam that makes you write an essay and then makes a person re-read it to judge, Jev is an exam designed only for objective formats, reading the value straight from the sheet.

That metaphor carries through this post. "The value in the slot" is the choice candidate probability, the noul proposition probability, and the score expectation.

## A Backbone That Wakes Only 3B of 35B, With the Text Head Removed

Both models share the same parts: audio encoder, audio-to-language adapter, language backbone, decision head. The differences are scale, attention, and serving mode.

```mermaid
flowchart TB
  A["Audio input<br/>16 kHz"] --> B["Audio encoder<br/>Jev ~636M (full attention)<br/>Tiny ~160M (160 ms local attention)"]
  B --> C["Audio-to-language adapter<br/>frame grouping + projection"]
  D["Question + answer space<br/>choice, noul, score spec"] --> E
  C --> E["Language backbone<br/>Jev: Qwen3.5-35B-A3B MoE (~3B active)<br/>Tiny: Qwen3.5-0.8B dense"]
  E --> F["Decision token<br/>full-clip: decide, streaming: decide_streaming (160 ms)"]
  F --> G["Decision head<br/>three linear projections"]
  G --> H["choice<br/>candidate probabilities (softmax)"]
  G --> I["noul<br/>proposition probability (sigmoid)"]
  G --> J["score<br/>expected level"]
```

Jev pairs a ~636M audio encoder (full attention) with the Qwen3.5-35B-A3B MoE backbone: 40 layers, hidden 2048, 256 experts with 8 active per token, ~35B total and ~3B active. It handles complete-clip decisions only, no streaming. Jev-Tiny pairs a ~160M encoder with the Qwen3.5-0.8B dense backbone (24 layers, hidden 1024) and supports both complete-clip and streaming. The 160 ms local attention in the Tiny encoder is the core of streaming.

The biggest structural choice in both models is dropping the autoregressive text output head. A model that emits no text has no sentence to parse. And the decision head is, literally, three linear projections. That one line is what "the model decides instead of writing" actually means. Training is two stages: first an audio-understanding SFT (captioning, open-ended QA, audio grounding, multiple choice) to prepare the backbone, then a joint SFT of encoder, adapter, backbone, and head once the decision head is attached. Each example activates only the loss of its required primitive.

## What Remains After Removing Transcribe, Generate, and Parse

The old pipeline's cost is split across three stages: ASR transcription errors leaking into the decision, the LLM's output tokens generating an answer sentence, and the failure handling of parsing that sentence with rules. Jev compresses all three into the audio encoder and the decision head.

![The old pipeline transcribes, generates an answer sentence, then parses it. Jev takes audio, question, and answer space, and reads probabilities and scores straight from the decision head.](/assets/images/qwen-audio-jev-open-weight-fig-arch-en.webp)
*The old pipeline transcribes, generates an answer sentence, then parses it. Jev takes audio, question, and answer space, and reads probabilities and scores straight from the decision head.*

The price is specifying the answer space up front. An answer that is not on the sheet cannot be chosen. An open-ended question like "how does this sound to you?" becomes a choice decision only after you fix the candidates. If the decision can be structured, this architecture pays. If the task must stay open-ended, it does not.

The repo README gives median latencies for resident inference: Jev 0.320 to 0.346 s, Jev-Tiny 0.046 to 0.048 s, against 4.372 to 15.718 s for Gemini 3.1 Pro API calls including network overhead. Put in operational terms, a decision in tens to hundreds of milliseconds removes that cost from the wait time of an agent loop.

## What the Paper Measured Across 32 Dataset-Tasks

The complete-clip evaluation spans 32 dataset-task configurations: 15 choice, 7 noul, 10 score. Streaming evaluation (AISHELL-4 voice activity, rolling SNR) is separate from these 32.

![Two choice benchmarks (MMAU Full, MMSU) and one noul benchmark (VoxCeleb1-O speaker verification). All three values are accuracies reported by the paper.](/assets/images/qwen-audio-jev-open-weight-fig-bars-en.webp)
*Two choice benchmarks (MMAU Full, MMSU) and one noul benchmark (VoxCeleb1-O speaker verification). All three values are accuracies reported by the paper.*

| Benchmark (type) | Metric | Jev | Jev-Tiny |
|---|---|---|---|
| MMAU Full (choice, 10,000 questions) | accuracy | 79.23 | 71.79 |
| MMSU (choice) | accuracy | 82.38 | 66.58 |
| MMAR (choice) | accuracy | 67.70 | 52.90 |
| FLEURS-20 (choice, language ID) | accuracy | 99.10 | 40.10 |
| VoxCeleb1-O (noul, speaker verification) | accuracy / EER | 94.20 / 5.66 | 93.23 / 6.85 |
| Smart Turn (noul, turn completion, 31,527 clips) | accuracy | 96.39 | 95.49 |
| NISQA overall (score) | NMAE / Pearson | 0.1110 / 0.8164 | 0.1090 / 0.8057 |
| MELD (choice, emotion) | accuracy / macro-F1 | 56.85 / 38.84 | 53.93 / 33.24 |

The nuance behind the numbers matters more. Jev's MMAU 79.23 combines the 1,000 public-answer questions (MMAU-mini) with the 9,000 hidden-answer questions, divided by 10,000. The NISQA overall NMAE of 0.1110 corresponds to a 0.4439 MOS-point error. The paper also measures stability under candidate reordering: Jev's mean accuracy changes by less than 0.3 points between native order and a 64-slot rotation, with semantic consistency above 91%. Candidate order is not a bias here. Jev-Tiny drops 5.9 to 8.5 points under the same conditions.

## Tiny Refreshes a Decision Every 160 ms

Jev-Tiny streaming cuts 16 kHz audio into 160 ms chunks (2,560 samples). After each chunk it inserts a decide_streaming token and produces another decision from that state. Each decision uses only current and preceding audio, so it is causal. The evaluation is a recording replay, not a real-time latency measurement. Keep that distinction.

On AISHELL-4 voice activity (VAD), 1,441 audio clips produced 286,310 decision readouts: accuracy 92.03, F1 95.67, recall 97.35, EER 18.35, threshold 0.20 (fixed after selecting on validation F1). Rolling SNR used 360 clips, 29,736 readouts, estimating the preceding 1.28 s window on 10 levels (from minus 10 dB to 30 dB). Level MAE 0.6348, exact-level accuracy 53.13, within one level 88.79.

These two tasks are the "ears" of a voice agent pipeline. Whether the customer is still speaking (VAD), whether noise is present (rolling SNR), and whether the turn has ended are all noul/score decisions at a 160 ms interval. Smart Turn completion at 96.39% (paper-reported) is the same breed.

## Serving Economics: What One 80 GB Card Covers

The GPU setup described here uses Linux, Python 3.10 to 3.12, CUDA builds of PyTorch and TorchAudio, Transformers 5.3.0, FFmpeg, and one visible GPU.

**December 7 update.** Jev-Tiny also runs decisions on CPU in float32 with the native Hugging Face backend. After following the [Tiny CPU setup](https://github.com/QwenAudio/Qwen-Audio-Jev/blob/d8e6060e33ad4b343cfa898734869b07887d684b/docs/environment.md#run-jev-tiny-on-cpu), run this from the SDK checkout to classify the bundled instrument recording:

```bash
qwen-audio-jev --backend hf --gpus 0 --checkpoint "$JEV_CHECKPOINT" --input examples/choice.json
```

The vLLM path goes through the FunASR integration. The repo's validation record ran the official examples on one 81,559 MiB (~80 GB) GPU with max_model_len 2048 and max_num_seqs 2, using gpu memory utilization 0.88 for base and 0.30 for Tiny. That is roughly 72 GB and roughly 24 GB: base nearly fills an 80 GB card, and Tiny starts serving on a 24 GB card. Tiny's 0.9B parameters in bf16 weigh about 2 GB (1,884 MB in our earlier hands-on report), small enough to share a card with other small models.

The 35B-A3B MoE serving profile is worth remembering. Per-token compute is 3B-class, but memory holds the full 35B. Capacity, not FLOPs, is the bottleneck: a typical MoE serving profile. So "only 3B wakes up, so it is cheap" is true for compute and wrong for memory. From a vLLM perspective, the custom decision head means the official backend is the FunASR vLLM integration, and multiple questions are per-question passes, so the batch unit is the question. SGLang has no official validation.

From DaKikCloud's ai-platform perspective, if a customer's on-prem environment needs an audio decision endpoint, base is one 80 GB GPU and Tiny is one 24 GB card. Pairing Tiny decisions with other small models on the same 24 GB card is a workable combination.

## Weights Non-Commercial, Code MIT: Reading the License

The most important line of this release is the license. Both HF model cards (3.1-Jev, 3.1-Jev-Tiny) state that the weights are CC BY-NC-SA 4.0 and that the accompanying code keeps its original licenses. The GitHub repo's LICENSE is MIT. The paper itself is CC BY 4.0.

| Item | License | On-prem, internal | Commercial use |
|---|---|---|---|
| Model weights (Jev, Tiny) | CC BY-NC-SA 4.0 | OK | NC: non-commercial, derived weights also SA |
| Inference code (GitHub) | MIT | OK | OK |
| Paper (arXiv 2610.21614) | CC BY 4.0 | OK | OK |

The NC clause is what splits the serving decision. Running it for internal operations and R&D is fine; selling decisions to external customers as a commercial service requires resolving the restriction. The resolution is a separate agreement with the rights holders, not the license itself, and before that, "internal use" and "commercial use" need legal review. Do not forget SA either: if you fine-tune the weights, the derived weights carry the same license. The MIT code means you can modify the pipeline freely, but the range of the weights it carries does not change.

## Where This Model Sits in Paxis and ai-platform

Three seats in the Paxis lens. First, choice, noul, and score are exactly the structured output an agent needs. In agent workflows, "the LLM writes JSON and a validator checks it" is the structured-output gate pattern DaKikCloud already uses, and the decision head is the end of that design lineage: reading probabilities directly removes the parsing-failure failure path. Second, 160 ms streaming VAD and rolling SNR are the sensory layer of a voice agent pipeline. "Has the user finished speaking?" is a noul, "is there noise?" is a score, and one model refreshes both at the same interval. Third, the three primitives become a reusable interface for gate design: choice for candidate routing, noul for binary policy gates, score for quality ratings.

Two items remain in the ai-platform lens. The on-prem serving economics of a 3B-active MoE (previous section), and the fact that the non-commercial license enters as a product constraint. Raising the weight license to an independent field in the model registry, so the platform itself answers "can this model serve a commercial customer?", should become the norm in the open-weight era of NC weights.

## What It Has Not Answered Yet

Five items remain. First, the non-commercial weight license, covered above. Second, the generalization limit of single-forward-pass decisions: multiple questions need per-question passes, open-ended judgment is outside the interface, and a decision that cannot pre-specify its answer space cannot be converted. Third, the limits of the benchmarks themselves: MMAU and MMSU are curated multiple-choice formats that may differ from real decision distributions, and multi-cue integration (MMAR 67.70) and emotion (MELD 56.85) are clearly lower. Jev-Tiny shows a large gap in language identification (FLEURS-20 40.10). Fourth, streaming evaluation is a replay, not real-time latency. The paper has no latency or throughput numbers; the README medians are all the published figures exist. Fifth, threshold dependence. In In-the-Wild synthetic speech detection, Jev's false-negative rate at a fixed 0.5 threshold is 59.31% with a ROC AUC of 72.55%. Tasks that must not be decided by a single threshold actually exist.

## To Close

The value of this release is the shape of the decision, not the benchmark scores. A decision that can be defined as choice, noul, or score can now remove generation and parsing from its architecture. Zero output tokens, zero parsing failures, in exchange for the duty to specify the answer space. That exchange is worth it for the right tasks.

Two things to remember. The weights are non-commercial, so check the license before any commercial service, and multiple questions are still per-question passes. The first experiment you can run today: pick one repeating decision in your pipeline, write its answer space as choice candidates or a noul proposition, and run Tiny on a 24 GB card, starting with 160 ms streaming turn detection.

- Paper: [Qwen-Audio-Jev: A Unified Interface for Audio Decisions](https://arxiv.org/abs/2610.21614) (arXiv 2610.21614, CC BY 4.0)
- Code (MIT): [github.com/QwenAudio/Qwen-Audio-Jev](https://github.com/QwenAudio/Qwen-Audio-Jev)
- Weights (CC BY-NC-SA 4.0): [Qwen-Audio-3.1-Jev](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev) / [Qwen-Audio-3.1-Jev-Tiny](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) / [ModelScope](https://modelscope.cn/models/FunAudioLLM/Qwen-Audio-3.1-Jev)
