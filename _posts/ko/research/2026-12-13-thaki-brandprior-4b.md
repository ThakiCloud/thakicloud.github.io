---
title: "AI 답변에 등장할 브랜드를 예측하는 Thaki-BrandPrior-4B"
seo_title: "AI 답변에 등장할 브랜드를 예측하는 Thaki-BrandPrior-4B | ThakiCloud"
seo_description: "제품 질문과 후보 브랜드를 짝지어 세 언어 모델의 언급 순위를 추정합니다. 테스트에서 순위 상관계수는 0.481에서 0.560으로 올랐습니다."
excerpt: "제품 질문과 후보 브랜드를 짝지어 세 언어 모델의 언급 순위를 추정합니다. 테스트에서 순위 상관계수는 0.481에서 0.560으로 올랐습니다."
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

“출장 때 들고 다닐 가벼운 노트북을 추천해 주세요.” 질문에는 회사 이름이 하나도 없습니다. 검색을 끈 AI 비서가 어떤 브랜드를 자주 언급할지 알아보려면 보통 질문을 여러 모델에 보내고 답변을 읽어야 합니다.

Thaki-BrandPrior-4B는 질문과 브랜드 이름을 한 쌍씩 받아 점수 하나를 돌려줍니다. 후보가 많을 때 어떤 브랜드부터 실제 답변에서 확인할지 순서를 정하는 데 쓸 수 있습니다.

![질문 하나를 후보 브랜드별로 나눠 점수를 매기는 방식](/tech-blog/assets/images/thaki-brandprior-4b-fig-io.webp)

## 점수의 기준이 된 세 모델

검색 결과가 순서에 영향을 주지 않도록 각 비서에서 검색을 끄고 동일한 질문에 한 번씩 답하게 했습니다. 세 답변 중 두 곳에서 이름이 나왔다면 그 브랜드의 관측 빈도는 3분의 2입니다.

2026년 10월에 사용한 모델은 GPT-4.1 mini, Gemini 2.5 Flash, Mistral Medium 3.1입니다. 이때 관측한 빈도를 학습에 사용했습니다. 답변에 나온 순서나 호의적인 표현 여부는 이 값에 반영되지 않습니다.

## 인기 브랜드를 먼저 놓는 방법과 비교하면

| 지표 | 카테고리 인기순 | Qwen3-Reranker-4B | Thaki-BrandPrior-4B |
|---|---|---|---|
| Precision@3 (테스트, 253문항) | 0.520 | 0.921 | 0.955 |
| Recall@5 (테스트) | 0.197 | 0.413 | 0.439 |
| nDCG@10 (테스트) | 0.504 | 0.804 | 0.887 |
| Spearman, 점수 vs 언급 비율 (테스트) | 0.201 | 0.481 | 0.560 |
| Recall@5 (처음 보는 카테고리, 292문항) | 0.328 | 0.430 | 0.469 |
| nDCG@10 (처음 보는 카테고리) | 0.655 | 0.767 | 0.853 |

상위 열 개 결과의 순위를 평가하는 nDCG@10과 전체 순서가 얼마나 비슷한지 보여 주는 스피어만 상관계수가 함께 올랐습니다. 그래도 특정 비서가 다음 응답에서 어떤 브랜드를 말할지 확정할 정도의 결과는 아닙니다.

## 검색을 켜면 다시 확인해야 합니다

가격 비교나 최신 제품 검색을 허용하면 검색 결과와 재고 정보가 답변에 개입합니다. 그 환경을 평가하려면 실제 서비스와 같은 검색 설정에서 답변을 다시 모아야 합니다. 판매량이나 소비자 선호도는 별도 자료가 필요합니다.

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

**출처**

- [ThakiCloud/Thaki-BrandPrior-4B](https://huggingface.co/ThakiCloud/Thaki-BrandPrior-4B)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/thaki-brandprior-4b-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/thaki-brandprior-4b-fig-bars.webp)

</details>
