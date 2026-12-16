---
title: "Cohere Transcribe 2와 Nano를 vLLM으로 실행하기"
seo_title: "Cohere Transcribe 2와 Nano를 vLLM으로 실행하기 | ThakiCloud"
seo_description: "2B와 450M 모델의 기능, 단어별 시간 정보, 배치 처리량을 비교합니다. 녹음 한 건의 응답 시간은 별도로 측정해야 합니다."
excerpt: "2B와 450M 모델의 기능, 단어별 시간 정보, 배치 처리량을 비교합니다. 녹음 한 건의 응답 시간은 별도로 측정해야 합니다."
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
permalink: /ko/llmops/cohere-transcribe-2/
categories: [llmops]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/cohere-transcribe-2/"
audiobook: "https://drive.google.com/file/d/1HXmZbW0z8HXMaGnemOP2fWCKMRfuilO6/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

전사할 녹음이 수천 건 쌓여 있다면 한 시간에 몇 건을 끝내는지가 중요합니다. 상담원이 통화를 마친 뒤 기록을 기다린다면 한 건의 결과가 돌아오는 시간이 더 중요합니다. Transcribe 2의 성능표를 읽을 때도 두 기준을 구분해야 합니다.

## 2B와 450M 모델이 지원하는 기능

코히어는 Transcribe 2와 Nano를 Apache 2.0으로 공개했습니다. 두 모델은 14개 언어를 지원하며, 전사문에 단어별 시간 정보를 붙일 수 있습니다. 원래 발화를 살리거나 읽기 편하게 정리하는 출력 방식도 선택할 수 있습니다.

![음성 입력에서 얻을 수 있는 전사문과 시간 정보](/tech-blog/assets/images/cohere-transcribe-2-fig-io.webp)

## 초당 오디오 4,310초의 의미

코히어가 H100 한 장에서 보고한 4,310배는 일정 시간 동안 처리한 전체 오디오 길이를 나타냅니다. 여러 파일을 묶어 처리한 값이므로 1분짜리 파일 하나가 14밀리초 만에 돌아온다는 뜻은 아닙니다.

단어별 시간 정보를 켠 경우 같은 지표는 3,969배였습니다. 긴 녹음에서 원문을 찾아 듣는 기능이 필요하면 이 설정으로 처리 가능한 양을 계산해야 합니다.

![단어별 시간 정보 사용 여부에 따른 처리량](/tech-blog/assets/images/cohere-transcribe-2-fig-bars-rtf.webp)

## vLLM 서버를 띄우는 예시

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

실행 후에는 짧은 파일 하나로 첫 응답을 확인하고, 여러 길이의 녹음을 동시에 넣어 대기 시간과 처리량을 따로 기록합니다. 아래는 Transformers 경로로 비교할 때 필요한 패키지입니다.

```bash
pip install "transformers[torch,audio] @ git+https://github.com/huggingface/transformers.git"
```

## 참고 자료

- [Nemotron 3.5 Transcribe: vLLM에서 day-0 서빙](/tech-blog/ko/dev/nemotron-3-5-transcribe/)
- [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [CohereLabs/cohere-transcribe-2.0-vllm](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2)

<details markdown="1">
<summary>그림 더 보기</summary>

- [성능 비교](/tech-blog/assets/images/cohere-transcribe-2-fig-bars.webp)
- [슬라이드 2](/tech-blog/assets/images/cohere-transcribe-2-slide-02.webp)
- [인포그래픽 1](/tech-blog/assets/images/posts/news/cohere-transcribe-2/nlm-infographic-1.webp)
- [구조도](/tech-blog/assets/images/cohere-transcribe-2-fig-arch.webp)
- [슬라이드 6](/tech-blog/assets/images/cohere-transcribe-2-slide-06.webp)
- [슬라이드 7](/tech-blog/assets/images/cohere-transcribe-2-slide-07.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/cohere-transcribe-2/nlm-infographic-2.webp)
- [슬라이드 8](/tech-blog/assets/images/cohere-transcribe-2-slide-08.webp)

</details>
