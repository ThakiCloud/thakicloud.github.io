---
title: "한국 법령 207,591조 검색: Recall@10 27.7%→80.4%, 그리고 서브샘플이 88.7%라고 말한 이유"
seo_title: "한국 법령 207,591조 검색: Recall@10 27.7%→80.4%, 그리고 서브샘플이 88.7%라고 말한 이유"
seo_description: "bge-m3를 같은 법령 안 hard negative로 이어 학습해 한국 법령 207,591조 전수 코퍼스에서 Recall@10을 0.277에서 0.804로 올렸습니다. 12,000조 서브샘플 평가는 같은 모델을 0.887로 약 8pp 부풀렸습니다."
excerpt: "bge-m3를 같은 법령 안 hard negative로 이어 학습해 한국 법령 207,591조 전수 코퍼스에서 Recall@10을 0.277에서 0.804로 올렸습니다. 12,000조 서브샘플 평가는 같은 모델을 0.887로 약 8pp 부풀렸습니다."
date: 2026-11-30
tags:
  - embedding
  - retrieval
  - korean
  - legal-rag
  - bge-m3
  - research-preview
permalink: /ko/research/thakiedu-embedding-korean-statute-retrieval/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/"
---

*ThakiEdu 시리즈 1편입니다. 영어판은 /tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/ (en)에서 읽을 수 있습니다.*

**요약**

- `BAAI/bge-m3` 를 한 가지 일에 맞춰 이어 학습했습니다. 한국어 법률 질문과 지문을 받아 답이 되는 법령 조문 하나를 찾는 일입니다. 전수 코퍼스 207,591조에서 Recall@10 은 bge-m3 원본 **0.277**, 이전 사내 모델(r2) **0.304** 에서 **0.804**(r3, 공개 seed 29)로 올랐습니다. bge-m3 대비 차이는 **+0.526, 95% CI [0.483, 0.572]**(질의 458개 짝 부트스트랩)입니다.
- 이 글의 핵심은 모델보다 측정에 있습니다. 학습 단계 평가는 12,000조 서브샘플로 했고 **0.887** 이 나왔습니다. 같은 체크포인트와 같은 458개 질의로 전수 코퍼스에서 재면 **0.804** 로 **약 8pp 낮습니다**. R@1 은 0.596 에서 0.373 으로 떨어집니다. 서브샘플은 새 모델뿐 아니라 이전 모델의 성적도 부풀렸습니다.
- 학습 seed 3개에서 R@10 은 0.799~0.804 로 안정적이지만(7.3절 주 참고) R@1 은 0.373~0.465 로 흔들립니다. 공개 seed(29)는 전수 결과를 보기 전에 정한 규칙으로 골랐는데, 공교롭게도 셋 중 R@1 이 가장 낮습니다.
- 평가 질의는 학습 질의와 같은 dev 풀에서 나왔습니다. 문항과 정답 겹침은 제거했지만 법령과 문체 분포는 공유합니다. 봉인 holdout 이 아니므로 한국어 검색 일반에 대한 주장도 아닙니다. 공문서 QA 는 과제가 이미 포화돼 있어 bge-m3 와 차이가 없습니다.
- PyTorch 가중치와 FP32 ONNX 를 공개했습니다. INT8 은 **공개하지 않았습니다**. recall 은 유지됐지만 FP32 대비 상위 10개 일치(overlap@10)가 평균 0.904, 최소 0.80 이어서 순위 동등성을 보이지 못했습니다.

![전수 코퍼스 Recall@10](/assets/images/thakiedu-01-headline-recall10.webp)

## 1. 문제

교육·공공 업무에는 답이 법령 조문인 질문이 많습니다. 교사는 학교폭력 처리 절차를 묻습니다. 공무원은 보조금에 어느 시행령이 적용되는지 묻고 학생은 세금 감면 범위를 글로 씁니다. 튜터, 문서 도우미, 법령 인용 선택기 같은 하위 모델은 맞는 조문을 컨텍스트로 받아야 합니다. 검색이 놓친 조문은 파이프라인 뒤 단계에서 되살릴 수 없습니다.

검색 단위는 법령 전체가 아니라 조문 하나("제N조")입니다. 국가법령정보센터 원문을 담은 Legalize-KR 스냅샷 기준으로 첫 코퍼스(v1)는 약 1,874개 법령의 173,569조, 현재 코퍼스(v2)는 207,591조입니다. 같은 법령의 이웃 조문은 어휘와 정의 조항, 구조를 공유합니다. 그래서 어려운 쪽은 "소득세법 이야기인가"가 아니라 "소득세법의 몇 조인가"를 가리는 일입니다. 일반 임베딩 모델은 앞의 질문은 대체로 풀지만 뒤의 질문은 대체로 놓칩니다.

과제는 dense retrieval 로 정의했습니다.

- **질의**: 질문 + 개행 + 질문이 다루는 지문의 앞 1,000자. 학습과 평가 모두 이 형식으로 고정했고, 짧은 질문만 넣는 경우는 평가하지 않았습니다.
- **문서**: 조문 하나. 학습 때는 384 토큰, 추론 때는 512 토큰에서 자릅니다.
- **정답**: 질의마다 조문 정확히 하나.
- **지표**: Recall@k(정답 조문이 상위 k 안에 있는가), nDCG@10, MRR.

![thakiedu-embedding-korean-statute-retrieval 슬라이드 1](/assets/images/thakiedu-embedding-korean-statute-retrieval-slide-01.webp)

## 2. 관련 연구

널리 알려진 요소를 조합했으며 방법론 자체로 새로운 것은 없습니다.

- **bge-m3**(Chen et al., 2024, "BGE M3-Embedding")는 XLM-RoBERTa 기반 다국어 임베딩 모델로 dense·sparse·multi-vector 모드를 지원합니다. 여기서는 dense CLS 출력만 씁니다.
- 손실 함수는 **InfoNCE**(van den Oord et al., 2018)입니다. 배치 내 negative 와 BM25 hard negative 를 쓰는 dense passage retrieval 은 DPR(Karpukhin et al., 2020)의 방식입니다. 학습 중인 모델이나 그 이전 모델로 negative 를 채굴하는 방식은 ANCE(Xiong et al., 2021) 계열 연구를 따랐습니다.
- negative 를 채굴할 때 BM25 순위와 dense 순위를 **Reciprocal Rank Fusion**(Cormack et al., 2009)으로 합칩니다.

다른 한국어 법률 검색기와는 비교하지 않았습니다. 그 검색기들 사이에서 이 모델이 어디쯤인지도 주장하지 않습니다.

## 3. 데이터

학습과 평가 질문은 모두 **AI 허브(AI-Hub)의 금융 법률 문서 기계독해(71610)** 에서 나왔습니다. 보존 점검에는 **AI 허브(AI-Hub)의 행정 문서 대상 기계독해(569)** 를 썼습니다. 두 데이터 모두 신청자 본인이 국내 환경 안에서만 이용했습니다. **데이터 재배포 불가, 신청자 본인 내부 이용.** AI 허브 원본·재가공 데이터, 평가 문항, 코퍼스 샘플은 모델과 함께 공개하지 않습니다. 이 글의 예문은 모두 직접 지어낸 합성 문장입니다.

법령 본문은 국가법령정보센터(공공저작물)의 현행(HEAD) 판본을 Legalize-KR 저장소에서 가져왔습니다.

**평가 세트.** 봉인 벤치마크의 법령 인용 dev 분할을 문항 id 해시 순으로 정렬해 앞 600건을 잡았습니다. 이 중 458건이 *resolvable*, 즉 정답 문자열("…법 제N조")을 코퍼스의 특정 조문으로 연결할 수 있는 문항입니다. 정답 상당수는 "법 제N조" 꼴이고 법령명은 지문에만 있으므로 지문의 법령을 알아야 키가 풀립니다. 이 키를 바로잡는 데만 몇 라운드가 걸렸습니다(9절).

**학습 세트.** 앞 600건 뒤의 dev 문항입니다. 문항 id·질의 문자열·정답 조문이 평가와 겹치지 않는지 잡 안의 코드가 확인하며 겹치면 잡을 종료합니다. 정답 조문이 평가 정답 조문 중 하나와 같은 학습 문항도 전부 뺐습니다. 377건을 제거해 **학습 문항은 364건** 이 남았습니다. 작은 세트라서 한계 절에서 다시 다룹니다.

dev 풀의 나머지는 이전 진단에 이미 쓰였습니다. 평가 질문은 문항과 정답 조문 단위로는 학습과 분리돼 있지만 법령·주제·문체는 공유합니다. 그래서 이 결과를 dev 평가라고 부릅니다.

## 4. 학습 알고리즘

### 4.1 경과: r1 → r2 → r3

| 라운드 | 데이터 | 결과 |
|---|---|---|
| r1 | 569 만으로 만든 2,812쌍 | 사내 dev 풀 MRR 0.934 → 0.978. 작은 풀에서 base r@1 이 이미 0.957 로 포화. |
| r2 | 569 + 71610, 8,527쌍 | 큰 dev 풀 r@1 0.729 → 0.810. 좋아 보였지만 전수 법령 코퍼스에서는 R@10 **0.304** 로 bge-m3(0.277)와 거의 같음. |
| r3 | 법령 문항 364건, 같은 법령 hard negative | 전수 R@10 **0.804**. |

r1·r2 의 negative 는 너무 쉬웠습니다. 대부분 주제가 다른 문서였습니다. 그래서 모델은 문서를 구분하는 법은 배웠지만 같은 법령의 조문끼리 구분하는 법은 배우지 못했습니다. r3 사전등록 가설은 이 점을 겨냥했습니다. *같은 법령의 다른 조문을 hard negative 로 쓰는 대조학습은 조문 구분력을 R@10 +0.05 이상 올리고 일반 QA 검색은 보존합니다.* 사전등록에는 단일 변경 원칙도 적었습니다. 평가 세트·코퍼스·평가 코드·질의 구성·양자화 설정은 r2 평가와 같고 학습만 다릅니다.

### 4.2 Hard negative 채굴

정답 조문이 $g$ 인 학습 질의 $q$ 에 대해, $\mathcal{A}(q)$ 를 $q$ 의 지문에서 식별된 법령의 조문 전체라고 두겠습니다. 후보 풀은 다음과 같습니다.

$$
\mathcal{C}(q) = \{\, a \in \mathcal{A}(q) \;:\; a \neq g,\; \text{text}(a) \neq \text{text}(g),\; a \notin G_{\text{eval}},\; s_{r2}(q,a) \le 0.95\, s_{r2}(q,g) \,\}
$$

$G_{\text{eval}}$ 는 평가 정답 조문 전체, $s_{r2}$ 는 r2 모델의 코사인 유사도입니다. 마지막 조건은 false negative 를 거릅니다. r2 가 정답과 거의 같은 점수를 주는 조문은 실제로도 답일 수 있기 때문입니다.

후보는 두 번 정렬합니다. 한 번은 문자 bigram BM25(질의는 IDF 상위 100 bigram 만 사용)로, 다른 한 번은 r2 dense 코사인으로 정렬한 뒤 RRF 로 합칩니다.

$$
\text{RRF}(a) = \sum_{r \in \{\text{bm25},\, \text{dense}\}} \frac{1}{k + \text{rank}_r(a)}, \qquad k = 60 .
$$

상위 8개가 $N(q)$ 입니다. 같은 법령 negative 가 4개 미만인 문항은 빼며, 다른 법령 조문으로 채우지 않습니다.

### 4.3 손실

질의와 조문은 같은 인코더 $f$ 를 씁니다. 출력은 CLS 은닉 상태를 L2 정규화한 값입니다. 질의 $B$ 개짜리 배치에서 문서 집합 $D$ 는 각 질의의 정답과 $N(q_i)$ 에서 뽑은 negative 2개로 이뤄지므로 $|D| = 3B$ 입니다. $s(q,d) = f(q)^\top f(d)$, 온도는 $\tau = 0.05$ 로 둡니다.

$$
\mathcal{L} = -\frac{1}{B}\sum_{i=1}^{B} \log
\frac{\exp\!\big(s(q_i, d_i^{+})/\tau\big)}
{\sum_{d \in D \setminus M_i} \exp\!\big(s(q_i, d)/\tau\big)}
$$

$M_i$ 는 $d_i^+$ 를 뺀 나머지 중 조문이 $q_i$ 의 정답이기도 한 문서를 가립니다. 이 마스크가 없으면 정답 조문이 같은 두 질의가 서로의 정답을 밀어냅니다.

### 4.4 의사코드

```text
# r3 학습 (seed 하나)
model ← load(r2 체크포인트)                      # XLM-RoBERTa-24, CLS 풀링
for q in train_items:
    pool ← q.지문 속 법령의 조문 전체
    cand ← { a ∈ pool : a ∉ gold(q), text(a) ∉ text(gold(q)),
                       a ∉ eval_gold, cos_r2(q,a) ≤ 0.95·cos_r2(q,gold) }
    N[q] ← top8( RRF(rank_bm25(q,cand), rank_dense_r2(q,cand), k=60) )
    |N[q]| < 4 이면 q 제외

for epoch in 1..3:
    for 질의 32개 배치:
        docs ← ∪_i { pos(q_i) } ∪ sample(N[q_i], 2)
        Q ← normalize(CLS(encode(q, max_len=512)))
        Dm ← normalize(CLS(encode(docs, max_len=384)))
        logits ← Q·Dmᵀ / 0.05
        logits[i, j] ← −∞  (docs[j] 가 q_i 의 정답 조문이고 j ≠ pos_index(i) 일 때)
        loss ← cross_entropy(logits, pos_index)
        AdamW 스텝 (lr 1e-5, 선형 warmup 10%, wd 0.01, grad clip 1.0)
```

하이퍼파라미터는 사전등록에 고정했습니다. AdamW, lr 1e-5, 3 epoch, 배치 32, 질의당 hard negative 2개, warmup 10%, weight decay 0.01, bf16 autocast + fp32 master, 질의 길이 512, 문서 길이 384, gradient clip 1.0 입니다. seed 는 20261128·20261129·20261130(이하 s28·s29·s30)입니다. seed 는 학습·배치 순서·negative 샘플링에만 작용하며 평가 샘플링 seed 는 따로 고정했습니다.

![thakiedu-embedding-korean-statute-retrieval 슬라이드 2](/assets/images/thakiedu-embedding-korean-statute-retrieval-slide-02.webp)

## 5. 아키텍처

구조는 bge-m3 와 같습니다. XLM-RoBERTa 24층, 1024차원 CLS 출력, L2 정규화, 지시 접두어 없음, 최대 길이 512입니다. 공개 저장소에 Sentence Transformers 설정(CLS Pooling + Normalize 모듈)이 들어 있으므로 `SentenceTransformer(...)` 로 바로 불러올 수 있습니다.

## 6. 실험 설계

- **사전등록 게이트(GPU 잡 제출 전).** seed 마다 G1 law R@10 ≥ 0.467(r2 0.417 + 0.05, 12,000조 서브샘플 기준), G2 QA R@10 ≥ 0.978(r2 0.988 − 0.01)을 요구했습니다. 세 seed 가 모두 통과해야 하며 최고 seed 를 고르거나 평균을 내서 실패를 구제하는 것은 금지했습니다. INT8 overlap 은 보고만 했습니다.
- **게이트 결과.** R3_PASS 입니다. 서브샘플에서 law R@10 0.8908 / 0.8865 / 0.8865, QA R@10 0.9862 / 0.9850 / 0.9838 이 나왔습니다.
- **사전등록의 경고.** 사전등록에는 서브샘플이라 절대 recall 이 낙관적이므로 전수 코퍼스 확인 전에는 절대 recall 을 주장하지 말라고 적혀 있었습니다. 그래서 모델 카드를 쓰기 전에 전수 확인을 했습니다.
- **전수 코퍼스 평가.** 별도 잡에서 학습 잡의 질의·정답 빌더를 그대로 썼습니다. 새 수치를 내기 전에 옛 서브샘플 설정을 다시 돌려 원장 수치를 재현했습니다. r3 s29 서브샘플 R@10 0.8865, r2 0.4148(원장 0.417)이었고 QA 도 일치했습니다. 그다음에 전수 코퍼스를 쟀습니다.
- **공개 체크포인트.** 전수 평가 전에 규칙을 고정했습니다. 서브샘플 law R@10 의 중앙값 seed 를 고르고, 동률이면 QA R@10 으로 가립니다. 그 결과가 **seed 29** 입니다.

## 7. 결과

### 7.1 주 결과: 법령 검색, 질의 458개

| 모델 | 코퍼스 | R@1 | R@5 | R@10 | R@50 | nDCG@10 | MRR |
|---|---|---|---|---|---|---|---|
| **r3 s29 (공개)** | **v2 전수 207,591** | 0.373 | 0.723 | **0.804** | 0.871 | 0.595 | 0.532 |
| r3 s29 | v1 전수 173,569 | 0.382 | 0.729 | 0.804 | 0.878 | 0.599 | 0.538 |
| r3 s29 | 12,000 서브샘플 | 0.596 | 0.871 | 0.887 | 0.915 | 0.756 | 0.714 |
| r3 s28 / s30 | v2 전수 | 0.465 / 0.441 | 0.727 / 0.738 | 0.804 / 0.799 | 0.873 / 0.869 | 0.631 / 0.620 | 0.580 / 0.566 |
| r2 | v2 전수 | 0.076 | 0.256 | 0.304 | 0.393 | 0.189 | 0.158 |
| BAAI/bge-m3 | v2 전수 | 0.074 | 0.236 | 0.277 | 0.384 | 0.179 | 0.153 |

R@10 짝 차이(질의 부트스트랩, n = 458): r3 s29 − bge-m3 = **+0.526 [0.483, 0.572]**, r3 s29 − r2 = **+0.500 [0.452, 0.548]**.

### 7.2 서브샘플은 약 8pp 낙관적이었다

![서브샘플 대 전수 코퍼스](/assets/images/thakiedu-01-subsample-vs-full.webp)

체크포인트와 질의 458개는 같고 코퍼스만 다릅니다. R@10 은 0.887 에서 0.804 로 8.3pp 떨어집니다. 순위 위쪽 지표일수록 낙폭이 커서 R@5 −14.8, MRR −18.2, R@1 −22.3 입니다. 12,000조만 있으면 정답 조문과 같은 법령의 이웃 조문이 상당수 빠지므로 모델이 그 조문들을 이길 필요가 없습니다. 전수 코퍼스에는 그 이웃 조문이 모두 들어 있습니다.

이전 모델도 마찬가지입니다. r2 는 서브샘플에서 0.417, 전수에서 0.304 였습니다. 서브샘플이 r2 와 r3 의 순위를 뒤집지는 않았으므로 게이트 판정은 유효합니다. 다만 서브샘플이 낸 절대 수치는 모두 높게 나왔으므로 모델 카드에는 전수 수치를 씁니다.

v1(173,569)에서 v2(207,591)로 바꿔도 영향은 거의 없습니다. R@10 은 둘 다 0.804, R@1 은 0.382 대 0.373 입니다. 정답 키 458개는 모두 v2 에 있고, 추가된 34,022조는 대부분 정답 조문과 같은 법령의 이웃이 아닙니다. 서브샘플보다 약 15배 큰 코퍼스는 8pp 를 깎았지만 거기서 다시 1.2배 키운 코퍼스는 거의 깎지 않았습니다. 그래서 낙관의 원인은 크기 자체보다 서브샘플에서 빠진 *이웃 조문* 이라고 봅니다. 이 해석을 직접 실험으로 확인하지는 않았습니다.

### 7.3 Seed: R@10 은 안정, R@1 은 불안정

![seed 간 편차](/assets/images/thakiedu-01-seed-spread.webp)

R@10 은 s28·s29·s30 순으로 0.804·0.804·0.799 입니다(주: 원장 19행 요약은 범위를 0.799~0.806 으로 적었으나 같은 원장 13행 seed 별 표의 최댓값은 0.804 라 서로 맞지 않습니다. 여기서는 표 값 0.799~0.804 를 씁니다). R@1 은 0.465·0.373·0.441 로, 공개 seed 의 R@1 이 셋 중 가장 낮습니다. 선택 규칙은 이 수치가 나오기 전에 정했으므로 그대로 둡니다. 지금 바꾸면 사전등록으로 막으려던 선택 편향이 그대로 들어옵니다. top-1 성능이 중요하다면 값 하나 대신 0.373~0.465 범위를 참고하는 편이 맞습니다.

### 7.4 일반 QA: 이득도 손실도 없다

![짝 비교 신뢰구간](/assets/images/thakiedu-01-paired-ci.webp)

공문서 QA(569, 질의 800·문서 1,500)에서 R@10 은 r3 0.985, r2 0.988, bge-m3 0.981 입니다. 차이는 r3 − r2 = −0.0025 [−0.006, 0.000], r3 − bge-m3 = +0.004 [−0.003, +0.010] 입니다. 과제가 포화돼 있으므로 법령 학습이 이 과제를 해치지 않았다는 정도만 말할 수 있습니다. 이 모델은 범용 임베딩을 개선한 모델이 아닙니다.

## 8. Ablation

바꿔 본 요인과 결과는 다음과 같습니다.

| 요인 | 변형 | 결과(별도 표기 없으면 R@10) |
|---|---|---|
| 학습 negative | r2(쉬운 다른 문서) → r3(같은 법령 hard negative), 나머지 고정 | 전수 0.304 → 0.804 |
| 코퍼스 | 12,000 서브샘플 / v1 173,569 / v2 207,591 | 0.887 / 0.804 / 0.804 |
| seed | s28 / s29 / s30 | 0.804 / 0.804 / 0.799, R@1 0.465 / 0.373 / 0.441 |
| 내보내기 | PyTorch FP32 / ONNX FP32 / ONNX INT8 | ONNX FP32 는 순위 동일, INT8 은 상위 10개 순서가 바뀜(13절) |
| 검색 범위 | 지문 법령 안(평균 약 236조) 대 전수 | 법령 풀 안 dense @8: r2 0.680 / 0.749 → r3 0.846 / 0.851(dev 조각 2개, 각 resolvable 175), @1 0.080 / 0.120 → 0.491 / 0.514 |

**ablation 하지 않은 것:** τ, hard negative 수, BM25 단독·dense 단독 채굴, false negative 문턱 0.95, hard negative 없이 배치 내 negative 만 쓰는 학습입니다. r2→r3 비교에서는 *negative* 와 함께 학습 데이터도 법령 인용 문항 쪽으로 옮겼습니다. 그래서 "hard negative 때문이다"는 결과와 맞아떨어지는 사전등록 가설일 뿐이며, 구성 요소 ablation 으로 분리해 확인하지는 않았습니다.

검색 범위 행은 별도의 결합 파이프라인 잡(1회 실행, Legalize-KR v2, 지문 법령 풀)에서 나왔으므로 458개 질의 표와 비교할 수 없습니다. 그 파이프라인은 2편(/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)에서 다룹니다. 요점만 적으면 r5 리랭커 아래에 r3 를 넣어도 최종 @8 은 +0.01~+0.02 오를 뿐이고 CI 가 0 을 포함합니다. 또 법령 풀 안에서는 r3 dense 단독 @1(0.49~0.51)이 r3 + 리랭커 @1(0.38~0.43)보다 *높습니다*.

![thakiedu-embedding-korean-statute-retrieval 슬라이드 3](/assets/images/thakiedu-embedding-korean-statute-retrieval-slide-03.webp)

## 9. 실패했거나 우리를 오도한 실험

1. **포화된 dev 풀(r1, r2).** r1 은 사내 풀에서 MRR 0.978, r2 는 r@1 0.810 을 냈습니다. 하지만 둘 다 조문 검색 능력은 보여 주지 못했습니다. r2 는 전수 코퍼스에서 R@10 0.304 로 학습하지 않은 bge-m3 와 비슷합니다. 풀의 negative 가 쉬웠기 때문입니다.
2. **법령 식별 없이 전수 검색(law v4, R4 팔).** 173,569조 전체에서 dense 로 찾고 r4 리랭커로 정렬했더니 resolvable dev 156건에서 recall@8 이 0.256 이었습니다. 지문 법령 풀로 좁혔을 때는 0.718 이었습니다. r3 이전의 r2 임베딩 기준입니다.
3. **커버리지 문제로 보였던 채점 키 버그(law v3).** 첫 전수 검색은 recall@8 **0.055**, "정답이 코퍼스에 있는 비율 0.07"을 보고했습니다. 원인을 세어 보니 정답 대부분이 "법 제N조" 꼴이고 법령명은 지문에만 있었습니다. 지문에서 법령을 풀자 코퍼스 안 정답이 200건 중 148건으로 늘었고 같은 검색 코드가 0.718(v4)을 냈습니다. v3 의 FAIL 판정은 그대로 둡니다. 검색기를 의심하기 전에 정답 키부터 감사해야 한다는 점을 확인했습니다.
4. **12,000조 서브샘플(r3 게이트 런).** 모델이 아니라 수치가 틀린 경우입니다. 사전등록이 전수 확인을 요구하지 않았다면 0.887 이 모델 카드에 올라갔을 것입니다.
5. **INT8**(13절).

## 10. 재현성

- 사전등록은 GPU 제출 전에 커밋했으며 코드 파일 8개의 SHA-256 을 담았습니다. 잡은 시작할 때 해시를 대조하고 다르면 종료합니다. 전수 평가에서도 8개 해시가 모두 일치했습니다.
- 전수 평가 하네스는 새 수치를 내기 전에 옛 서브샘플 수치를 재현했습니다(6절).
- seed·분할 규칙·채굴 규칙·게이트는 사전등록에 고정했고 결과를 본 뒤의 변경은 금지했습니다. 게이트는 seed 3개 중 3개가 통과했습니다.
- 누수 점검(s28 분할) 결과 문항 id·질의·정답 조문 겹침은 0이었고, 정답이 겹친 학습 문항 377건은 제거했습니다.
- 공개 체크포인트는 seed 3개 중 하나입니다. 3-seed 범위는 재현성 지표로, seed 29 수치는 내려받은 파일의 실제 성능으로 읽으면 됩니다.

## 11. 한계

- **봉인 holdout 이 아닌 dev 풀 평가.** 질문은 문항과 정답 조문 단위로 학습과 분리돼 있습니다. 하지만 풀은 진단에 반복 사용됐고 학습과 법령·문체를 공유하므로 SOTA 나 일반화를 주장할 수 없습니다.
- **질의 형식 고정.** "질문 + 개행 + 지문 앞 1,000자" 형식만 쟀습니다. 짧은 질문만 입력하는 사용은 측정 범위 밖입니다.
- **현행 판본.** 코퍼스는 현행판입니다. 옛 판본 기준으로 쓴 지문은 지금과 다른 조 번호를 가리킬 수 있습니다.
- **작은 학습 세트(364건).** 효과는 크지만 다루는 법령의 폭은 이 세트 범위를 넘지 못합니다.
- **길이 불일치.** 학습 때는 조문을 384 토큰에서, 추론 때는 512 토큰에서 자릅니다.
- **법령 밖 도메인** 의 검색 성능은 측정하지 않았습니다.
- **R@1 의 seed 편차**(0.373~0.465)가 큽니다.

![thakiedu-embedding-korean-statute-retrieval 슬라이드 4](/assets/images/thakiedu-embedding-korean-statute-retrieval-slide-04.webp)

## 12. 추론 코드

예문은 모두 합성 문장이고 모델 id 는 공개 저장소 이름입니다.

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("ThakiCloud/ThakiEdu-Embedding-KO-v0.1")  # CLS 풀링 + Normalize, 접두어 없음

# 학습·평가와 같은 질의 형식: 질문 + "\n" + 지문 앞 최대 1000자
question = "학교 안에서 학생 사이에 다툼이 생기면 학교는 누구에게 먼저 알려야 하나요?"
passage = "어느 중학교에서 쉬는 시간에 학생 두 명이 말다툼을 하다가 한 학생이 다쳤다. 담임교사는 이 사실을 알게 되었다."
query = question + "\n" + passage[:1000]

articles = [
    "제1조(목적) 이 법은 학생의 안전한 학교생활을 보장하기 위하여 필요한 사항을 정함을 목적으로 한다.",
    "제5조(신고 의무) 학교 안의 다툼을 알게 된 교직원은 지체 없이 학교의 장에게 알려야 한다.",
    "제9조(벌칙) 이 법을 위반한 자에게는 과태료를 부과한다.",
]

q = model.encode([query], normalize_embeddings=True)
d = model.encode(articles, normalize_embeddings=True)
scores = (q @ d.T)[0]
for s, a in sorted(zip(scores, articles), reverse=True):
    print(f"{s:.3f}  {a[:40]}")
```

위 조문은 설명을 위해 지어낸 것이며 실제 법령이 아닙니다.

다음은 onnxruntime 으로 CPU 에서 FP32 ONNX 를 돌리는 예시입니다. 그래프 출력은 CLS 은닉 상태이므로 정규화는 사용자가 직접 합니다.

```python
import numpy as np
import onnxruntime as ort
from huggingface_hub import hf_hub_download
from transformers import AutoTokenizer

repo = "ThakiCloud/ThakiEdu-Embedding-KO-v0.1"
onnx_path = hf_hub_download(repo, "onnx/model_fp32.onnx")
hf_hub_download(repo, "onnx/model_fp32.onnx_data")   # 외부 가중치 파일, .onnx 와 같은 폴더에 있어야 한다
tok = AutoTokenizer.from_pretrained(repo)
sess = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])

def embed(texts):
    enc = tok(texts, truncation=True, max_length=512, padding=True, return_tensors="np")
    out = sess.run(None, {"input_ids": enc["input_ids"].astype(np.int64),
                          "attention_mask": enc["attention_mask"].astype(np.int64)})[0]
    cls = out if out.ndim == 2 else out[:, 0]          # CLS 은닉 상태
    return cls / np.linalg.norm(cls, axis=1, keepdims=True)

q = embed(["학교 안 다툼은 누구에게 알려야 하나요?\n쉬는 시간에 학생 두 명이 다투었다."])
d = embed(["제5조(신고 의무) 학교 안의 다툼을 알게 된 교직원은 지체 없이 학교의 장에게 알려야 한다."])
print(float(q @ d.T))
```

## 13. 배포

지금까지 검증한 내용은 다음과 같습니다.

- **ONNX FP32 대 PyTorch:** 코사인 최소 1.0, 최대 |Δ| 4e-6, overlap@10 1.0(서브샘플 설정의 질의 50 × 문서 500). Sentence Transformers 대 PyTorch(고정 12문장)도 코사인 최소 1.0 입니다. 앞서 r2 에서도 ONNX FP32 는 두 평가 세트 모두에서 PyTorch 와 같았습니다(overlap@10 1.0, R@10 동일).
- **CPU 지연**(onnxruntime FP32, 8스레드): 배치 1·128 토큰 p50 115ms, 512 토큰 p50 496ms.
- **HF 공개:** 공개 저장소의 LFS SHA-256 과 크기를 릴리스 manifest 와 대조했으며 불일치는 0건입니다. 저장소에는 데이터 파일·샘플·평가 문항이 없습니다.

![INT8 순위 보존](/assets/images/thakiedu-01-int8-overlap.webp)

**INT8 을 뺀 이유.** r2 에서 동적 INT8 을 FP32 와 비교했습니다. recall 은 유지됐고(law R@10 0.419 대 0.417, QA 0.986 대 0.988) 처리량은 두 배였습니다(CPU ONNX 15.3 대 7.5 텍스트/초). 그러나 사전등록 순위 게이트(overlap@10 ≥ 0.9)에서 law 0.823, QA 0.833 으로 실패했고 Kendall τ 는 0.67~0.73 이었습니다. 그 전의 합성 6질의 점검은 코사인 ≥ 0.971, top-1 일치 1.0 이어서 이 문제를 잡지 못했습니다. r3 의 INT8 overlap 은 seed 별 law 0.852~0.864, QA 0.845~0.850(보고만)입니다. 릴리스 패키지에서는 평균 0.904, 최소 0.80, 코사인 최소 0.957 이었습니다. 평균 0.904 에 최소 0.80 으로는 순위 동등성을 말할 수 없어 FP32 만 공개했습니다. 그림의 막대는 서로 다른 질의 세트에서 잰 값이므로 직접 비교하면 안 됩니다. r2 판정 때 정한 방침도 그대로입니다. INT8 은 리랭커가 뒤에 붙는 경로에서만 허용하며 단독 검색에는 FP32 ONNX 를 씁니다.

**새 환경 확인.** 공개 뒤 인증정보와 로컬 캐시가 없는 환경에서 공개 저장소를 내려받아 짧은 합성 한국어 문장 쌍으로 Sentence Transformers 추론을 돌렸습니다. 출력은 1,024차원, 노름 1.0이었고 유사도는 관련 조문 0.532, 무관한 조문 0.068이었습니다. LFS 파일의 해시와 크기는 릴리스 manifest와 일치합니다. 공개 ONNX 파일도 내려받은 저장소에서 ONNX Runtime으로 실행했고 Sentence Transformers 결과와 코사인 1.0으로 일치했습니다.

## 14. 시리즈와 링크

- 모델: https://huggingface.co/ThakiCloud/ThakiEdu-Embedding-KO-v0.1
- 컬렉션: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5
- 2편, 리랭커는 항상 검색을 개선하는가: /tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/
- 3편, 568M 안전 분류기: /tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/
- 4편, 27B→1.7B 구조화 증류: /tech-blog/ko/research/thakiedu-1p7b-structured-distillation/
- 5편, ThakiEdu 전체 아키텍처: /tech-blog/ko/research/building-thakiedu-model-ecosystem/

**출처.** 학습·평가 질문: AI 허브(AI-Hub)의 금융 법률 문서 기계독해(71610). 보존 점검: AI 허브(AI-Hub)의 행정 문서 대상 기계독해(569). 데이터 재배포 불가, 신청자 본인 내부 이용. 법령 본문: 국가법령정보센터(공공저작물), Legalize-KR. 베이스 모델: BAAI/bge-m3(MIT).

## Evidence

이 글의 모든 수치는 아래 원장에서 가져왔습니다.

- `data/ledgers/release/result-embed-full-corpus-1130.md`: 전수 코퍼스 표, seed, 짝 CI, QA, 하네스 재현, 한계
- `data/ledgers/sdk/result-embed-r3-1129.md`: r3 게이트 런(서브샘플), seed 3개, 누수 점검, seed 별 INT8 overlap
- `data/ledgers/sdk/prereg-embed-r3-1129.json`: 가설, 채굴 규칙, 손실, 하이퍼파라미터, 게이트, 코드 해시
- `data/ledgers/sdk/result-embed-retrieval-1129.md`, `prereg-embed-retrieval-1129.json`: r2 서브샘플 기준선, ONNX/INT8 보존, 처리량
- `release/cards/ThakiEdu-Embedding-KO-v0.1.md`: 공개 모델 카드
- `RELEASE_STATUS.md`: Embedding 블록(코퍼스 v1/v2, seed 선택 규칙, ONNX 점검, 지연, 릴리스 패키지 INT8 점검, HF manifest 대조)
- `data/ledgers/train-v1b/train-v1b-1127.md`, `data/ledgers/p1/p1-r1-1127.md`: r1·r2 경과
- `data/ledgers/law-diag/result-law-v3-retrieve-1128.md`, `result-law-v4-retrieve-1128.md`: 채점 키 실패, 전수 R4 팔
- `data/ledgers/release/result-law-combined-1130.md`: 법령 풀 안 dense @1/@8 과 결합 파이프라인
