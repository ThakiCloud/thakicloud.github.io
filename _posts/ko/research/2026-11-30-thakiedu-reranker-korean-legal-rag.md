---
title: "리랭커는 항상 검색을 개선하는가 · recall@8 은 올렸지만 top-1 은 내린 한국어 법령 리랭커"
seo_title: "한국어 법령 리랭커 ThakiEdu-Reranker-KO-v0.1: recall@8 은 오르고 top-1 은 내렸습니다"
seo_description: "한국어 법령 조문 리랭커 ThakiEdu-Reranker-KO-v0.1 은 이전 리랭커보다 recall@8 을 0.15~0.20 올렸습니다. 그러나 강한 임베딩 뒤에서는 top-1 이 0.49~0.51 에서 0.38~0.43 으로 내려갔으며 그 원인은 아직 검증하지 않은 가설입니다."
excerpt: "한국어 법령 조문 리랭커 ThakiEdu-Reranker-KO-v0.1 은 이전 리랭커보다 recall@8 을 0.15~0.20 올렸습니다. 그러나 강한 임베딩 뒤에서는 top-1 이 0.49~0.51 에서 0.38~0.43 으로 내려갔으며 그 원인은 아직 검증하지 않은 가설입니다."
date: 2026-11-30
tags:
  - reranker
  - rag
  - korean
  - legal-rag
  - cross-encoder
  - research-preview
permalink: /ko/research/thakiedu-reranker-korean-legal-rag/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/"
---

*이 글은 **Building AI for Korean Education and Public Services** 시리즈의 2편입니다. 임베딩 모델은 1편에서 다뤘습니다(/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/).*

**요약.** 법령 조문 후보를 다시 줄 세우는 한국어 cross-encoder `ThakiEdu-Reranker-KO-v0.1`(내부명 r5)을 학습했습니다. BM25 + Dense → 리랭커 파이프라인에서 이전 리랭커(r4)보다 recall@8 이 **+0.15~+0.20** 오릅니다. 평가 조각 두 개와 임베딩 두 종류 모두에서 문항 짝 부트스트랩 95% CI 가 0 을 포함하지 않습니다.

top-1 결과는 다릅니다. Dense 단계에 새 임베딩 r3(공개명 `ThakiEdu-Embedding-KO-v0.1`)을 쓰면 **Dense 단독 top-1 이 0.49~0.51 인데, 리랭커를 붙이면 0.38~0.43 으로 내려갑니다.** 리랭커가 학습한 후보 분포와 새 임베딩이 만드는 후보 분포가 다르기 때문이라고 보고 있지만 아직 가설입니다. 이를 확인하거나 기각할 실험은 돌리지 않았습니다. 이 가설이 틀릴 수 있는 이유도 아래에 함께 적었습니다.

실패한 후속 실험 두 개도 다룹니다. 인접 조 hard negative(r6b)는 기각됐습니다. 데이터를 갱신한 r6a 는 seed 하나에서는 확실히 좋아 보였는데, 다른 seed 에서 무너졌습니다.

---

## 1. 문제

과제는 한국어 법률 독해에서 나옵니다. 질문과 지문이 들어오면 답의 근거가 되는 조문, 예를 들어 "○○법 제3조"를 찾아야 합니다. 뒤 단계의 언어 모델이 검색된 조문을 읽고 하나를 고르므로 검색 품질이 시스템 전체의 상한이 됩니다.

검색 대상은 현행 법령 코퍼스 Legalize-KR 이고 스냅샷은 둘입니다. v1 은 173,569조, v2 는 207,591조입니다. 7.1절의 r4/r5 런은 v1 에서, 7.2절 결합 파이프라인과 9절 r6 런은 v2 에서 쟀으며 표마다 코퍼스를 밝혔습니다. 이 글의 리랭커 수치는 모두 **지문이 가리키는 법령 풀 안**(v2 런 기준 질의당 평균 약 236조)에서 잰 값입니다. 코퍼스 전체를 대상으로 한 전수 Dense 검색은 1편에서 다룹니다.

지표는 두 개를 봅니다.

- **recall@8**: 정답 조문이 상위 8개 안에 있는가. 다음 단계 선택기가 후보 8개를 읽으므로, 이 값이 선택 단계의 상한이 됩니다.
- **recall@1**: 정답이 1위인가. 선택기가 없거나 첫 후보를 그대로 쓰는 경로에서 중요합니다.

recall@8 은 좋고 recall@1 은 나쁜 리랭커도 쓸모가 있습니다. 다만 지금 가진 리랭커가 어느 쪽인지는 알고 써야 합니다.

![thakiedu-reranker-korean-legal-rag 슬라이드 1](/assets/images/thakiedu-reranker-korean-legal-rag-slide-01.webp)

## 2. 관련 연구

실제로 읽고 참고한 연구만 인용합니다.

- **Cross-encoder 재정렬**: Nogueira & Cho(2019, "Passage Re-ranking with BERT"). 1차 검색 뒤에 (질의, 문서) 쌍을 BERT 계열 인코더로 함께 읽어 점수를 매기는 구조입니다. 이 모델도 같은 구조를 씁니다.
- **베이스**: `BAAI/bge-reranker-v2-m3`. XLM-RoBERTa 기반 다국어 cross-encoder 입니다(BGE 계열, Chen et al. 2024, BGE M3-Embedding).
- **결합**: Reciprocal Rank Fusion(Cormack, Clarke & Büttcher, SIGIR 2009)으로 BM25 순위와 Dense 순위를 합칩니다.
- **Hard negative**: DPR(Karpukhin et al. 2020)은 검색기가 뽑은 오답이 무작위 오답보다 학습에 중요하다는 것을 보였습니다. RocketQA(Qu et al. 2021)는 그렇게 뽑은 오답 상당수가 사실은 정답(거짓 오답)이라는 문제를 지적했습니다.
- **1차 검색기에 맞춘 리랭커 학습**: Gao, Dai & Callan(ECIR 2021, "Rethink Training of BERT Rerankers in Multi-Stage Retrieval Pipeline")은 실제로 쓸 1차 검색기가 뽑은 오답 묶음에 그룹 softmax 를 걸어 리랭커를 학습했고 리랭커가 그 검색기의 후보 분포를 봐야 한다고 주장했습니다. 우리 손실도 같은 그룹 softmax 이고 top-1 결과도 그 주장과 맞는 방향이지만, 직접 검증하지는 않았습니다(9절).

## 3. 데이터

- **학습 원천**: AI 허브(AI-Hub) 금융 법률 문서 기계독해(71610)의 법령 MRC 부분. 봉인 문서는 빼고 빌드했습니다. **데이터 재배포 불가, 신청자 본인 내부 이용.** 이 글과 모델 저장소에는 원본·재가공 데이터와 평가 문항 원문이 없습니다. 아래 예문은 모두 합성입니다.
- **법령 본문**: Legalize-KR(국가법령정보센터 공공저작물 기반 현행 법령).
- **학습 그룹**: r5 레시피는 742행에서 시작합니다. 정답 키 해석과 코퍼스 존재 확인을 통과한 것은 309그룹(학습 281, 내부 검증 28)입니다. 나머지 433행은 코퍼스에 키가 없습니다. 그중 지문에 법령명이 없는 것이 294행, 모호한 것이 79행입니다. 평가 지문과 해시가 같은 학습 행은 뺐습니다. 평가 조각 A·C 와의 겹침은 **0건**입니다.
- **평가**: 법령 근거 dev 풀의 질의를 씁니다. 조각 A 는 앞 200개, 조각 C 는 400~599번입니다. 조각마다 정답 조문을 코퍼스 키로 풀 수 있는(resolvable) 질의가 175개입니다. **이 질의들은 내부 진단에 여러 번 쓴 dev 문항이며 봉인 holdout 은 아닙니다.** 조각 C 는 A 보다 덜 쓰였습니다.

여기까지 온 과정도 짧게 적습니다. 처음 두 번(v2·v3)의 법령 검색 결과는 처참해 보였습니다. v3 의 R3 recall@8 은 0.055 였습니다. 원인은 대부분 검색이 아니라 채점 키였습니다. 정답 대부분이 법령명 없이 "법 제N조"로 적혀 있고 어느 법인지는 지문이 정합니다. 지문에서 법령을 풀어 키를 만들자(키 v4) 같은 검색 코드가 0.718 을 냈습니다. 이 글의 수치는 모두 엄격 키(v4/v5) 기준입니다.

## 4. 학습 알고리즘

### 4.1 모델

Cross-encoder 는 (질의, 조문) 한 쌍을 함께 읽어 점수 하나를 냅니다.

$$ s(q, d) = \mathbf{w}^\top \mathrm{XLMR}_{24}\big([\mathrm{CLS}]\; q\; [\mathrm{SEP}]\; d\big)_{\mathrm{CLS}} + b $$

XLM-RoBERTa 24층 위에 로짓 하나짜리 헤드를 얹었습니다. 입력은 최대 512토큰이고 `truncation="longest_first"` 로 자릅니다. 질의는 질문 뒤에 지문 앞부분을 붙인 문자열입니다.

### 4.2 손실: 그룹 softmax 교차 엔트로피

학습 그룹 하나는 정답 조문 $d^+$ 1개와 같은 법령의 오답 $n=7$ 개로 이뤄집니다. 그룹 안 softmax 에서 정답의 교차 엔트로피를 최소화합니다.

$$ \mathcal{L}(q) = -\log \frac{\exp s(q, d^+)}{\exp s(q, d^+) + \sum_{j=1}^{7} \exp s(q, d^-_j)} $$

후보 8개에 대한 listwise 목적함수입니다. 선택기가 읽는 후보 수도 8개입니다.

### 4.3 오답을 어디서 가져오는가

가장 중요한 설계는 오답 구성입니다. 학습 질문마다 다음 순서를 따릅니다.

1. 지문에 나온 법령들로 법령 풀을 만듭니다.
2. 풀을 BM25 와 Dense 임베딩 **r2** 로 각각 줄 세우고 RRF 로 합칩니다.
   $\mathrm{RRF}(d) = \sum_{r \in \{\mathrm{bm25}, \mathrm{dense}\}} \frac{1}{60 + \mathrm{rank}_r(d) + 1}$ (순위는 0부터)
3. RRF 상위 50개에서 정답을 뺀 나머지를 **이전 리랭커 r4** 로 채점합니다.
4. 오답 = r4 점수 상위 오답 6개 + 같은 법령에서 무작위 1개.

즉 r5 는 **r2 + BM25 가 뽑고 r4 가 높게 친 오답**과 정답을 가르도록 배웁니다. 이 점은 8절에서 다시 다룹니다.

### 4.4 의사코드

```python
# r5: r4 에서 이어 학습, 같은 법령 hard negative
for q, passage, gold in train_items:
    pool   = articles_of(statutes_named_in(passage))
    fused  = rrf(bm25_rank(q, pool), dense_rank_r2(q, pool))[:50]
    wrong  = [d for d in fused if d not in gold]
    hard   = top_k(wrong, key=lambda d: r4.score(q, d), k=6)
    negs   = hard + random.sample(pool - gold - hard, 1)
    groups.append((q, gold[0], negs))           # 정답 1 + 오답 7

model = load("r4")                               # 이어 학습
opt   = AdamW(model.parameters(), lr=1e-5, weight_decay=0.01)
sched = linear_warmup_decay(warmup=0.06)
for epoch in range(2):
    for batch in shuffle(groups, batch_groups=4):    # 4그룹 = 32쌍
        logits = model(pairs(batch)).view(4, 8)       # 0열 = 정답
        loss = cross_entropy(logits, zeros(4))
        loss.backward(); clip_grad_norm(model, 1.0)
        opt.step(); sched.step(); opt.zero_grad()
```

잡 제출 전에 커밋한 사전등록에서 lr 1e-5, 2 epoch, 배치당 4그룹, max_len 512, warmup 6% 후 선형 감쇠, seed 20261128 을 고정했습니다. bf16 autocast 는 사전등록에 없던 항목으로, 잡 설정(`bench/law_r5.py`)에서 정했습니다. 내부 검증 MRR 은 0.20 → 0.49 → 0.65(2 epoch)로 올랐습니다.

### 4.5 r4 까지의 경과

- **r1·r2**: 쉬운 오답(다른 문서)으로 학습했습니다. dev top-1 이 1.0 으로 포화돼 모델 간 차이를 가를 수 없었습니다.
- **r3**: cascade(임베딩 상위 20 → 리랭커)로 평가했습니다. 쉬운 오답으로 학습하니 학습 전 베이스보다 오히려 조금 낮았습니다(r@1 0.853 vs 0.866, CI 겹침).
- **r4**: 검색기가 뽑은 hard negative(정답 아닌 상위 20 중 질의당 4개)로 학습했습니다. cascade r@1 은 0.900 으로 베이스 0.866 보다 높았습니다(CI 일부 겹침, 짝 검정은 하지 않음). 이 평가는 조문 검색 과제가 아닌 일반 문서 cascade 평가였습니다.
- **r5**: 같은 아이디어를 같은 법령 안 조문 단위로 옮겼습니다.

![thakiedu-reranker-korean-legal-rag 슬라이드 2](/assets/images/thakiedu-reranker-korean-legal-rag-slide-02.webp)

## 5. 파이프라인 구조

```
질문 + 지문
      │
      ├─ 법령 풀 (지문에 나온 법령, 평균 ~236조)
      │
      ├─ BM25 순위 ─┐
      ├─ Dense 순위 ┴─► RRF (k=60) ─► 상위 50 ─► cross-encoder r5 ─► 상위 8 ─► 선택기
      │
      └─ (대안) Dense 상위 k 만 사용
```

표의 약어는 다음과 같습니다. **R2** = 법령 풀 안 Dense 단독, **R3** = RRF 상위 50 → 리랭커.

## 6. 실험 설계

- 모델을 바꿀 때마다 가설, 게이트, 해석표를 담은 **사전등록**을 잡 제출 전에 커밋했습니다. 결과를 본 뒤 게이트를 바꾸지 않았습니다.
- 짝 비교에는 문항 단위 짝 부트스트랩의 95% 백분위 CI 를 씁니다(원장에 반복 수가 적힌 곳은 2,000회).
- r5 게이트: W1 R3 recall@8 ≥ 0.80, W1c R3 ≥ R2, W2 r4 대비 +0.05 이상.
- 따로 적지 않으면 seed 1회입니다. 이 단서가 중요한 이유는 9절에서 설명합니다.

## 7. 결과

### 7.1 v4 dev 에서 r5 (코퍼스 v1, 173,569조)

v4 하네스 런(`result-law-v4-retrieve-1128.md`, `result-law-r5-1128.md`)입니다. 코퍼스는 v2 대신 **v1** 을 썼습니다.

| 팔 (resolvable n=156) | @1 | @3 | @5 | @8 | @20 | @50 | MRR |
|---|---|---|---|---|---|---|---|
| R2 Dense 단독(임베딩 r2) | 0.064 | 0.551 | 0.641 | 0.699 | 0.808 | 0.904 | 0.332 |
| R3 → r4 | 0.397 | 0.571 | 0.635 | 0.718 | 0.801 | 0.878 | 0.513 |
| R3 → **r5** | **0.430** | **0.731** | **0.801** | **0.827** | 0.872 | 0.878 | **0.585** |

![recall@k](/assets/images/thakiedu-02-recall-at-k.webp)

게이트 셋을 모두 통과했습니다(0.827 ≥ 0.80, ≥ 0.699, +0.109 ≥ +0.05). r5 는 recall@8 을 RRF@50 상한(0.878)의 5pp 안까지 끌어올렸으므로, 이제 recall 을 더 크게 제약하는 쪽은 후보 생성입니다. 지문에 법령명이 없는 43건까지 넣은 전체 200 분모로 계산하면 recall@8 은 0.645 입니다.

### 7.2 결합 파이프라인: 임베딩 2 × 리랭커 2 × 조각 2

공개 전 검증 잡이고 코퍼스는 **v2**(207,591조)입니다. 조합마다 단일 실행이며 조각당 resolvable 175개입니다.

| 임베딩 | 리랭커 | 조각 | Dense @1 · @8 | R3 @1 · @8 · @50 · MRR |
|---|---|---|---|---|
| r2 | r4 | A | 0.080 · 0.680 | 0.360 · 0.657 · 0.863 · 0.468 |
| r2 | **r5** | A | 0.080 · 0.680 | 0.440 · **0.806** · 0.863 · 0.582 |
| r3 | r4 | A | 0.491 · 0.846 | 0.354 · 0.646 · 0.903 · 0.468 |
| r3 | **r5** | A | 0.491 · 0.846 | 0.429 · **0.823** · 0.903 · 0.577 |
| r2 | r4 | C | 0.120 · 0.749 | 0.360 · 0.640 · 0.857 · 0.461 |
| r2 | **r5** | C | 0.120 · 0.749 | 0.429 · **0.811** · 0.857 · 0.584 |
| r3 | r4 | C | 0.514 · 0.851 | 0.371 · 0.623 · 0.891 · 0.467 |
| r3 | **r5** | C | 0.514 · 0.851 | 0.383 · **0.823** · 0.891 · 0.558 |

R3 recall@8 짝 비교:

| 대비 | 조각 A | 조각 C |
|---|---|---|
| r5 − r4 (임베딩 r2) | +0.149 [+0.097, +0.206] | +0.171 [+0.114, +0.234] |
| r5 − r4 (임베딩 r3) | +0.177 [+0.120, +0.240] | +0.200 [+0.137, +0.263] |
| 임베딩 r3 − r2 (리랭커 r5) | +0.017 [−0.011, +0.046] | +0.011 [−0.011, +0.034] |

![짝 비교 CI](/assets/images/thakiedu-02-r5-vs-r4-ci.webp)

recall@8 에서 **r5 는 네 칸 모두 r4 를 이깁니다.** r2+r5 수치(0.806 / 0.811)는 이전 원장 값과 같아 재현이 확인됐습니다. 임베딩을 r2 에서 r3 로 바꿔도 **파이프라인** recall@8 은 거의 움직이지 않습니다(+0.01~+0.02, CI 가 0 포함). r3 가 **단독으로는** 훨씬 좋은데도 그렇습니다.

## 8. top-1 문제와 그 원인 후보

![top-1](/assets/images/thakiedu-02-top1-paradox.webp)

recall@1 열을 보면 다음과 같습니다.

- 임베딩 **r2** 에서는 Dense 단독 top-1 이 약합니다(0.08 / 0.12). 리랭크하면 0.43~0.44 로 올라 기대한 대로 움직입니다.
- 임베딩 **r3** 에서는 Dense 단독이 이미 **0.491 / 0.514** 입니다. RRF 와 r5 를 거치면 **0.429 / 0.383** 으로 떨어져, 리랭크 때문에 top-1 을 6~13pp 잃습니다.

recall@8 에서도 약하게 같은 모양이 보입니다. r3 Dense 단독은 0.846 / 0.851 이고 r3 + r5 파이프라인은 0.823 / 0.823 입니다. 원장에 이 대비(Dense 단독 vs 파이프라인)의 짝 CI 가 없으므로 @8 에서 차이가 있다고 주장하지는 않습니다. 점추정이 리랭커 쪽에 유리하지 않다는 사실만 기록합니다.

r5 의 top-1 이 어떤 임베딩을 넣어도 비슷하다는 점도 눈여겨볼 만합니다(r2 로 0.44 / 0.43, r3 로 0.43 / 0.38). 리랭커는 Dense 순서를 활용하지 않고 덮어씁니다. 그래서 Dense 가 맞힌 1위도 r5 가 다르게 판단하면 그대로 버려집니다.

**작업 가설: 후보 분포 불일치.** r5 의 오답은 RRF(BM25, r2) 에서 뽑아 r4 점수로 골랐습니다(4.3절). 그래서 r5 는 r3 가 만드는 헷갈리는 후보를 학습 중에 보지 못했습니다. r3 는 상위권에서 r2 보다 훨씬 강하므로 어려운 사례의 모양도 다를 수 있습니다. 그렇다면 r5 는 실제 파이프라인과 다른 혼동 사례에 맞춰 학습된 셈입니다. Gao et al.(2021)이 다단 파이프라인에 대해 제기한 주장과 같은 내용입니다.

**가설을 기각할 실험**(둘 다 아직 돌리지 않았습니다):

1. r5 오답을 r3 로 다시 채굴합니다(같은 레시피, 같은 seed 정책). R3 recall@1 이 최소한 r3 Dense 단독 수준으로 회복되는지 봅니다.
2. 점수를 덮어쓰는 대신 합칩니다. 예를 들어 Dense 점수와 리랭커 점수를 보간하거나, 리랭커로 2~8위만 다시 줄 세웁니다. 이것만으로 top-1 손실이 사라지면 원인은 학습 분포가 아니라 순서를 정하는 방식입니다.

**배제하지 못한 다른 설명:**

- **r3 의 dev 풀 이점.** 임베딩 평가 원장에 따르면 임베딩 학습 질의는 이 평가 질의와 같은 dev 풀에서 나왔습니다(겹침은 제거, 1편 참고). r3 의 top-1 이 강한 이유 중 일부는 리랭커가 놓친 신호 때문이라기보다 r3 가 이 분포에 가깝기 때문일 수 있습니다.
- **리랭커가 같은 법령 안 1위 구분 자체에 약할 수 있습니다.** 9절에서 보듯 top-1 은 seed 와 오답 구성에 따라 가장 크게 흔들리는 부분입니다.
- **입력 차이.** 리랭커는 질문과 잘린 지문을 조문과 함께 512토큰 안에 넣습니다. r3 도 추론은 512토큰이지만 학습은 384토큰이었습니다.

**실무 결론.** 상위 8개 후보 묶음이 필요한 경로(우리 선택기)에서는 r5 가 지금 가진 리랭커 중 가장 낫습니다. 선택기 없이 첫 결과를 그대로 쓰는 경로라면, 지금 원장으로는 `ThakiEdu-Embedding-KO-v0.1` 뒤에 r5 를 붙일 근거가 없습니다. 모델 카드에도 그렇게 적었습니다.

![thakiedu-reranker-korean-legal-rag 슬라이드 3](/assets/images/thakiedu-reranker-korean-legal-rag-slide-03.webp)

## 9. Ablation 과 실패한 실험

### 9.1 인접 조 hard negative(r6b): 기각

이 절의 r6 런은 코퍼스 **v2**(207,591조)에서 쟀습니다.

가설은 top-1 오류 대부분이 이웃 조(제N조 vs 제N±1조, "제N조의2" 변형) 혼동이라는 데서 출발했습니다. 인접 조를 최대 3개 오답으로 넣으면 나아질 것으로 봤습니다. 짝 팔 r6a 는 같은 갱신 데이터를 쓰되 인접 조를 넣지 않았습니다.

| 조각 | 팔 | @1 | @3 | @8 | MRR |
|---|---|---|---|---|---|
| A (반복 사용, n=175) | r5 | 0.446 | 0.703 | 0.806 | 0.584 |
| | r6a | 0.503 | 0.737 | 0.823 | 0.627 |
| | r6b | 0.314 | 0.709 | 0.811 | 0.526 |
| B (첫 사용, n=167) | r5 | 0.383 | 0.713 | 0.844 | 0.558 |
| | r6a | 0.539 | 0.743 | 0.862 | 0.662 |
| | r6b | 0.311 | 0.731 | 0.838 | 0.538 |

r6b − r5 top-1 은 A −0.131 [−0.211, −0.051], B −0.072 [−0.150, 0.000] 으로 주 게이트에서 실패했습니다. 인접 조를 오답으로 넣으면 r6a 대비 top-1 이 0.19~0.23 **떨어지고** @8 은 거의 그대로입니다. 남은 설명 두 가지는 검증하지 않았습니다. 첫째, 개정 과정에서 내용이 "제N조"와 "제N조의2" 사이를 옮겨 다니므로 인접 조가 사실은 정답일 수 있습니다(RocketQA 가 말한 거짓 오답 문제). 둘째, 표면이 거의 같은 오답을 1:7 로 몰아넣으면 점수 척도가 무너질 수 있습니다.

### 9.2 데이터 갱신(r6a): seed 하나에서만 이긴 실험

조각 B 에서 r6a 는 r5 보다 top-1 이 **+0.156 [+0.084, +0.222]** 높았습니다. seed 하나에서 나왔지만 CI 가 0 에서 한참 떨어진 큰 효과였습니다. 그래도 주 팔이 아니라 보고 팔이었기 때문에 채택하지 않았습니다. 대신 seed 두 개를 더하고 처음 쓰는 조각 C 에서 확인하는 실험을 사전등록했습니다.

| seed | r6a @1 | r5 @1 | r6a − r5 @1 [95% CI] | r6a @8 | r5 @8 |
|---|---|---|---|---|---|
| 20261128 | 0.514 | 0.429 | +0.086 [+0.017, +0.154] | 0.829 | 0.811 |
| 20261129 | 0.291 | 0.429 | **−0.137** [−0.217, −0.063] | 0.823 | 0.811 |
| 20261130 | 0.549 | 0.434 | +0.114 [+0.040, +0.194] | 0.829 | 0.811 |

![실패한 r6](/assets/images/thakiedu-02-failed-r6.webp)

평균은 +0.021 로 게이트(+0.05)에 못 미쳤고 seed 하나는 분명히 음수였습니다. **판정 FAIL, r5 유지.** 조각 A·B 에서도 모양이 같습니다(seed 29: −0.143, −0.048). 조각을 잘못 고른 탓으로 보기는 어렵습니다. 학습 자체가 seed 에 불안정한 것으로 판단합니다. 두 가지를 덧붙입니다.

- seed 29 도 recall@8 은 r5 이상이었습니다. 상위 8개 묶음은 지켰고 1위 정렬만 무너졌습니다.
- 그룹 349개, 검증 33그룹으로는 이 붕괴를 잡지 못했습니다. seed 29 의 검증 지표는 다른 seed 와 비슷했습니다.

이 결과를 보면 r5 도 다르게 읽어야 합니다. **r5 도 seed 1회입니다.** 운 좋은 seed 였을 수 있습니다. 모델 카드에도 그렇게 적었습니다.

(r5 의 조각 C top-1 은 한 잡에서 0.429, 다른 잡에서 0.434 였습니다. 1문항 차이이고 검색 단계의 비결정성으로 추정합니다. 판정에는 영향이 없습니다.)

### 9.3 리랭커 다음 단계: 조문 전문 cross-encoder 선택기

top-1 을 직접 고치려고 r5 상위 8개 위에서 조문 전문(1,500자, max_len 1024)을 읽는 별도 cross-encoder 선택기도 학습했습니다. pointwise, pairwise, listwise 손실을 seed 3개씩 시험했지만 **손실 세 가지 모두 게이트 6개를 전부 통과하지 못했습니다(REJECT).** 합성 질문 그룹 약 6,000개를 더하자 listwise 가 seed 3개 모두에서 r5 1위를 넘었습니다(+0.11~+0.15, CI 0 초과). 그래도 제품 게이트에는 못 미쳤습니다(end-to-end 0.55~0.59 vs 0.65). 합성 그룹을 다시 두 배로 늘리자 오히려 나빠졌습니다(−0.061 [−0.097, −0.027]). 참고로 27B 모델(비사고 모드)을 선택기로 쓴 경우 조각 A end-to-end 가 0.663 이었으나, oracle 게이트와 새 조각 게이트는 넘지 못했습니다. 이 중 공개한 것은 없습니다. 그럼에도 여기 적는 이유는, 같은 법령 안에서 1위를 가리는 일이 r5 만이 아니라 우리가 시험한 모든 모델에 어려웠음을 보여 주기 때문입니다.

## 10. 재현성

- 실험마다 제출 전에 커밋한 사전등록 JSON(게이트 고정)과 집계만 담은 결과 원장이 있습니다.
- 레시피는 4.4절에 있습니다. seed 는 r5 가 20261128, r6a 확인이 20261128/29/30 입니다.
- 잡은 결과를 회수한 뒤 지웠습니다. 공개한 r5 체크포인트를 빼면 가중치와 실행 산출물은 사내 저장소에만 있습니다.
- 공개 자료로 재현할 수 있는 것은 모델, ONNX, 아래 추론 코드입니다. 평가 질의는 AI 허브 데이터라 배포할 수 없습니다.

## 11. 한계

- 공개 체크포인트는 **학습 seed 1회**입니다. 비슷한 레시피(r6a)는 seed 에 따라 top-1 이 −0.14 에서 +0.11 까지 흔들렸습니다.
- 평가에는 **봉인 holdout 대신 dev 질의**를 썼습니다. 조각 A·C 는 진단에 반복 사용돼 선택 편향 여지가 있습니다. r5 학습 지문과의 겹침은 0건입니다.
- **법령 풀 안 검색**입니다. 후보는 질의당 평균 약 236조이며 207,591조 전체를 대상으로 한 재정렬 성능은 재지 않았습니다.
- **판본 시점**: 코퍼스는 각 법령의 현행판입니다. 옛 판본 기준으로 쓴 질문과 조 번호가 어긋날 수 있습니다.
- **도메인**: 한국 법령만 평가했습니다.
- **top-1**: 8절을 참고하십시오. 강한 Dense 검색기 뒤에서 1위를 고르는 용도로는 권하지 않습니다.

![thakiedu-reranker-korean-legal-rag 슬라이드 4](/assets/images/thakiedu-reranker-korean-legal-rag-slide-04.webp)

## 12. 추론 코드

PyTorch 예시이며 예문은 합성입니다.

```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

repo = "ThakiCloud/ThakiEdu-Reranker-KO-v0.1"
tok = AutoTokenizer.from_pretrained(repo)
model = AutoModelForSequenceClassification.from_pretrained(repo).eval()

query = "학교 도서관 운영위원회는 몇 명 이내로 구성하나요?\n(지문) 어느 학교가 도서관 운영위원회를 새로 꾸리려 한다."
articles = [
    "제5조(운영위원회) 운영위원회는 위원장 1명을 포함한 7명 이내의 위원으로 구성한다.",
    "제6조(위원의 임기) 위원의 임기는 2년으로 하며, 한 차례 연임할 수 있다.",
    "제1조(목적) 이 규정은 학교 도서관 운영에 필요한 사항을 정함을 목적으로 한다.",
]

with torch.no_grad():
    batch = tok([query] * len(articles), articles, padding=True,
                truncation="longest_first", max_length=512, return_tensors="pt")
    scores = model(**batch).logits[:, 0]

for s, a in sorted(zip(scores.tolist(), articles), reverse=True):
    print(f"{s:+.3f}  {a[:30]}")
```

파이프라인에서는 결합 상위 50개를 넣고 **상위 8개를 씁니다.** `ThakiCloud/ThakiEdu-Embedding-KO-v0.1` 을 함께 쓴다면 Dense 1위와 리랭크 1위를 나란히 로그로 남겨 두기를 권합니다. 우리 데이터에서는 Dense 1위가 더 자주 맞았습니다(8절).

## 13. 배포 (ONNX)

저장소에는 `onnx/model_fp32.onnx` 와 `onnx/model_fp32.onnx_data` 가 있으며 **FP32 만** 제공합니다.

```python
import numpy as np, onnxruntime as ort
from huggingface_hub import snapshot_download
from transformers import AutoTokenizer

repo = "ThakiCloud/ThakiEdu-Reranker-KO-v0.1"
path = snapshot_download(repo, allow_patterns=["onnx/*"])
tok = AutoTokenizer.from_pretrained(repo)
sess = ort.InferenceSession(f"{path}/onnx/model_fp32.onnx", providers=["CPUExecutionProvider"])

q = "개인정보를 수집할 때 동의를 받아야 하나요?"
docs = ["제15조(수집ㆍ이용) 개인정보를 수집하려면 정보주체의 동의를 받아야 한다.",
        "제30조(공개) 처리방침을 정하여 공개하여야 한다."]
enc = tok([q] * len(docs), docs, padding=True, truncation="longest_first",
          max_length=512, return_tensors="np")
feed = {i.name: enc[i.name].astype(np.int64) for i in sess.get_inputs()}
print(sess.run(None, feed)[0][:, 0])
```

공개 전에 확인한 사실은 다음과 같습니다.

- **FP32 ONNX vs PyTorch**(합성 20질의 × 10문서): 점수 최대 차이 1.05e-5, Kendall τ 1.0, top-1 일치 1.0.
- **CPU 지연**(onnxruntime, 8스레드, 짧은 합성 문장): 질의 1 × 문서 10 p50 376ms, 단일 쌍 p50 44ms.
- **INT8 을 넣지 않은 이유**: 이전 리랭커 r4 를 동적 INT8 로 바꾸자 합성 6질의 중 1개에서 1위가 뒤집혔습니다(top-1 일치 0.833). per-channel 로 바꿔도 같았습니다(Spearman 0.897 → 0.944, top-1 은 그대로 0.833). SDK 규칙은 top-1 ≥ 0.98 일 때만 INT8 을 허용하므로 리랭커는 FP32 로 싣습니다. 다만 INT8 시험 세트는 6질의로 매우 작았습니다. 큰 세트에서 INT8 이 recall@k 에 주는 영향은 재지 않았습니다.
- **허브 무결성**: 공개 저장소(파일 12개, Apache-2.0)를 manifest 와 대조했습니다. LFS sha256 과 크기가 일치했고 불일치는 0건입니다.

![ONNX 일치](/assets/images/thakiedu-02-onnx-agreement.webp)

**새 환경 확인.** 공개 뒤 인증정보와 로컬 캐시가 없는 환경에서 공개 저장소를 내려받아 합성 한국어 질의·조문 두 쌍을 점수화했습니다. 관련 쌍은 -1.554, 무관한 쌍은 -6.202로 순서가 맞았습니다. LFS 파일의 해시와 크기는 릴리스 manifest와 일치합니다. 공개 ONNX 파일도 내려받은 저장소에서 ONNX Runtime으로 실행했고, PyTorch와의 점수 최대 차이는 1.2e-6이며 1순위가 같습니다.

## 14. 정리

1. **자기 파이프라인에서 오답을 채굴하면 효과가 있습니다. 두 과제에서 따로 확인했습니다.** 일반 문서 cascade 에서는 쉬운 오답을 쓴 r3 가 학습 전 베이스를 넘지 못했고(r@1 0.853 대 0.866), 검색기로 채굴한 오답을 쓴 r4 는 0.900 이 됐습니다. 이와 별개로 법령 풀 과제에서는 r5 가 r4 보다 recall@8 을 +0.15~0.20(CI 0 제외) 올렸습니다. 과제와 지표가 달라 두 수치를 이어 읽으면 안 됩니다.
2. **한 1차 검색기에 맞춰 학습한 리랭커가 다른 검색기 뒤에서도 좋다는 보장은 없습니다.** 더 강한 임베딩 뒤에서 top-1 이 내려갔습니다. 원인은 후보 분포로 보고 있지만 아직 검증하지 않았습니다.
3. **seed 1회로는 top-1 개선을 입증할 수 없습니다.** r6a 의 +0.156 은 확실해 보였으나 두 번째 seed 에서 재현되지 않았습니다.

## 시리즈·링크

- 1편 · 임베딩: /tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/
- 2편 · 리랭커(이 글): /tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/
- 3편 · 안전 분류기: /tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/
- 4편 · 27B → 1.7B 증류: /tech-blog/ko/research/thakiedu-1p7b-structured-distillation/
- 5편 · 전체 구조: /tech-blog/ko/research/building-thakiedu-model-ecosystem/
- 모델: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- 컬렉션: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5

**데이터 출처.** AI 허브(AI-Hub)의 금융 법률 문서 기계독해(71610) 데이터셋. 데이터 재배포 불가, 신청자 본인 내부 이용. 법령 본문: 국가법령정보센터 / Legalize-KR.

## Evidence

이 글의 수치는 모두 프로젝트 저장소의 아래 파일에서 가져왔습니다.

- `data/ledgers/release/result-law-combined-1130.md`: 결합 파이프라인 표, 짝 CI, top-1 관찰
- `release/cards/ThakiEdu-Reranker-KO-v0.1.md`, `release/cards_en/ThakiEdu-Reranker-KO-v0.1.md`: 카드 주장, 지연, ONNX 동등성
- `data/ledgers/law-diag/result-law-r5-1128.md`, `prereg-law-r5-1128.json`: r5 레시피, 게이트, recall@k, 그룹 수
- `data/ledgers/law-diag/result-law-r6-l19-1128.md`, `prereg-law-r6-l19-1128.json`: r6a/r6b
- `data/ledgers/law-diag/result-law-r6a-confirm-1128.md`, `prereg-law-r6a-confirm-1128.json`: seed 3개 확인
- `data/ledgers/law-diag/result-law-v2-1128.md`, `result-law-v3-retrieve-1128.md`, `result-law-v4-retrieve-1128.md`: 키 수정, r4 기준선
- `data/ledgers/law-diag/result-law-v4-select-1128.md`, `result-law-v5-select-1128.md`, `result-law-v6-select-1128.md`: 후속 선택 단계 맥락
- `data/ledgers/law-diag/result-law-selector-1129.md`, `result-law-selector-r2-1129.md`, `result-law-selector-r3-1130.md`: 전문 선택기
- `data/ledgers/train-v1b/train-v1b-1127.md`: r1~r4 경과
- `data/ledgers/sdk/result-sdk-onnx-1128.md`: r4 INT8 0.833
- `RELEASE_STATUS.md`: FP32 ONNX 확인, 허브 sha256 검증
