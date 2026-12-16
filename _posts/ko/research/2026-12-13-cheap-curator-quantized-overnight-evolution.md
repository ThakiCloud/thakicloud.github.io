---
title: "스킬 목록을 정리하는 모델을 FP8로 바꾸면 얼마나 절약될까?"
seo_title: "스킬 목록을 정리하는 모델을 FP8로 바꾸면 얼마나 절약될까? | ThakiCloud"
seo_description: "스킬 목록을 정리하자 90개 질문에서 정답이 78개에서 86개로 늘었습니다. FP8으로 바꿨을 때의 비용은 호출 시간과 GPU 요금에 따라 달라집니다."
excerpt: "스킬 목록을 정리하자 90개 질문에서 정답이 78개에서 86개로 늘었습니다. FP8으로 바꿨을 때의 비용은 호출 시간과 GPU 요금에 따라 달라집니다."
date: 2026-12-13
tags:
  - overnight-skill-evolution
  - model-quantization
  - nvfp4
  - curator-precision-factorial
  - cost-quality-frontier
  - self-evolving-harness
  - sra-bench
  - evolution-roi
  - h200-serving
  - token-cost-optimization
canonical_url: "https://thakicloud.com/tech-blog/ko/research/cheap-curator-quantized-overnight-evolution/"
categories: [research]
author_profile: true
toc: true
---

에이전트가 엉뚱한 도구를 고를 때는 도구 설명부터 확인할 필요가 있습니다. 이름이 다른 두 항목이 사실은 같은 일을 하거나, 이미 없어진 기능이 설명에 남아 있으면 검색 순위가 달라집니다.

이런 항목을 매일 밤 작은 모델로 정리하려고 합니다. 먼저 **목록을 제대로 고쳤을 때 얼마나 나아지는지** 확인했습니다. 그래야 자동화한 모델의 결과와 비교할 기준이 생깁니다.

## 같은 질문 90개에서 여덟 개를 더 맞혔습니다

스킬 120개에 중복 항목과 오래된 설명, 더 이상 쓰지 않는 기능을 섞었습니다. 정답 기준에 따라 중복을 합치고 불필요한 항목을 제거하자 100개가 남았습니다. 검색 방식은 두 목록 모두 BM25로 고정했습니다.

| 검색 대상 | 첫 번째 결과가 맞은 질문 | 정답률 |
|---|---:|---:|
| 정리 전 | 78/90 | 86.7% |
| 정답 기준으로 정리한 뒤 | 86/90 | 95.6% |

![같은 질문을 정리 전후의 목록에서 검색한 결과](/tech-blog/assets/images/posts/research/cheap-curator-quantized-overnight-evolution/fig1-anchor-endpoints.webp)

두 번째 행은 미리 정해 둔 답에 맞춰 목록을 고친 경우입니다. FP8 모델이 이 가운데 몇 개를 바로잡을 수 있는지는 아직 확인하지 못했습니다.

## 밤마다 34센트라는 계산은 어디서 나왔을까

운영 규모를 스킬 2,029개로 잡고 항목마다 한 번씩 호출한다고 가정했습니다. 한 번에 1초가 걸리면 총 2,029초, 약 34분입니다. 시간당 0.60달러를 적용하면 약 0.34달러, 2.50달러를 적용하면 약 1.41달러입니다.

가중치만 16.4GB인 8B BF16 모델은 12GB 카드에 들어가지 않습니다. FP8로 줄인 모델이 작업 중 필요한 메모리까지 포함해 12GB 안에 들어간다면 더 싼 카드를 선택할 여지가 생깁니다.

![가중치 크기와 가정한 GPU 요금에 따른 비용 비교](/tech-blog/assets/images/posts/research/cheap-curator-quantized-overnight-evolution/fig3-tier-ranks.webp)

비용 차이는 어떤 카드를 빌리느냐에서 나옵니다. 같은 장비를 계속 쓰고 처리 시간도 같다면 정밀도를 바꿔도 청구액은 같습니다. 저렴한 카드에서 호출 한 번에 걸리는 시간이 약 4.2배를 넘으면 계산상 이점도 사라집니다.

## 투자 대비 효과가 1,315배라는 계산의 전제

논문은 정답률 1%포인트의 가치를 임의로 50달러로 놓았습니다. 질문 여덟 개를 더 맞힌 효과를 돈으로 바꾸면 약 444달러입니다. 이 금액을 반올림 전의 하루 처리 비용으로 나누면 약 1,315배가 됩니다.

이 계산에는 두 가지 가정이 동시에 들어갑니다. FP8 모델이 정답 기준대로 목록을 고칠 수 있어야 하고, 그 작업이 실제로 444달러의 가치를 만들어야 합니다. 두 조건 모두 아직 확인되지 않아 이 배수를 예산 절감 근거로 쓸 수 없습니다.

## 교체 전에 확인할 두 가지

8B와 27B 모델 각각에 BF16, FP8, NVFP4를 적용한 여섯 조합은 비교 대상입니다. 조합별 실행 시간과 편집 결과가 아직 없어 어느 모델을 운영에 쓸지 결정하기는 이릅니다.

먼저 같은 목록을 각 모델에 맡기고 어떤 항목을 합치거나 삭제했는지 비교해야 합니다. 그다음 처음 보는 질문에서 맞힌 개수와 실제 GPU 사용 시간을 함께 보면, 아낀 비용만큼 잘못된 도구 선택이 늘어나는지 판단할 수 있습니다.

## 참고 자료

- [스킬 편집 모델의 비용 분석 원문과 데이터](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-13-cheap-curator-quantized-overnight-evolution)
- [선행 연구 · 검색 후보 재정렬 모델의 크기와 정밀도](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-11-12-quantized-reranker-size-precision-factorial)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/cheap-curator-quantized-overnight-evolution-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/cheap-curator-quantized-overnight-evolution-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/cheap-curator-quantized-overnight-evolution-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/cheap-curator-quantized-overnight-evolution-slide-04.webp)

</details>
