---
title: "EmbeddingGemma 2를 줄여도 기존 검색 색인을 쓸 수 있을까"
seo_title: "EmbeddingGemma 2를 줄여도 기존 검색 색인을 쓸 수 있을까 | ThakiCloud"
seo_description: "문서 벡터는 그대로 두고 검색어를 처리하는 모델만 바꿨습니다. 같은 용량에서도 어떤 단어에 비트를 더 쓰느냐에 따라 검색 결과가 달라졌습니다."
excerpt: "문서 벡터는 그대로 두고 검색어를 처리하는 모델만 바꿨습니다. 같은 용량에서도 어떤 단어에 비트를 더 쓰느냐에 따라 검색 결과가 달라졌습니다."
date: 2026-12-13
last_modified_at: 2026-12-16
header:
  image: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title.webp
  teaser: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title.webp
tags:
  - embeddinggemma-2
  - quantization
  - mixed-precision
  - gptq
  - embeddings
  - retrieval
  - query-encoder
  - on-device
  - hugging-face
  - open-weight
categories:
  - owm
  - product
author_profile: true
toc: true
toc_label: "목차"
permalink: /ko/owm/eg2-text-hybrid-vocab-2bit/
canonical_url: "https://thakicloud.com/tech-blog/ko/owm/eg2-text-hybrid-vocab-2bit/"
---

문서 수백만 건을 다시 처리하지 않고 검색 서버를 가볍게 만들 수 있을까요? 문서는 기존 BF16 벡터로 유지하고 검색어만 양자화한 EmbeddingGemma 2로 변환해 봤습니다.

## 자주 쓰는 단어에 더 많은 비트 배정하기

텍스트 모델 가중치의 절반가량은 토큰을 벡터로 바꾸는 표입니다. 트랜스포머는 4비트로 두고 표의 기본 정밀도를 2비트로 낮췄습니다. 그중 빈도와 복원 오차를 기준으로 고른 행에는 다시 4비트를 배정했습니다.

129.5MB 버전은 다국어 검색에서 원본과 이웃 문서가 겹치는 정도가 0.850이었습니다. 비슷한 크기에서 복원할 행을 무작위로 고르면 0.750이었습니다. 이 값은 기존 결과와 얼마나 겹치는지를 나타내며, 사용자가 원하는 문서를 찾았는지는 따로 평가해야 합니다.

## 119MB 버전을 고를 때

파일 크기를 120MB 아래로 제한해야 할 때 쓸 수 있습니다. 두 버전의 평가 세트가 다르고 119MB 버전은 이미지와 텍스트 간 검색 호환성을 확인하지 않았습니다. 평가 자료도 공개되지 않아 자체 검색어, 특히 드문 제품 코드로 재검증하는 편이 좋습니다.

## 129MB 모델 불러오기

```python
import sys
from huggingface_hub import snapshot_download

path = snapshot_download("ThakiCloud/eg2-text-hybrid-129m")
sys.path.insert(0, path)
from eg2_quant import load_quantized_text_model, QUERY_PREFIX, DOC_PREFIX

model, processor = load_quantized_text_model(path)
```

## 참고 자료

- [eg2-text-hybrid-129m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m)
- [eg2-text-hybrid-119m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m)
