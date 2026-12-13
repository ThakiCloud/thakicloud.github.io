---
title: "AI 비서가 어떤 브랜드를 먼저 말할지, 답을 받기 전에 순위로 추정합니다: Thaki-BrandPrior-4B"
seo_title: "Thaki-BrandPrior-4B: 브랜드 언급 경향을 예측하는 4B 질의-브랜드 리랭커 (research preview)"
seo_description: "브랜드를 지목하지 않은 제품 질문에 검색 없는 AI 비서가 어떤 브랜드를 스스로 언급할지 점수로 매기는 Qwen3-Reranker-4B LoRA 모델입니다. 테스트 nDCG@10 0.804→0.887, Spearman 0.481→0.560. 시장 점유율이나 선호도 지표가 아닙니다."
excerpt: "브랜드를 지목하지 않은 제품 질문에 검색 없는 AI 비서가 어떤 브랜드를 스스로 언급할지 점수로 매기는 Qwen3-Reranker-4B LoRA 모델입니다. 테스트 nDCG@10 0.804→0.887, Spearman 0.481→0.560. 시장 점유율이나 선호도 지표가 아닙니다."
date: 2026-12-13
tags:
  - reranker
  - brand-mentions
  - generative-engine-optimization
  - qwen3-reranker
  - lora
  - ranking
  - llm-evaluation
  - research-preview
permalink: /ko/research/thaki-brandprior-4b/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thaki-brandprior-4b/"
---

사용자가 AI 비서에게 "10명 규모 영업팀에 맞는 CRM은 뭐가 좋아?"처럼 브랜드를 지목하지 않고 제품을 묻는 일이 늘었습니다. 이때 비서가 답에 어떤 브랜드를 꺼내는지 알고 싶은 팀이 있습니다. 제품 마케팅 담당자는 자기 카테고리에서 어떤 이름이 자주 나오는지 궁금하고 생성형 검색 최적화(Generative Engine Optimization, AI 답변에 어떤 출처와 이름이 나오는지를 다루는 분야)를 연구하는 사람은 측정 비용이 고민입니다. 직접 재려면 질문마다 여러 모델을 호출하고 답에서 브랜드를 뽑아내야 하기 때문입니다.

**Thaki-BrandPrior-4B** 는 이 측정을 LLM을 돌리기 전에 대략 추정하려고 만든 질의-브랜드 리랭커입니다. 질문과 후보 브랜드 목록을 넣으면 검색 없이 답하는 AI 비서가 각 브랜드를 스스로 언급할 가능성을 점수로 매겨 순서대로 세웁니다. 보지 않은 테스트 질문 253개에서 nDCG@10이 베이스 리랭커의 0.804에서 0.887로, 점수와 관측 언급 비율의 순위 상관(Spearman)이 0.481에서 0.560으로 올랐습니다. 공개 상태는 research preview입니다.

이 글은 이 모델이 무엇을 재는지와 재지 않는지, 학습 데이터를 어떻게 만들었는지, 평가 수치를 어디까지 믿어도 되는지를 모델 카드 기준으로 정리합니다. 글 안의 브랜드 이름은 모두 "브랜드 A"처럼 자리표시자로 씁니다.

모델: [ThakiCloud/Thaki-BrandPrior-4B](https://huggingface.co/ThakiCloud/Thaki-BrandPrior-4B) (Apache-2.0, 2026-10-27 공개)

## 텍스트를 쓰지 않고 쌍마다 점수 하나를 돌려줍니다

먼저 분명히 할 점이 있습니다. 이 모델은 텍스트 생성 모델이 아닙니다. 리랭커(reranker)는 질문과 문서 한 쌍을 받아 둘이 얼마나 맞는지 점수 하나를 내는 모델입니다. 검색 시스템에서는 1차로 모은 후보 문서를 다시 줄 세우는 데 씁니다. BrandPrior는 여기서 "문서" 자리에 브랜드 이름과 카테고리를 넣습니다.

입력 형식은 베이스 모델인 Qwen3-Reranker의 프롬프트를 그대로 따릅니다. 지시문은 "브랜드를 지목하지 않은 사용자 질문에 대해, AI 비서가 웹 검색 없이 답할 때 이 브랜드를 언급할지 판단하라"는 내용입니다. Query 자리에는 사용자 질문이, Document 자리에는 `Brand: <브랜드명>` 과 `Category: <카테고리>` 두 줄이 들어갑니다.

![질문과 후보 브랜드를 한 쌍씩 넣으면 쌍마다 점수 하나가 나오고, 점수 순으로 줄을 세웁니다. 값은 형식을 보여 주는 예시입니다.](/assets/images/thaki-brandprior-4b-fig-io.webp)
*질문과 후보 브랜드를 한 쌍씩 넣으면 쌍마다 점수 하나가 나오고, 점수 순으로 줄을 세웁니다. 값은 형식을 보여 주는 예시입니다.*

점수는 모델이 마지막 위치에서 낸 "yes" 토큰 로짓에서 "no" 토큰 로짓을 뺀 값입니다. 높을수록 언급될 가능성이 크다는 뜻이지만 확률은 아닙니다. 같은 질문 안에서 후보끼리 순서를 비교하는 용도로 쓰고 0.7 같은 절대값을 "70% 확률"로 읽으면 안 됩니다.

## 이 점수가 뜻하는 것과 뜻하지 않는 것

모델 카드는 점수의 의미를 좁게 정의합니다. 점수는 **관측에 쓴 검색 없는 LLM 세 개가 그 질문에 그 브랜드를 언급하는 상대적 경향**입니다. 다음은 점수가 뜻하지 않는 것들입니다.

| 해석 | 판정 | 이유 |
|---|---|---|
| 세 모델이 검색 없이 이 브랜드를 꺼내는 상대적 경향 | ✅ | 학습 라벨이 정확히 이것입니다 |
| 시장 점유율 | ⚠️ 아님 | 판매·사용 데이터를 쓰지 않았습니다 |
| 소비자 선호도·제품 품질 | ⚠️ 아님 | 사람 평가가 없습니다 |
| 구매 확률 | ⚠️ 아님 | 구매 행동을 관측하지 않았습니다 |
| 모든 ChatGPT·Gemini·Claude 사용자가 보는 답 | ⚠️ 아님 | 특정 모델 세 개를 한 번씩, temperature 0으로 샘플링했습니다 |
| 검색을 켠 비서가 인용할 출처 | ⚠️ 아님 | 검색 없는 답만 관측했습니다 |

이 구분이 중요한 이유는 점수가 브랜드 자체에 대한 평가처럼 읽히기 쉽기 때문입니다. 낮은 점수는 "이 세 모델이 이 질문에 이 이름을 잘 꺼내지 않았다"는 관측일 뿐이고 브랜드의 좋고 나쁨과는 관계가 없습니다.

## 라벨은 세 모델의 언급 비율입니다

학습 데이터는 네 단계로 만들었습니다.

1. **질문.** 공개 대화 데이터셋 WildChat-4.8M(allenai, ODC-BY)의 사용자 발화에서 사내 LLM이 제품 탐색·비교·구매 질문이면서 브랜드를 지목하지 않은 것을 골랐습니다. 3,261개입니다. 사람 이름, 이메일, 전화번호, URL이 하나라도 있는 질문은 뺐습니다.
2. **응답.** 각 질문을 openai/gpt-4.1-mini, google/gemini-2.5-flash, mistralai/mistral-medium-3.1 에 한 번씩 보냈습니다. temperature는 0이고 웹 검색은 껐습니다.
3. **브랜드 추출.** 사내 LLM이 응답에서 브랜드를 뽑았고 응답에 글자 그대로 나오는 문자열만 남겼습니다.
4. **라벨과 후보.** 라벨은 세 모델 중 그 브랜드를 언급한 비율(0, 1/3, 2/3, 1)입니다. 후보는 그 질문에서 관측된 브랜드 전부에, 같은 카테고리의 다른 질문에서 관측된 브랜드(라벨 0)를 더해 질문당 최대 30개로 맞췄습니다.

최종 규모는 질문 3,246개, 질문-브랜드 쌍 98,188개입니다. 사람이 붙인 정답(gold)이 아니라 LLM 응답을 관측해 만든 실버(silver) 라벨이라는 점을 카드가 명시합니다.

![직접 재려면 질문마다 여러 LLM의 답을 받아 브랜드를 뽑아내야 합니다. BrandPrior는 그렇게 만든 라벨로 학습해, 답을 받기 전에 후보 순위를 추정합니다.](/assets/images/thaki-brandprior-4b-fig-arch.webp)
*직접 재려면 질문마다 여러 LLM의 답을 받아 브랜드를 뽑아내야 합니다. BrandPrior는 그렇게 만든 라벨로 학습해, 답을 받기 전에 후보 순위를 추정합니다.*

학습은 Qwen3-Reranker-4B에 LoRA(r=16)를 붙여 2 에폭 돌렸습니다. LoRA는 원래 가중치를 고정하고 작은 저차원 행렬만 학습하는 미세조정 방법입니다. 저장소의 평가 매니페스트(`eval_manifest.json`)에 따르면 손실은 언급 비율에 대한 이진 교차 엔트로피와 질문 단위 리스트와이즈 교차 엔트로피를 함께 썼고 학습 후 LoRA를 베이스에 병합해 단일 가중치 파일로 공개했습니다. NVIDIA B200 한 장에서 36분이 걸렸습니다.

공개 저장소에는 WildChat 원문, LLM 응답, 학습 쌍이 하나도 들어 있지 않습니다. 가중치와 토크나이저, 추론 예제, 평가 매니페스트만 있습니다.

## 순서를 맞히는 능력이 가장 크게 좋아졌습니다

평가는 학습에 쓰지 않은 질문으로 했습니다. 테스트 셋(253문항) 외에, 학습에 한 번도 나오지 않은 제품 카테고리 다섯 개로 만든 "처음 보는 카테고리" 셋(292문항)을 따로 뒀습니다. 언급된 브랜드가 하나 이상인 질문만 채점했습니다. 비교 대상은 학습 전 베이스 리랭커와, 카테고리 안에서 많이 언급된 순서대로 세우는 인기순 기준선입니다.

| 지표 | 카테고리 인기순 | Qwen3-Reranker-4B | Thaki-BrandPrior-4B |
|---|---|---|---|
| Precision@3 (테스트, 253문항) | 0.520 | 0.921 | 0.955 |
| Recall@5 (테스트) | 0.197 | 0.413 | 0.439 |
| nDCG@10 (테스트) | 0.504 | 0.804 | 0.887 |
| Spearman, 점수 vs 언급 비율 (테스트) | 0.201 | 0.481 | 0.560 |
| Recall@5 (처음 보는 카테고리, 292문항) | 0.328 | 0.430 | 0.469 |
| nDCG@10 (처음 보는 카테고리) | 0.655 | 0.767 | 0.853 |

지표를 짧게 풀면 이렇습니다. Precision@3은 상위 3개 중 실제로 언급된 브랜드의 비율, Recall@5는 언급된 브랜드 중 상위 5개 안에 든 비율입니다. nDCG@10은 상위 10개의 순서가 언급 비율 순서와 얼마나 맞는지를 위쪽에 가중치를 두고 잰 값이고 Spearman은 전체 후보에서 점수 순위와 언급 비율 순위의 상관입니다.

테스트 셋에서 베이스 대비 향상 폭의 짝지은 부트스트랩 95% 구간은 Recall@5 +0.026 [0.017, 0.036], nDCG@10 +0.083 [0.069, 0.097], Spearman +0.078 [0.062, 0.095]입니다. 세 구간 모두 0을 포함하지 않습니다.

![학습으로 가장 크게 바뀐 것은 후보를 언급 빈도 순으로 세우는 능력입니다. 베이스 리랭커 0.481에서 0.560으로 올랐습니다.](/assets/images/thaki-brandprior-4b-fig-bars.webp)
*학습으로 가장 크게 바뀐 것은 후보를 언급 빈도 순으로 세우는 능력입니다. 베이스 리랭커 0.481에서 0.560으로 올랐습니다.*

이 표를 읽을 때 주의할 점이 하나 있습니다. 베이스 리랭커의 Precision@3이 이미 0.921입니다. 오답 후보가 "같은 카테고리의 다른 질문에서 나온 브랜드"라서 질문과 관련 있는 브랜드를 위에 올리는 일은 학습 전에도 대체로 됩니다. 카드도 학습의 주된 효과는 관련 여부를 가려내는 쪽이 아니라 **후보를 언급 빈도 순으로 세우는 쪽**이라고 설명합니다. 그래서 이 글의 결과 도표도 Spearman을 골랐습니다.

## 사용법

저장소의 `example_inference.py` 가 기준 구현입니다. transformers의 `AutoModelForCausalLM` 으로 불러 마지막 위치의 "yes"·"no" 로짓 차를 읽습니다. 아래는 그 파일의 핵심만 옮기고 브랜드 이름을 자리표시자로 바꾼 것입니다.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "ThakiCloud/Thaki-BrandPrior-4B"
PREFIX = ('<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the Instruct provided. '
          'Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n')
SUFFIX = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
INSTRUCT = ("Given a user's question to an AI assistant that names no brand, judge whether the assistant would mention "
            "this brand in its answer without searching the web.")

def fmt(question, brand, category):
    doc = f"Brand: {brand}\nCategory: {category.replace('_', ' ')}"
    return f"{PREFIX}<Instruct>: {INSTRUCT}\n<Query>: {question}\n<Document>: {doc}{SUFFIX}"

tok = AutoTokenizer.from_pretrained(MODEL_ID, padding_side="left")
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.bfloat16).to("cuda").eval()

@torch.no_grad()
def rank(question, brands, category):
    yes, no = tok.convert_tokens_to_ids("yes"), tok.convert_tokens_to_ids("no")
    enc = tok([fmt(question, b, category) for b in brands], padding=True, truncation=True,
              max_length=512, return_tensors="pt", add_special_tokens=False).to(model.device)
    lg = model(**enc).logits[:, -1].float()
    z = (lg[:, yes] - lg[:, no]).tolist()
    return sorted(zip(brands, z), key=lambda x: -x[1])

for brand, score in rank("what's a good CRM for a 10-person sales team?",
                         ["Brand A", "Brand B", "Brand C"], "technology_software"):
    print(f"{score:7.2f}  {brand}")
```

질문은 영어로 넣습니다. 학습 질문이 대부분 영어 챗봇 대화였고 카드의 언어 태그도 영어 하나입니다. 실제로 쓸 때는 후보 목록을 직접 준비해야 합니다. 모델은 후보를 만들어 내지 않고 주어진 후보를 줄 세우기만 합니다.

## 다키클라우드 플랫폼에서는 측정 전 필터 자리에 들어갑니다

다키클라우드는 고객이 자기 GPU에서 모델을 돌리는 ai-platform을 운영합니다. 브랜드 언급을 직접 재는 방식은 질문마다 외부 상용 LLM 여러 개를 호출해야 해서 질문 수가 늘면 비용과 외부 전송이 같이 늘어납니다. 4B 리랭커는 생성 없이 쌍마다 한 번의 순전파로 점수를 내므로, 고객 환경 안의 GPU 한 장에서 후보 목록을 일괄 채점하는 구성이 가능합니다. 이 구성에서 처리량이나 비용은 아직 재지 않았습니다.

Paxis에서는 마케팅·리서치 에이전트가 "어떤 질문을 실제 LLM으로 측정할 가치가 있는가"를 고르는 1차 필터로 쓸 수 있습니다. 랭커로 후보를 좁힌 뒤 꼭 필요한 질문만 실제 모델로 확인하는 순서입니다. 이것도 구상 단계이고 운영 환경에서 검증하지 않았습니다.

## 쓰기 전에 알아둘 점

- 라벨은 특정 모델 세 개(gpt-4.1-mini, gemini-2.5-flash, mistral-medium-3.1)를 2026년 10월에 temperature 0으로 한 번씩 샘플링한 결과입니다. 다른 모델, 이후 버전, 샘플링을 켠 경우, 검색을 켠 비서에서는 결과가 다를 수 있습니다.
- 질문은 대부분 2023~2024년의 영어 챗봇 대화입니다.
- 브랜드 이름은 적힌 그대로 맞춥니다. 같은 브랜드라도 제품명을 붙인 표기와 붙이지 않은 표기가 서로 다른 후보로 갈려 라벨이 나뉠 수 있습니다.
- 사람이 검수한 정답이 아니라 LLM 응답에서 추출한 실버 라벨입니다. 브랜드 추출도 사내 LLM이 했습니다.
- 시장 점유율, 품질, 소비자 선호, 구매 확률의 척도가 아닙니다. 특정 브랜드를 평가하거나 순위를 매기는 근거로 쓰면 안 됩니다.
- 평가 매니페스트를 보면 처음 보는 카테고리로 잰 Spearman은 인기순 기준선이 0.520, 이 모델이 0.547로 차이가 작습니다. 처음 보는 카테고리에서 언급 빈도 순서를 맞히는 이득은 테스트 셋보다 작게 보는 것이 맞습니다.
- 공개 상태는 research preview입니다.

## 끝으로

Thaki-BrandPrior-4B는 브랜드를 지목하지 않은 제품 질문에서 검색 없는 AI 비서가 어떤 브랜드를 스스로 꺼낼지 답을 받기 전에 순위로 추정하는 4B 리랭커입니다. 학습의 효과는 관련 브랜드를 찾는 데보다 언급 빈도 순서를 맞추는 데 있었고 테스트 Spearman이 0.481에서 0.560으로 올랐습니다. 점수는 세 모델의 관측된 경향일 뿐 브랜드에 대한 평가가 아닙니다.

써 보려면 자기 카테고리의 영어 질문 몇 개와 후보 목록으로 `example_inference.py` 를 돌려 순위를 보고 그중 일부 질문을 실제 LLM에 물어 순위가 얼마나 맞는지 직접 대조해 보는 것부터 권합니다.

## 데이터 출처와 공개 범위

- 질문 원천: WildChat-4.8M (allenai, ODC-BY). 사람 이름·이메일·전화번호·URL이 있는 질문은 제외했습니다.
- 라벨용 응답: openai/gpt-4.1-mini, google/gemini-2.5-flash, mistralai/mistral-medium-3.1 (검색 없음, temperature 0, 질문당 1회).
- 공개 저장소와 이 글에는 WildChat 원문, LLM 응답, 학습 쌍을 싣지 않았습니다.
- 모델 Apache-2.0. 베이스 Qwen/Qwen3-Reranker-4B. 베이스 저작권은 원저작자에게 있습니다.
- 수치 사본은 저장소의 `eval_manifest.json` 에 있습니다.
