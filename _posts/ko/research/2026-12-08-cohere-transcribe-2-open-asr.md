---
title: "Transcribe 2: 오픈 음성인식이 상용 API를 추월한 날"
seo_title: "Cohere Transcribe 2(2B, Apache 2.0) 오픈 ASR 검증 · Open ASR Leaderboard 오픈 1위, vLLM 단일 H100 4,310배 실시간, FLEURS 한국어 실측"
seo_description: "코히어가 2026-12-07에 Apache 2.0으로 공개한 2B 오픈웨이트 음성인식 모델 Transcribe 2. Open ASR Leaderboard 7세트 평균 4.39 WER로 오픈 모델 1위, vLLM 단일 H100에서 4,310배 실시간 처리. ThakiCloud가 FLEURS 테스트 세트 전체(한국어 382 · 영어 647 클립)로 실측 검증했습니다."
excerpt: "음성인식(ASR)의 선택지는 오랫동안 두 개였습니다. 정확하지만 분당 과금되고 데이터가 밖으로 나가는 상용 API, 그리고 무료로 굴리지만 정확도와 처리량에서 한참 뒤지는 오픈 모델. 코히어가 12월 7일 Apache 2.0로 공개한 Transcribe 2(2B)는 그 격차를 한 번에 줄였습니다. 오픈 모델 중 최저 WER에, 단일 H100에서 1초에 오디오 4,310초를 전사합니다. ThakiCloud는 FLEURS 테스트 세트 전체(한국어 382 · 영어 647 클립)를 직접 돌려 검증했고, 10ms 워드 타임스탬프가 서빙 economics에 주는 의미까지 정리했습니다."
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
canonical_url: "https://thakicloud.com/tech-blog/ko/research/cohere-transcribe-2-open-asr/"
categories: [research]
author_profile: true
toc: true
---
법정 속기사를 상상해 보세요. 말하는 사람을 듣는 동안 글자로 옮겨 적고, 각 단어가 언제 나왔는지 시간까지 기록해 놓는 일입니다. 나중에 "그 단어가 언제 나왔지"라고 물으면 녹음 파일을 다시 듣지 않고 시간만 알려줍니다. 음성인식(ASR, Automatic Speech Recognition) 모델도 같은 세 가지 일을 하지만, 그동안 전사(번역이 아니라 글자 그대로 옮기는 것)는 모델이, 시간 기록은 별도 도구(강제정렬, forced alignment)가 맡았습니다. 두 번의 패스, 두 번의 오류 누적이 그 대가였습니다.

코히어가 2026년 12월 7일에 공개한 Transcribe 2는 그 속기사를 2B 파라미터의 단일 모델 하나로 합쳤습니다. Apache 2.0 라이선스, 14개 언어, 전사와 동일한 인코더 패스에서 10ms 해상도의 워드 타임스탬프까지 돌려주며 같은 헤드를 별개의 강제정렬기도로 쓸 수 있습니다. 발표 시점 기준 Hugging Face Open ASR Leaderboard의 오픈 모델 1위(7세트 평균 4.39 WER)이고 vLLM으로 단일 H100을 돌리면 1초에 오디오 4,310초를 전사하는 실시간 배속(4,310×)을 냅니다.

이 글은 온프렘(사내) 음성 파이프라인을 운용하는 AI 인프라 엔지니어, 그리고 "상용 API를 계속 쓸 것인가, 오픈 모델로 갈아탈 것인가"를 결정하려는 개발자를 위한 검증 보고입니다. 핵심 결론을 먼저 적으면, 오픈 ASR이 상용 API와 정확도 격차를 한 자리 수(퍼센트)로 줄인 데다 서빙 처리량까지 앞섰기 때문에 온프렘 음성 파이프라인의 기본값이 이번주에 바뀝니다. 다만 이 결론은 깨끗한 읽은 말(clear speech) 기준이며, 실제 한국어 현장 성능은 이 글의 실측 섹션에서 따로 다룹니다.

![Cohere Transcribe 2(2B) · 정확도와 처리 속도 모두 상용 API 수준에 도달한 첫 오픈 ASR](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig1-title.webp)
*Cohere Transcribe 2(2B) · 정확도와 처리 속도 모두 상용 API 수준에 도달한 첫 오픈 ASR*

## 쉽게 말하면

Transcribe 2는 "글자를 쓰면서 시계도 보는 속기사"입니다. 기존 오픈 모델은 글자만 쓰는 쪽입니다(Whisper 계열). 상용 API는 글자를 잘 쓰지만 시계(타임스탬프)가 비공개이거나 별도 요금입니다. Transcribe 2는 글자를 잘 쓰고(오픈 모델 최저 WER), 시계도 같은 눈으로 봅니다(동일 패스 10ms 타임스탬프), 그리고 "이 글자가 녹음 어디에 있었나"를 거꾸로 찾는 일(강제정렬)도 같은 눈으로 보는 것입니다. 이 세 가지가 하나의 인코더 패스에서 나오기 때문에, 서빙 비용이 두 패스짜리보다 낮은 이유입니다.

![같은 패스에서 전사 텍스트와 10ms 워드 타임스탬프를 함께](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig2-io.webp)
*같은 오디오 패스에서 전사 텍스트와 10ms 해상도 워드 타임스탬프를 함께 돌려줍니다. 예시는 모델카드 quickstart 실측 출력입니다.*

## 한 번의 패스로 전사와 시간 기록을 함께

모델은 두 크기입니다. 2B 파라미터의 Transcribe 2와 450M의 Transcribe 2 Nano. Nano도 같은 기능 묶음(14개 언어, 워드 타임스탬프, 언어 감지, verbatim/clean 모드)을 갖는 변형입니다. 지원 언어는 영어·프랑스·독일·이탈리아·스페인·포르투갈·그리스·네덜란드·폴란드·중국어(만다린)·일본어·한국어·베트남어·아랍어 14개입니다.

아키텍처는 Conformer 계열 인코더-디코더입니다. FastConformer 인코더(회전 위치부호, QK 정규화, SwiGLU, RMSNorm)가 음성 특징을 뽑고 lightweight Transformer 디코더(그룹드 쿼어 어텐션, GQA)가 토큰을 생성하는 구조입니다. 인코더에는 두 개의 작은 헤드가 달려 있는데, 이 헤드가 단어 시간을 10ms 해상도로 정하는 장치입니다. 그래서 타임스탬프가 별도 패스가 아니라 전사의 부산물입니다.

![전사·타임스탬프·강제정렬, 하나의 패스](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig3-arch.webp)
*이전 방식은 전사 후에 별도 강제정렬(forced alignment) 패스를 돌렸지만, Transcribe 2는 전사와 같은 인코더 패스에서 워드 타임스탬프(10ms)를 읽어냅니다. 같은 헤드가 별개의 강제정렬 도구로도 동작합니다.*

두 가지 출력 모드가 있습니다. verbatim은 말한 그대로(거의, 그리고, 같은 filled와 반복 포함)를 남기고 clean은 문장을 다듬어 냅니다. 언어는 자동 감지하거나 14개 코드(ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) 중 하나로 고정하는 방식입니다.

서빙 경로는 OpenAI 호환입니다. vLLM 전용 모델 레포(`CohereLabs/cohere-transcribe-2.0-vllm`)를 띄우면 `/v1/audio/transcriptions` 엔드포인트가 열립니다.

```mermaid
flowchart TB
    A[음성 오디오 16kHz] --> B[vLLM 서빙<br/>packed-frame 인코더]
    B --> C["/v1/audio/transcriptions<br/>(OpenAI 호환)"]
    C --> D[전사 텍스트]
    C --> E[워드 타임스탬프 10ms]
    B -.별계 정렬.-> F[강제정렬 모드로 재사용<br/>텍스트+오디오→시간]
```

## 깨끗한 말에서는 오픈 모델 최저, 소음에서는 상용과 붙음

정확도 수치는 벤더(Cohere)가 공개한 것입니다. 이 한 마디만 먼저 드리면, 독립 재실행은 아직 많지 않은 영역입니다.

Open ASR Leaderboard 영어 7세트 평균 WER(낮을수록 좋음) 기준, Transcribe 2는 4.39%로 오픈 모델 중 최저입니다. 전작(03-2026, 6.26%) 대비 1.87%p, Whisper large-v3(7.84%) 대비 3.45%p입니다. Nano(5.22%)도 Whisper large-v3보다 앞서는 수치입니다. 상용 API 둘(yoob ASR Pro, Zoom Scribe)이 오픈 모델 전체보다 위에 있지만, 전체 순위에서 Transcribe 2는 3위입니다.

![Open ASR Leaderboard 영어 7세트 평균 WER](/assets/images/posts/research/cohere-transcribe-2-open-asr/fig4-bars.webp)
*2B의 Transcribe 2가 오픈 모델 중 최저 WER(4.39)이고, 450M Nano도 Whisper large-v3보다 앞섭니다.*

다국어(FLEURS 14개 언어 평균)는 2.99%로, Microsoft MAI-Transcribe-2와 ElevenLabs Scribe v3와 0.3%p 이내입니다. 한국어 개별 수치는 FLEURS 기준 CER 2.28%로, 14개 언어 중 상위권입니다(이 수치가 진짜인지 아래 실측에서 확인합니다).

정말 격차가 큰 곳은 소음·원거리(far-field)입니다. CHiME-6(원거리 대화, 잡음)에서 13.26%로 ElevenLabs Scribe v3(21.50%)보다 38%, Whisper large-v3(20.29%)보다 35% 적은 오류를 냅니다. Far-field ASR Leaderboard는 1위(8.13%, 2위 Ishiki-ASR-1.0보다 2.21%p 앞선 것)입니다. 코드스위칭(SwitchLingua)도 7.05%로 Nemotron 3.5(19.77%)의 오류를 64% 줄인 수치입니다.

비음성 오디오에 환각을 내는 빈도(HushBench)는 0.00%입니다. 전작은 48.71%였습니다. 전화·인터뷰 녹음처럼 말하지 않는 구간이 긴 오디오를 돌릴 때 이게 실용적입니다.

영어 오디오에서 전작과 쌍대 비교한 인간 선호 평가에서는 70.8%로 Transcribe 2가 선호됐습니다. WER로는 안 보이는 '듣기에 자연스러운가' 차이를 사람이 확인한 값입니다.

| 속성 | Transcribe 2 (2B) | Transcribe 2 Nano (450M) | Whisper large-v3 |
|---|---|---|---|
| 라이선스 | ✅ Apache 2.0 | ✅ Apache 2.0 | ✅ MIT |
| 언어 수 | ✅ 14개 (한국어 포함) | ✅ 14개 (한국어 포함) | ⚠️ 90+개 |
| 워드 타임스탬프 | ✅ 10ms · 동일 패스 | ✅ 10ms · 동일 패스 | ⚠️ 별도 도구 필요 |
| 강제정렬기 겸용 | ✅ 가능 | ✅ 가능 | ❌ |
| verbatim/clean 모드 | ✅ | ✅ | ❌ |
| CHiME-6 WER (벤더 보고) | ✅ 13.26 | ⚠️ 14.92 | ⚠️ 20.29 |
| 환각 빈도 HushBench | ✅ 0.00% | ⚠️ 0.61% | 미공개 |

## FLEURS 전체 테스트 세트를 돌렸습니다 (한국어 382 · 영어 647 클립)

벤더 수치를 그대로 옮기는 글은 보고가 될 수 없는 글입니다. FLEURS 테스트 세트 전체, 한국어 382개와 영어 647개, 오디오 80~106분치로 단 하나의 H100에서 돌려 본 결과입니다.

- 한국어 실측 CER: **3.49%** (벤더 공개 2.28%)
- 영어 실측 WER: **3.67%** (벤더 공개 2.98%)
- 실시간 배속: 11.8× / 11.0× (단일 스트림 순차 전사)
- 워드 타임스탬프: 10ms 해상도로 정상 출력 ("다리" = 1.2~1.44초)

실측이 벤더 공개 수치보다 1.2%p(한국어), 0.7%p(영어) 높은 값입니다. 같은 등급의 성능이며, 디코딩 조건과 정규화 방식의 차이로 보는 쪽입니다. 중요한 것은 방향입니다. 이 모델은 실제 환경에서 돌아, 깨끗한 말 기준 한국어가 최상위권이고, 오류가 나는 곳은 예측 가능한 지점에 몰려 있습니다.

오류가 몰린 곳을 보면, 첫째 코드스위칭과 외래어입니다. "솅겐 zone"을 "셰인겐조"로, "great yarmouth"를 "야머스"로, "rossby number"를 "로스비 수"로 옮기는 식입니다. 영어 숫자 표기도요. "11:35 pm"을 "eleven thirty-five pm"처럼 풀어 쓰는 편입니다. 한 클립에서는 문장 중반에서 끝나는 절단도 관찰된 사례입니다.

실측 11.8×는 12초짜리 클립을 하나씩 순서대로 돌린 값입니다. 벤더의 vLLM 4,310×(장시간 오디오, 연속 배치)와 조건이 다르니, 비교 대상이 될 수 없는 값입니다. "돌고, 제자리에 앉는다"를 보여주는 숫자입니다.

## 1초에 4,310초: 서빙 economics가 바뀐 이유

정확도 격차도 있지만, 이 모델의 서빙 처리량이 온프렘 채택을 결정하는 축입니다. vLLM 단일 H100에서 장시간 오디오 기준 Transcribe 2는 4,310×, Nano는 8,120×입니다. 워드 타임스탬프를 함께 내도 3,969×입니다(8% 감소). 경쟁 오픈 파이프라인 중 가장 빠른 것보다 4.3배 빠르다는 것이 벤더의 주장입니다.

<figure class="fig-video"><video src="/assets/images/posts/research/cohere-transcribe-2-open-asr/fig5-race.mp4" poster="/assets/images/posts/research/cohere-transcribe-2-open-asr/fig5-race.webp" autoplay muted loop playsinline preload="metadata" aria-label="vLLM · 1×H100 공개 실시간 배속(RTFx)을 실제 속도로 재생"></video><figcaption>모델카드 공개 RTFx(10초 오디오당 처리 시간 = 10초 ÷ RTFx)를 실제 속도로 재생했습니다. Transcribe 2가 워드 타임스탬프를 포함한 가장 빠른 경쟁 오픈 파이프라인보다 4.3배 빠릅니다.</figcaption></figure>

셈을 한 번 해 보죠. 1시간(3,600초) 오디오를 단일 H100으로 전사하면 3,600 ÷ 4,310 ≈ 0.83초입니다. 타임스탬프를 함께 내도 1초가 채 안 걸리는 값입니다. 온프렘에서 "서빙 비용"이 정확도가 아니라 GPU 대역폭과 배치 관리가 되는 영역입니다. 배치 오프라인(Fast-GPU-ASR, H200)에서는 8,700×, Nano는 20,000×입니다. FP8 스케일(`fp8_scales.safetensors`)이 모델 레포에 들어 있어, FP8 경로가 열려 있는 셈입니다.

실용적으로, 2B(가중치 약 4.3GB)는 단일 80GB 카드의 몇 %도 차지하지 않는 수준입니다. 다국어 서빙을 위한 언어별 엔드포인트 분리가 필요 없고 14개 언어를 하나의 모델·하나의 엔드포인트로 돌리는 구조입니다.

## ThakiCloud 제품 적용 시사점

**ai-platform(인프라) 렌즈.** ThakiCloud의 ai-platform은 K8s 위에서 모델 서빙을 사업으로 하는 팀입니다. Transcribe 2는 그 사업에 몇 가지 물음을 안기는 변수입니다. 첫 번째, vLLM 이미지(`CohereLabs/cohere-transcribe-2.0-vllm`)는 OpenAI 호환 컨트랙트로 올라오기 때문에 서빙 스택 추가 없이 엔드포인트 하나로 14개 언어 음성 전사를 노출 가능한 구조입니다. 두 번째, Apache 2.0이므로 고객 온프렘(Aegis) 배포에서도 걸림돌이 될 수 없는 라이선스입니다. 세 번째, 4.3GB footprint는 GPU 스케줄링(Kueue) 관점에서 가장 싼 등급의 워크로드입니다. 음성이 제품에서 차지하는 비중이 커지는 지금, "14개 언어 ASR을 상용 API 월액 없이 온프렘으로"라는 제안은 ai-platform의 제안서에 한 줄 더하는 수준입니다.

**Paxis 렌즈.** Paxis는 에이전트 워크플로에서, 음성을 텍스트로 바꾸는 지점에 이 모델을 넣는 자리입니다. dictation(문장 입력)은 clean 모드, 자막·타임코드는 워드 타임스탬프, 녹음 아카이브 검색은 강제정렬 모드. 한 모델로 에이전트 음성 입구의 세 가지 유즈케이스를 커버하는 구조입니다.

ThakiCloud는 10월에 자체 한국어 ASR(Thaki-ASR-KO-1.7B)을 공개한 바 있습니다([관련 글](/tech-blog/ko/agentops/thaki-asr-paxis-voice-to-mission/)). 둘은 경쟁이 아니라 층(layer)입니다. Thaki-ASR-KO-1.7B는 한국어 특화 소형 모델이고 Transcribe 2는 14개 언어 범용 레이어입니다. 한국어 전용 품질이 최우선인 지점에는 자체 모델, 다국어·소음·원거리·타임스탬프가 필요한 지점에는 Transcribe 2. Paxis 음성 파이프라인의 라우팅에 추가할 후보가 된 것입니다.

## 배포 전에 볼 것

- **FLEURS는 깨끗한 읽은 말입니다.** 실제 한국어(방언, 혼잡 환경, 전문 용어) 성능은 이 벤치의 수치가 아닙니다. 현장 도입 전에 자체 도메인 오디오로 재측정해야 하는 영역입니다.
- **실측(3.49%)과 벤더 공개(2.28%)의 1.2%p 격차가 있습니다.** 디코딩·정규화 조건 차이를 의심하지만, 이 글의 실측은 단일 조건 한 번의 실행입니다. 조건을 고정하고 반복해야 격차의 귀추가 가려지는 지점입니다.
- **정확도 수치는 벤더 보고입니다.** Open ASR Leaderboard와 달리, 독립 재실행은 아직 많지 않은 편입니다.
- **14개 언어는 제한입니다.** Whisper(90+개)의 다국어 커버리지에는 미치지 못하는 수준입니다. 소규모 언어가 필요한 파이프라인에는 부적합입니다.
- **워드 타임스탬프는 처리량에 8~20% 비용을 겁니다.** Nano에서는 20%입니다. 타임스탬프가 필수인 지점과 아닌 지점을 나누어 엔드포인트를 설계할 만합니다.
- **FP8은 별도 경로입니다.** 공개 가중치는 bf16 기준이며, FP8 스케일이 레포에 포함되어 있지만, fast-gpu-asr 같은 별도 서빙 스택을 요구하는 경로입니다.

## 끝으로

음성인식의 온프렘/상용 선택은 그동안 "정확도 vs 비용"의 단일 축이었습니다. Transcribe 2는 정확도 축에서 상용 API와 한 자리 수 격차, 비용 축에서 오픈 모델 최강 처리량이라는 두 축을 동시에 움직인 모델입니다. 2B에 워드 타임스탬프와 강제정렬을 한 패스로 합친 것이 그 원천입니다.

오늘 바로 할 수 있는 첫 실험은 하나입니다. 자신의 도메인 오디오(고객 통화, 회의, 독음) 10개를 FLEURS처럼 CER로 재어 보는 것입니다. 2B 모델을 단일 H100에 올리고 10개 클립을 돌려 벤더 수치와 자기 도메인 수치를 나란히 놓고 비교하는 일입니다. 그 차이가 온프렘 도입의 실제 결정 변수입니다.

**링크**
- [모델 (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Nano (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [vLLM 서빙 레포](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere 공식 블로그](https://cohere.com/blog/transcribe-2)
- [기술 리포트](https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07)
- [Thaki-ASR-KO-1.7B (관련 글)](/tech-blog/ko/agentops/thaki-asr-paxis-voice-to-mission/)
