---
title: "문서 색인은 그대로 두고 검색용 임베딩 모델만 줄이기"
seo_title: "문서 색인은 그대로 두고 검색용 임베딩 모델만 줄이기 | ThakiCloud"
seo_description: "EmbeddingGemma 2의 어휘 표와 연산층에 서로 다른 비트 수를 적용했습니다. 129MB와 119MB 버전은 검색 품질과 저장 공간에서 차이가 납니다."
excerpt: "EmbeddingGemma 2의 어휘 표와 연산층에 서로 다른 비트 수를 적용했습니다. 129MB와 119MB 버전은 검색 품질과 저장 공간에서 차이가 납니다."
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

이미 색인한 문서가 수백만 건이라면 모델 파일을 줄이는 것보다 문서 벡터를 다시 만드는 일이 더 비쌀 수 있습니다. 그래서 문서는 BF16 모델로 만든 벡터를 그대로 두고, 새 질문을 벡터로 바꾸는 모델만 교체했습니다.

## 어휘 표에서 공간을 확보했습니다

EmbeddingGemma 2 텍스트 모델은 가중치의 약 절반을 어휘 표가 차지합니다. 한 질문에 실제로 쓰이는 행은 일부입니다. 연산에 쓰이는 선형층에는 4비트를 유지하고 어휘 표를 2비트로 줄인 이유입니다.

![어휘 표와 트랜스포머에 할당한 비트 수](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-arch.webp)

119M과 129M은 파라미터 수가 아니라 파일 크기를 MB로 나타낸 이름입니다. 129MB 버전은 일부 중요한 행의 정밀도를 높이는 데 10MB를 더 썼습니다.

## 같은 문서를 다시 찾았는가

문서 순위가 얼마나 달라졌는지 보려고 다국어 문장과 함수 검색, 드문 식별자를 따로 평가했습니다. 각 칸에서 앞의 값은 정답과 가장 유사한 오답 사이의 유사도 차이입니다. 뒤의 값은 원본의 상위 열 개 검색 결과 중 양자화한 뒤에도 남은 비율입니다.

| 설정 | 크기 | 다국어 | 코드 doc→fn | 코드 fn→doc | 희귀 식별자 |
|---|---|---|---|---|---|
| BF16 원본 | 원본 | 0.1234 / 1.000 | 0.0884 / 1.000 | 0.0908 / 1.000 | 0.1226 / 1.000 |
| 4비트 RTN (`eg2-text-q4`) | 152.5MB | 0.1154 / 0.849 | 0.0850 / 0.890 | 0.0871 / 0.888 | 0.1152 / 0.818 |
| **Hybrid-129M** | **129.5MB** | **0.1147 / 0.850** | **0.0825 / 0.878** | **0.0877 / 0.885** | **0.1088 / 0.799** |
| 균일 3비트 RTN | 118.7MB | 0.0855 / 0.652 | 0.0683 / 0.780 | 0.0676 / 0.766 | 0.0876 / 0.631 |
| 같은 구조, 무작위 30% 행 4비트 | 129.4MB | 0.1005 / 0.750 | 0.0811 / 0.864 | 0.0825 / 0.862 | 0.0993 / 0.717 |

## 120MB 제한이 선택을 가릅니다

129MB 버전은 균일한 4비트 모델보다 23MB 작습니다. 파일 크기에 엄격한 제한이 없다면 이 버전으로 먼저 검색 결과를 대조할 수 있습니다. 119MB 모델의 별도 평가에서 다국어 검색 결과의 일치율은 70.7%로, 같은 평가의 4비트 모델이 기록한 84.8%보다 낮았습니다. 120MB 미만이어야 한다면 고유명사나 상품 코드처럼 드문 문자열의 누락을 따로 확인하는 편이 좋습니다.

![119MB 모델과 같은 조건에서 평가한 검색 결과 일치율](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-bars119.webp)

두 버전의 평가 문항은 일부 다르며 평가 도구는 공개되지 않았습니다.

```python
import sys
from huggingface_hub import snapshot_download

path = snapshot_download("ThakiCloud/eg2-text-hybrid-129m")
sys.path.insert(0, path)
from eg2_quant import load_quantized_text_model, QUERY_PREFIX, DOC_PREFIX

model, processor = load_quantized_text_model(path)
```

## 참고 자료

- [EmbeddingGemma 2](/tech-blog/ko/owm/embeddinggemma-2-multimodal-embedding/)
- [eg2-text-hybrid-129m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m)
- [eg2-text-hybrid-119m](https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m)
- [사용 가이드](/tech-blog/ko/tutorials/eg2-edge-usage-guide/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [입출력 예시](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-io.webp)
- [성능 비교](/tech-blog/assets/images/eg2-text-hybrid-vocab-2bit-fig-bars129.webp)

</details>
