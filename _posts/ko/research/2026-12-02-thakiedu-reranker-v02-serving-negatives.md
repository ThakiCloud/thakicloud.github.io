---
title: "서빙 후보로 다시 학습하자 top-1 이 돌아왔습니다: ThakiEdu-Reranker-KO-v0.2 공개"
seo_title: "ThakiEdu-Reranker-KO-v0.2: 서빙 후보 분포에서 hard negative 를 다시 뽑은 한국어 법령 리랭커"
seo_description: "한국어 법령 조문 리랭커 v0.2 는 봉인 holdout 679문항에서 recall@1 0.6598 로 Dense 단독(0.5169)보다 +0.1429, v0.1(0.4315)보다 +0.2283 높았습니다. 권장 서빙 순서 F_r7 은 0.7290 입니다."
excerpt: "한국어 법령 조문 리랭커 v0.2 는 봉인 holdout 679문항에서 recall@1 0.6598 로 Dense 단독(0.5169)보다 +0.1429, v0.1(0.4315)보다 +0.2283 높았습니다. 권장 서빙 순서 F_r7 은 0.7290 입니다."
date: 2026-12-02
tags:
  - reranker
  - rag
  - korean
  - legal-rag
  - cross-encoder
  - hard-negative
  - research-preview
permalink: /ko/research/thakiedu-reranker-v02-serving-negatives/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-reranker-v02-serving-negatives/"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 후속 글입니다. v0.1 이 top-1 을 내린 문제는 2편 [리랭커는 항상 검색을 개선하는가](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)에서 다뤘습니다.*

법령 질의응답 시스템을 만들다 보면 이런 장면을 자주 만납니다. 검색 단계가 정답 조문을 후보 안에 넣어 두었는데 1등 자리에는 옆 조문이 올라와 있습니다. 리랭커를 붙였더니 상위 8개 안에 드는 비율은 올랐는데 1등 정답률은 오히려 떨어집니다. 뒤 단계의 언어 모델은 대개 1등 조문부터 읽으므로 이 차이는 답의 품질로 바로 이어집니다.

지난달 공개한 v0.1 이 그랬습니다. 그래서 학습에 쓰는 오답 후보(hard negative)를 실제 서빙에서 리랭커가 받는 후보 분포에서 다시 뽑아 v0.2 를 학습했습니다. 바꾼 것은 그 하나입니다. 학습·진단·선택에 한 번도 쓰지 않은 봉인 holdout 679문항에서 v0.2 의 recall@1 은 **0.6598** 로, Dense 단독 0.5169 보다 +0.1429, v0.1 0.4315 보다 +0.2283 높았습니다. Dense 순위와 v0.2 순위를 합친 권장 서빙 순서(F_r7)는 **0.7290** 입니다. 이 글에서는 무엇을 바꿨고 어떻게 쟀고 어디까지 믿어도 되는지를 정리합니다.

모델: [ThakiCloud/ThakiEdu-Reranker-KO-v0.2](https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.2) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

![ThakiEdu-Reranker-KO-v0.2 타이틀 카드](/assets/images/thakiedu-reranker-v02-serving-negatives-fig-title.webp)

## 리랭커는 질의와 조문 한 쌍에 점수 하나를 매깁니다

리랭커(cross-encoder)는 질의와 후보 문서 한 쌍을 함께 읽고 관련도 점수 하나를 내는 모델입니다. 임베딩 검색이 질의와 문서를 따로 벡터로 만들어 비교한다면, 리랭커는 둘을 한 입력으로 붙여 읽기 때문에 더 세밀하게 비교할 수 있습니다. 대신 후보마다 한 번씩 계산해야 하므로 앞 단계가 추려 준 후보 수십 개에만 씁니다.

v0.2 는 XLM-RoBERTa 24층 구조에 출력 1개를 단 cross-encoder 입니다. v0.1 가중치에서 이어 학습했고 v0.1 의 원 베이스는 `BAAI/bge-reranker-v2-m3` 입니다. 질의는 `질문 + 줄바꿈 + 지문 앞 1,000자`, 문서는 `<법령명> 제<N>조 (<제목>) <조문 앞 600자>` 형식이고 최대 512 토큰을 읽습니다.

![리랭커 입력과 출력 예시](/assets/images/thakiedu-reranker-v02-serving-negatives-fig-io.webp)
*설명을 위해 새로 쓴 질의와 실제 법령 조문 제목으로 만든 예시입니다. 점수는 형식 예시이며 실측값이 아닙니다.*

후보는 BM25 와 [ThakiEdu-Embedding-KO-v0.1](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) Dense 검색 결과를 RRF(Reciprocal Rank Fusion, 순위 역수 합산)로 합친 상위 50개입니다. 리랭커는 이 50개의 순서만 바꿉니다.

## 학습 오답을 서빙 후보에서 다시 뽑았습니다

hard negative 는 정답과 헷갈리기 쉬운 오답 문서입니다. 리랭커는 정답 조문과 이 오답들을 구분하도록 학습하므로, 어떤 오답을 보여 주느냐가 모델이 무엇을 구분하게 되는지를 정합니다.

2편에서 v0.1 이 강한 임베딩 뒤에서 top-1 을 내린 이유로 "학습 후보 분포와 서빙 후보 분포가 다르다"는 가설을 적었습니다. v0.2 는 이 가설을 따라 한 가지만 바꿨습니다. 학습 hard negative 를 실제 서빙 후보 분포에서 다시 채굴했습니다. 구체적으로는 ThakiEdu-Embedding-KO Dense 검색이 상위에 올린 오답 조문과 v0.1 이 정답보다 높게 매긴 조문입니다.

![v0.1 과 v0.2 의 학습 후보 비교](/assets/images/thakiedu-reranker-v02-serving-negatives-fig-arch.webp)
*v0.2 는 서빙 때 리랭커가 실제로 받는 후보에서 오답을 뽑아 학습했습니다. 나머지 입력 형식과 후보 생성 방식은 같습니다.*

학습 원천은 AI 허브(AI-Hub)의 금융 법률 문서 기계독해 데이터(71610) 학습 분할 지문이며 평가 지문은 전부 뺐습니다. 학습 그룹은 351개, 검증 그룹은 33개로 작습니다. 학습 seed 는 3개를 돌렸고 공개 체크포인트는 결과를 보기 전에 정한 seed 20261129 입니다.

## 봉인 holdout 679문항에서 Dense 단독보다 +0.143 높았습니다

평가 기준은 평가 코드를 쓰기 전에 사전등록했고 이후 바꾸지 않았습니다. holdout 은 법령 근거를 묻는 800문항이고 1회만 평가했습니다. 정답 조문이 코퍼스(Legalize-KR v2, 207,591조)에 있는 679문항이 분모입니다. 나머지 121문항은 정답 조문이 개정·폐지 등으로 현행 코퍼스에 없어 뺐습니다. 학습 지문과 holdout 지문의 겹침은 0행이었습니다.

| 최종 순서 | recall@1 | recall@3 | recall@8 | recall@50 |
|---|---|---|---|---|
| Dense(ThakiEdu-Embedding-KO-v0.1) 단독 | 0.5169 | 0.7982 | 0.8498 | 0.8940 |
| RRF top-50 → v0.1 리랭커 | 0.4315 | 0.6951 | 0.8321 | 0.8969 |
| RRF top-50 → **v0.2** | **0.6598** | 0.8218 | 0.8689 | 0.8969 |
| F_r5 (Dense top-20 + v0.1, RRF) | 0.6289 | 0.8027 | 0.8689 | 0.8969 |
| **F_r7 (Dense top-20 + v0.2, RRF), 권장** | **0.7290** | 0.8351 | 0.8733 | 0.8969 |

![봉인 holdout recall@1 막대 그래프](/assets/images/thakiedu-reranker-v02-serving-negatives-fig-bars.webp)
*v0.1 은 Dense 단독보다 recall@1 이 낮았고 v0.2 는 Dense 단독과 v0.1 보다 모두 높습니다. 권장 서빙 순서 F_r7 이 0.7290 으로 가장 높습니다.*

문항 짝 부트스트랩(2,000회, 95% 신뢰구간)으로 본 recall@1 차이는 다음과 같습니다.

- v0.2 − Dense 단독: +0.1429 [0.1031, 0.1826]
- v0.2 − v0.1: +0.2283 [0.1929, 0.2651]
- F_r7 − v0.2: +0.0692 [0.0442, 0.0943]
- F_r7 − Dense 단독: +0.2121 [0.1782, 0.2445]

recall@8 에서도 v0.2 는 Dense 단독보다 +0.0191 [0.0044, 0.0339], v0.1 보다 +0.0368 [0.0206, 0.0560] 높았습니다. 사전등록한 통과 기준 네 개(resolvable 문항 200 이상, v0.2−Dense recall@1 신뢰구간 하한 > 0, v0.2 recall@8 이 v0.1 보다 0.02 이상 낮지 않음, v0.2−v0.1 recall@1 신뢰구간 하한 > 0)를 모두 통과했고 판정은 HOLDOUT_PASS 입니다.

바꾼 것이 학습 오답 하나이므로 이 차이는 hard negative 를 서빙 후보에서 뽑은 변경에서 왔다고 봅니다. 2편의 가설과 같은 방향입니다. 다만 holdout 은 공개 seed 하나로 1회 평가했고 아래 dev 조각에서는 seed 에 따라 효과 크기가 달랐습니다.

## 권장 서빙 순서는 Dense 순위와 리랭커 순위를 합친 F_r7 입니다

F_r7 은 Dense 상위 20개 순위와 v0.2 의 상위 50개 순위를 RRF(k=60)로 합친 최종 순서입니다. holdout 을 돌리기 전에 "F_r7 − v0.2 recall@1 신뢰구간 하한 > 0 이고 recall@8 이 0.02 이상 떨어지지 않으면 F_r7 을 권장한다"는 규칙을 정해 두었고 하한 0.0442, recall@8 0.8733 으로 이 규칙을 통과했습니다.

```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

repo = "ThakiCloud/ThakiEdu-Reranker-KO-v0.2"
tok = AutoTokenizer.from_pretrained(repo)
model = AutoModelForSequenceClassification.from_pretrained(repo).eval()

query = "학교가 학부모 연락처를 모을 때 근거가 되는 조문은?\n" + "가정통신문 회신서에 보호자 휴대전화 번호를 적도록 했다."[:1000]
docs = [
    "개인정보 보호법 제15조 (개인정보의 수집ㆍ이용) …",
    "도로교통법 제17조 (자동차등과 노면전차의 속도) …",
]
with torch.no_grad():
    batch = tok([query] * len(docs), docs, padding=True,
                truncation="longest_first", max_length=512, return_tensors="pt")
    scores = model(**batch).logits[:, 0]
print(scores)  # 높을수록 관련
```

위 질의는 설명을 위해 새로 쓴 문장입니다. 저장소의 `examples/rerank_fusion.py` 에 리랭커 단독 순서와 F_r7 순서가 모두 들어 있습니다.

## dev 조각에서는 seed 에 따라 효과 크기가 달랐습니다

학습 중 진단에 반복해서 쓴 dev 조각 두 개(B: resolvable 167, C: 175)는 봉인 세트가 아니라 보조 지표입니다.

| 최종 순서 | B recall@1 | C recall@1 | B recall@8 | C recall@8 |
|---|---|---|---|---|
| Dense 단독 | 0.461 | 0.514 | 0.868 | 0.851 |
| RRF top-50 → v0.1 | 0.371 | 0.383 | 0.862 | 0.823 |
| RRF top-50 → **v0.2** | **0.647** | **0.606** | 0.898 | 0.851 |

seed 3개의 v0.2 recall@1 은 B 0.623~0.653, C 0.589~0.663 범위였습니다. 조각 C 에서 seed 20261130 은 Dense 대비 +0.074 였고 95% 신뢰구간이 0 을 포함했습니다. 방향은 seed 가 달라도 같았지만 효과 크기는 seed 에 따라 달라졌습니다. holdout 의 0.6598 은 dev 범위 안에 들어갔습니다.

## 쓰기 전에 알아 둘 다섯 가지

**개선 범위는 지문이 함께 주어진 법령 질의입니다.** 질의는 질문과 법령을 언급한 지문을 함께 받는 형식이고 코퍼스는 현행판 Legalize-KR v2 입니다. 지문 없는 짧은 질문이나 법령 풀 밖 질의는 재지 않았습니다. 법령 외 분야도 평가하지 않았고 법률 자문 도구가 아닙니다.

**recall@50 은 모든 리랭커 구성에서 0.8969 로 같습니다.** 리랭커는 순서만 바꾸므로 후보 생성 단계가 상한을 정합니다. 다음 개선은 후보 생성(임베딩·법령 풀) 쪽에서 해야 합니다.

**학습셋이 작고 공개 seed 는 하나입니다.** 학습 그룹 351개, 검증 33개이며 holdout 은 1회 평가했습니다.

**이번 공개에는 ONNX 가 없습니다.** 가중치는 `model.safetensors` 만 있습니다. v0.1 은 FP32 ONNX 를 제공합니다. v0.1 의 INT8 변환은 순위가 뒤집혀서 INT8 공개 계획은 없습니다.

**v0.1 은 그대로 남아 있습니다.** v0.2 는 가중치가 다른 별도 체크포인트라 다른 저장소로 공개했습니다. v0.1 을 고정해 쓰던 사용자는 시험한 모델을 그대로 쓸 수 있습니다.

## 공개 뒤 새 환경에서 다시 내려받아 확인했습니다

공개 저장소(Apache-2.0)에는 가중치, 토크나이저, 모델 카드, 예제, 파일별 크기와 sha256 목록(`release_manifest.json`), holdout 집계(`eval/holdout_summary.json`)가 있습니다. 공개 뒤에는 인증 정보가 없는 새 환경에서 저장소를 익명으로 내려받았습니다. 가중치와 토크나이저의 sha256 이 기록값과 같았고 설명용 질의 3건에서 관련 조문이 무관한 조문보다 높은 점수를 받았으며 F_r7 결합 예제도 동작했습니다. 3건은 동작 확인이지 성능 지표가 아닙니다.

## 끝으로

v0.2 는 학습 오답을 서빙 때 받는 후보에서 뽑는 한 가지 변경으로 v0.1 의 top-1 하락을 되돌렸고 봉인 holdout 에서 Dense 단독보다 recall@1 이 +0.143 높았습니다. 다키클라우드는 교육·공공 고객이 데이터를 밖으로 보내지 않고 법령 근거 검색을 쓰도록 이 리랭커를 ThakiEdu 검색 경로에 넣어 검토합니다. 직접 써 본다면 이미 쓰는 Dense 검색 결과 위에 v0.2 를 붙이고 리랭커 단독 순서와 F_r7 순서의 recall@1 을 자기 질의로 비교해 보는 것부터 권합니다. 전체 구성은 [ThakiEdu 만들기](/tech-blog/ko/research/building-thakiedu-model-ecosystem/)에 정리했습니다.

## 데이터 출처와 이용 조건

- AI 허브(AI-Hub) — 금융 법률 문서 기계독해(71610): 학습 분할 지문을 학습에 썼습니다. 데이터 재배포 불가, 신청자 본인 내부 이용. 이 글과 모델 저장소에는 원본·재가공 데이터·샘플·평가 문항이 없고 학습한 가중치와 집계 수치만 공개합니다.
- 조문 코퍼스: Legalize-KR v2. 법령 본문은 국가법령정보센터(공공저작물)입니다.
- 베이스: ThakiEdu-Reranker-KO-v0.1 ← `BAAI/bge-reranker-v2-m3`(Apache-2.0).
- 시리즈: [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/) · [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/) · [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/) · [4편 1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/) · [5편 전체 구조](/tech-blog/ko/research/building-thakiedu-model-ecosystem/) · [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- 함께 공개한 글: [부서 Top-3 분류기](/tech-blog/ko/research/thakiedu-classifier-top3-department-recommendation/) · [안전 분류기 INT8](/tech-blog/ko/research/thakiedu-safety-int8-onnx-cpu/) · [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)
