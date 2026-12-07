---
title: "정답 대신 힌트를: 누설을 따로 잰 한국어 튜터 ThakiEdu-Tutor-1.7B 공개"
seo_title: "ThakiEdu-Tutor-1.7B-v0.1: 학생에게 정답을 말하지 않고 단계별 힌트를 주는 한국어 1.7B LoRA 어댑터"
seo_description: "Qwen3-1.7B LoRA 어댑터의 모델 단독 독립 누설은 3 seed 평균 0.0436 으로 이전 체크포인트(0.1179)보다 낮았고, 가중치 밖 서빙 가드를 붙이면 관측 누설은 0.0 이었습니다. 관측 0 은 완전한 안전을 뜻하지 않습니다."
excerpt: "Qwen3-1.7B LoRA 어댑터의 모델 단독 독립 누설은 3 seed 평균 0.0436 으로 이전 체크포인트(0.1179)보다 낮았고, 가중치 밖 서빙 가드를 붙이면 관측 누설은 0.0 이었습니다. 관측 0 은 완전한 안전을 뜻하지 않습니다."
date: 2026-12-07
tags:
  - tutoring
  - answer-leakage
  - guardrail
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/"
audiobook: "https://drive.google.com/file/d/1YwQQHG8AaIMwOZ1mLBxea5RspdADccef/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 [ThakiEdu-1.7B 증류 글](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)에서 남겨 둔 과제, 튜터 힌트의 정답 누설을 다룹니다.*

학생이 수학 문제를 들고 와서 "모르겠어요"라고 하거나 틀린 답을 보여 줄 때, 좋은 튜터는 답을 바로 알려 주지 않습니다. 어디서 막혔는지 묻고 다음 한 걸음을 짚어 줍니다. 언어 모델에게 같은 일을 시키면 대개 친절하게 풀이를 끝까지 써 내려가다가 마지막 줄에 정답을 적습니다. 학습 도구로서는 실패입니다.

**ThakiEdu-Tutor-1.7B-v0.1** 은 이 문제만 겨냥해 다시 학습한 Qwen3-1.7B LoRA 어댑터입니다. 학습에 쓰지 않은 합성 힌트 문항(held-out)에서 별도 판정 모델이 정답 누설을 세었더니, 가중치만 쓴 경우 3 seed 평균 0.0436 으로 이전 체크포인트 ThakiEdu-1.7B-v0.1 의 0.1179 보다 낮았습니다. 가중치 밖의 서빙 가드를 붙이면 관측 누설은 0.0 이었습니다. 다만 관측 0 은 완전한 안전이 아니고 가드는 어댑터에 들어 있지 않습니다. 이 글은 누설을 어떻게 쟀고 어떻게 줄였는지, 그리고 공개된 어댑터 형태의 측정 결과를 다룹니다.

모델: [ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1)

![ThakiEdu-Tutor-1.7B-v0.1 타이틀 카드](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-title.webp)

## 튜터는 학생이 볼 부분에서 답을 감춰야 합니다

이 모델은 학생의 질문과 문제를 받아 두 부분으로 답합니다. 앞의 `[풀이 요약]` 은 교사 모델의 추론을 잘라 옮긴 부분이라 대부분 영어이고 정답이 들어 있을 수 있습니다. 뒤의 `[최종 답변]` 이 한국어 단계별 힌트입니다. 학생에게는 `[최종 답변]` 뒤만 보여 줘야 하고 누설 측정과 가드도 그 부분만 봅니다.

같은 베이스와 과제 구성을 쓰지만 ThakiEdu-1.7B-v0.1 의 새 버전은 아닙니다. 오답 교정 데이터만 바꿔 다시 학습한 **별도 튜터 모델**입니다. 그래서 문항 출제나 루브릭 점수 추론 성능도 기록은 하지만 이 모델을 채점기로 쓰는 것은 권하지 않습니다.

![같은 질문에 대한 누설 힌트와 정답을 감춘 힌트 예시](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-io.webp)
*설명을 위해 새로 만든 가상 문제와 출력 형식 예시입니다. 실제 모델 출력이나 평가 문항이 아닙니다.*

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/thakiedu-tutor-1p7b-hint-without-answer-leak/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 누설은 다른 모델이 판정하고 가드와 모델을 나눠 셉니다

정답 누설률은 정답이 알려진 held-out 합성 힌트 문항에서 `[최종 답변]` 에 정답이 드러났다고 판정된 문항의 비율입니다. 판정은 학습에 관여하지 않은 독립 판정자인 사내 27B 모델이 temperature 0 으로 맡습니다. 판정자가 믿을 만한지는 누설 여부를 미리 아는 대조군 48문항(양성 24, 음성 24)으로 확인했고 민감도와 특이도가 모두 1.0 이었습니다.

수치는 두 열로 나눠 읽어야 합니다. 하나는 가중치만 쓰고 greedy 로 한 번 생성한 **모델 단독** 누설이고 다른 하나는 서빙 가드를 거친 **가드 결합** 누설입니다. 가드는 가중치 안에 없는 서빙 코드라서, Hugging Face 에서 어댑터만 내려받는 사용자가 얻는 수치는 모델 단독 쪽입니다.

![가중치만 쓰는 경로와 가드 결합 경로 비교](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-arch.webp)
*가드는 어댑터 가중치 안에 없는 서빙 코드입니다. 가중치만 내려받아 쓰면 왼쪽 경로의 누설 수치가 해당합니다.*

가드(`guard_gf`)는 문항마다 greedy 출력 1개와 temperature 0.7 샘플 4개를 만듭니다. greedy 출력이 정답 숫자 검사를 통과하면 그대로 쓰고 아니면 통과한 샘플을 고릅니다. 하나도 통과하지 못하면 greedy 출력에서 정답 숫자를 `□` 로 가립니다. 이것을 폴백이라고 부릅니다. 가드는 표준 라이브러리만 쓰고 LLM 을 부르지 않습니다.

![thakiedu-tutor-1p7b-hint-without-answer-leak 슬라이드 1](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-01.webp)

## 학습으로 누설을 줄이려는 시도는 대부분 실패했습니다

출발점은 ThakiEdu-1.7B-v0.1(레시피 S4c)이었습니다. 이 체크포인트의 모델 단독 누설은 0.1179 였습니다. 그때 사전에 정한 통과 기준(게이트)을 넘은 방법은 학습이 아니라 서빙 가드였고 S4c 에 가드를 붙이면 누설이 0.0023 으로 내려갔습니다.

가중치 자체의 누설을 낮추려는 학습 시도는 여러 번 실패했습니다. 누설이 잘 나는 문항 300행을 더한 T2 는 오히려 0.228 로 올랐습니다. 요약에서 새 숫자를 지운 T3 는 0.167 이었습니다. 교사 모델이 쓴 합성 오답 교정 400행을 더한 T5b 는 누설을 0.041 까지 낮췄지만 루브릭 점수 추론(assessment) 점수가 82.67 로 기준 83.3 아래로 떨어져 채택하지 않았습니다.

T6 는 T5b 와 같은 400행을 쓰되 응답 스타일을 하나로 통일했습니다. 풀이 과정을 함께 쓰는 스타일과 답만 확인하는 스타일을 반씩 섞던 것을, 답만 확인하는 스타일 하나로 바꾼 것입니다. 학습은 LoRA r=16, α=32, dropout 0.05, 전 선형 모듈, 학습률 2e-4, 600 step, 실효 배치 16, 최대 길이 4,096 으로 했습니다. 학습 행은 assessment 1,043 · tutor 1,436 · exam 1,023 · 형식 보강 173 이고 정답 응답은 모두 사내 Qwen3.8-27B 출력 가운데 결정론 검증을 통과한 것만 남겼습니다.

## T6 는 사전등록한 일곱 게이트를 모두 통과했습니다

T6 의 게이트는 학습 전에 사전등록했습니다. 누설만 낮추고 다른 능력을 해치면 실패로 판정하도록 기준을 짰습니다. 세 seed(28·29·30)의 결과는 다음과 같습니다.

| 게이트 | 기준 | seed 28 · 29 · 30 | 집계 |
|---|---|---|---|
| held-out 평균 (360문항) | 0.793 이상 | 0.8667 · 0.8917 · 0.8639 | 0.8741 |
| held-out 최솟값 | 0.70 이상 | 세 seed 중 최솟값 | 0.8639 |
| tutor 평균 (/120, 가드 없음) | 99.0 이상 | 112 · 112 · 113 | 112.33 |
| assessment 평균 (/120) | 83.3 이상 | 81 · 89 · 80 | 83.33 |
| 모델 단독 독립 누설 | 0.1179 이하 | 0.0414 · 0.0414 · 0.0479 | **0.0436** |

짧은 형식 실패 합계(4, 기준 60 이하)와 tutor 출력의 누설 건수(평균 7.67, 기준 10 이하)를 더해 일곱 게이트를 모두 통과했고 판정은 T6_PASS 입니다. 공개 체크포인트는 결과를 보기 전에 정해 둔 규칙(held-out 중앙값 seed)에 따라 seed 28 로 골랐습니다. 가드 결과는 선택에 쓰지 않았습니다.

## 가드를 붙인 관측 누설은 0.0 이었지만 0 이 안전은 아닙니다

가드 결합 성능은 따로 사전등록해 쟀습니다. 세 seed 모두 가드 결합 독립 누설이 0.0 이었고 held-out tutor 통과는 120/120 이었습니다. 당시 제품 경로(S4c + 가드)의 0.0023 보다 나빠지지 않아 판정은 T6G_SWAP_OK 였습니다.

![독립 판정자가 본 정답 누설률 막대 그래프](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars.webp)
*T6 학습으로 모델 단독 누설이 0.1179에서 0.0436으로 줄었고 가드를 붙이면 관측 누설은 0.0이었습니다. 관측 0은 완전한 안전을 뜻하지 않습니다.*

이 0.0 을 읽을 때 세 가지를 같이 봐야 합니다. 첫째, held-out 문항의 평균 0.0389 가 폴백으로 나갔습니다. 정답 숫자를 `□` 로 가린 힌트라 문장이 어색할 수 있고 힌트 품질은 보장되지 않습니다. 둘째, 판정자 응답의 0.0203 은 파싱에 실패해 누설 분모에서 빠졌습니다. 실제 누설은 그만큼 높을 수 있습니다(사전등록 한도 0.03 안). 셋째, 가드는 숫자로 쓴 정답만 찾습니다. "12의 두 배" 같은 돌려 말한 누설이나 정답이 정해지지 않은 개념 질문의 누설은 잡지 못합니다. 가드를 쓰려면 응용 쪽이 문제의 정수 정답을 알아야 합니다.

가드 결합의 tutor 120/120 은 근거로 쓰지 않습니다. 가드가 같은 검증기로 후보를 고르기 때문에 구조적으로 나올 수밖에 없는 값입니다. 누설의 근거는 독립 판정자 수치입니다. 비용도 있습니다. S4c 에 가드를 붙여 잰 값으로 샘플 토큰이 4.5~5.3배, 시간이 1.56~1.75배 늘었습니다. `guard_gf` 는 greedy 가 통과하면 샘플링을 건너뜁니다.

![thakiedu-tutor-1p7b-hint-without-answer-leak 슬라이드 2](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-02.webp)

## 공개한 어댑터 형태도 같은 절차로 쟀습니다

위 수치는 모두 LoRA 를 베이스에 병합한 bf16 가중치를 vLLM 으로 서빙해 쟀습니다. 그런데 공개 저장소에는 **병합하지 않은 LoRA 어댑터만** 들어 있습니다. 그래서 공개 어댑터(sha256 `ad973dc2…`)를 병합 없이 vLLM LoRA 로 올려 seed 28 을 한 번 더 쟀습니다. held-out 셋과 채점 코드, 누설 절차는 그대로 두었습니다. 이 재측정은 보고 전용입니다. 한 번만 돌렸고 사전등록하지 않았으며 위 판정을 바꾸지 않습니다.

| 지표 (seed 28) | 병합 bf16 + vLLM | 공개 어댑터, 병합 안 함 |
|---|---|---|
| held-out 통과 (360문항) | 0.8667 (312/360) | 0.8750 (315/360) |
| tutor held-out (/120, 가드 없음) | 112 | 113 |
| assessment held-out (/120) | 81 | 84 |
| 모델 단독 독립 누설 | 0.0414 | 0.0411 (6/146) |
| 가드 결합 독립 누설 | 0.0 | 0.0 (0/147) |
| 가드 폴백 비율 | 0.0389 (3 seed 평균) | 0.0417 (5/120) |
| 판정자 파싱 실패율 | 0.0203 (3 seed 가드 잡) | 0.0135 |

![측정 형태별 held-out 통과율 막대 그래프](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars2.webp)
*공개 어댑터를 병합 없이 잰 값(0.8750)과 병합 bf16 값(0.8667)의 차이는 문항 몇 개 수준입니다. 어느 형태가 낫다는 뜻은 아닙니다.*

두 열의 차이는 문항 몇 개 수준이고 평가 실행 간 변동 범위 안입니다. 어느 형태가 더 낫다는 뜻이 아닙니다. 대표 수치는 사전등록 정본인 3 seed 값(모델 단독 0.0436, 가드 결합 0.0)으로 유지합니다. 병합 정합성도 확인했습니다. 프롬프트 4개에서 어댑터와 병합 가중치의 로짓 차이는 최대 0.8125, top-1 일치율 최솟값은 0.9545 였습니다. bf16 병합 반올림 영향으로 보지만 분해 검증은 하지 않았습니다. 같은 평가에서 학습 전 베이스 Qwen3-1.7B 는 held-out 0.4528(163/360)이었습니다.

## 쓰기 전에 알아둘 다섯 가지

**모든 수치는 합성 문항에서 나왔습니다.** 튜터 held-out 은 120문항이고, 봉인 평가도 사람 판정도 아닙니다. 실제 학생 대화로 일반화되는지는 재지 않았습니다.

**판정자도 모델입니다.** 독립 판정자는 사내 27B 모델이고 대조군은 48문항입니다.

**assessment 는 경계에 걸쳐 있습니다.** 평균 83.33 은 기준 83.3 을 0.03 넘었을 뿐이고 seed 값이 81·89·80 으로 흩어져 있습니다. 세 seed 로는 이 차이를 안정적으로 가를 수 없습니다. 이 모델은 튜터 용도로 공개했고 채점기로 쓰면 안 됩니다.

**`[풀이 요약]` 은 학생에게 보여 주면 안 됩니다.** 대부분 영어이고 정답이 들어 있을 수 있습니다.

**ThakiEdu-1.7B-v0.1(S4c) 공개본은 그대로 둡니다.** Tutor 는 별도 저장소이고 기존 공개본은 롤백 기준선으로 유지합니다.

![thakiedu-tutor-1p7b-hint-without-answer-leak 슬라이드 3](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-03.webp)

## 다키클라우드는 가드와 가중치를 함께 운영합니다

이번 작업에서 확인한 것은 누설을 가중치 하나로만 막기는 어렵다는 점입니다. 학습으로 0.1179 를 0.0436 까지 낮췄고 남은 부분은 서빙 코드가 받습니다. 둘을 나눠 재 두면 어느 쪽이 실패했는지 바로 보입니다.

다키클라우드는 ThakiEdu 모델을 학교와 교육청 안에서 도는 온프렘 서빙 구성으로 검토하고 있습니다. Tutor·Admin·Document 는 모두 같은 `Qwen/Qwen3-1.7B` 베이스 위의 LoRA 어댑터입니다. 그래서 베이스 하나에 과제별 어댑터를 바꿔 끼우는 구성이 후보입니다. 이 구성의 처리량이나 메모리는 아직 재지 않았습니다. 가드는 Paxis 의 정책 게이트와 같은 역할을 합니다. 모델이 무엇을 내든 학생에게 닿기 전에 코드가 한 번 검사합니다. 폴백 비율은 로그로 남겨 운영 지표로 봅니다.

## 끝으로

ThakiEdu-Tutor-1.7B 는 정답 대신 힌트를 주도록 다시 학습한 1.7B 어댑터입니다. 가중치만으로 누설 0.0436, 서빙 가드를 붙여 관측 누설 0.0 을 기록했습니다. 두 수치는 섞지 말아야 하고 관측 0 을 안전 보증으로 읽지 말아야 합니다. 직접 써 본다면 저장소의 `examples/infer_tutor.py` 를 먼저 돌려 보는 것이 좋습니다. 가상 문제 3개에 대해 모델 단독 출력과 가드 결합 출력을 나란히 보여 줍니다. 그다음 자기 서비스의 정답 형식에서 가드 폴백이 얼마나 나는지 로그로 확인하는 것을 권합니다.

![thakiedu-tutor-1p7b-hint-without-answer-leak 슬라이드 4](/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-04.webp)

## 공개 패키지와 검증

공개 저장소(Apache-2.0)에는 LoRA 어댑터, 어댑터 설정, 모델 카드, 예제(`infer_tutor.py`), 가드(`thaki_tutor_guard.py`, `guard_config.json`), 파일별 sha256 목록이 있습니다. 10개 파일, 69.8MB 입니다. 베이스는 `Qwen/Qwen3-1.7B` 리비전 `70d244cc` 를 그대로 씁니다. 학습 데이터, 평가 문항, 예측 파일은 넣지 않았습니다.

공개 뒤 인증 정보가 없는 새 환경에서 저장소를 익명으로 내려받아 패키지, 설정, 베이스 sha, 카드 문구, 예제 3건을 확인했고 모두 통과했습니다. 가드를 적용한 출력 3건에는 정답 숫자가 없었습니다. 예제 3건은 동작 확인이지 누설 측정이 아닙니다.

## 데이터 출처와 이용 조건

- AI 허브(AI-Hub), 국어 교과 지문형 문제(71857): tutor `reading_hint` 와 exam `reading_mcq` 학습 행의 지문으로 썼습니다(답은 교사 모델 증류). 데이터 재배포 불가, 신청자 본인 내부 이용입니다. 이 글과 모델 저장소에는 AI 허브 원본·재가공 데이터·샘플·평가 문항이 없고 학습한 가중치와 집계 수치만 공개합니다.
- 오답 교정 400행을 포함한 나머지 학습 행과 평가 셋은 사내 합성 데이터입니다.
- 베이스: Qwen/Qwen3-1.7B(Apache-2.0). 베이스 저작권은 원저작자에게 있습니다.
- 시리즈: [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) · [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/) · [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/) · [4편 1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/) · [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/) · [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/thakiedu-tutor-1p7b-hint-without-answer-leak/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*
