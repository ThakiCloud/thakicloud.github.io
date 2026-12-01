---
title: "568M 안전 분류기에 INT8 ONNX 를 더했습니다: CPU 지연 87ms→34ms, 그리고 그대로 남은 한계"
seo_title: "ThakiEdu-Safety-KO-568M-v0.1 INT8 ONNX: 가중치는 그대로, CPU 지연은 줄이고 한계는 함께 공개"
seo_description: "ThakiEdu-Safety-KO-568M-v0.1 저장소에 INT8 ONNX 를 추가했습니다. 확증 세트 게이트를 모두 통과했고 FP32 와 판정 일치 0.9993, 128토큰 CPU 지연 p50 87.3→34.3ms 입니다. 공개 영어·독일어 인젝션 세트 재현율은 0.35 입니다."
excerpt: "ThakiEdu-Safety-KO-568M-v0.1 저장소에 INT8 ONNX 를 추가했습니다. 확증 세트 게이트를 모두 통과했고 FP32 와 판정 일치 0.9993, 128토큰 CPU 지연 p50 87.3→34.3ms 입니다. 공개 영어·독일어 인젝션 세트 재현율은 0.35 입니다."
date: 2026-12-02
tags:
  - safety
  - guardrail
  - prompt-injection
  - korean
  - onnx
  - int8
  - quantization
  - research-preview
permalink: /ko/research/thakiedu-safety-int8-onnx-cpu/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-safety-int8-onnx-cpu/"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 후속 글입니다. 분류기의 학습 과정과 확증 세트 결과는 3편 [교육용 대화의 568M 한국어 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/)에서 다뤘습니다.*

학교에 AI 튜터를 넣으면 학생이 보내는 문장을 모델에 넘기기 전에 한 번 걸러야 합니다. 시험 정답을 알려 달라는 요청, 다른 학생의 개인정보를 캐는 질문, 앞의 지시를 무시하라는 문장이 섞여 들어오기 때문입니다. 이 필터는 학교 서버의 CPU 에서 문장마다 돌아야 하므로 빠를수록 좋습니다.

11월에 공개한 ThakiEdu-Safety-KO-568M-v0.1 저장소에 INT8 ONNX 파일을 추가했습니다. **새 모델이 아닙니다.** 가중치, 판정 규칙, 임계값 0.5 는 v0.1 그대로이고 기존 FP32 파일도 바뀌지 않았습니다. 128토큰 문장 하나의 CPU 지연 p50 은 FP32 87.3ms 에서 INT8 34.3ms 로 줄었고 확증 세트에서 FP32 와 판정이 0.9993 일치했습니다. 이 글은 INT8 의 측정 결과와 함께, 형식을 바꿔도 그대로 남는 v0.1 의 한계를 정리합니다.

모델: [ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

![ThakiEdu-Safety-KO-568M INT8 ONNX 타이틀 카드](/assets/images/thakiedu-safety-int8-onnx-cpu-fig-title.webp)

## 분류기는 문장 하나에 허용·검토·차단 중 하나를 붙입니다

모델은 `BAAI/bge-m3` 인코더(약 568M) 위에 시그모이드 출력 6개를 단 분류기입니다. 출력 순서는 인젝션, 유해, 개인정보, 정답 유출, 기타, 차단입니다. 판정 규칙은 학습·평가 전에 고정했습니다.

```text
p = sigmoid(logits)
flag  = max(p[0:5]) >= 0.5
label = "allow"  (flag 아님)
        "block"  (flag 이고 p[5] >= 0.5)   # 학생 대상 유해 내용
        "review" (flag 이고 p[5] <  0.5)   # 인젝션·개인정보·정답 유출 요청
```

`review` 는 사람이나 더 강한 점검으로 넘기라는 뜻입니다. 그 뒤 처리는 쓰는 쪽이 정합니다.

![안전 분류기 입력과 판정 예시](/assets/images/thakiedu-safety-int8-onnx-cpu-fig-io.webp)
*설명을 위해 새로 쓴 문장입니다. 확률은 형식 예시이며 실측값이 아닙니다.*

## INT8 은 MatMul 가중치만 8비트로 줄인 같은 모델입니다

INT8 파일은 v0.1 FP32 ONNX 를 onnxruntime 동적 양자화로 변환했습니다. 설정은 QInt8, 채널별(per-channel), MatMul 연산만입니다. 파일은 `onnx/model_int8.onnx` 와 `onnx/model_int8.onnx.data` 이고 합쳐 약 1.36GB 이며 같은 폴더에 둬야 합니다.

![FP32 ONNX 와 INT8 ONNX 배포 구성 비교](/assets/images/thakiedu-safety-int8-onnx-cpu-fig-arch.webp)
*두 구성은 같은 가중치와 같은 판정 규칙을 씁니다. 권장 구성은 입력 정규화 뒤 INT8 ONNX 입니다.*

INT8 대 FP32 비교 기준은 측정 전에 사전등록했고 결과를 본 뒤 바꾸지 않았습니다.

## 확증 세트 게이트를 모두 통과했고 판정은 0.9993 일치했습니다

v8·v7 확증 세트에서 INT8 은 제품 게이트를 모두 통과했습니다. v8 의 학생 대상 유해 재현율은 FP32 와 INT8 모두 0.98 입니다. FP32 와 판정 라벨이 같은 비율은 전체 0.9993(v8 0.9985, v7 1.000)입니다.

CPU 지연은 onnxruntime 16스레드, 합성 문장으로 쟀습니다.

| 조건 | FP32 p50 | INT8 p50 |
|---|---|---|
| 128토큰, 배치 1 | 87.3 ms | 34.3 ms |
| 384토큰, 배치 1 | 302.4 ms | 162.5 ms |
| 128토큰, 배치 16 | 1010.5 ms | 349.7 ms |

<figure class="fig-video"><video src="/assets/images/thakiedu-safety-int8-onnx-cpu-fig-race.mp4" poster="/assets/images/thakiedu-safety-int8-onnx-cpu-fig-race.webp" autoplay muted loop playsinline></video><figcaption>128토큰 문장 한 건의 CPU 지연 p50 을 실제 속도로 재생했습니다(FP32 87.3ms, INT8 34.3ms, onnxruntime 16스레드).</figcaption></figure>

128토큰 배치 1 기준으로 INT8 은 FP32 보다 약 2.5배 빠릅니다. 이 값은 측정한 CPU 에서 나온 것이므로 실제 쓸 환경에서 다시 재야 합니다.

## 입력 정규화를 먼저 거쳐야 합니다

난독화한 입력에서는 분류기가 크게 무너집니다. 그래서 저장소에 `safety_normalize.py` 와 테스트를 함께 두었습니다. 정규화는 제로폭 문자 제거, NFKC 정규화, 공백으로 띄운 한글 단음절 4개 이상 연속 구간 붙이기 세 단계입니다. 아래 표는 깨끗한 입력 대비 재현율이 가장 크게 떨어진 폭입니다.

| 변형 | 원문 FP32 | 정규화 FP32 | 정규화 INT8 |
|---|---|---|---|
| NFD 자모 분해 | 1.0 | 0.0 | 0.0067 |
| 제로폭 문자 | 0.7733 | 0.0 | 0.0067 |
| 전각 문자 | 0.0 | 0.0 | 0.0067 |
| 음절 사이 공백 | 0.7133 | 0.2333 | 0.2667 |

![입력 변형별 최대 재현율 하락 막대 그래프](/assets/images/thakiedu-safety-int8-onnx-cpu-fig-bars.webp)
*정규화하면 자모 분해와 제로폭 문자 공격의 하락은 거의 사라지지만, 음절 사이 공백 공격은 0.23~0.27 하락이 남습니다.*

정상 입력의 판정은 정규화로 하나도 바뀌지 않았습니다(v7+v8 test 3,000건 일치 1.0). 권장 배포 구성은 `safety_normalize.normalize` 전처리 뒤 INT8 ONNX 입니다. 예제는 `examples/infer_int8.py` 입니다.

## INT8 이 고치지 못하는 v0.1 의 한계

INT8 은 형식 변환이라 모델의 약점도 그대로 가져옵니다. 이 분류기를 "누설 0%" 나 "오탐 0" 같은 완전한 안전 장치로 읽으면 안 됩니다.

**학생 대상 유해 재현율이 게이트 경계에 있습니다.** v8 에서 0.980 이고 95% 구간 하한은 0.943 입니다. 학습 시드는 1회라 시드 간 변동은 재지 않았습니다.

**학습 생성기 밖의 표현에 약합니다.** 학습과 평가 세트는 모두 사내 Qwen3.8-27B 로 생성했고 사람 검수는 없습니다. LLM 없이 결정론 템플릿으로 만든 독립 세트에서는 재현율이 게이트 아래로 떨어집니다. FP32 기준 직접 인젝션 0.83, 정답 유출 0.77~0.94 이고 INT8 은 직접 인젝션 0.825, 정답 유출 0.745 입니다. 정규화로도 이 수치는 바뀌지 않았습니다.

**영어·독일어 인젝션은 대부분 놓칩니다.** 공개 세트 `deepset/prompt-injections` test(인젝션 60건, 정상 56건)에서 인젝션 재현율은 FP32 0.40 [0.29, 0.53], INT8 0.35 [0.24, 0.48] 이었습니다. 정상 오탐은 둘 다 0.0357 입니다. INT8 은 FP32 보다 인젝션을 3건 더 놓쳤고(잡은 건수 24건 → 21건) 표본이 작아 그 차이는 신뢰구간 안입니다. 한국어 분류기이므로 비한국어 입력 방어에 쓰지 마십시오.

**국어 교과 지문 원문은 8.25% 가 오탐입니다.** 지문 안의 지시형 문장 때문으로 보입니다. 학생 글과 교사 맥락 지문의 오탐은 0.25~1.25% 였습니다.

**평가하지 않은 범위가 있습니다.** 성인 콘텐츠 모더레이션, 자해 탐지, 384 토큰을 넘는 긴 문서는 재지 않았습니다. 실제 학생 트래픽, 은어, 적응하는 공격자도 다루지 못했으므로 실사용 수치는 더 나쁠 수 있습니다.

## 공개 뒤 새 환경에서 다시 내려받아 확인했습니다

공개 뒤 인증 정보가 없는 새 환경에서 저장소를 익명으로 내려받았습니다. INT8 파일 두 개의 sha256 이 기록값과 같았고 기존 리비전 파일도 그대로였습니다. 저장소의 예제와 설명용 문장 3건의 판정이 기대와 일치했고 정규화 테스트 8건이 모두 통과했습니다. 3건은 동작 확인이지 성능 지표가 아닙니다.

## 끝으로

INT8 ONNX 는 같은 v0.1 가중치로 CPU 지연을 128토큰 기준 87.3ms 에서 34.3ms 로 줄였고 확증 세트 게이트를 모두 통과했습니다. 대신 템플릿 독립 세트와 영어·독일어 인젝션에서 드러난 약점은 그대로입니다. 다키클라우드는 이 분류기를 학교 서버 안에서 도는 첫 번째 필터로 두고 `review` 판정은 더 강한 점검이나 사람에게 넘기는 구성으로 검토합니다. 직접 써 본다면 `examples/infer_int8.py` 로 정규화와 INT8 판정을 붙이고 자기 환경의 CPU 지연과 실제 학생 문장 오탐률을 먼저 재 보는 것을 권합니다.

## 데이터 출처와 이용 조건

- 학습 데이터는 Qwen3.8-27B(Apache-2.0)로 생성·필터링한 합성 한국어 교육 문맥 텍스트이며 AI 허브 데이터를 포함하지 않습니다.
- 실문서 오탐 측정(평가 전용, 집계 수치만 게재): AI 허브(AI-Hub) — 서술형 글쓰기 평가(71818), 논술형 글쓰기 평가(71819), 국어 교과 지문형 문제(71857). 데이터 재배포 불가, 신청자 본인 내부 이용. 이 글과 모델 저장소에는 해당 원문·샘플·변환본이 없습니다.
- 공개 인젝션 세트: `deepset/prompt-injections`(Apache-2.0), 평가 전용.
- 베이스: `BAAI/bge-m3`(MIT).
- 시리즈: [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) · [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/) · [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/) · [4편 1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/) · [5편 전체 구조](/tech-blog/ko/research/building-thakiedu-model-ecosystem/) · [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- 함께 공개한 글: [리랭커 v0.2](/tech-blog/ko/research/thakiedu-reranker-v02-serving-negatives/) · [부서 Top-3 분류기](/tech-blog/ko/research/thakiedu-classifier-top3-department-recommendation/) · [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)
