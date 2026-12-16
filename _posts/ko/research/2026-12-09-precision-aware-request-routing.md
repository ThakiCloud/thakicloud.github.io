---
title: "도구 호출 요청마다 모델 정밀도를 바꿀 만할까?"
seo_title: "도구 호출 요청마다 모델 정밀도를 바꿀 만할까? | ThakiCloud"
seo_description: "27B 모델의 4비트 도구 호출 평가를 바탕으로, 요청에 따라 FP8이나 BF16을 선택하는 정책을 검증하려면 무엇이 더 필요한지 살펴봅니다."
excerpt: "27B 모델의 4비트 도구 호출 평가를 바탕으로, 요청에 따라 FP8이나 BF16을 선택하는 정책을 검증하려면 무엇이 더 필요한지 살펴봅니다."
date: 2026-12-09
tags:
  - precision-aware-routing
  - request-level-quantization
  - bf16-fp8-nvfp4
  - tool-call-category-tolerance
  - cost-accuracy-frontier
  - model-tier-routing
  - multi-step-agent-loops
  - bfcl-tool-calling
  - h200-serving
  - unattended-agent-loops
  - verifier-fallback
  - token-factory
canonical_url: "https://thakicloud.com/tech-blog/ko/research/precision-aware-request-routing/"
categories: [research]
author_profile: true
toc: true
---

함수 하나를 고르는 요청과 여러 함수를 병렬로 호출하는 요청에 같은 정밀도를 써야 할까요? 저렴한 모델에서 자주 틀리는 요청만 더 높은 정밀도로 보내면 비용을 줄일 여지가 있습니다. 단, 정밀도를 올리면 그 오류가 실제로 사라지는지부터 확인해야 합니다.

## 800개 요청에서 확인한 범위

27B NVFP4 모델의 도구 호출 정확도는 전체 89.6%였습니다. 단일 호출, 복수 후보 선택, 병렬 호출 사이의 점수 차이는 2.8%포인트였습니다.

![NVFP4 모델의 요청 유형별 도구 호출 결과](/tech-blog/assets/images/posts/research/precision-aware-request-routing/fig1-anchor-tolerance-band.webp)

이 차이는 같은 4비트 모델에서 과제별로 나타난 차이입니다. BF16이나 FP8로 바꿨을 때 얻을 수 있는 개선 폭은 아직 모릅니다.

## 한 번의 오류가 뒤의 호출에 미치는 영향

각 단계가 독립적으로 98% 확률로 성공하고 열 단계가 모두 맞아야 한다면 전체 성공 확률은 약 82%입니다. 실제로는 이전 결과가 다음 입력이 되므로 오류가 연쇄적으로 이어질 수도 있습니다.

![단계별 성공 확률을 여러 번 곱했을 때의 계산 예시](/tech-blog/assets/images/posts/research/precision-aware-request-routing/fig3-loop-compounding-threshold.webp)

## 요청을 나누기 전에 채울 비교표

같은 질문을 세 정밀도에서 실행하고 4비트에서 틀렸다가 높은 정밀도에서 맞힌 사례와 그 반대 사례를 함께 셉니다. 이후 재시도와 모델 전환까지 포함한 작업당 비용을 비교하면 어떤 요청에 정밀도를 높일 이유가 있는지 드러납니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-09-precision-aware-request-routing)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/precision-aware-request-routing-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/precision-aware-request-routing-slide-02.webp)
- [도표 3](/tech-blog/assets/images/posts/research/precision-aware-request-routing/fig2-per-request-dividend.webp)
- [슬라이드 3](/tech-blog/assets/images/precision-aware-request-routing-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/precision-aware-request-routing-slide-04.webp)

</details>
