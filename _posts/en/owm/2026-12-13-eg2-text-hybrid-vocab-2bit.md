---
title: "Shrinking EmbeddingGemma 2 without rebuilding the document index"
seo_title: "Shrinking EmbeddingGemma 2 without rebuilding the document index | ThakiCloud"
seo_description: "A smaller query encoder can reuse BF16 document vectors. The tricky cases are rare names and searches that cross from prose to code."
excerpt: "A smaller query encoder can reuse BF16 document vectors. The tricky cases are rare names and searches that cross from prose to code."
date: 2026-12-13
last_modified_at: 2026-12-13
header:
  image: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title-en.webp
  teaser: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title-en.webp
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
toc_label: "Contents"
permalink: /en/owm/eg2-text-hybrid-vocab-2bit/
canonical_url: "https://thakicloud.com/tech-blog/en/owm/eg2-text-hybrid-vocab-2bit/"
lang: en
---

Re-encoding millions of documents can cost more than a smaller model saves. We kept the document vectors from the BF16 encoder and changed only the model that embeds incoming queries.

## Where the bytes went

The vocabulary table accounts for about half the text model’s weights. Each query touches a small fraction of its rows. That made the table a candidate for two-bit storage while the linear layers stayed at four bits.

The names 119M and 129M refer to megabytes on disk. The larger file spends its extra 10 MB on higher precision for selected rows.

![Allocation of precision across the text encoder](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-arch-en.webp)

## Did the same documents come back?

Each cell reports the similarity margin over the closest wrong answer, followed by overlap with the original top ten. Rare identifiers deserve their own check because changing a single function name can send a developer to the wrong file.

| Configuration | Size | Multilingual | Code doc→fn | Code fn→doc | Rare identifiers |
|---|---|---|---|---|---|
| BF16 baseline | Original | 0.1234 / 1.000 | 0.0884 / 1.000 | 0.0908 / 1.000 | 0.1226 / 1.000 |
| 4-bit RTN (`eg2-text-q4`) | 152.5MB | 0.1154 / 0.849 | 0.0850 / 0.890 | 0.0871 / 0.888 | 0.1152 / 0.818 |
| **Hybrid-129M** | **129.5MB** | **0.1147 / 0.850** | **0.0825 / 0.878** | **0.0877 / 0.885** | **0.1088 / 0.799** |
| Uniform 3-bit RTN | 118.7MB | 0.0855 / 0.652 | 0.0683 / 0.780 | 0.0676 / 0.766 | 0.0876 / 0.631 |
| Same layout, random 30% of rows at 4 bits | 129.4MB | 0.1005 / 0.750 | 0.0811 / 0.864 | 0.0825 / 0.862 | 0.0993 / 0.717 |

![Retrieval behavior for multilingual queries, functions and rare identifiers](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-bars119-en.webp)

The 129 MB version saves 23 MB over uniform four-bit storage. A hard 120 MB limit rules it out. In its own multilingual test, the 119 MB build retained 70.7% of the top ten results against 84.8% for four-bit weights. The two releases used partly different questions and the evaluation harness is unavailable, so replay queries from the index you intend to keep.

```python
import sys
from huggingface_hub import snapshot_download

path = snapshot_download("ThakiCloud/eg2-text-hybrid-129m")
sys.path.insert(0, path)
from eg2_quant import load_quantized_text_model, QUERY_PREFIX, DOC_PREFIX

model, processor = load_quantized_text_model(path)
```

## Sources and further reading

- [Multimodal retrieval with EmbeddingGemma 2](/tech-blog/en/owm/embeddinggemma-2-multimodal-embedding/)
- [eg2-text-hybrid-129m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m)
- [eg2-text-hybrid-119m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m)
- [EmbeddingGemma 2 on edge devices](/tech-blog/en/tutorials/eg2-edge-usage-guide/)
