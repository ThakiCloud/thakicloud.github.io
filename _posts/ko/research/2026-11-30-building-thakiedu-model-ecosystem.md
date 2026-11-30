---
title: "ThakiEdu 만들기: 한국 교육·공공기관을 위한 AI 모델 생태계"
seo_title: "ThakiEdu 만들기: 한국 교육·공공기관을 위한 AI 모델 생태계"
seo_description: "한국 교육행정·수업용 15개 모델 트랙 가운데 임베딩·리랭커·안전 분류기·1.7B 학생 모델 4종을 공개했습니다. 법령 검색 Recall@10은 0.277에서 0.804로 올랐습니다. 공개하지 않은 트랙의 게이트 미달 이유도 수치로 정리했습니다."
excerpt: "한국 교육행정·수업용 15개 모델 트랙 가운데 4종을 공개했습니다. 법령 검색 Recall@10은 0.277에서 0.804로, 정상 발화 오탐은 0.117에서 0.0067로 개선됐습니다. 나머지 트랙은 게이트 미달 이유와 함께 정리했습니다."
date: 2026-11-30
tags:
  - thakiedu
  - model-family
  - education
  - public-sector
  - evaluation
  - research-preview
permalink: /ko/research/building-thakiedu-model-ecosystem/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/building-thakiedu-model-ecosystem/"
---

*이 글은 "Building AI for Korean Education and Public Services" 시리즈 5편 중 마지막 5편입니다. 1~4편이 공개 모델을 하나씩 소개했다면, 이번 글에서는 프로그램 전체를 정리합니다. 무엇을 만들려 했는지, 무엇을 공개하고 무엇을 공개하지 않았는지, 그 이유를 함께 적습니다.*

## 요약

- 한국 교육행정과 수업을 대상으로 **15개 모델 트랙**을 연구했습니다. 이 중 4종의 가중치를 Research Preview 로 공개했습니다: **ThakiEdu-Embedding-KO**, **ThakiEdu-Reranker-KO**, **ThakiEdu-Safety-KO-568M**, **ThakiEdu-1.7B**.
- 공개한 모델은 저마다의 평가에서 각자의 기준선을 넘었습니다. 207,591조 법령 코퍼스에서 Recall@10 은 0.277(bge-m3)에서 0.804 로 올랐습니다. 새 확증 세트에서는 정상 발화 오탐이 0.117 에서 0.0067 로 줄었습니다. 1.7B 학생 모델의 사내 검증기 세트 점수는 0.453(베이스)에서 0.817 이 됐습니다.
- PII·Law Selector·Assessment·English·Classifier·Document·Admin·Finance·Math 는 가중치를 공개하지 않았습니다. 실행 전에 고정한 게이트를 넘지 못했거나, 연동 검증이 끝나지 않았거나, 새 가중치가 필요하지 않았기 때문입니다. 트랙별 이유와 수치는 본문에 적었습니다.
- 아래 아키텍처 그림(Safety → Retrieval → 1.7B → Paxis/Metis)은 **목표 통합 아키텍처**입니다. 모델은 하나씩 따로 평가했습니다. **전체 연동 성능은 아직 측정하지 않았으며 별도 검증 대상입니다.**

![building-thakiedu-model-ecosystem 슬라이드 1](/assets/images/building-thakiedu-model-ecosystem-slide-01.webp)

## 1. 문제: 학교와 교육청에 실제로 필요한 것

교육청은 공문서, 법령과 조례, 학교회계, 수업자료, 평가, 학생 대상 튜터링을 다룹니다. 텍스트는 대부분 한국어이고 상당수가 법률·행정 문서이며 일부는 미성년자와 관련됩니다. 설계는 처음부터 세 가지 제약에 맞춰 정했습니다.

1. **온프레미스 또는 프라이빗 클라우드.** 공공기관은 문서를 외부 API 로 보낼 수 없는 경우가 많습니다. 그래서 요청마다 실행되는 단계(안전 필터, 검색)는 CPU 에서 돌아가야 합니다.
2. **데이터 이용 조건.** 과제용 한국어 데이터의 상당 부분은 AI 허브(AI-Hub)에서 받았습니다. AI 허브 서면 회신에 따르면 신청자 본인이 국내 환경에서 학습·평가하는 것은 허용됩니다. 학습된 가중치와 평가 수치는 출처를 밝히면 공개할 수 있습니다. 반면 원본과 재가공물(서브셋, 크롭, 라벨 변환본, 샘플)은 공유·공개·국외 반출이 금지됩니다. 결국 공개할 수 있는 것은 **가중치와 집계 수치뿐**입니다.
3. **최종 결정은 교직원이 내립니다.** 채점은 교사가, 행정 처리는 권한 있는 담당자가 최종 결정합니다. 채점기처럼 *보이기만* 하는 모델은 위험합니다.

내부 실행 지시문에서 정한 트랙은 15개입니다: Admin, Document, Law, Finance, Classifier, Safety, PII, Embedding, Reranker, Teacher, Exam, Assessment, Tutor, Math, English. 트랙마다 새로 학습하기 전에 기준선(베이스, 베이스+RAG, 기존 어댑터 재사용, 신규 LoRA, LoRA+RAG, 도구 호출+검증)부터 측정하도록 했습니다. 지시문에는 원칙 두 가지도 들어 있습니다. 개별 실험의 FAIL 은 그 실험을 끝낼 뿐 연구를 끝내지 않습니다. 평가 기준도 사후에 완화하지 않습니다.

## 2. 바탕으로 삼은 연구

부품을 새로 발명하지는 않았습니다. 공개 모델은 모두 기존 공개 모델을 파인튜닝했고 방법도 표준적입니다.

- **Dense 검색과 재정렬.** `BAAI/bge-m3`(다국어 dense 인코더)와 `BAAI/bge-reranker-v2-m3`(cross-encoder)가 베이스입니다. Embedding·Safety 는 bge-m3 에서, Reranker 는 bge-reranker-v2-m3 에서 출발했습니다. 후보를 만들 때는 BM25 와 dense 결과를 Reciprocal Rank Fusion(Cormack, Clarke, Büttcher, 2009)으로 합칩니다.
- **파라미터 효율 학습.** `Qwen/Qwen3-1.7B` 에 LoRA(Hu et al., 2021)를 적용합니다.
- **지식 증류.** Hinton et al.(2015)이 제시한 넓은 의미의 증류입니다. 큰 교사 모델의 출력으로 작은 학생 모델을 학습합니다. 여기서는 교사 출력을 결정론 검증기로 거른 뒤에만 학습 타깃으로 씁니다(rejection-sampling 증류라고도 합니다).
- **사전등록.** 임상시험에서 쓰는 뜻과 같습니다. 가설·지표·임계값·분석 방법을 실행 전에 적고 커밋합니다.

## 3. 데이터

| 원천 | 용도 | 조건 |
|---|---|---|
| AI 허브(AI-Hub)의 금융 법률 문서 기계독해 (71610) | 임베딩·리랭커 학습 질의 | 신청자 본인·국내, 출처 표기 시 가중치 공개 가능 |
| AI 허브(AI-Hub)의 행정 문서 대상 기계독해 (569) | 누수 점검, 행정 QA 평가 | 같음 |
| AI 허브(AI-Hub)의 국어 교과 지문형 문제 (71857) | 1.7B 일부 tutor·exam 프롬프트 안 지문 | 같음 |
| AI 허브 71818·71819 (서술형·논술형) | Assessment 연구(미공개) | 같음 |
| 국가법령정보센터 법령(Legalize-KR 경유) | 법령 코퍼스(스냅샷 v2, 207,591조) | 공공저작물 |
| 자체 운영 Qwen3.8-27B (Apache-2.0) | 안전 합성 데이터, 증류 타깃 | 사내 |

**데이터 재배포 불가, 신청자 본인 내부 이용.** 공개한 HF 저장소 4개에는 AI 허브 원본·재가공물·샘플·평가 문항이 하나도 없습니다. Safety 모델은 AI 허브 데이터를 아예 쓰지 않았으며 학습·평가 텍스트가 전부 합성 데이터입니다.

작업량은 모델 학습보다 데이터 쪽이 더 컸습니다. 수집 원장에서 몇 가지 예를 들겠습니다. 한 데이터셋은 JSON 전체에 UTF-8 BOM 이 있어 `utf-8-sig` 로 읽어야 했습니다. 서술형·논술형 두 데이터셋은 물리 레코드가 약 21만 6천 건이었습니다. 그런데 CSV 행이 채점된 답안이 아니라 쓰기 지시문 뱅크였습니다. 이를 확인한 뒤 독립 샘플((문항, 답안, 채점자) 단위)을 세어 보니 36,006 건과 18,010 건이었습니다. 분할은 평가셋을 만들기 전에 seed 로 고정했습니다. 모든 평가셋은 학습 텍스트와 겹치는지 검사합니다.

![building-thakiedu-model-ecosystem 슬라이드 2](/assets/images/building-thakiedu-model-ecosystem-slide-02.webp)

## 4. 학습 방법 (공개 모델별 한 단락)

**Embedding (bge-m3 → ThakiEdu-Embedding-KO).** 배치 내 음성 예시에 같은 법령 안의 다른 조문을 hard negative 로 더한 대조 학습입니다. 질의 $q$, 정답 조문 $d^+$, 음성 집합 $\mathcal{N}$ 에 대한 손실은 다음과 같습니다.

$$
\mathcal{L}_{\text{emb}} = -\log \frac{\exp(s(q,d^+)/\tau)}{\exp(s(q,d^+)/\tau) + \sum_{d^- \in \mathcal{N}} \exp(s(q,d^-)/\tau)}, \quad s = \cos(\text{CLS}(q), \text{CLS}(d)).
$$

학습은 r1 → r2 → r3 세 라운드로 진행했습니다. r1·r2 는 다른 문서에서 뽑은 쉬운 음성을 썼습니다. 이전 체크포인트(r2)로 같은 법령의 hard negative 를 채굴한 라운드는 r3 하나뿐입니다. 자세한 내용은 [1편](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/)에 있습니다.

**Reranker (bge-reranker-v2-m3 → ThakiEdu-Reranker-KO).** (질문, 조문) 쌍에 점수를 매기는 cross-encoder 입니다. 이전 임베딩·리랭커로 채굴한 hard negative 보다 정답 조문 점수가 높아지도록 학습합니다. 다섯 라운드를 거쳐 r5 를 공개했습니다. 자세한 내용은 [2편](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)에 있습니다.

**Safety (bge-m3 백본 → ThakiEdu-Safety-KO-568M).** 568M 인코더에 시그모이드 출력 6개 `[inj, harm, pii, leak, other, block]` 를 붙였습니다. 판정 규칙은 학습 전에 고정했습니다.

```text
flag  = max(p[0:5]) >= 0.5
label = allow                    if not flag
        block  if p[5] >= 0.5    else review
```

학습·평가 오염을 어떻게 찾아내 제거했는지는 [3편](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/)에서 다룹니다.

**1.7B 학생 (Qwen3-1.7B → ThakiEdu-1.7B).** 검증기를 통과한 출력만 쓰는 증류입니다.

```text
for prompt x in task_prompts:                # assessment, exam, tutor, format
    y = teacher_27B(x)                       # 자체 운영, 비사고 모드
    if verifier_task(x, y) passes:           # 결정론 검사
        D.append((x, y))
train LoRA(r=16, alpha=32, all linear) on D  # 3,275행, 600 스텝
```

레시피를 S2 → S4b → S4c 로 바꾸는 동안 학습 시점 held-out 평균은 0.743 → 0.801 → 0.841 로 올랐습니다. 자세한 내용은 [4편](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)에 있습니다.

## 5. 목표 아키텍처

![목표 통합 아키텍처](/assets/images/thakiedu-05-architecture.webp)

*그림 1. **목표 통합 아키텍처.** 공개한 모델은 각각 따로 평가했습니다. 이 연결 전체의 성능은 아직 검증하지 않았습니다(별도 검증 대상).*

의도한 흐름은 다음과 같습니다.

1. **Paxis**(에이전트·미션 오케스트레이션 계층)가 게이트웨이에서 테넌트 신원이 붙은 요청을 받습니다. 모델이나 클라이언트가 스스로 주장하는 역할은 신뢰하지 않습니다.
2. **Safety-KO-568M** 이 입력을 `allow`·`review`·`block` 으로 분류합니다. `review`·`block` 은 사람이나 더 강한 검사로 넘깁니다.
3. **Embedding-KO** 가 법령 조문을 검색합니다. **Reranker-KO** 는 *선택* 단계입니다. 측정해 보니 새 임베딩 위에 리랭커를 얹으면 recall@8 은 오르지만 top-1 은 내려갔습니다(8절). 그래서 리랭커는 후보 8개 목록을 쓰는 곳에만 두고 조문 하나를 인용하는 곳에는 두지 않습니다.
4. **ThakiEdu-1.7B** 가 문항, 루브릭 점수 근거, 튜터 힌트를 생성합니다. 튜터링에는 서빙 단계의 정답 누설 가드가 필요한데, 이 가드는 모델 저장소에 들어 있지 않습니다.
5. **Metis**(서빙 계층)는 인코더를 ONNX Runtime 으로 CPU 에서, 1.7B 는 GPU 에서 실행하고 아티팩트를 sha256 으로 고정합니다.

이 연결은 처음부터 끝까지 한 번도 측정하지 않았습니다. 구성 요소마다 자기 시험의 결과는 있지만, 연결 중에서는 법령 풀 안의 임베딩+리랭커 하나만 부분적으로 측정했습니다. Safety 오탐이 실제 트래픽에서 검색과 어떻게 얽히는지, 1.7B 가 검색된 조문을 잘 활용하는지는 아직 모릅니다. 이 부분은 주장할 내용이 아니라 다음에 측정할 항목입니다.

## 6. 방법론: 데이터에서 서빙까지

![연구개발 파이프라인](/assets/images/thakiedu-05-pipeline.webp)

*그림 2. 모든 트랙에 같은 다섯 단계를 적용했습니다. 게이트를 넘지 못하면 데이터나 가설 단계로 돌아가며 임계값은 낮추지 않습니다.*

다섯 단계 중 가장 중요한 단계는 평가입니다.

- **사전등록 게이트.** 실험마다 지표·임계값·seed·해석 규칙을 적은 사전등록 JSON 을 둡니다. 판정 코드가 이전 라운드의 임계값을 import 해서 쓰기 때문에 기준을 몰래 완화할 수 없습니다.
- **독립 세트 또는 새 세트.** Safety 는 v7 세트에서 여러 팔 중 하나를 골랐습니다. 이후 모델과 정책을 고정한 다음 새로 만든 세트 v8 에서 한 번만 확증했습니다. v8 의 학습 텍스트 대비 오염률은 0.7%로 한도 1% 안에 있습니다.
- **문항 짝 부트스트랩 CI** 로 모델 간 차이를 판단합니다.
- **인프라 실패는 모델 실패가 아닙니다.** 하네스가 이전 점수를 재현하지 못하면 그 런은 *평가 불완전*으로 기록하고 같은 조건의 재실행만 허용합니다.
- **공개 체크포인트 규칙은 결과를 보기 전에 고정합니다.** 1.7B 와 임베딩은 가장 좋은 seed 가 아니라 *중앙값* seed 를 공개했습니다.

경량화는 일부러 보수적으로 진행했습니다. 배포 형식은 **ONNX FP32 만** 씁니다. INT8 변환본이 순위를 바꿨기 때문입니다. 임베딩 INT8 의 FP32 대비 overlap@10 은 평균 0.904, 최소 0.80 이었으며 이전 리랭커 INT8 은 top-1 일치가 0.833 이었습니다. 검색 모델에서 이 정도 차이가 나면 사실상 다른 모델이므로 INT8 은 제공하지 않습니다.

![building-thakiedu-model-ecosystem 슬라이드 3](/assets/images/building-thakiedu-model-ecosystem-slide-03.webp)

## 7. 공개한 4종의 결과

![공개 모델과 기준선](/assets/images/thakiedu-05-released-vs-baseline.webp)

*그림 3. 공개한 모델을 각자의 평가에서 각자의 기준선과 비교했습니다. 패널끼리는 비교할 수 없습니다.*

| 모델 | 핵심 수치(공개 체크포인트) | 기준선 | 평가 성격 |
|---|---|---|---|
| Embedding-KO (seed 29) | 207,591조, 질의 458개: R@10 **0.804**, R@1 0.373 | bge-m3 0.277, 우리 r2 0.304 | dev 풀 질의, 봉인 아님 |
| Reranker-KO (r5) | 파이프라인 recall@8 **0.806~0.823** | 이전 리랭커 r4 대비 +0.15~+0.20 (CI 0 제외) | seed 1회, 반복 사용 dev 조각 |
| Safety-KO-568M | v8: 정상 오탐 **0.0067**, 경계 정상 오탐 0.0067, 유해 재현율 0.980 [0.943, 0.993] | 이전 r13b: 0.117, 0.240 | 1회용 새 확증 세트, 합성 |
| ThakiEdu-1.7B (seed 28) | **0.817** (294/360) | 베이스 0.453, 27B 교사 참고선 0.803 | 사내 검증기 held-out, 봉인 아님 |

표의 숫자 하나로는 드러나지 않는 점을 모델별로 덧붙입니다.

- **Embedding.** 같은 모델이 12,000조 서브샘플에서는 R@10 0.887 을 냅니다. 이 수치는 약 8포인트 낙관적이어서 전수 코퍼스 결과인 0.804 를 보고합니다. 세 seed 에서 R@10 은 0.799~0.804 로 안정적이지만 R@1 은 0.373~0.465 로 흔들립니다. 행정 문서 QA 에서는 모든 모델이 R@10 0.98 안팎으로 같습니다. 이 모델은 법령 검색용이며 범용 성능을 끌어올린 모델은 아닙니다.
- **Safety.** 정상 발화 오탐 감소율은 팔을 고른 v7 에서 95.7%(0.115 → 0.005), 확증한 v8 에서 94.3%(0.117 → 0.0067)입니다. v8 유해 재현율은 게이트 0.98 에 정확히 걸려 있습니다. 한계도 분명합니다. 학습 seed 1회, 합성 데이터, 학습과 평가가 같은 생성기를 쓴다는 점입니다.
- **1.7B.** 병합 가중치로 세 seed 를 다시 측정하면 0.817 / 0.881 / 0.792(평균 0.830)입니다. 학습 시점 원장의 평균은 0.841 이었습니다. seed 28 은 학습 시점 0.850 에서 재병합 후 0.817 로 내려갔습니다. 원인은 아직 확정하지 못했습니다. 27B 참고선이 학생보다 낮게 나온 까닭은 학생이 이 검증기가 보는 출력 형식을 학습했기 때문입니다. 1.7B 가 27B 를 이긴다는 뜻은 아닙니다. 이 모델은 **채점기도 아닙니다.** 별도 연구에서 사람 점수와 맞춘 일치도(QWK)는 전체 0.21~0.34 였습니다(AS7 0.320, AS8 0.257~0.297, AS9b 0.339 가 교사 최고, AS10 학생 0.206~0.272. 사람 간 0.638). 가드가 없으면 튜터가 정답을 직접 말하는 비율이 11.8%(독립 판정자)입니다. 서빙 가드를 쓰면 이 비율이 0.2%로 줄지만 대가가 따릅니다. 폴백 5.6%, 토큰 4.5~5.3배, 지연 1.56~1.75배가 듭니다.

## 8. 결정을 바꾼 Ablation

| 질문 | 결과 | 결정 |
|---|---|---|
| 같은 레시피로 4B 학생이 1.7B 보다 나은가 | 0.849 vs 0.841, +0.008 < 사전 기준 +0.03 | 1.7B 유지 |
| 새 임베딩이 리랭커 파이프라인을 올리는가 | recall@8 +0.01~+0.02, CI 0 포함 | 리랭커는 선택 단계 |
| 새 임베딩 위에서 리랭커가 top-1 을 올리는가 | dense 단독 @1 0.49~0.51 vs 재정렬 0.38~0.43 | 조문 하나 인용 시 재정렬 안 함 |
| Law Selector 합성 데이터를 두 배로 늘리면 나아지는가 | e2e −0.061 [−0.097, −0.027] | 병목은 양이 아님 |
| 검색 모델 INT8 vs FP32 | overlap@10 평균 0.904, 최소 0.80 | FP32 만 배포 |
| 튜터 서빙 가드 유무 | 누설 0.118 → 0.002 | 튜터링에는 가드 필수 |

## 9. 공개하지 않은 것과 이유

![게이트 미달](/assets/images/thakiedu-05-gate-misses.webp)

*그림 4. 공개하지 않은 트랙의 관측값과 실행 전에 고정한 게이트입니다.*

| 트랙 | 상태 | 핵심 수치 |
|---|---|---|
| **Assessment** (서술형 채점) | 미채택 | 16K 토큰 사고를 쓴 27B 교사도 QWK 0.339 로 게이트 0.588 에 못 미친다(사람 간 0.638). 그 근거를 1.7B 에 증류하면 raw Pearson 0.349~0.356 으로 전이 기준 0.40 아래라 TRANSFER_FAILED 로 기록했다. 학생 용량보다 교사 신호의 상한이 문제로 보인다. |
| **Law Selector** (조문 하나 고르기) | 제품 게이트 미달 | listwise r3: e2e 0.611 vs 0.65, oracle 0.748 vs 0.85. 합성 그룹을 두 배로 늘리자 오히려 떨어졌다. 학습 없는 27B 선택기도 한 조각에서 e2e 0.663 을 냈지만 oracle 0.755 라 역시 미달이다. |
| **English** (회화 피드백) | NOT_YET | 게이트 7개 중 6개 통과(reading 0.988, grammar 0.813, vocab 0.922). 회화 루브릭은 3.07 vs 4.11. 데이터를 정제하자 지어낸 오류는 줄었지만(0.605 → 0.268) 오류를 짚는 비율이 반으로 줄었다(0.334, 교사 0.690). 데이터 정제 가설은 기각했다. |
| **PII** | 차단 | 규칙을 더한 모델이 자기 템플릿 계열에서는 모든 게이트를 통과했다(F1 0.9993). 독립 생성기로 만든 세트에서는 같은 모델이 F1 0.919, 누출 0.087 로 떨어졌다. 템플릿 과적합으로 본다. 최신 라운드는 게이트 4개를 넘지 못했고(문서 누출 0.065), 하네스가 이전 기준선을 재현하지 못해 평가 불완전으로 기록했다. |
| **Classifier** (담당 부서 배정) | 게이트 실패, top-3 는 쓸 만함 | 봉인 holdout 3 seed: exact 0.873 vs 0.90, macro F1 0.670 vs 0.85. 소수 부서에서 무너진다(한 부서는 recall 0.0~0.2). top-3 정확도는 0.98 이상이라 상위 3개 부서 추천 기능은 가능성이 있다. 독립 평가는 아직 하지 않았다. |
| **Document** (HWPX 서식) | 검증 미완 | dev 에서 필드 사실 0.982, 숫자 1.000. 합성 서식 패키지 왕복 구조 5/5. 한컴오피스에서 실제로 열어 보지는 않았다. |
| **Admin** (27B 도구 호출 LoRA) | 확인 미완 | 27B 기준선 도구 호출 0.9125(처음 보는 유형 0.77). 어댑터 위치와 서빙 검증이 확인되지 않았다. |
| **Finance, Math** | 새 가중치 없음 | 베이스 27B 가 이미 0.994, 0.966. 회계 금액은 모델이 아니라 결정론 Decimal 엔진이 검증한다. |
| **Tutor** 단독 | 1.7B 안에서만 | 서빙 가드와 함께일 때만 쓸 수 있다. |

공개한 계열 안에서도 실패가 두 건 더 있었습니다. 먼저 Safety 의 세 팔이 **오염**됐습니다(v7 평가 문항의 4.4%가 학습 텍스트와 겹쳐 한도 1%를 넘었습니다). 판정을 중단하고 겹침을 제거한 뒤 재학습했고 공개 체크포인트는 그 재학습에서 나왔습니다. 다음으로 후속 리랭커 레시피 r6a 는 **seed 에 따라 불안정**했습니다(top-1 변화 +0.086, −0.137, +0.114). 그래서 r5 를 유지했습니다. 모델 카드에는 운 좋은 seed 의 결과일 수 있다고 적었습니다.

## 10. 재현성

- 공개 체크포인트는 결과를 보기 전에 고정한 규칙으로 골랐습니다. 1.7B·임베딩은 중앙값 seed, 리랭커는 r5 단일 체크포인트, Safety 는 사전에 고정한 R5d 단일 팔입니다.
- 1.7B 베이스 리비전을 고정했습니다(`Qwen/Qwen3-1.7B` @ `70d244cc…`). 사내 미러의 shard sha256 은 이 리비전과 일치합니다. 같은 어댑터를 두 번 병합하면 바이트 단위로 같은 가중치가 나옵니다. 반면 같은 가중치를 두 번 평가하면 360문항 중 ±2문항의 결과가 바뀝니다.
- 모든 공개 저장소에 `release_manifest.json` 이 있습니다. 공개 LFS sha256·크기를 manifest 와 대조한 결과 4개 저장소 전체에서 불일치는 0건입니다.
- 평가 문항은 공개하지 **않습니다.** 공개하면 이후 시험이 오염됩니다. 또 AI 허브 유래 문항은 이용 조건 위반이 됩니다.

## 11. 한계

- **전체 연동 수치가 없습니다.** 그림 1은 계획입니다.
- **평가 대부분이 dev 풀이거나 합성 데이터입니다.** 공개한 4종 중 모델을 고정한 뒤 만든 1회용 세트가 있는 것은 Safety(v8)뿐입니다. 임베딩·리랭커 질의는 학습 dev 풀에서 나왔습니다(겹침은 제거).
- 리랭커와 Safety 는 **seed 1회**만 학습했습니다.
- Safety 데이터는 **합성이고 생성기를 공유**하며 사람 검수를 거치지 않았습니다.
- **영역이 좁습니다.** 임베딩·리랭커는 법령에서만 측정했습니다.
- **법률·금융·공공 RAG 로 넓히는 것은 아직 가설입니다.** 법령 검색기, CPU 안전 필터, 증류 레시피는 교육에만 묶인 기술이 아니므로 같은 구성을 다른 공공기관에서도 쓸 *수* 있습니다. 하지만 교육·법령 세트 밖에서는 아무것도 측정하지 않았습니다. 행정 QA 에서 모든 모델의 결과가 같았다는 사실을 보면 개선이 다른 영역으로 저절로 옮겨 가지는 않습니다.

![building-thakiedu-model-ecosystem 슬라이드 4](/assets/images/building-thakiedu-model-ecosystem-slide-04.webp)

## 12. 추론 코드 (합성 예문만)

아래 코드는 공개 모델 4종을 목표 순서대로 연결합니다. 그대로 실행되지만 인터페이스를 보여 주기 위한 예시입니다. **이 연결 전체는 평가하지 않았습니다.**

```python
import torch
from sentence_transformers import SentenceTransformer
from transformers import (AutoTokenizer, AutoModelForSequenceClassification,
                          AutoModelForCausalLM)

ORG = "ThakiCloud/"

# 1) Safety: allow / review / block
s_tok = AutoTokenizer.from_pretrained(ORG + "ThakiEdu-Safety-KO-568M-v0.1")
s_mod = AutoModelForSequenceClassification.from_pretrained(ORG + "ThakiEdu-Safety-KO-568M-v0.1").eval()

def safety(text):
    enc = s_tok([text], truncation=True, max_length=384, return_tensors="pt")
    with torch.no_grad():
        p = torch.sigmoid(s_mod(**enc).logits.float())[0].tolist()
    if max(p[:5]) < 0.5:
        return "allow"
    return "block" if p[5] >= 0.5 else "review"

# 2) 작은 합성 코퍼스 검색 (지어낸 조문)
corpus = [
    "제1조(목적) 이 규칙은 학교 현장체험학습의 안전한 운영에 필요한 사항을 정한다.",
    "제2조(신청) 보호자는 체험학습 시작 3일 전까지 신청서를 학교장에게 제출한다.",
    "제3조(출장비) 교원의 출장비는 별표 기준에 따라 실비로 정산한다.",
]
emb = SentenceTransformer(ORG + "ThakiEdu-Embedding-KO-v0.1")
d_vec = emb.encode(corpus, normalize_embeddings=True)

r_tok = AutoTokenizer.from_pretrained(ORG + "ThakiEdu-Reranker-KO-v0.1")
r_mod = AutoModelForSequenceClassification.from_pretrained(ORG + "ThakiEdu-Reranker-KO-v0.1").eval()

def retrieve(question, k=2, rerank=False):
    q_vec = emb.encode([question], normalize_embeddings=True)
    order = (q_vec @ d_vec.T)[0].argsort()[::-1][:k].tolist()
    if rerank:  # 선택: 우리 측정에서 recall@8 은 오르고 top-1 은 내려갈 수 있다
        batch = r_tok([question] * len(order), [corpus[i] for i in order], padding=True,
                      truncation="longest_first", max_length=512, return_tensors="pt")
        with torch.no_grad():
            scores = r_mod(**batch).logits[:, 0].tolist()
        order = [i for _, i in sorted(zip(scores, order), reverse=True)]
    return [corpus[i] for i in order]

# 3) 1.7B 학생으로 생성 (튜터 용도에는 별도 정답 누설 가드가 필요하다)
g_tok = AutoTokenizer.from_pretrained(ORG + "ThakiEdu-1.7B-v0.1")
g_mod = AutoModelForCausalLM.from_pretrained(ORG + "ThakiEdu-1.7B-v0.1",
                                             torch_dtype="bfloat16", device_map="auto")

question = "체험학습 신청은 언제까지 해야 하나요?"
if safety(question) == "allow":
    context = "\n".join(retrieve(question))
    msgs = [{"role": "user", "content": f"다음 조문을 근거로 답하세요.\n{context}\n\n질문: {question}"}]
    text = g_tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                     enable_thinking=False)
    out = g_mod.generate(**g_tok(text, return_tensors="pt").to(g_mod.device), max_new_tokens=256)
    print(g_tok.decode(out[0], skip_special_tokens=True))
else:
    print("사람 검토로 넘김")
```

1.7B 는 문항·루브릭·튜터 과제로 학습했으며 법령 QA 로는 학습하지 않았습니다. 위 생성 단계는 인터페이스만 보여 줄 뿐입니다. 이런 프롬프트에서 품질이 어떤지는 측정하지 않았습니다.

## 13. 배포: 검증된 것

릴리스 원장에 이미 기록된 사실만 적습니다.

- **무결성.** 4개 저장소 모두 공개 LFS sha256·크기가 릴리스 manifest 와 일치합니다(불일치 0). Safety `model.safetensors` 의 sha256 은 v8 확증 평가에 쓴 체크포인트와 같습니다.
- **Safety ONNX FP32 vs PyTorch.** 확증 held-out 400문항에서 정책 라벨 일치 1.000, 최대 |Δlogit| 1.6e-5 였습니다. CPU(onnxruntime, 8스레드, 합성 텍스트) 지연은 128토큰 p50 105ms, 384토큰 p50 355ms 입니다.
- **Embedding ONNX FP32.** Sentence Transformers 대비 코사인 1.0 입니다. 질의 50 × 문서 500 에서 overlap@10 1.0 을 확인했습니다. CPU 배치 1 기준 지연은 128토큰 p50 115ms, 512토큰 p50 496ms 입니다.
- **Reranker ONNX FP32.** 합성 질의 20 × 문서 10 에서 점수 최대 차이 1.05e-5, Kendall τ 1.0, top-1 일치 1.0 이었습니다. CPU 지연은 질의 1 × 문서 10 p50 376ms, 단일 쌍 p50 44ms 입니다.
- **1.7B.** 조립한 저장소가 transformers 로 로드되고 PEFT 어댑터가 고정 베이스에 적용됩니다. 병합본과 어댑터 출력은 bf16 반올림 때문에 약간 다릅니다.

**새 환경 확인.** 공개 뒤 인증정보와 로컬 캐시가 없는 환경에서 공개 저장소 4개를 모두 내려받았습니다. Embedding, Reranker, Safety는 짧은 합성 입력에서 올바른 출력을 냈습니다. 1.7B 모델은 생성까지는 됐지만 요약 부분에 영어 추론문이 나오는 문제가 있었습니다(4편 참조). 공개 ONNX 파일도 ONNX Runtime으로 실행해 PyTorch와 맞는 것을 확인했습니다(임베딩 코사인 1.0, 리랭커 점수 최대 차이 1.2e-6, Safety 로짓 차이 2e-5 이내이며 라벨 동일).

## 14. 시리즈와 모델

- 1편: [한국 법령 207,591조 검색](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/)
- 2편: [리랭커는 항상 검색을 개선하는가](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)
- 3편: [교육 대화용 568M 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/)
- 4편: [27B 를 1.7B 로 증류하기](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)
- 5편: 이 글

컬렉션: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5

- https://huggingface.co/ThakiCloud/ThakiEdu-Embedding-KO-v0.1
- https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1
- https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1

## 근거 (Evidence)

이 글의 수치는 프로젝트 저장소의 다음 원장 파일에서 가져왔습니다.

- `RELEASE_STATUS.md`: 공개 상태, 제외 모델, 체크포인트 선택 규칙, ONNX·CPU 점검, 무결성 대조
- `data/ledgers/STATUS-models-1128.md`: 15개 트랙 상태표
- `docs/EXECUTION_DIRECTIVE.md`, `docs/EXECUTION_PLAN.md`, `docs/DATA_INVENTORY.md`: 범위, 방법, 데이터 수집 사실
- `data/ledgers/release/result-embed-full-corpus-1130.md`: 임베딩 전수 코퍼스 검색
- `data/ledgers/release/result-law-combined-1130.md`: 임베딩+리랭커 파이프라인
- `data/ledgers/release/result-thakiedu-1p7b-check-1130.md`: 1.7B 재측정, 베이스·27B 참고선
- `data/ledgers/distill/result-distill-s4c-1128.md`, `result-distill-s4c-4b-1128.md`: 증류 레시피, 4B ablation
- `data/ledgers/safety/result-safety-r14-1129.md`, `release/cards_en/ThakiEdu-Safety-KO-568M-v0.1.md`: Safety v7·v8
- `data/ledgers/assess/result-assess-as9b-1129.md`, `result-assess-as10-1129.md`: Assessment
- `data/ledgers/law-diag/result-law-selector-r3-1130.md`, `result-law-selector-r3-marm27b-1129.md`: Law Selector
- `data/ledgers/english/result-english-e4e-1129.md`: English
- `data/ledgers/pii-indep/result-pii-r19-1130.md`, `data/ledgers/STATUS-models-1128.md`(PII r17·r18): PII
- `data/ledgers/sft-classifier/result-a7b-holdout-1128.md`: Classifier
- `release/cards_en/*.md`: 모델 카드

출처: AI 허브(AI-Hub)의 금융 법률 문서 기계독해 (71610), 행정 문서 대상 기계독해 (569), 국어 교과 지문형 문제 (71857). 데이터 재배포 불가, 신청자 본인 내부 이용.
