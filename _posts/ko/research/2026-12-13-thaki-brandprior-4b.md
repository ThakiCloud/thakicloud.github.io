---
title: "AI 비서가 자주 언급하는 브랜드를 질문만 보고 예측할 수 있을까"
seo_title: "AI 비서가 자주 언급하는 브랜드를 질문만 보고 예측할 수 있을까 | ThakiCloud"
seo_description: "검색을 끈 AI 비서 세 모델의 브랜드 언급 순위를 예측했습니다. 상위 10개 순위 점수는 기본 모델 0.804에서 0.887로 올랐습니다."
excerpt: "검색을 끈 AI 비서 세 모델의 브랜드 언급 순위를 예측했습니다. 상위 10개 순위 점수는 기본 모델 0.804에서 0.887로 올랐습니다."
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

“10명짜리 영업팀에 어떤 CRM이 좋을까?”라는 질문을 받으면 Thaki-BrandPrior-4B는 후보 브랜드마다 점수 하나를 냅니다. 후보를 이 점수순으로 정렬하면 답변을 매번 생성하지 않고도 어떤 이름이 자주 등장할지 추정할 수 있습니다.

## 첫 번째로 언급할 브랜드도 맞힐까

학습에 사용한 정답은 검색 없이 답한 세 모델의 **언급 비율**입니다. 한 답변 안의 등장 순서나 구매 확률을 학습한 결과가 아닙니다. 후보 목록에 없는 브랜드도 찾아낼 수 없습니다.

상위권의 순서를 더 중요하게 보는 nDCG@10과 전체 순위의 상관관계인 Spearman을 함께 비교했습니다. 검색을 켜거나 비서 모델을 교체하면 언급 패턴이 달라질 수 있어 별도 평가가 필요합니다.

| 지표 | 카테고리 인기순 | Qwen3-Reranker-4B | Thaki-BrandPrior-4B |
|---|---|---|---|
| Precision@3 (테스트, 253문항) | 0.520 | 0.921 | 0.955 |
| Recall@5 (테스트) | 0.197 | 0.413 | 0.439 |
| nDCG@10 (테스트) | 0.504 | 0.804 | 0.887 |
| Spearman, 점수 vs 언급 비율 (테스트) | 0.201 | 0.481 | 0.560 |
| Recall@5 (처음 보는 카테고리, 292문항) | 0.328 | 0.430 | 0.469 |
| nDCG@10 (처음 보는 카테고리) | 0.655 | 0.767 | 0.853 |

## 질문과 브랜드를 한 쌍으로 채점하기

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

## 참고 자료

- [Thaki-BrandPrior-4B](https://huggingface.co/ThakiCloud/Thaki-BrandPrior-4B)
