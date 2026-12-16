---
title: "Which brands will an AI assistant mention without search?"
seo_title: "Which brands will an AI assistant mention without search? | ThakiCloud"
seo_description: "Thaki-BrandPrior-4B scores question and brand pairs using mention frequencies from three assistants in October 2026."
excerpt: "Thaki-BrandPrior-4B scores question and brand pairs using mention frequencies from three assistants in October 2026."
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
permalink: /en/research/thaki-brandprior-4b/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thaki-brandprior-4b/"
---

“Can you recommend a lightweight laptop for business trips?” The question names no manufacturer. To find out which brands come to mind, you could ask several assistants and count the names in their answers.

Thaki-BrandPrior-4B gives each candidate brand a score for that question. With a long list of manufacturers, the scores help decide which ones to check first in actual responses.

## What a mention means

In October 2026 we asked GPT-4.1 mini, Gemini 2.5 Flash and Mistral Medium 3.1 each question once with search disabled. A brand mentioned by two assistants had an observed frequency of two thirds. Those observations supplied the training targets.

![How three answers produce a mention frequency for each brand](/tech-blog/assets/images/thaki-brandprior-4b-fig-io-en.webp)

## Would a popularity list work just as well?

A category ranking always puts the same laptop makers first. The table compares that shortcut with scores conditioned on the question, including a separate test on previously unseen categories.

| Metric | Popularity by category | Qwen3-Reranker-4B | Thaki-BrandPrior-4B |
|---|---|---|---|
| Precision@3 (test, 253 questions) | 0.520 | 0.921 | 0.955 |
| Recall@5 (test) | 0.197 | 0.413 | 0.439 |
| nDCG@10 (test) | 0.504 | 0.804 | 0.887 |
| Spearman correlation with mention frequency (test) | 0.201 | 0.481 | 0.560 |
| Recall@5 (unseen categories, 292 questions) | 0.328 | 0.430 | 0.469 |
| nDCG@10 (unseen categories) | 0.655 | 0.767 | 0.853 |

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

An assistant with search enabled can pick up a new product or a retailer’s comparison page. Repeat the original question in that setting before drawing conclusions about current visibility.

## Sources and further reading

- [Thaki-BrandPrior-4B](https://huggingface.co/ThakiCloud/Thaki-BrandPrior-4B)
