---
title: "모델은 필드만, 문서는 엔진이: 학교 문서 요청을 JSON 으로 옮기는 ThakiEdu-Document-1.7B 공개"
seo_title: "ThakiEdu-Document-1.7B-v0.1: 교사의 문서 작성 요청에서 학교 양식 필드를 뽑는 한국어 1.7B LoRA"
seo_description: "Qwen3-1.7B LoRA 어댑터가 held-out 229문항에서 사실 보존 0.985, 숫자 정확도 0.9971 로 27B 교사(0.990, 1.0)와 비열등했습니다. 학습·평가는 합성 데이터이고 한컴오피스 실기기 호환은 검증하지 않았습니다."
excerpt: "Qwen3-1.7B LoRA 어댑터가 held-out 229문항에서 사실 보존 0.985, 숫자 정확도 0.9971 로 27B 교사(0.990, 1.0)와 비열등했습니다. 학습·평가는 합성 데이터이고 한컴오피스 실기기 호환은 검증하지 않았습니다."
date: 2026-12-02
tags:
  - information-extraction
  - small-language-model
  - korean
  - education
  - hwpx
  - lora
  - research-preview
permalink: /ko/research/thakiedu-document-1p7b-school-forms/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 후속 글입니다. 같은 1.7B 베이스로 만든 [행정 도구 호출 어댑터](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)와 짝을 이룹니다.*

교사는 가정통신문, 상담 일정 안내, 예산 품의서 같은 문서를 자주 씁니다. 요청은 대개 메신저 투로 옵니다. "다음 주 수요일 3학년 현장체험학습 안내문, 참가비 만이천 원, 회신은 금요일까지" 같은 식입니다. 이 문장을 언어 모델에 주고 문서 전체를 쓰게 하면 그럴듯한 글이 나오지만, 날짜가 바뀌거나 금액 자릿수가 틀리거나 요청에 없던 내용이 끼어듭니다.

그래서 역할을 나눴습니다. 모델은 요청문에서 **문서 양식의 필드 값만 JSON 으로 뽑고**, 문서 파일(.hwpx)은 결정론 엔진이 만듭니다. Qwen3-1.7B 위에 학습한 LoRA 어댑터 **ThakiEdu-Document-1.7B-v0.1** 은 held-out 229문항에서 사실 보존 0.985, 숫자 정확도 0.9971 로 사내 27B 교사 모델(0.990, 1.0)과 비열등했습니다. 다만 학습·평가 요청문은 모두 합성이고 만든 파일을 한컴오피스(한글)에서 열어 보는 검증은 하지 않았습니다. 이 글은 방법, 결과, 그리고 이 숫자를 어디까지 믿어야 하는지를 다룹니다.

모델: [ThakiCloud/ThakiEdu-Document-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Document-1.7B-v0.1) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

![ThakiEdu-Document-1.7B 타이틀 카드](/assets/images/thakiedu-document-1p7b-school-forms-fig-title.webp)

## 모델은 필드 값만 뽑고 문서 파일은 엔진이 씁니다

지원하는 문서는 8종입니다. 가정통신문(현장체험학습), 학부모 상담 일정 안내, 방과후학교 신청서, 교직원 출장 복명서, 예산 집행 품의서, 학교운영위원회 회의록 요약, 시설 보수 요청 공문, 학생 표창 추천서입니다. 유형마다 고정 스키마가 있고 모델은 그 스키마 키로 JSON 객체 하나를 냅니다.

![기존 방식과 필드 추출 방식 비교](/assets/images/thakiedu-document-1p7b-school-forms-fig-arch.webp)
*언어 모델이 문서 전체를 쓰면 숫자와 날짜가 문장 속에 섞여 검증하기 어렵습니다. 필드 추출 방식은 값만 JSON 으로 받아 검증한 뒤 엔진이 문서를 만듭니다.*

날짜는 모델이 계산하지 않습니다. "다음 주 수요일" 같은 표현을 그대로 옮기고 응용 코드가 기준일을 받아 ISO 날짜로 바꿉니다. 달력 계산을 모델 밖으로 빼면 모델이 틀릴 수 있는 곳이 하나 줄어듭니다. 문서 파일은 같은 저장소의 `examples/document/thaki_hwpx/` 엔진이 만듭니다. 이 엔진은 Apache-2.0 이고 파이썬 표준 라이브러리만 씁니다.

![요청문에서 필드 JSON 으로 바뀌는 예시](/assets/images/thakiedu-document-1p7b-school-forms-fig-io.webp)
*설명을 위해 새로 쓴 요청문입니다. 출력은 형식 예시이며 평가 문항이 아닙니다.*

## 27B 교사의 만점 답만 골라 1,660행으로 학습했습니다

학습 데이터는 사내에서 서빙하는 Qwen3.8-27B(NVFP4) 교사 모델의 출력 가운데 채점 만점인 것만 남겨 만들었습니다(거부 샘플링). 만점은 필드 값과 숫자가 모두 맞고 근거 없는 값과 요청에 없던 부수 정보가 0이고 날짜 원문을 그대로 유지한 경우입니다. 요청문도 사내 템플릿과 같은 27B 모델이 작성한 합성 문장입니다. AI 허브 데이터는 쓰지 않았습니다.

학습 행은 1,660개입니다. LoRA r=16, α=32, dropout 0.05, 전 선형 모듈, 학습률 2e-4, 실효 배치 16, 300 step 이고 seed 는 20261130 입니다. GPU 1장에서 331초 걸렸습니다. 학습과 평가 모두 추론 모드를 껐습니다(`enable_thinking=False`).

## held-out 229문항에서 27B 교사와 비열등했습니다

평가 기준은 학습 전에 사전등록했습니다. held-out 229문항을 같은 채점기로 세 모델에 적용했습니다. 사실 보존(fact_preserve)은 요청문에 있는 사실이 출력 필드에 맞게 옮겨졌는지, 숫자 정확도(num_acc)는 금액·인원 같은 숫자가 정확한지를 봅니다.

| 지표 | 기준 | 이 모델 | 27B 교사 | 학습 전 베이스 |
|---|---|---|---|---|
| render_ok (최소 HWPX 검사) | 0.99 이상 | 1.0 | 1.0 | 1.0 |
| 사실 보존 | 0.95 이상 | **0.985** | 0.990 | 0.851 |
| 숫자 정확도 | 0.98 이상 | 0.9971 | 1.0 | 0.768 |
| 근거 없는 필드 비율 | 0.02 이하 | 0.0 | 0.0 | 0.0189 |
| 부수 정보 유출 문항 비율 | 0.05 이하 | 0.0 | 0.0 | 0.0786 |

![held-out 사실 보존과 숫자 정확도 막대 그래프](/assets/images/thakiedu-document-1p7b-school-forms-fig-bars.webp)
*학습 전 베이스는 숫자 정확도 0.768 이었고 학습한 1.7B 어댑터는 0.9971 로 27B 교사(1.0)에 가까워졌습니다.*

문항별로 (모델 − 교사) 사실 보존 차이를 평균하면 −0.0049 이고 짝 신뢰구간 95% 는 [−0.0122, 0.0017] 입니다. 사전등록한 비열등 기준은 하한 −0.03 이상이었고 이를 통과했습니다. 1.7B 가 교사보다 조금 낮지만, 그 차이는 정해 둔 허용 폭 안에 있습니다.

## 체크포인트를 고정한 뒤 seed 와 요청문 구조를 바꿔 다시 쟀습니다

공개 체크포인트는 결과를 보기 전에 seed 20261130 으로 고정했습니다. 그 뒤 확증 평가를 따로 사전등록하고 추가 seed 2개가 더 좋게 나와도 바꾸지 않는다는 조건을 두었습니다.

먼저 같은 held-out 에서 seed 3개의 사실 보존은 0.985, 0.98, 0.9882 였습니다. 다음으로 학습에 없던 요청문 구조 4종(공문 개조식, 표, 이메일, 회의록 발췌)으로 독립 세트 S2 240문항을 만들었습니다.

| S2 지표 (240문항) | 기준 | seed 20261130(공개) | 20261201 | 20261202 |
|---|---|---|---|---|
| render_ok | 0.99 이상 | 1.0 | 1.0 | 1.0 |
| 사실 보존 | 0.95 이상 | 0.9831 | 0.9819 | 0.9836 |
| 숫자 정확도 | 0.98 이상 | 0.9917 | 0.9868 | 0.991 |
| 근거 없는 필드 비율 | 0.02 이하 | 0.0013 | 0.0006 | 0.0013 |
| 부수 정보 유출 문항 비율 | 0.05 이하 | 0.0042 | 0.0042 | 0.0042 |

S2 에서 공개 체크포인트와 교사의 사실 보존 차이는 평균 +0.0032, 95% 신뢰구간 [−0.0046, 0.0109] 였습니다. seed 간 사실 보존 폭은 held-out 0.0082, S2 0.0017 로 기준(0.03 이하) 안이었습니다. 마지막으로 레포 코드 없이 공개 패키지 파일과 베이스 모델만으로 새 컨테이너에서 예제 5건을 돌려 JSON 파싱, 스키마 검증, .hwpx 구조 검사를 모두 통과했습니다. 일곱 개 확증 게이트를 모두 통과해 판정은 DOC17_RELEASE_OK 입니다.

## 이 숫자를 어디까지 믿어야 하나

**모든 수치는 합성 요청문에서 나왔습니다.** 실제 교육청·학교 요청문으로 일반화되는지는 재지 않았습니다. 지역이나 학교마다 다른 양식은 지원하지 않습니다.

**교사에게 유리한 평가 조건이 있습니다.** S2 요청문과 교사 출력이 같은 27B 모델에서 나왔습니다.

**render_ok 는 한컴오피스 호환 지표가 아닙니다.** 모델 출력이 최소 HWPX 구조 검사를 통과했는지만 봅니다. 만든 .hwpx 를 한컴오피스(한글) 실기기에서 열어 보는 검증은 하지 않았습니다.

**학생 표창 추천서가 가장 약합니다.** held-out 에서 추천서의 텍스트 사실 보존은 0.9355 였습니다. 학습 데이터에 추천서 행이 1개뿐이었습니다. 추천서 보강 학습은 후속 버전 연구로 따로 진행 중이고 이 체크포인트에는 들어 있지 않습니다.

**스키마 검증은 형식 검사입니다.** 값이 요청문과 맞는지는 쓰는 쪽이 확인해야 합니다. 8개 유형 밖 문서나 스키마 밖 필드는 내지 않습니다.

## 공개 패키지와 검증

공개 저장소(Apache-2.0)에는 LoRA 어댑터, 어댑터 설정, 모델 카드, 예제(`infer_peft_hwpx.py`, `infer_cases5.py`), HWPX 엔진, 파일별 sha256 목록이 있습니다. 베이스는 `Qwen/Qwen3-1.7B` 리비전 `70d244cc` 를 그대로 씁니다. 학습 데이터, 평가 문항, 예측 파일은 넣지 않았습니다.

공개 뒤에는 인증 정보가 없는 새 환경에서 저장소를 익명으로 내려받았습니다. 어댑터 sha256 이 기록값과 같았고 베이스 가중치 샤드도 공개 리비전과 같은 파일이었습니다. `infer_cases5.py` 의 가상 요청 5건(가정통신문, 상담 안내, 방과후 신청서, 예산 품의서, 시설 보수 공문)이 모두 JSON 파싱, 스키마 검증, .hwpx 구조 검사를 통과했습니다. 5건은 동작 확인이지 성능 지표가 아닙니다.

## 끝으로

ThakiEdu-Document-1.7B 는 문서를 직접 쓰지 않고 필드 값만 뽑아, 1.7B 크기로도 held-out 사실 보존 0.985 로 27B 교사와 비열등했습니다. 다키클라우드는 이 구조를 학교 안에서 도는 문서 작성 보조 기능으로 검토합니다. 남은 과제는 실제 요청문 평가, 한컴오피스 실기기 확인, 추천서 보강입니다. 직접 써 본다면 `infer_cases5.py` 로 자기 학교의 요청 문장 몇 개를 넣고 나온 JSON 값이 요청문과 맞는지부터 확인하는 것을 권합니다.

## 데이터 출처와 이용 조건

- 학습 데이터: 합성(사내 템플릿 + 사내 Qwen3.8-27B 작성 요청문). AI 허브 데이터를 쓰지 않았습니다.
- 베이스: Qwen/Qwen3-1.7B(Apache-2.0). 베이스 저작권은 원저작자에게 있습니다.
- 시리즈: [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) · [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/) · [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/) · [4편 1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/) · [5편 전체 구조](/tech-blog/ko/research/building-thakiedu-model-ecosystem/) · [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- 함께 공개한 글: [리랭커 v0.2](/tech-blog/ko/research/thakiedu-reranker-v02-serving-negatives/) · [부서 Top-3 분류기](/tech-blog/ko/research/thakiedu-classifier-top3-department-recommendation/) · [안전 분류기 INT8](/tech-blog/ko/research/thakiedu-safety-int8-onnx-cpu/)
