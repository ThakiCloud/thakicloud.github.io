---
title: "Testing Cohere Transcribe 2 on 382 Korean recordings"
seo_title: "Testing Cohere Transcribe 2 on 382 Korean recordings | ThakiCloud"
seo_description: "Our Korean FLEURS character error rate was 3.49%, compared with Cohere’s 2.28%. Text normalization is one variable worth isolating."
excerpt: "Our Korean FLEURS character error rate was 3.49%, compared with Cohere’s 2.28%. Text normalization is one variable worth isolating."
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
lang: en
---

We transcribed 382 Korean clips and 647 English clips on one H100. In both languages our error rate exceeded Cohere’s published FLEURS figure.

| Language | Metric | ThakiCloud | Cohere report |
|---|---|---:|---:|
| Korean | Character error rate (CER) | 3.49% | 2.28% |
| English | Word error rate (WER) | 3.67% | 2.98% |

## What counts as an error?

The Korean gap was 1.21 percentage points and the English gap 0.69. Korean scoring counts characters while English scoring counts words. The lower Korean number cannot tell us which language the model recognizes better.

![Transcript and word timestamps from the same recording](/tech-blog/assets/images/posts/research/cohere-transcribe-2-open-asr/fig-io-en.webp)

Take the Korean phrase for thirty minutes. A reference might spell out the number while the recognizer writes “30” followed by the unit. That can produce several character edits for the same spoken phrase.

Rescore the saved transcripts with matched rules for numerals, spacing and punctuation before changing decoding settings. Until the evaluations agree on those details, the cause of the gap remains uncertain.

## Moving from read speech to calls

For meetings and customer calls, collect a separate sample with overlapping voices, names and numbers. Check the errors in those fields directly. One wrong digit can matter more to the caller than several differences in spacing.

## Sources and further reading

- [Connecting Korean speech recognition to Paxis](/tech-blog/en/agentops/thaki-asr-paxis-voice-to-mission/)
- [cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [cohere-transcribe-2.0-vllm](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere official blog](https://cohere.com/blog/transcribe-2)
- [Technical report](https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07)
