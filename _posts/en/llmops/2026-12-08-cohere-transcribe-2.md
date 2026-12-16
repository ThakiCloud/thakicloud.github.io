---
title: "Serving Cohere Transcribe 2 and Nano with vLLM"
seo_title: "Serving Cohere Transcribe 2 and Nano with vLLM | ThakiCloud"
seo_description: "Cohere reported 4,310 seconds of audio per second on one H100. A caller waiting for a single transcript needs a separate latency measurement."
excerpt: "Cohere reported 4,310 seconds of audio per second on one H100. A caller waiting for a single transcript needs a separate latency measurement."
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

An archive team has thousands of recordings to transcribe by morning. A support agent needs the last call on screen before taking the next one. They can use the same model and still need different performance tests.

## Choosing an output

Cohere released the 2B Transcribe 2 and 450M Nano under Apache 2.0. Both support 14 languages, word timestamps and a choice between verbatim and cleaned-up transcripts.

![Transcription models and output options](/tech-blog/assets/images/cohere-transcribe-2-fig-io-en.webp)

## How much audio fits in a batch?

The reported 4,310× real-time figure adds up audio duration across files on one H100. It would be a mistake to promise a 14-millisecond turnaround for one minute of audio on that basis. Word timestamps bring the reported rate to 3,969×. Use that figure when planning a searchable archive that jumps to the original speech.

![Aggregate audio throughput with and without timestamps](/tech-blog/assets/images/cohere-transcribe-2-fig-bars-rtf-en.webp)

## Starting the server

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

Try one short recording first. Then submit a mix of durations concurrently and record queue time separately from total audio processed. For a comparison using Transformers, install the following packages.

```bash
pip install "transformers[torch,audio] @ git+https://github.com/huggingface/transformers.git"
```

## Sources and further reading

- [Nemotron 3.5 Transcribe](/tech-blog/en/dev/nemotron-3-5-transcribe/)
- [cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [cohere-transcribe-2.0-vllm](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2)
