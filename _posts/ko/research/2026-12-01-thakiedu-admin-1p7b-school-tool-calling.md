---
title: "학교 행정 요청을 도구 호출로 바꾸는 1.7B 어댑터: ThakiEdu-Admin 공개"
seo_title: "ThakiEdu-Admin-1.7B: 학교 행정 요청을 도구 호출 JSON 으로 바꾸는 한국어 1.7B LoRA"
seo_description: "Qwen3-1.7B LoRA 어댑터가 봉인 holdout strict 정확도 0.82(3 seed 평균 0.8108)로 27B 기준 모델 0.685 를 넘었습니다. 같은 데이터로 학습한 27B LoRA(0.9075)보다는 낮고, 독립 세트는 형식·인자 복사 위주라는 한계가 있습니다."
excerpt: "Qwen3-1.7B LoRA 어댑터가 봉인 holdout strict 정확도 0.82(3 seed 평균 0.8108)로 27B 기준 모델 0.685 를 넘었습니다. 같은 데이터로 학습한 27B LoRA(0.9075)보다는 낮고, 독립 세트는 형식·인자 복사 위주라는 한계가 있습니다."
date: 2026-12-01
tags:
  - tool-calling
  - function-calling
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /ko/research/thakiedu-admin-1p7b-school-tool-calling/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/"
audiobook: "https://drive.google.com/file/d/1VFpJkEGMLsILGh6gdaCUE_wTr-nm2EqY/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

**요약.** 학교 행정 요청 한 문장을 받아 `{"tool": ..., "args": {...}}` 형태의 도구 호출 JSON 한 줄로 바꾸는 Qwen3-1.7B LoRA 어댑터 **ThakiEdu-Admin-1.7B-v0.1** 을 공개합니다. 대표 지표는 봉인 holdout 400문항의 strict 정확도입니다. 도구 이름, 인자 키, 정규화한 인자 값이 모두 맞아야 정답으로 칩니다. 공개 체크포인트는 **0.820**, 3 seed 평균은 0.8108 이었습니다. 같은 문항을 같은 프롬프트로 받은 27B 기준 모델은 0.685 였습니다.

다만 같은 데이터 계열로 학습한 27B LoRA 는 0.9075 로 더 높았습니다. 이 27B 어댑터는 공개하지 않고 연구 자산으로 남겨 둡니다. 결정론 템플릿으로 만든 독립 세트에서 1.7B 는 strict 0.98 안팎을 기록했습니다. 이 세트는 주로 형식 준수와 인자 값 복사를 재므로, 업무 이해력의 근거로 읽어서는 안 됩니다.

모델: [ThakiCloud/ThakiEdu-Admin-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

---

## 1. 왜 행정 도구 호출인가

교무실 업무의 상당 부분은 정해진 시스템에 정해진 값을 넣는 일입니다. 공문을 담당 부서에 배정하고 학생 출결을 조회하고 가정통신문을 보내고 예산 집행 내역을 확인합니다. 교사가 "3학년 2반 체험학습 안내문을 학부모에게 보내 주세요" 라고 말하면, 시스템이 받아야 하는 것은 문장이 아니라 어떤 도구를 어떤 인자로 부를지입니다.

이 변환은 학생·교직원 정보가 오가는 경로라서 외부 API 로 보내기 어렵습니다. 27B 모델을 학교마다 운영하기도 부담스럽습니다. 그래서 1.7B 모델이 이 일을 얼마나 정확히 할 수 있는지, 그리고 27B 와 비교하면 어디까지 따라가고 어디서 못 따라가는지를 확인했습니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/thakiedu-admin-1p7b-school-tool-calling/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 2. 무엇을 만들었나

입력은 요청 문장과 도구 목록입니다. 도구 목록에는 이름, 한 줄 설명, 인자 키가 들어 있습니다. 출력은 JSON 한 줄입니다.

```text
다음 요청을 처리하는 tool call을 JSON 한 줄로 출력하라.
[요청] 도서관 대출 현황을 조회한다. 학번: 20240517, 도서명: 어린 왕자
[도구 목록]
- library_loan_query: 도서관 대출 현황을 조회한다 (args: student_id, book_title)
- club_register: 동아리 가입을 등록한다 (args: student_id, club_name, semester)
- lost_item_report: 분실물을 신고한다 (args: place, item, date)
```

위 예시는 설명을 위해 새로 쓴 요청이고 평가 세트 문항이 아닙니다.

학습 데이터는 사내에서 서빙하는 27B 교사 모델의 답 가운데 결정론 검증을 통과한 것만 남겨 만들었습니다. 도구 이름과 인자 키, 인자 값이 정답과 완전히 같아야 남깁니다. 이렇게 남은 학습 행은 2,405개이고 그중 505개는 AI 허브 행정 문서 기계독해 데이터(569)의 문맥을 요청으로 썼습니다. 학습 프롬프트와 평가 문항이 겹치지 않는지 정규화 해시로 확인했고 겹침은 0건이었습니다.

학습 설정은 앞서 공개한 ThakiEdu-1.7B 와 같습니다. LoRA r=16, α=32, 전 선형 모듈, 600 step, 실효 배치 16, `enable_thinking=False` 입니다. 시드 3개로 따로 학습했습니다.

![thakiedu-admin-1p7b-school-tool-calling 슬라이드 1](/assets/images/thakiedu-admin-1p7b-school-tool-calling-slide-01.webp)

## 3. 어떻게 평가했나

평가 기준과 공개 체크포인트 선택 규칙은 학습 전에 사전등록했습니다. 결과를 본 뒤 임계값이나 세트를 바꾸지 않는다는 조건입니다. 세트는 두 가지입니다.

- **봉인 holdout 400문항**: 학교 행정 8개 업무 계열입니다. 이 중 2개 계열(66문항)은 학습 데이터에 한 건도 없습니다.
- **독립 세트 480문항**: LLM 없이 결정론 템플릿으로 만들었습니다. 18개 계열 가운데 학습에 없는 신규 도구 6종이 240문항을 차지합니다. 학교명·인명·업체명 어휘도 학습 데이터와 겹치지 않게 따로 골랐습니다.

지표는 두 가지입니다. 도구 호출 정확도는 도구 이름과 필수 인자 키만 봅니다. strict 정확도는 인자 키 집합이 같고 정규화한 값까지 같아야 맞습니다. 실제로 쓸 수 있는지는 strict 가 더 잘 보여 주므로 이를 대표 지표로 삼았습니다.

![thakiedu-admin-1p7b-school-tool-calling 슬라이드 2](/assets/images/thakiedu-admin-1p7b-school-tool-calling-slide-02.webp)

## 4. 결과

봉인 holdout strict 정확도부터 보겠습니다. 네 모델 모두 같은 400문항, 같은 채점기로 쟀습니다.

| 모델 | 봉인 strict |
|---|---|
| **ThakiEdu-Admin-1.7B, 공개 체크포인트(seed 20261128)** | **0.820** |
| ThakiEdu-Admin-1.7B, 3 seed 평균 | 0.8108 (0.820 / 0.7875 / 0.825) |
| 27B 기준 모델 A0 (어댑터 없음, 같은 프롬프트) | 0.685 |
| 27B Admin LoRA A3 (비공개) | 0.9075 |

![봉인 holdout strict 정확도 막대 그래프: 27B LoRA 0.9075, 1.7B 공개 0.82, 3 seed 평균 0.8108, 27B 기준 0.685](/assets/images/thakiedu-admin-1p7b-school-tool-calling-fig-bars.webp)
*1.7B 공개 체크포인트는 0.820 으로 27B 기준 모델 0.685 보다 높고, 같은 데이터로 학습한 비공개 27B LoRA 0.9075 보다 낮습니다.*

1.7B 어댑터는 27B 기준 모델보다 strict 정확도가 약 0.13 높습니다. 그래도 같은 데이터 계열로 학습한 27B LoRA 와는 약 0.09 차이가 납니다. 크기를 줄이면서 잃은 부분이 분명히 있습니다.

나머지 지표는 아래와 같습니다.

| 지표 | 공개 체크포인트 | 3 seed 평균 | 27B A0 | 27B A3 |
|---|---|---|---|---|
| 봉인 도구 호출 정확도 (400) | 0.9975 | 0.9958 | 0.9125 | 1.0 |
| 봉인 학습에 없던 계열 (66) | 1.0 | 1.0 | 0.7727 | 1.0 |
| 봉인 학습에 없던 계열 strict (66) | 0.7879 | - | 0.7424 | 0.7879 |
| 독립 세트 학습에 없던 도구 (240) | 1.0 | 1.0 | 0.5583 | 1.0 |
| 독립 세트 strict (480) | 0.9792 | 0.9834 | 0.5667 | 1.0 |

봉인 도구 호출 정확도에서 공개 체크포인트와 27B 기준 모델의 차이는 paired 부트스트랩 95% 신뢰구간 하한이 +0.0568 로, 0 보다 큽니다. 시드 3개 모두 같았습니다. 사전등록한 통과 기준 6개도 모두 충족했습니다.

공개 체크포인트는 사전등록 규칙에 따라 봉인 도구 호출 정확도가 가장 높은 시드를 골랐습니다. 대표 수치로는 이 체크포인트의 값을 쓰고 3 seed 평균은 재현성 지표로 따로 적었습니다.

![thakiedu-admin-1p7b-school-tool-calling 슬라이드 3](/assets/images/thakiedu-admin-1p7b-school-tool-calling-slide-03.webp)

## 5. 이 숫자를 어디까지 믿어야 하나

**독립 세트 수치는 업무 이해력의 근거가 아닙니다.** 독립 세트 요청은 대부분 인자 값을 문장에 그대로 적어 둡니다. 그래서 이 세트는 형식을 지키는지, 값을 빠뜨리지 않고 옮기는지를 주로 잽니다. 1.7B 의 0.98 과 27B 기준 모델의 0.57 차이를 "1.7B 가 업무를 더 잘 안다" 로 읽으면 틀립니다. 27B 기준 모델이 독립 세트에서 틀린 문항은 출력이 `{tool, args}` 스키마를 벗어난 경우와 정확히 겹쳤습니다. 스키마 준수율 0.5708 이 도구 호출 정확도 0.5708 과 같습니다. 1.7B 는 이 형식으로 학습했고 27B 기준 모델은 그렇지 않았습니다. 이 차이가 크게 작용했다고 봅니다.

**봉인 strict 0.82 가 남은 약점을 보여 줍니다.** 날짜 순서, 코드 표기 같은 인자 값 정규화에서 아직 틀립니다. 학습에 없던 계열의 strict 는 0.7879 로, 27B LoRA 와 같은 값이었습니다. 출력은 반드시 JSON 파싱과 스키마 검증을 거친 뒤 실행해야 합니다. 실제 시스템 호출과 권한 확인은 호출하는 쪽이 맡아야 합니다.

평가는 사내 봉인 세트와 사내 결정론 세트로 했습니다. 실제 학교 업무 시스템에 붙여 사용자 요청을 받아 측정한 값은 아닙니다. 자유 대화나 요약 능력은 평가하지 않았습니다.

![thakiedu-admin-1p7b-school-tool-calling 슬라이드 4](/assets/images/thakiedu-admin-1p7b-school-tool-calling-slide-04.webp)

## 6. 공개 범위와 검증

공개 저장소에는 LoRA 어댑터(약 70MB), 어댑터 설정, 모델 카드(영어 원문·한국어판), 라이선스, 추론 예제, 파일별 sha256 목록만 있습니다. 베이스는 `Qwen/Qwen3-1.7B` 를 그대로 씁니다. 학습 데이터, 평가 문항, AI 허브 원본이나 재가공물은 넣지 않았습니다. 같은 체크포인트는 이 이름으로만 공개합니다.

공개 뒤에는 인증 정보와 캐시가 없는 새 환경에서 저장소를 익명으로 내려받아 추론까지 확인했습니다. 내려받은 어댑터의 sha256 이 공개 전 기록값과 같았고 베이스 가중치는 Hugging Face 공개 리비전과 바이트 단위로 같은 파일을 썼습니다. 설명용 새 요청 3개를 CPU 에서 돌렸고 세 번 모두 JSON 으로 파싱됐으며 도구와 인자 값까지 정답과 같았습니다. 3건은 동작 확인용이지 성능 지표가 아닙니다.

## 7. 다키클라우드가 이 결과로 하는 일

다키클라우드는 교육·공공 고객이 데이터를 밖으로 내보내지 않고 AI 를 쓰도록 돕는 플랫폼을 만듭니다. 이번 결과는 "작은 모델에 업무 형식을 학습시키면 어댑터 없는 큰 모델보다 도구 호출이 정확해진다" 는 점을 봉인 세트에서 확인한 사례입니다. 동시에 "같은 데이터로 학습한 큰 모델은 여전히 더 정확하다" 는 점도 보여 줍니다. 그래서 정확도가 중요한 업무에는 27B 어댑터를, 학교 단위의 가벼운 배치에는 1.7B 어댑터를 쓰는 식으로 나눠 검토합니다. 1.7B 의 strict 약점(값 정규화)은 다음 라운드의 학습 데이터 보강 대상입니다.

## 데이터 출처와 이용 조건

- AI 허브(AI-Hub), 행정 문서 대상 기계독해 데이터(569): 학습 행 일부의 요청 문맥으로 썼습니다. 데이터 재배포 불가, 신청자 본인 내부 이용. 이 글과 모델 저장소에는 원본·재가공 데이터·샘플·평가 문항이 없고 학습한 가중치와 집계 수치만 공개합니다.
- 교사 출력은 Qwen3.8-27B(Apache-2.0)로 만들었습니다. 베이스 모델은 Qwen/Qwen3-1.7B(Apache-2.0)입니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/thakiedu-admin-1p7b-school-tool-calling/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*
