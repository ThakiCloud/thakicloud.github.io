---
title: "Ranking Which Brands an AI Assistant Will Name Before It Answers: Thaki-BrandPrior-4B"
seo_title: "Thaki-BrandPrior-4B: a 4B query-brand reranker that predicts brand-mention tendency (research preview)"
seo_description: "A Qwen3-Reranker-4B LoRA model that scores how likely a no-search AI assistant is to name a brand on its own for a product question that names no brand. Test nDCG@10 0.804→0.887, Spearman 0.481→0.560. Not a measure of market share or preference."
excerpt: "A Qwen3-Reranker-4B LoRA model that scores how likely a no-search AI assistant is to name a brand on its own for a product question that names no brand. Test nDCG@10 0.804→0.887, Spearman 0.481→0.560. Not a measure of market share or preference."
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

More and more people ask an AI assistant product questions without naming a brand, such as "what's a good CRM for a 10-person sales team?". Some teams want to know which brands the assistant brings up in its answer. A product marketer wants to see which names come up often in their category.

A researcher working on generative engine optimization (the study of which sources and names appear in AI-generated answers) worries about the cost of measuring it, because direct measurement means calling several models for every question and extracting the brands from each answer.

**Thaki-BrandPrior-4B** is a query-brand reranker built to estimate that measurement before running any LLM. Give it a question and a list of candidate brands, and it scores how likely a no-search AI assistant is to name each brand on its own, then sorts the list.

On 253 held-out test questions, nDCG@10 rose from 0.804 for the base reranker to 0.887, and the rank correlation between score and observed mention share (Spearman) rose from 0.481 to 0.560. The release status is research preview.

This post covers what the model measures and what it does not, how the training data was built, and how far the evaluation numbers can be trusted, all based on the model card. Every brand name in this post is a placeholder such as "Brand A".

Model: [ThakiCloud/Thaki-BrandPrior-4B](https://huggingface.co/ThakiCloud/Thaki-BrandPrior-4B) (Apache-2.0, released 2026-10-27)

## It returns one score per pair and writes no text

One thing first: this is not a text-generation model. A reranker takes a query and a document as a pair and returns a single score for how well they match. Search systems use rerankers to reorder candidate documents gathered in a first pass. BrandPrior puts a brand name and its category in the "document" slot.

The input follows the prompt format of the base model, Qwen3-Reranker. The instruction asks the model to judge whether an AI assistant, answering a user question that names no brand, would mention this brand without searching the web. The Query slot holds the user question, and the Document slot holds two lines: `Brand: <brand name>` and `Category: <category>`.

![Each question-brand pair gets one score, and the candidates are sorted by it. Values only show the output format.](/assets/images/thaki-brandprior-4b-fig-io-en.webp)
*Each question-brand pair gets one score, and the candidates are sorted by it. Values only show the output format.*

The score is the model's "yes" token logit minus its "no" token logit at the last position. Higher means more likely to be mentioned, but it is not a probability. Use it to compare candidates within the same question, and do not read an absolute value such as 0.7 as "a 70% chance".

## What the score means and what it does not

The model card defines the score narrowly. It is **the relative propensity of the three observed no-search LLMs to mention the brand for that question**. The table below lists what the score does not mean.

| Interpretation | Verdict | Why |
|---|---|---|
| Relative tendency of the three models to name this brand without search | ✅ | This is exactly the training label |
| Market share | ⚠️ No | No sales or usage data was used |
| Consumer preference or product quality | ⚠️ No | There is no human judgment |
| Purchase probability | ⚠️ No | No purchase behaviour was observed |
| What every ChatGPT, Gemini or Claude user sees | ⚠️ No | Three specific models were sampled once each at temperature 0 |
| Which sources a search-enabled assistant would cite | ⚠️ No | Only no-search answers were observed |

The distinction matters because the score is easy to misread as a judgment about the brand itself. A low score only records that these three models rarely brought up that name for that question. It says nothing about whether the brand is good or bad.

## The label is the mention share across three models

The training data was built in four steps.

1. **Questions.** From user turns in the public conversation dataset WildChat-4.8M (allenai, ODC-BY), an in-house LLM selected product discovery, comparison or purchase questions that name no brand: 3,261 in total. Any question containing a person name, email, phone number or URL was excluded.
2. **Responses.** Each question was sent once to openai/gpt-4.1-mini, google/gemini-2.5-flash and mistralai/mistral-medium-3.1, at temperature 0 with web search off.
3. **Brand extraction.** An in-house LLM extracted brands from the responses, keeping only strings that appear verbatim in the response.
4. **Labels and candidates.** The label is the share of the three models that mentioned the brand (0, 1/3, 2/3, 1). The candidates are all brands observed for the question, plus brands observed for other questions in the same category (label 0), up to 30 per question.

The final size is 3,246 questions and 98,188 question-brand pairs. The card states plainly that these are silver labels observed from LLM responses, not human gold labels.

![Measuring directly means collecting answers from several LLMs per question and extracting brands. BrandPrior is trained on those labels and estimates the candidate order before any answer is generated.](/assets/images/thaki-brandprior-4b-fig-arch-en.webp)
*Measuring directly means collecting answers from several LLMs per question and extracting brands. BrandPrior is trained on those labels and estimates the candidate order before any answer is generated.*

Training attached LoRA (r=16) to Qwen3-Reranker-4B for 2 epochs. LoRA is a fine-tuning method that freezes the original weights and trains only small low-rank matrices.

According to the evaluation manifest in the repository (`eval_manifest.json`), the loss combined binary cross-entropy on the mention share with a per-question listwise cross-entropy, and the LoRA was merged into the base after training and released as a single weight file. It took 36 minutes on one NVIDIA B200.

The public repository contains no WildChat text, no LLM responses and no training pairs. It holds only the weights, tokenizer, an inference example and the evaluation manifest.

## The biggest gain is in getting the order right

Evaluation used questions not seen in training. Besides the test set (253 questions), there is a separate "unseen categories" set (292 questions) built from five product categories that never appear in training.

Only questions with at least one mentioned brand are scored. The comparisons are the base reranker before training and a category-popularity baseline that sorts brands by how often they are mentioned within the category.

| Metric | Category popularity | Qwen3-Reranker-4B | Thaki-BrandPrior-4B |
|---|---|---|---|
| Precision@3 (test, 253 questions) | 0.520 | 0.921 | 0.955 |
| Recall@5 (test) | 0.197 | 0.413 | 0.439 |
| nDCG@10 (test) | 0.504 | 0.804 | 0.887 |
| Spearman, score vs. mention share (test) | 0.201 | 0.481 | 0.560 |
| Recall@5 (unseen categories, 292 questions) | 0.328 | 0.430 | 0.469 |
| nDCG@10 (unseen categories) | 0.655 | 0.767 | 0.853 |

In short: Precision@3 is the share of mentioned brands among the top 3, and Recall@5 is the share of mentioned brands that land in the top 5. nDCG@10 measures how well the top-10 order matches the mention-share order, weighting the top positions more, and Spearman is the correlation between score rank and mention-share rank across all candidates.

On the test set, the paired bootstrap 95% intervals for the gain over the base are Recall@5 +0.026 [0.017, 0.036], nDCG@10 +0.083 [0.069, 0.097] and Spearman +0.078 [0.062, 0.095]. None of the three intervals includes zero.

![The largest change from training is ordering candidates by how often they are mentioned: 0.481 for the base reranker, 0.560 after training.](/assets/images/thaki-brandprior-4b-fig-bars-en.webp)
*The largest change from training is ordering candidates by how often they are mentioned: 0.481 for the base reranker, 0.560 after training.*

One caution when reading the table: the base reranker already reaches a Precision@3 of 0.921. Because the negative candidates are "brands from other questions in the same category", putting a relevant brand on top mostly works even before training.

The card also explains that the main effect of training is not in telling relevant brands apart but in **ordering candidates by mention frequency**. That is why the results figure in this post uses Spearman.

## Usage

The reference implementation is `example_inference.py` in the repository. It loads the model with transformers' `AutoModelForCausalLM` and reads the "yes" minus "no" logit gap at the last position. Below is the core of that file, with brand names replaced by placeholders.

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

Ask questions in English. Most training questions were English chatbot traffic, and English is the only language tag on the card. You also have to supply the candidate list yourself. The model does not generate candidates; it only orders the ones it is given.

## On the ThakiCloud platform it fits as a pre-measurement filter

ThakiCloud runs ai-platform, where customers serve models on their own GPUs. Measuring brand mentions directly means calling several external commercial LLMs for every question, so cost and outbound traffic both grow with the number of questions.

A 4B reranker produces each score in one forward pass without generation, which makes it possible to batch-score candidate lists on a single GPU inside the customer's environment. Throughput and cost for this setup have not been measured yet.

In Paxis, a marketing or research agent could use it as a first-pass filter to choose which questions are worth measuring with real LLMs: narrow the candidates with the ranker, then confirm only the questions that matter with the actual models. This is also a design idea that has not been validated in production.

## Things to know before using it

- The labels come from three specific models (gpt-4.1-mini, gemini-2.5-flash, mistral-medium-3.1), each sampled once at temperature 0 in October 2026. Other models, later versions, sampling, or search-enabled assistants can differ.
- Questions are mostly English chatbot traffic from 2023-2024.
- Brand names are matched as written. The same brand written with and without a product suffix can split into separate candidates and split the label.
- These are silver labels extracted from LLM responses, not human-reviewed gold labels. Brand extraction was also done by an in-house LLM.
- It is not a measure of market share, quality, consumer preference or purchase probability. Do not use it as grounds to evaluate or rank specific brands.
- The evaluation manifest shows that on unseen categories, Spearman is 0.520 for the popularity baseline and 0.547 for this model, a small gap. Expect a smaller gain in mention-order accuracy on unseen categories than on the test set.
- The release status is research preview.

## Closing

Thaki-BrandPrior-4B is a 4B reranker that, for product questions naming no brand, estimates in rank order which brands a no-search AI assistant will bring up on its own, before any answer is generated. Training helped less with finding relevant brands than with ordering them by mention frequency, raising test Spearman from 0.481 to 0.560.

The score is the observed tendency of three models, not a judgment about any brand.

To try it, run `example_inference.py` with a few English questions from your category and a candidate list, look at the ranking, then ask some of those questions to real LLMs and check how well the order matches.

## Data sources and release scope

- Question source: WildChat-4.8M (allenai, ODC-BY). Questions with a person name, email, phone number or URL were excluded.
- Label responses: openai/gpt-4.1-mini, google/gemini-2.5-flash, mistralai/mistral-medium-3.1 (no search, temperature 0, once per question).
- Neither the public repository nor this post contains WildChat text, LLM responses or training pairs.
- Model Apache-2.0. Base Qwen/Qwen3-Reranker-4B. Copyright of the base model belongs to its original authors.
- A copy of the numbers is in `eval_manifest.json` in the repository.
