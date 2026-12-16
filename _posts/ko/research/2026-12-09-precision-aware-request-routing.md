---
title: "도구 호출 유형에 따라 AI 모델의 정밀도를 바꿔도 될까"
seo_title: "도구 호출 유형에 따라 AI 모델의 정밀도를 바꿔도 될까 | ThakiCloud"
seo_description: "27B 모델은 단일 호출과 병렬 호출에서 정확도가 2.8%포인트 달랐습니다. 이 차이를 활용해 비용을 줄일 수 있는 조건을 계산했습니다."
excerpt: "27B 모델은 단일 호출과 병렬 호출에서 정확도가 2.8%포인트 달랐습니다. 이 차이를 활용해 비용을 줄일 수 있는 조건을 계산했습니다."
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

도구 하나를 부르는 요청과 여러 도구를 병렬로 부르는 요청에 같은 양자화 모델을 써도 될까요? 내부 800개 평가 문항에서 NVFP4 모델의 정확도는 단일 호출 90.8%, 다중 호출 89.0%, 병렬 호출 88.0%였습니다.

## 2.8%포인트가 말해 주는 것

이 수치는 같은 모델이 서로 다른 문제를 풀었을 때의 차이입니다. 병렬 호출을 BF16 모델에 보내면 2.8%포인트가 회복된다는 근거는 없습니다. 이를 확인하려면 같은 문항을 정밀도별로 다시 풀어야 합니다.

## 한 단계의 정확도와 전체 작업의 성공률

예를 들어 단계마다 성공 확률이 90%이고 각 단계가 독립이라면 다섯 번 연속 성공할 확률은 약 59%입니다. 재시도나 앞선 오류의 영향이 있으면 이 계산도 달라집니다.

따라서 요청별로 모델을 바꾸는 정책은 전체 작업의 성공률을 같게 맞춘 뒤 재시도와 대기까지 포함한 비용으로 비교해야 합니다. 여기서 제시한 비용 분석은 가정에 따른 계산이며 실제 절감액은 확인되지 않았습니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-09-precision-aware-request-routing)
