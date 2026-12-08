---
title: "Cohere Transcribe 2.0: 오픈 ASR 리더십이 2B Apache 2.0으로 넘어왔다"
seo_title: "Cohere Transcribe 2.0 (2B) 리뷰: Open ASR Leaderboard 오픈웨이트 1위, Apache 2.0, day-0 vLLM 서빙"
seo_description: "Cohere가 2026년 12월 7일 Transcribe 2.0(2B)과 Nano(450M)를 Apache 2.0으로 공개했습니다. Open ASR Leaderboard 영어 7세트 평균 WER 4.39로 오픈웨이트 1위, 14개 언어(한국어 포함) 지원, vLLM day-0 서빙(1×H100 기준 4,310× 실시간 처리)까지 같은 날 열렸습니다."
excerpt: "Cohere가 12월 7일 Transcribe 2.0(2B)과 Nano(450M)를 Apache 2.0으로 공개했습니다. Open ASR Leaderboard 영어 평균 WER 4.39로 오픈웨이트 1위, 14개 언어 지원, day-0 vLLM 서빙까지 같은 날 열렸습니다."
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
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

*이 글은 10월 30일 [Nemotron 3.5 Transcribe: vLLM에서 day-0 서빙](/tech-blog/ko/dev/nemotron-3-5-transcribe/)에 이어, ASR가 LLM 서빙 스택에 들어온 이후의 두 번째 릴리스를 다룹니다.*

음성 전사(STT) 파이프라인의 베이스 모델을 고르는 팀에는 대안이 셋이었습니다. 상업 API, 30B급 오픈 모델, 그리고 API급 성능의 소형 오픈 모델. K8s 기반 AI 플랫폼에서 STT 서빙을 운영하는 엔지니어, 소버린(자체 호스팅) 고객을 위해 ASR를 셀프호스팅해야 하는 팀, 회의 녹음이나 통화 녹음에 워드 타임스탬프를 붙이고 싶은 개발자라면 이 셋 중 어디를 고를지 판단이 서지 않는 상황이 오래 이어졌습니다. 핵심 결론부터 적습니다. 2026년 12월 7일, Cohere가 **Transcribe 2.0(2B)**과 **Transcribe 2 Nano(450M)**를 Apache 2.0 라이선스로 공개했습니다. 오픈웨이트 중 가장 높은 정확도, 완전 상업 활용이 가능한 라이선스, vLLM 스택 day-0 서빙이라는 세 가지가 한 번에 들어선 첫 오픈 ASR입니다.

핵심 수치는 이렇습니다. 2026년 12월 4일 스냅샷의 Hugging Face Open ASR Leaderboard에서 영어 7세트 평균 WER 4.39(비공개 2세트 포함 9세트 평균 4.97)로 오픈웨이트 1위, 상업 API 2개(yoob ASR Pro 4.47, Zoom Scribe 4.87)에 이어 전체 3위입니다. FLEURS 14개 언어 평균 WER/CER는 2.99이고, 그중 한국어 CER는 2.28입니다. 1×H100 기준 처리량은 4,310× 실시간(RTFx)입니다. 이 글에서는 아키텍처를 뜯어보고, 서빙 스택을 실제 명령으로 확인하고, 한국어 데이터에 쓰기 전에 다시 잴 것을 나열합니다.

![Cohere Transcribe 2.0 타이틀 카드: Open ASR Leaderboard 영어 평균 WER 4.39, 오픈웨이트 1위](/assets/images/cohere-transcribe-2-fig-title.webp)

## 오픈웨이트 1위는 2B Apache 2.0이다

벤더 발표(공식 블로그) 표현을 그대로 쓰면 "오픈웨이트 음성 인식 모델 중 세계 최고"입니다. 이 주장이 선으로 서 있는 자리가 Open ASR Leaderboard입니다. 2026년 12월 4일 스냅샷 기준, 영어 9세트(공개 7 + 비공개 2) 평균 WER는 Transcribe 2.0이 4.97로 오픈웨이트 중 가장 낮습니다.

![Open ASR Leaderboard 영어 9세트 평균 WER 비교: Transcribe 2.0(4.97)이 오픈웨이트 1위](/assets/images/cohere-transcribe-2-fig-bars.webp)

같은 선두 그룹에서 상대 위치를 보면, ishiki-asr-1.0(5.02)이 0.05점 차いで 뒤를 따르고, whisper-large-v3-turbo(5.65)·Musci-ASR(5.70)·Nemotron-3.5-Transcribe-30B(6.13)·Qwen3-ASR-1.7B(6.15)·whisper-large-v3(8.24)가 그 뒤를 잇습니다. 상용 API 두 개를 뺀 오픈웨이트만 놓고 보면 1위입니다. FLEURS 14개 언어 평균에서도 같은 구조가 됩니다. Transcribe 2.0이 2.99로 오픈웨이트 1위이고, 1B 이상 오픈 모델 중 Musci-ASR(7.74)·Nemotron-3.5-Transcribe-30B(5.75)·Qwen3-ASR-1.7B(6.83)·whisper-large-v3(5.31)이 전부 그 위입니다.

장음·원거리·장문, 세 가지 어려운 조건에서도 이전 릴리스를 크게 압도합니다. 원거리 회의 녹음 벤치 CHiME-6 평균 WER는 13.26(이전 16.02)이고, Far-field ASR Leaderboard WER 8.13으로 2위와 2.21점 차입니다. 영어 장문 6세트 평균 WER는 7.77로, 이전 릴리스(14.07)의 절반 미만입니다. 배경 소음·낮은 시신비 조건을 다루는 HushBench는 이전 릴리스 48.71에서 0.00으로 내려갔고, 8개 언어 코드스위칭(SwitchLingua)은 17.31에서 7.05로 줄었습니다. 자동 벤치마크가 아닌 사람 평가에서도 이전 릴리스 대비 70.8% 선호(영어 페어와이즈)로, 평가한 11개 시스템 중 9개 이상 이기는 결과가 발표되었습니다.

![Transcribe 2.0의 세 축: 오픈웨이트 1위 정확도, Apache 2.0 완전 상업 자유, vLLM day-0 서빙](/assets/images/cohere-transcribe-2-slide-02.webp)

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/cohere-transcribe-2/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 타이밍 헤드 2개: 전사에서 강제 정렬까지

아키텍처는 엔코더-디코더입니다. conformer 스타일 오디오 인코더와 transformer 디코더, 그리고 작은 타이밍 헤드 2개(10ms 경계 헤드와 80ms CTC 헤드)로 구성됩니다. 16kHz 모노 오디오를 받고, 35초를 넘는 클립은 조용한 지점에서 자동 분할해 `audio_chunk_index`로 재조합합니다.

```mermaid
flowchart TB
    A[오디오 입력<br/>16kHz 모노, 35초 초과 시 자동 분할] --> B[conformer 스타일 오디오 인코더]
    B --> C[transformer 디코더<br/>2B / Nano 450M]
    C --> D[전사 텍스트<br/>verbatim / clean 모드]
    B --> E[타이밍 헤드 2개<br/>10ms 경계 / 80ms CTC]
    E --> F["워드 타임스탬프<br/>강제 정렬(forced alignment)"]
    C -. 언어 자동 감지 .-> G[4초 미만 클립 주의<br/>3초 미만 +0.90pp]
```

전사 모드는 두 가지입니다. 기본 `verbatim`은 "음, 음" 같은 채워말과 반복을 그대로 남기고, `clean`은 말더듬이를 제거해 독학(타자기 입력)에 가깝게 다듬습니다. 강제 정렬은 기존 전사가 있는 오디오에 인코더만 돌려 단어 위치를 돌려주는 기능입니다. 정렬되지 않은 단어는 `unaligned_words`로 사유와 함께 보고됩니다.

이전 릴리스와 경쟁 모델을 한 표로 보면 이렇습니다.

| | Transcribe 03-2026 (3월) | Transcribe 2.0 (12월) | Nemotron 3.5 (10월) |
|---|---|---|---|
| 파라미터 | 2B | 2B (Nano 450M) | 30B-A4B MoE |
| 언어 | 14 | 14 | 40 |
| Open ASR LB 영어 9세트 평균 | 6.72 | 4.97 | 6.13 |
| FLEURS 14개 언어 평균 | 5.33 | 2.99 | 5.75 |
| 지시어 제어 | ❌ | ❌ | ✅ |
| 화자 구분(diarization) | ❌ | ❌ | ✅ (동결 모델 내장) |
| 라이선스 | Apache 2.0 | Apache 2.0 | OpenMDW-1.1 |

![ASR 오픈모델 세 길 비교: 이전 2B, Transcribe 2.0(타이밍 헤드 2), Nemotron 3.5 30B-A4B](/assets/images/cohere-transcribe-2-fig-arch.webp)

Nano(450M)는 같은 핵심 기능을 1/4 크기로 가져가는 소형형입니다. 공식 모델카드는 "모든 14개 언어 평균에서 이전 2B 릴리스를 이긴다"고 발표하고, 수치는 FLEURS 4.51, 리더보드 9세트 평균 5.77, RTFx 8,120입니다.

![입출력 세 가지 모양: verbatim 전사, clean 모드, 워드 타임스탬프](/assets/images/cohere-transcribe-2-fig-io.webp)
*설명을 위해 새로 만든 가상 입력과 출력 형식 예시입니다. 실제 모델 출력이나 평가 문항이 아닙니다.*

## 서빙은 LLM 스택에서 day-0

서빙 경로는 LLM이 쓰는 것과 같은 vLLM 스택입니다. 별도 저장소 `CohereLabs/cohere-transcribe-2.0-vllm`에 vLLM 레이아웃으로 다시 포장한 가중치가 있고, Docker 이미지가 `vllm/vllm-openai:cohere-asr-v2`입니다.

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

API는 OpenAI 호환 `/v1/audio/transcriptions`입니다. LLM 서버에 붙인 클라이언트가 `model` 필드만 바꾸면 ASR를 부를 수 있는 구조입니다. vLLM 경로는 80ms CTC 타이밍 헤드를 써 워드 타임스탬프 분해능이 80ms이고, 배치 상한은 시퀀스 1,024·스텝당 토큰 16,384입니다.

1×H100 장음 조건 처리량(RTFx)은 같은 공식 표에서 비교할 수 있습니다.

![1×H100 장음 처리량 RTFx 비교: Nano 8,120, Transcribe 2.0 4,310, 워드 타임스탬프 활성화 시 3,969/6,115](/assets/images/cohere-transcribe-2-fig-bars-rtf.webp)

RTFx 4,310은 벽시계 1초에 4,310초짜리 오디오를 처리한다는 뜻입니다. 1분짜리 녹음 한 건이 대략 14ms에 처리되는 속도이고, 워드 타임스탬프를 켜도 3,969로 8%만 줄어듭니다. NVIDIA GPU에서는 `fast-gpu-asr` 경로(연속 배치 + FP8 인코더 GEMM + CUDA graphs)가 따로 준비돼 있고, 공식 모델카드는 1×B200 소배치 지연 0.14초(60초 오디오 기준)를 발표합니다. 엣지·로컬은 `mlx-audio`(Apple silicon), CrispASR GGUF(로컬 CPU/GPU), Rust 포트(`cohere_transcribe_rs`)가 있습니다. Superwhisper, Handy, Spokenly 같은 독학(타자기) 앱이 공개와 함께 연결됐습니다.

transformers 경로는 메인 브랜치 설치만 가능합니다.

```bash
pip install "transformers[torch,audio] @ git+https://github.com/huggingface/transformers.git"
```

## 손으로 확인한 것과 확인 못 한 것

2026년 12월 8일, 격리 샌드박스에서 확인 가능한 검증 세 가지를 진행했습니다.

첫째, Hugging Face API로 세 저장소(2B·Nano·vLLM 레이아웃) 실존과 파일 구성을 확인했습니다. 2B 저장소는 47개 파일로, `model.safetensors`가 4.29GB(BF16)이고 `fp8_scales.safetensors`가 37KB(fast-gpu-asr의 FP8 경로용 스케일)입니다. `alignment_tokenizer`와 `tests/samples.json`이 함께 들어 있습니다.

둘째, 설치된 transformers 5.12.0으로 모델 config를 로드했습니다. `ValueError: model type cohere_asr_v2 but Transformers does not recognize this architecture`가 나왔습니다. 즉 안정판 transformers는 이 모델을 못 알고, 메인 브랜치 설치나 vLLM 이미지가 필요합니다. "main branch only"라는 모델카드 문구가 사실임을 코드 수준에서 확인한 것입니다.

셋째, 재현 시도 중 실패한 경로를 명시합니다. 4.3GB 가중치를 로컬 Mac으로 내려받아 추론하는 것은 이 환경의 모델 스테이징 제약 때문에 수행하지 못했습니다. 따라서 이 글의 벤치마크 수치는 전부 공식 모델카드와 공식 블로그에서 확인한 벤더 발표 값입니다. 두 출처의 수치는 항목별로 일치했습니다.

## ThakiCloud 관점: ASR는 이제 LLM 큐의 워크로드

ai-platform 렌즈에서 보면, 이번 릴리스의 의미는 "더 좋은 ASR"이 아니라 워크로드 위치의 변화입니다. ASR가 별도 서빙 인프라가 아니라 LLM과 같은 vLLM 런타임·같은 GPU 큐(Kueue)·같은 OpenAI 호환 API 표면에서 도는 일급 워크로드가 됐습니다. `cohere-asr-v2` 이미지가 서빙 스택에 그대로 들어가는 형태입니다.

비용 구조도 달라집니다. BF16 가중치가 4.3GB(실측)라 1개의 중간급 GPU가 충분하고, 멀티 GPU나 80GB 메모리 요건이 없습니다. 1×H100에 4,310× 실시간 처리량이면, 분당 오디오당 GPU 비용을 API 과금과 비교할 때 셀프호스팅이 앞서는 구간이 넓어집니다.

![서빙 패러다임: ASR가 LLM 큐의 일급 워크로드로 통합되는 구조, 1×H100 4,310× RTFx, 4.3GB 가중치](/assets/images/cohere-transcribe-2-slide-06.webp) 10월 Nemotron 3.5(30B-A4B)가 "ASR는 LLM 서빙 스택에 온다"는 문을 열었다면, 이번 2B 릴리스는 그 문을 "중간급 GPU 한 장에서도 economics가 맞는" 수준으로 낮췄습니다.

라이선스는 셀프호스팅 관점에서 이전 경쟁 구도에서 벗어납니다. Apache 2.0은 상업 활용·재배포에 조건이 없으므로, 온프렘·소버린 고객 환경 배포에서 라이선스 리뷰를 거칠 필요가 없습니다. Nemotron 3.5의 OpenMDW-1.1은 제품 통합 전 조항 확인이 필요한 라이선스였습니다.

한국어는 FLEURS CER 2.28이 기준값입니다. 다만 FLEURS는 스튜디오 환경의 낭독 오디오라, 통화·회의·인터뷰 같은 실환경까지 일반화된다고 볼 수는 없습니다. 실데이터 세트에서 CER를 재측정하고, 공개된 Thaki-ASR-KO-1.7B와 Nemotron 3.5(한국어 CER 2.78)와 같은 조건에서 비교해야 합니다. 파인튜닝은 transformers 네이티브 경로(공식 문서 포함)가 열려 있습니다.

Paxis 렌즈에서도 한 줄입니다. 음성은 에이전트의 입력 채널 중 하나이고, STT 비용은 음성 기반 에이전트 실행 경제성의 최대 변수였습니다. 2B 오픈 모델이 서빙 스택 안에 들어오면서, 그 변수가 "API 과금"에서 "GPU 시간"으로 바뀝니다.

## 쓰기 전에 알아둘 네 가지

첫째, 오프라인 전용입니다. 네이티브 스트리밍이 없습니다. vLLM 위 VAD 분할 스트리밍(WebSocket)은 별도 구축 항목입니다. 실시간 대화가 목표라면 후보에서 제외됩니다.

둘째, 사용자 어휘가 없습니다. 자유 프롬프트나 커스텀 어휘 목록을 지원하지 않습니다. Nemotron 3.5의 지시어 제어(요약, 화자 귀속)도 없으므로, 도메인 고유명사나 전문 용어가 많은 데이터는 파인튜닝이나 사후 처리가 필요합니다.

셋째, 화자 구분(diarization)이 없습니다. 여러 사람이 섞인 녹음은 diarization 모델을 따로 붙여야 합니다.

넷째, 짧은 발화는 언어 자동 감지에서 약합니다. 4초 미만은 성능이 떨어지고(3초 미만 Common Voice 클립에서 WER +0.90pp, Nano는 +2.29pp), 감지 결과에 언어 라벨도 반환하지 않습니다. 짧은 발화 위주 앱이면 언어를 명시하고, VAD 세그먼트 4초 미만을 합치는 것을 권장합니다. 워드 타임스탬프 평가는 영어·프랑스어·네덜란드어만 커버됩니다.

![사용 전 제약 4가지: 오프라인 전용, 사용자 어휘 불가, 화자 구분 부재, 짧은 발화 취약](/assets/images/cohere-transcribe-2-slide-07.webp)

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/cohere-transcribe-2/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 끝으로

2026년 12월 7일, 오픈 ASR의 기준이 바뀌었습니다. 정확도(리더보드 영어 4.39, FLEURS 2.99)·라이선스(Apache 2.0)·서빙(day-0 vLLM, 1×H100 4,310×)이 한 세트로 들어온 첫 오픈 모델입니다. ASR에서 셀프호스팅이 API보다 빠르고 저렴한 구간이 생긴 것, 그리고 그 구간에 14개 언어 중 하나로 한국어가 들어 있는 것이 이번 릴리스의 실질입니다.

오늘 할 수 있는 첫 실험은 세 단계입니다. `cohere-asr-v2` 이미지를 당겨 자체 한국어 세트에서 CER와 RTFx를 쟁니다. 2위 후보(Nemotron 3.5, Qwen3-ASR)와 같은 조건의 비교 테이블을 만듭니다. 그 표가 음성 파이프라인 베이스 후보 선정의 근거가 됩니다.

![자체 데이터 검증 로드맵: cohere-asr-v2로 CER·RTFx 측정, Thaki-ASR-KO-1.7B·Nemotron 3.5·Qwen3-ASR 동일 환경 비교](/assets/images/cohere-transcribe-2-slide-08.webp)

- 모델: [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- vLLM 저장소: [CohereLabs/cohere-transcribe-2.0-vllm](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- 공식 발표: [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2)

**출처**

- Cohere, "Transcribe 2: Open-Weight Speech Recognition," cohere.com/blog/transcribe-2 (2026-12-07)
- CohereLabs, "cohere-transcribe-2.0" 모델카드, Hugging Face (Open ASR Leaderboard 스냅샷 v1.18.0, 2026-12-04)
- @cohere 발표 트윗 (RT via @hjguyhan, 2026-12-08)
