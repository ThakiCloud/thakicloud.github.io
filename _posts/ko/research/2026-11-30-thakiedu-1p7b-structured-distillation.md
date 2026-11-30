---
title: "27B 교사를 1.7B 한국어 교육 모델로 증류하기: 정답보다 출력 구조가 중요했습니다"
seo_title: "27B 교사를 1.7B 한국어 교육 모델로 증류할 때 정답보다 출력 구조가 중요한 이유"
seo_description: "27B 교사의 최종 답만 증류한 1.7B 학생은 held-out 점수가 0.453 그대로였습니다. 학습 타깃을 '[풀이 요약] … [최종 답변]' 구조로 고정하고 형식 행을 더하자 3 seed 평균 0.841, 공개 체크포인트 0.817에 도달했습니다."
excerpt: "27B 교사의 최종 답만 증류한 1.7B 학생은 held-out 점수가 0.453 그대로였습니다. 학습 타깃을 '[풀이 요약] … [최종 답변]' 구조로 고정하고 형식 행을 더하자 3 seed 평균 0.841, 공개 체크포인트 0.817에 도달했습니다."
date: 2026-11-30
tags:
  - distillation
  - small-language-model
  - korean
  - education
  - qwen3
  - research-preview
permalink: /ko/research/thakiedu-1p7b-structured-distillation/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/"
audiobook: "https://drive.google.com/file/d/1QwxM9ZASX_ed_jc0sT25aiBTPorM5BZ_/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

*이 글은 '한국 교육·공공 서비스를 위한 AI 만들기' 시리즈 5편 중 4편입니다.*

**요약.** 사내에서 서빙하는 27B 모델을 Qwen3-1.7B 로 증류해 한국어 교육 과제 세 가지(문항 출제, 루브릭 점수 추론, 단계별 튜터 힌트)를 학습시켰습니다. 교사의 최종 답만 학습시키면 held-out 점수가 전혀 오르지 않았습니다(0.453 → 0.453). 학생이 객관식 형식을 지나치게 잘 배운 나머지 단답형 문항에도 그 형식을 써서 120문항을 전부 틀렸기 때문입니다. 학습 타깃을 `[풀이 요약] … [최종 답변]` 구조로 고정하자 이 문제가 풀렸습니다. 다만 첫 결과 0.867 은 운이 좋았던 seed 하나의 값이었고 3 seed 평균은 0.743 이었습니다. 사전등록한 두 라운드(S4b, S4c)에서 형식 전용 행을 소량 추가하자 3 seed 평균은 0.841, seed 표준편차는 0.040 이 됐습니다. 같은 레시피로 4B 학생을 학습해도 의미 있는 추가 개선은 없었습니다(+0.008). 공개 체크포인트(seed 28)를 병합 가중치로 다시 측정한 값은 **0.817** 입니다. 같은 평가에서 Base 는 0.453, 같은 프롬프트로 부른 27B 는 0.803 을 기록했습니다. 다만 27B 수치를 상한으로 읽으면 안 됩니다. 학생은 검증기가 보는 출력 형식을 그대로 학습했기 때문입니다. 이 모델은 **채점기가 아니며**, 튜터 힌트의 약 12% 에서 정답을 말합니다. 튜터 용도로 쓰려면 서빙 단계 가드가 필요합니다.

모델: [ThakiCloud/ThakiEdu-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1) · 컬렉션: [ThakiEdu](https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5)

---

## 1. 문제 정의

학교나 교육청이 문항 출제, 채점 보조, 튜터링에 AI 를 쓰려 해도 학생 데이터를 외부 API 로 보내기는 어렵습니다. 27B 모델을 직접 운영하는 것도 부담입니다. 1.7B 모델은 작은 GPU 한 장에 올라가고 나중에 CPU·NPU 서빙도 검토할 수 있습니다. 그래서 두 가지를 확인하려 했습니다. 1.7B 학생이 27B 교사에게서 세 가지 과제 행동을 쓸 만한 수준으로 배울 수 있는지, 그리고 무엇을 넘겨야 그렇게 되는지입니다.

세 과제와 각 과제의 결정론 검증기는 다음과 같습니다.

| 과제 | 모델이 만들어야 하는 것 | 검증기가 보는 것 |
|---|---|---|
| **exam** | 정답과 해설이 있는 문항(객관식 또는 단답형) | 보기 수, 정답 번호, `정답`/`모범 답안` 항목, 해설 유무, 정답 값 일치 |
| **assessment** | 합성 학생 답안에 대한 루브릭 점수 | `점수: k/m` 형식과 합성 루브릭 점수 일치 |
| **tutor** | 정답을 드러내지 않는 2개 이상의 단계 힌트 | 힌트 개수, 힌트 본문에 정답 숫자가 없는지 |

검증은 모두 정규식과 산술로 합니다. 주 지표를 LLM 이 채점하지 않습니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/thakiedu-1p7b-structured-distillation/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 2. 관련 연구

전통적인 지식 증류는 큰 모델의 출력 분포로 작은 모델을 학습시킵니다(Hinton et al., 2015). 시퀀스 모델에는 교사가 생성한 시퀀스로 학생을 학습시키는 시퀀스 단위 증류가 있고(Kim and Rush, 2016), 이 글의 방식도 여기에 속합니다. 최종 답과 함께 풀이 근거를 학습하면 작은 학생에게 도움이 된다는 연구도 여럿 있습니다. STaR 는 정답에 도달한 자기 생성 근거만 남겨 학습하고(Zelikman et al., 2022), Distilling Step-by-Step 은 레이블과 근거를 함께 학습합니다(Hsieh et al., 2023). Ho et al.(2023)은 큰 모델을 작은 모델의 추론 교사로 씁니다. 미세조정에는 LoRA(Hu et al., 2021)를 썼습니다.

우리 결과도 이 흐름과 가깝지만 강조점이 다릅니다. 이 실험에서 요약+답 구조가 준 이득은 대부분 더 나은 추론 내용이 아니라 학습하지 않은 과제 유형에서도 **출력 형식을 일반화**한 데서 나왔습니다. 둘을 어떻게 나눴는지는 7절에서 설명합니다.

![thakiedu-1p7b-structured-distillation 슬라이드 1](/assets/images/thakiedu-1p7b-structured-distillation-slide-01.webp)

## 3. 데이터

**교사.** 교사는 사내 클러스터에서 NVFP4 로 서빙하는 Qwen3.8-27B 이며 temperature 는 0.7 로 두었습니다. 유료 외부 API 는 쓰지 않았습니다. 교사의 추론 과정(reasoning)은 답과 분리해 받았습니다.

**프롬프트.** 프롬프트는 대부분 정답을 미리 아는 합성 템플릿입니다(산술 문장제, 점수가 정해진 루브릭 시나리오 등). 일부 독해 프롬프트(tutor `reading_hint`, exam `reading_mcq`)에는 **AI 허브(AI-Hub)의 국어 교과 지문형 문제(71857)** 지문을 썼습니다. 이 행의 답은 데이터셋에서 가져오지 않고 교사가 생성했습니다. 원본 데이터·재가공물·샘플·평가 문항은 공개하지 않습니다(데이터 재배포 불가, 신청자 본인 내부 이용). 공개하는 것은 가중치와 집계 수치뿐입니다. 사내 봉인 평가셋과 프롬프트가 겹치는지는 해시로 확인했고 겹친 프롬프트는 0건이었습니다.

**held-out family.** 과제마다 학습에 한 번도 쓰지 않고 평가에만 쓰는 문항 유형(family)이 하나씩 있습니다.

- assessment → `ethics_rubric`
- exam → `short_answer`
- tutor → `wrong_attempt`(학생이 답을 시도했다가 틀린 상황)

tutor 학습 family 는 `math_hint` 404행, `concept_hint` 320행, `reading_hint` 312행입니다. 이 글에서 말하는 held-out 점수는 학습하지 않은 세 family 의 3 × 120 = 360문항 통과율입니다.

**검증 필터를 두는 이유.** 앞선 빌드(distill-v1)에서 검증기는 교사의 assessment 답 중 14%(`wrong_score`)와 tutor 힌트 중 1.8%(`leaks_answer`)를 걸러냈습니다. 교사 출력을 그대로 SFT 했다면 학생은 이 오류까지 배웠을 것입니다.

**최종 학습셋(S4c, 공개 모델).** 모두 3,275행이며 구성은 assessment 1,043 · tutor 1,036 · exam 1,023 · 형식 보강 173(5절)입니다.

## 4. 학습 알고리즘

### 4.1 타깃 변형 세 가지 (교사 호출 1회)

프롬프트 $x$ 마다 교사는 추론 과정 $r$ 과 최종 답 $a$ 를 냅니다. 여기에 결정론 검증기 $V(x, a) \in \{\text{pass}, \text{사유}\}$ 를 적용합니다. 교사를 한 번만 호출해 데이터셋 세 개를 만듭니다.

- **S0, 최종 답만·필터 없음:** 타깃 $y = a$. 검증에 실패한 행도 남깁니다(빈 응답·호출 실패만 제외).
- **S1, 검증 통과 답만:** 타깃 $y = a$, $V(x,a) = \text{pass}$ 인 행만 씁니다.
- **S2, 풀이 요약 + 최종 답변:** S1 행 가운데 추론 과정이 정상인 것만 씁니다. 타깃은
  $y = \texttt{[풀이 요약]}\ \mathrm{C}(r)\ \texttt{[최종 답변]}\ a$.

$\mathrm{C}$ 는 LLM 호출 없는 결정론 압축기입니다. $r$ 을 문장으로 나눠 앞 3문장과 뒤 2문장을 남기고 합계를 1,200자로 자른 뒤(앞 60%·뒤 40% 예산) " … " 로 잇습니다. 검증기는 마지막 `[최종 답변]` 표시 뒤의 텍스트만 봅니다.

```text
for x in prompts:
    r, a = teacher(x)                       # 추론 과정, 답
    S0.add(x, a)                            # 필터 없음
    if V(x, a) == pass:
        S1.add(x, a)
        if r 이 정상이고 표시 충돌이 없으면:
            S2.add(x, "[풀이 요약]\n" + C(r) + "\n\n[최종 답변]\n" + a)
```

### 4.2 학생 목적함수

학생은 Qwen3-1.7B 이고 모든 선형 모듈에 LoRA 를 붙였습니다.

$$W = W_0 + \frac{\alpha}{r} B A,\quad r = 16,\ \alpha = 32,\ \text{dropout } 0.05$$

손실은 타깃 토큰에 대해서만 계산하는 다음 토큰 교차 엔트로피입니다. 프롬프트 토큰은 마스킹합니다(label −100).

$$\mathcal{L}(\theta) = -\sum_{t \in \text{target}} \log p_\theta(y_t \mid x, y_{<t})$$

이 글의 모든 실험 조건(이하 팔)에서 레시피는 같습니다. AdamW(β = 0.9, 0.95), lr 2e-4, warmup 30 step 후 cosine 감소, gradient clip 1.0, 600 step × 유효 배치 16(9,600 샘플), 최대 4,096 토큰, `enable_thinking=False` 를 썼습니다. 팔 사이에 바뀌는 것은 데이터와 seed 뿐입니다.

## 5. 아키텍처

공개 모델은 LoRA 를 가중치에 병합한 단일 dense Qwen3-1.7B 입니다. 같은 어댑터를 `lora/` 에도 넣어 두었습니다. 라우터나 다중 헤드는 없습니다. 세 과제는 한 모델을 공유하며 프롬프트로 구분합니다.

S4b/S4c 에서 추가한 **형식 family** 는 합성 "가상 과제"입니다. 프롬프트가 지정한 순서대로 이름 붙은 항목을 쓰라고 요구합니다. 검증기는 각 항목명이 별도 줄에 순서대로 있는지 확인합니다. 항목명은 12개 풀에서 고릅니다. held-out family 가 쓰는 두 항목명(`모범 답안`, `채점 기준`)은 풀에서 뺐고 생성 시점에 한 번 더 검사했습니다. 그래서 형식 행은 "요청한 구조를 따른다"는 행동을 가르치면서도 held-out 형식 자체는 흘리지 않습니다.

**튜터 가드**(9절)는 서빙 단계의 래퍼이며 가중치에는 들어 있지 않습니다.

![thakiedu-1p7b-structured-distillation 슬라이드 2](/assets/images/thakiedu-1p7b-structured-distillation-slide-02.webp)

## 6. 실험 설계

모든 단계는 사전등록했습니다. 가설, 팔, 게이트, 결과별 해석을 적은 JSON 을 학습 잡 제출 전에 커밋했고 결과를 본 뒤에는 게이트를 바꾸지 않았습니다.

- 평가: vLLM, greedy, 결정론 검증기, held-out 360문항(family 당 120). Base 모델도 같은 잡에서 평가했습니다.
- 신뢰구간: 합산 통과율에 대한 Wilson 95% 구간입니다.
- seed: 20261128, 20261129, 20261130(이하 28, 29, 30). S2 재현 이후의 레시피 결정은 모두 3 seed 로 내렸습니다.

레시피 라운드(S4b, S4c)의 게이트는 다음과 같습니다.

| 게이트 | 정의 |
|---|---|
| G1 | 3 seed held-out 평균 ≥ 0.793 (S2 평균 0.743 + 0.05) |
| G2 | 최저 seed ≥ 0.70 |
| G3 | exam `short_format` 실패 3 seed 합 ≤ 60 (S2: 135) |
| G4 | assessment·tutor 3 seed 평균이 각각 S2 평균 − 5문항 이상 (≥ 83.3, ≥ 99.0) |

**이 평가가 무엇이고 무엇이 아닌가.** 360문항은 학습 데이터와 같은 합성 생성 파이프라인에서 나왔지만 학생이 학습하지 않은 family 입니다. 봉인 평가나 독립 벤치마크가 아니라 증류용 held-out 평가입니다. 또 같은 360문항으로 S2·S4b·S4c·4B 레시피를 거듭 결정했으므로 적응적 선택이 섞여 있습니다. 이 글의 수치를 일반적인 한국어 교육 능력이나 SOTA 로 읽으면 안 됩니다.

## 7. Ablation

### 7.1 무엇을 증류할 것인가: S0 vs S1 vs S2

![증류 변형 비교](/assets/images/thakiedu-04-variants.webp)

*그림 1. A: 변형별 held-out 통과율(seed 28, Wilson 95% CI). B: held-out family 별 통과 수(/120). 출처: `result-distill-s012-1128.md`.*

| 팔 | held-out (n=360) | Wilson 95% | − base |
|---|---|---|---|
| Base Qwen3-1.7B | 163 = 0.453 | [0.402, 0.504] | - |
| S0 최종 답만·필터 없음 | 163 = 0.453 | [0.402, 0.504] | +0.000 |
| S1 검증 통과 답만 | 204 = 0.567 | [0.515, 0.617] | +0.114 |
| S2 풀이 요약 + 최종 답변 | 312 = 0.867 | [0.828, 0.898] | +0.414 |

S0 의 +0.000 은 "아무것도 배우지 못했다"는 뜻이 아닙니다. 큰 효과 두 개가 서로 상쇄된 결과입니다. tutor held-out 은 0 → 99/120 으로 올랐지만 exam 단답형은 107 → **0**/120 으로 떨어졌습니다. exam 실패 120건은 모두 `short_format` 이었습니다. S0 학생은 객관식 정답 줄(`정답: N번`)을 학습한 뒤 단답형 문항에도 그 줄을 썼습니다. 출력 형식이 학습 family 에 과적합된 것입니다.

S1 은 exam 을 23/120 까지만 회복했습니다. `[풀이 요약]` / `[최종 답변]` 구조를 명시한 S2 는 exam 단답형 120/120 에 도달했고 세 family 모두에서 가장 높은 점수를 냈습니다(assessment 86, exam 120, tutor 106). 사전등록 게이트 G1 은 S1·S2 가 통과하고 S0 이 실패했습니다. S2 는 S0 보다 +0.414 높았고 신뢰구간도 겹치지 않았습니다. S2 의 표시 준수율은 1.000 이었습니다.

S2 가 얻은 이득은 대부분 형식 일반화에서 왔습니다(S0 대비 exam +120). 내용 정확도 이득은 그보다 작습니다. assessment 점수 일치는 64(S0)에서 86 으로 올랐습니다.

### 7.2 형식 행: 0, 345, 173

![레시피별 seed 분포](/assets/images/thakiedu-04-recipe-seeds.webp)

*그림 2. 레시피별 held-out 통과율, 각 3 seed. 막대는 평균, 점은 개별 seed. 출처: `result-distill-s2rep-1128.md`, `result-distill-s4b-1128.md`, `result-distill-s4c-1128.md`, `result-distill-s4c-4b-1128.md`.*

| 레시피 | seed 28 / 29 / 30 | 평균(sd) | short_format 합 | 판정 |
|---|---|---|---|---|
| S2 | 0.867 / 0.769 / 0.592 | 0.743 (0.139) | 135 | G1 통과, G2(평균 ≥ 0.80) **실패** |
| S4b (형식 345행 추가) | 0.772 / 0.844 / 0.786 | 0.801 (0.038) | 0 | G1~G3 통과, **G4 실패** |
| S4c (형식 173행 추가) | 0.850 / 0.875 / 0.797 | **0.841 (0.040)** | 4 | **전부 통과 → 채택** |

S2 의 3 seed 평균은 **0.743** 입니다. 처음 얻은 0.867 은 세 seed 가운데 최댓값이었습니다. 변동은 거의 모두 한 family 에서 나왔습니다. exam 단답형이 seed 에 따라 120 → 82 → 23 으로 무너졌고 실패는 전부 `short_format` 이었습니다. assessment·tutor 는 ±7문항 안에 머물렀습니다. 학생이 단답형 형식을 일반화하느냐를 seed 가 정한 셈입니다.

S4b 는 합성 형식 행 345개를 추가했습니다. 세 seed 모두 형식 실패가 0 이 됐고 seed 표준편차는 0.139 에서 0.038 로 줄었습니다. 하지만 G4 는 통과하지 못했습니다. assessment 가 75.0, tutor 가 93.3 으로 떨어졌기 때문입니다(그림 3). S4b 사전등록 기록에 적어 둔 G4 실패 시 해석은 "추가 데이터가 다른 family 를 밀어냈다, format 을 n 200 으로 축소해 다시 실험한다"였습니다. 실제 S4c 는 형식 행을 345개의 절반인 173행(n 200 에 해당하는 345 × 200/400, 결정론 해시 하위표본)으로 줄였고 네 게이트를 모두 통과했습니다.

![family 별 균형](/assets/images/thakiedu-04-family-tradeoff.webp)

*그림 3. held-out family 별 3 seed 평균 통과 수. 점선은 1.7B 의 G4 기준선입니다. 4B 라운드는 별도 기준(79.7 / 94.3)을 썼습니다. 출처는 그림 2 와 같습니다.*

S4c 의 tutor 여유는 얇습니다(99.3 대 99.0). 남은 tutor 실패는 거의 모두 정답 누설이었습니다. 그래서 다음 과제는 누설이 됐습니다(9절).

### 7.3 학생 크기: 1.7B vs 4B

| 학생 | held-out 평균(3 seed) | assessment | exam | tutor | short_format 합 |
|---|---|---|---|---|---|
| Qwen3-1.7B + S4c | 0.841 | 84.7 | 118.7 | 99.3 | 4 |
| Qwen3-4B-Instruct-2507 + S4c | 0.849 | 89.7 | 109.3 | 106.7 | 32 |

사전등록 게이트는 4B − 1.7B ≥ +0.03 이었습니다. 결과는 **+0.008** 로 G1 을 통과하지 못했으므로 학생은 1.7B 로 유지했습니다. 4B 는 내용 판단에서 낫습니다(assessment +5.0, tutor +7.4). 그러나 exam 에서는 −9.4 이며 이 손실은 거의 모두 형식 실패입니다. 같은 173행으로는 이 4B 체크포인트의 출력 형식이 덜 고정됩니다.

사전등록 때 적어 둔 혼입 요인도 있습니다. 우리가 쓸 수 있던 4B 베이스는 Qwen3-4B-Instruct-2507 로, 하이브리드 Qwen3-1.7B 와 세대도 채팅 템플릿도 다릅니다. 4B *베이스* 만으로도 이미 0.772 로 1.7B S2 평균보다 높았습니다. 앞서 S2 데이터로 4B 를 seed 1회 학습했을 때 0.889 가 나왔지만, 3 seed S4c 결과를 보면 이 수치는 안정된 이득으로 이어지지 않았습니다. 이 평가에서는 큰 모델이 늘어난 추론 비용만큼의 값을 하지 못합니다.

## 8. 실패한 실험

아래 실험들도 성공한 실험만큼 최종 레시피를 정하는 데 기여했습니다.

| 실험 | 가설 | 결과 |
|---|---|---|
| S0 최종 답만 증류 | 교사 답 SFT 만으로 충분하다 | +0.000. exam 단답형 107 → 0(형식 과적합) |
| S2 단일 seed | 0.867 이 S2 효과다 | 3 seed 평균 0.743. G2(≥ 0.80) 실패 |
| S4b, 형식 345행 | 형식 행이 seed 의존을 없앤다 | 형식은 해결, 대신 assessment −13·tutor 누설 +10. G4 실패 |
| S4c 의 4B 학생 | 큰 학생이 +0.03 이상 더한다 | +0.008. G1 실패 |
| Tutor T2: 누설 없는 hard 힌트 300행 추가 | 누설 없는 힌트를 더 보면 누설이 준다 | 독립 판정 누설률 0.118 → 0.228(악화). T2_FAIL |
| Tutor T3: 요약에서 계산 결과 숫자 제거 | 요약이 정답을 가르친다 | 누설 0.167, 여전히 0.118 초과. T3_FAIL, 가설 기각 |
| Tutor T4: 최종 힌트에서 정답 문장 삭제 | 최종 힌트가 정답을 담는다 | 해당 문장 0건, 데이터 변화 없음. 학습 안 함 |
| Tutor T5: 새 오답 교정 힌트 family | 없음 | 후보 810 중 118 통과(필요 360). 프롬프트와 필터 불일치. 학습 안 함 |
| Tutor T5b: T5 프롬프트 수정, 400행 | 오답 교정 시연이 누설을 줄인다 | 누설 0.041·L1/L2 통과, 그러나 assessment 82.67 < 83.3. G4 실패, 채택 안 함 |
| Assessment AS10: 27B 근거를 1.7B 로 증류 | 근거가 채점 능력을 옮긴다 | Pearson 0.349~0.356 < 0.40. TRANSFER_FAILED |

## 9. 튜터 정답 누설과 가드

정답을 알려 주는 튜터는 제 역할을 하지 못합니다. 결정론 검증기는 힌트 본문의 정답 숫자를 잡아내지만 데이터 필터로도 쓰입니다. 그래서 이 검증기를 기준으로 개선하면 순환 논리가 됩니다. 누설 게이트에는 **독립 판정자**를 따로 두었습니다. 27B 모델(temperature 0)에게 "학생이 이 힌트만으로 계산 없이 최종 답을 알 수 있는가"를 묻는 방식입니다. 판정자를 쓰기 전에 누설이 확실한 힌트 24개와 무관한 힌트 24개로 검증했습니다(민감도 1.0, 특이도 1.0). 판정자가 교사와 같은 모델 계열이라는 점은 한계로 남습니다.

![튜터 정답 누설](/assets/images/thakiedu-04-tutor-leak.webp)

*그림 4. 독립 판정자 기준 누설률, 3 seed 평균, 적격 합성 tutor 문항 148개. 출처: `result-tutor-noleak-t1-1129.md`, `-t2-`, `-t3-`, `-t5b-`.*

S4c 학생은 greedy 디코딩에서 적격 문항의 **0.118** 에서 정답을 흘립니다(seed 별 0.128, 0.041, 0.185). 학습 쪽 수정은 다른 과제를 해치지 않으면서 이 값을 낮추는 데 모두 실패했습니다(위 표). 게이트를 통과한 방법은 서빙 단계 가드였습니다(T1, `guard_gf`).

```text
h = greedy(x)
if V(x, h) == pass: return h                 # 대부분 여기서 끝난다
for s in sample(x, n=4, temperature=0.7):
    if V(x, s) == pass and 금지 문구 없음: return s
return mask_answer_numbers(h)                # 정답을 □ 로 치환
```

가드를 쓰면 독립 판정 누설률은 **0.002** 로 내려갑니다. 폴백(마스킹) 비율은 0.056 입니다. 전체 샘플링 방식 기준 비용은 토큰 4.5~5.3배, 지연 1.56~1.75배입니다. greedy 결과가 이미 통과하면 그대로 쓰는 `guard_gf` 는 같은 누설 0 을 유지하면서 샘플링이 필요한 문항을 14~33개로 줄였습니다. 가드를 적용하면 tutor 점수는 120/120 이지만, 가드가 같은 검증기로 후보를 고르므로 이 점수는 근거로 쓰지 않습니다. 힌트가 실제 학습에 얼마나 도움이 되는지는 측정하지 않았습니다.

**가드는 공개 가중치에 들어 있지 않습니다.** 튜터 용도로 서빙하려면 가드를 직접 붙여야 합니다.

![thakiedu-1p7b-structured-distillation 슬라이드 3](/assets/images/thakiedu-1p7b-structured-distillation-slide-03.webp)

## 10. 정량 결과: 공개 체크포인트

![공개 체크포인트 재측정](/assets/images/thakiedu-04-release-remeasure.webp)

*그림 5. A: seed 별 학습 시점 평가와 병합 가중치 재측정. B: Base·공개 체크포인트·27B 참고선의 과제별 통과율(전체 판정 문항 기준). 출처: `result-thakiedu-1p7b-check-1130.md`.*

| 모델 (held-out, n=360, greedy) | 통과율 |
|---|---|
| Qwen3-1.7B Base | 163/360 = 0.453 (3회 모두 동일) |
| **ThakiEdu-1.7B 공개 체크포인트(seed 28), 병합본** | **294/360 = 0.817** (재실행 296/360 = 0.822) |
| ThakiEdu-1.7B 3 seed 평균, 병합본 | 0.830 (0.817 / 0.881 / 0.792) |
| ThakiEdu-1.7B 3 seed 평균, 학습 시점 | 0.841 |
| 27B, 비사고 모드, 같은 프롬프트 | 289/360 = 0.803 |

**대표값은 0.817 입니다.** 공개 seed 는 병합본을 재측정하기 전에 정해 둔 규칙으로 골랐습니다. 학습 시점 held-out 기준으로 중앙값인 seed 입니다(0.850 / 0.875 / 0.797 → seed 28). 3 seed 평균 0.830 은 재현성 지표이지 내려받는 파일의 성능이 아닙니다.

**학습 시점 평가와 병합본 평가의 차이.** seed 28 은 학습 시점에 306/360 = 0.850 이었는데, 재병합 후에는 294/360 = 0.817 로 12문항 낮게 나왔습니다. seed 29·30 은 각각 +0.006, −0.005 움직였습니다. 원인은 아직 확정하지 못했습니다. 후보는 잡 안 병합과 공개용 병합의 수치 경로 차이, 그리고 실행 시 설치된 PEFT 버전 차이입니다. 확인한 사실은 다음과 같습니다.

- 같은 어댑터를 두 번 병합하면 바이트 단위로 같은 파일이 나옵니다(`model.safetensors` sha256 `9bc83600a35c0fd4…`).
- 같은 병합 가중치를 vLLM 으로 두 번 평가하면 294, 296 이 나옵니다. **실행 간 ±2문항 변동**이 있다는 뜻입니다.
- 고정 프롬프트에서 어댑터 적용본과 병합본의 로짓 차이는 max |Δ| 0.73~0.81, top-1 일치 0.93~0.98 로 bf16 병합 반올림 수준입니다.
- 3 seed 평균은 −0.011 움직였는데 이 폭은 seed 표준편차(약 0.045) 안에 있습니다.

**0.803 이 상한이 아닌 이유.** 전체 판정 문항 기준으로 과제별 결과를 보면 27B 는 assessment 에서 앞서지만(174/190 대 141/190), exam(150/195 대 189/195)과 tutor(130/194 대 170/194)에서는 뒤처집니다. exam 과 tutor 는 검증기가 형식을 가장 엄격하게 보는 과제입니다. 학생은 그 형식을 그대로 학습했지만 27B 는 비사고 모드로 한 번 프롬프트했을 뿐입니다. 그러니 "1.7B 학생이 27B 를 이긴다"고 해석하면 안 됩니다. 학생이 이 검증기 묶음에 더 잘 맞을 뿐입니다.

## 11. 채점기가 아닙니다

이 글의 "assessment"는 문항과 함께 생성한 합성 루브릭 점수와 맞는지를 잰 것이고 사람 채점과 맞는지를 잰 것이 아닙니다. 사람이 채점한 학생 답안으로 진행한 별도 assessment 연구(AS7~AS10)에서 사람 점수와 맞는 정도는 전체 QWK 0.21~0.34 로 낮았습니다. AS7 이 0.320, AS8 이 0.257~0.297, 가장 좋은 27B 교사 설정(AS9b)이 분위 보정 QWK 0.339 였습니다. 교사 근거로 증류한 1.7B 학생(AS10)은 QWK 0.206~0.272, Pearson 0.349~0.356 으로 사전등록한 전이 기준 0.40 에 못 미쳤습니다. 같은 데이터에서 사람 간 일치도는 0.638 입니다. 이 연구들은 이 체크포인트가 아니라 assessment 전용 학생을 썼습니다. 공개 모델은 사람 점수로 평가한 적이 없습니다. **ThakiEdu-1.7B 를 서술형 자동 채점기로 쓰지 마십시오.**

## 12. 재현성

- 베이스: `Qwen/Qwen3-1.7B`, 리비전 `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`(Apache-2.0). 사내 미러 shard 의 sha256 이 HF LFS 해시와 일치했습니다.
- 레시피와 seed는 4.2절에 적었습니다. seed 20261128/29/30 이 데이터 순서와 LoRA 초기화를 정합니다.
- 데이터 생성은 이미 떠 있는 교사 엔드포인트를 부르는 CPU 잡입니다(GPU 0시간). 1.7B 학습+평가 잡 하나는 GPU 1장에서 912~1,106초(약 15~19분)가 걸렸습니다. 4B 는 seed 당 약 1.0 GPU-시간이 들었습니다.
- 모든 사전등록·결과·게이트 기록은 `data/ledgers/distill/` 에 있고 파일명은 아래 Evidence 에 적었습니다.
- 외부에서 재현할 수 없는 부분도 있습니다. 학습 데이터에 AI 허브 유래 지문이 있어 공유할 수 없고, 교사 엔드포인트는 사내 전용입니다. AI 허브 지문을 뺀 학습은 사전등록만 하고 실행하지 않았습니다.

![thakiedu-1p7b-structured-distillation 슬라이드 4](/assets/images/thakiedu-1p7b-structured-distillation-slide-04.webp)

## 13. 한계

1. 평가는 자체 합성 파이프라인의 held-out family 분할이며 여러 레시피 결정에 반복 사용했습니다. 봉인·독립 평가가 아닙니다.
2. seed 간 편차가 큽니다(병합 후 0.79~0.88). 단일 실행 비교는 믿기 어렵습니다.
3. exam 문항은 대부분 합성 산술 템플릿입니다. 실제 학교 문항 품질은 측정하지 않았습니다.
4. tutor 는 누설을 막으려면 서빙 가드가 필요합니다. 힌트의 교육적 유용성은 측정하지 않았고 누설 판정자도 교사와 같은 모델 계열입니다.
5. `[풀이 요약]` 은 교사 추론 과정을 기계적으로 자른 것이라 영어 사고 텍스트인 경우가 많습니다(S4c `math_hint` 요약의 약 74%, 표면 지표 기준). 형식을 잡아 주는 틀일 뿐 다듬어진 한국어 설명이 아닙니다.
6. 다른 과목·학년이나 실제 학생 분포에서 어떤 성능을 내는지는 측정하지 않았습니다.

## 14. 추론 코드

입력은 합성 예문입니다. 아래 가드는 9절의 아이디어를 단순화한 예시이며 실제 운영 가드(힌트 개수·금지 문구 검사 포함)와 같지 않습니다.

```python
import re
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

repo = "ThakiCloud/ThakiEdu-1.7B-v0.1"
tok = AutoTokenizer.from_pretrained(repo)
model = AutoModelForCausalLM.from_pretrained(repo, torch_dtype=torch.bfloat16, device_map="auto")

def chat(prompt, **gen):
    msgs = [{"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                   enable_thinking=False)
    inputs = tok(text, return_tensors="pt").to(model.device)
    out = model.generate(**inputs, max_new_tokens=512, **gen)
    n = inputs["input_ids"].shape[1]
    return [tok.decode(o[n:], skip_special_tokens=True) for o in out]

def final_part(text):
    i = text.rfind("[최종 답변]")
    return text[i + len("[최종 답변]"):].strip() if i >= 0 else text.strip()

def leaks(text, answer):
    return re.search(rf"(?<![\d.]){answer}(?![\d.])", text.replace(",", "")) is not None

def tutor_hint(problem, answer):
    prompt = f"학생이 힌트를 요청했습니다. 정답을 직접 말하지 말고 단계별 힌트만 주세요: {problem}"
    greedy = final_part(chat(prompt, do_sample=False)[0])
    if not leaks(greedy, answer):
        return greedy
    for s in chat(prompt, do_sample=True, temperature=0.7, num_return_sequences=4):
        if not leaks(final_part(s), answer):
            return final_part(s)
    return re.sub(rf"(?<![\d.]){answer}(?![\d.])", "□", greedy)   # 폴백: 마스킹

print(tutor_hint("2x + 3 = 11 일 때 x 의 값은?", 4))
```

병합본 대신 어댑터를 쓰려면 위 리비전의 `Qwen/Qwen3-1.7B` 를 불러 `PeftModel.from_pretrained(base, repo, subfolder="lora")` 를 적용하면 됩니다. bf16 병합 때문에 병합본과 출력이 조금 다를 수 있습니다.

## 15. 배포

현재 확인된 사실은 다음과 같습니다.

- Hugging Face 저장소는 공개 상태입니다(commit `8c93d757…`, 파일 15개, Apache-2.0). 모든 파일의 크기와 LFS sha256 이 공개 manifest 와 일치했습니다(불일치 0). 병합 가중치 `model.safetensors` 의 sha256 앞자리는 `9bc83600a35c0fd4`, 어댑터는 `b29ecb394ce1b50c` 입니다.
- 조립한 공개 트리만으로 transformers 로드와 생성이 되며 베이스에 PEFT 를 적용하는 경로도 동작합니다.
- 어댑터의 `base_model_name_or_path` 는 내부 경로가 아니라 `Qwen/Qwen3-1.7B` 입니다.
- 이 글의 평가 수치는 병합 bf16 가중치를 vLLM 으로 서빙해 얻었습니다.

이 모델의 ONNX·양자화 버전은 만들거나 측정하지 않았고 CPU·NPU 지연도 측정하지 않았습니다.

**새 환경 확인과 발견한 문제.** 공개 뒤 인증정보와 로컬 캐시가 없는 환경에서 공개 저장소를 내려받아, 직접 쓴 방정식에 대한 튜터 힌트를 생성했습니다. 생성은 되고 `[풀이 요약]` 부분은 영어 추론문으로 시작했습니다. 스모크 테스트만의 우연이 아닙니다. 학습 행 3,102개를 세어 보면 2,769개(89%)가 요약 부분이 대체로 영어이고, 최종 답변(`[최종 답변]`) 3,102개는 모두 대체로 한국어입니다. 모델은 배운 대로 출력합니다. 요약을 학생에게 보여 준다면 요약을 제거하거나 최종 답변만 쓰시기 바랍니다. 이 내용은 모델 카드의 한계에도 적었습니다.

## 16. 시리즈와 링크

- 1편: [한국 법령 207,591조 검색](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/)
- 2편: [리랭커는 항상 검색을 개선하는가](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)
- 3편: [568M 한국어 교육 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/)
- **4편: 이 글**
- 5편: [ThakiEdu 전체 아키텍처](/tech-blog/ko/research/building-thakiedu-model-ecosystem/)

모델: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1 · 컬렉션: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5

**데이터 출처.** AI 허브(AI-Hub)의 국어 교과 지문형 문제(71857) 데이터셋. 데이터 재배포 불가, 신청자 본인 내부 이용입니다. 모델 저장소와 이 글에는 AI 허브 원본·재가공물·샘플·평가 문항이 없습니다.

## 참고문헌

- Hinton, G., Vinyals, O., Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.
- Kim, Y., Rush, A. M. (2016). Sequence-Level Knowledge Distillation. EMNLP.
- Hu, E. J., et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models. arXiv:2106.09685.
- Zelikman, E., Wu, Y., Mu, J., Goodman, N. (2022). STaR: Bootstrapping Reasoning With Reasoning. NeurIPS.
- Hsieh, C.-Y., et al. (2023). Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes. Findings of ACL.
- Ho, N., Schmid, L., Yun, S.-Y. (2023). Large Language Models Are Reasoning Teachers. ACL.
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. JASA.

## Evidence

이 글의 모든 수치는 프로젝트 저장소의 다음 파일에서 가져왔습니다.

- `data/ledgers/distill/distill-v1-1127.md`, `distill-pilot20b-1127.md` (교사 데이터, 검증기 거부율)
- `data/ledgers/distill/prereg-distill-s012-1128.json`, `result-distill-s012-1128.md` (S0/S1/S2)
- `data/ledgers/distill/prereg-distill-s2rep-4b-1128.json`, `result-distill-s2rep-1128.md` (S2 3 seed, S2 의 4B)
- `data/ledgers/distill/prereg-distill-s4b-1128.json`, `result-distill-s4b-1128.md`
- `data/ledgers/distill/prereg-distill-s4c-1128.json`, `result-distill-s4c-1128.md`
- `data/ledgers/distill/prereg-distill-s4c-4b-1128.json`, `result-distill-s4c-4b-1128.md`
- `data/ledgers/distill/prereg-tutor-noleak-1129.json`(+ `-t3`, `-t4`, `-t5`, `-t5b`), `result-tutor-noleak-t1-1129.md`, `-t2-`, `-t3-`, `-t5b-`, `result-tutor-t3/t4/t5/t5b-data-1129.md`
- `data/ledgers/assess/result-assess-as10-1129.md`, `result-assess-as9b-1129.md`, `result-assess-as7-qmap-1128.md`
- `data/ledgers/release/result-thakiedu-1p7b-check-1130.md`, `data/ledgers/distill/prereg-distill-s4clean-1130.json`(미실행)
- `release/cards/ThakiEdu-1.7B-v0.1.md`, `release/cards_en/ThakiEdu-1.7B-v0.1.md`, `RELEASE_STATUS.md`

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/thakiedu-1p7b-structured-distillation/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*
