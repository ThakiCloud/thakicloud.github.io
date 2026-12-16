---
title: "스킬을 정리하는 AI를 8B로 줄여도 될까"
seo_title: "스킬을 정리하는 AI를 8B로 줄여도 될까 | ThakiCloud"
seo_description: "질문 90개로 스킬 목록을 정리했을 때의 개선 여지를 측정했습니다. 8B 양자화 모델이 그 효과를 얼마나 유지할지는 아직 확인되지 않았습니다."
excerpt: "질문 90개로 스킬 목록을 정리했을 때의 개선 여지를 측정했습니다. 8B 양자화 모델이 그 효과를 얼마나 유지할지는 아직 확인되지 않았습니다."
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

## 먼저 목록을 잘 정리했을 때의 효과를 쟀습니다

중복된 스킬을 합치고, 폐기된 항목을 지우고, 설명을 고치는 일을 작은 모델에 맡길 수 있을까요? 우선 스킬 120개를 그대로 둔 경우와 정답으로 정해 둔 수정 사항을 적용한 경우를 비교했습니다.

같은 질문 90개에서 BM25가 올바른 스킬을 첫 번째로 고른 횟수는 78회에서 86회로 늘었습니다. **8건의 차이는 모범 수정안을 적용한 효과**입니다. 8B 모델이 직접 그만큼 개선한 결과로 읽으면 안 됩니다.

## 메모리 추정과 품질 검증은 별개입니다

Qwen3-8B의 BF16 가중치는 16.4GB였습니다. 가중치당 비트 수만 절반으로 줄이면 약 8.2GB가 되지만 실제 실행에는 추가 메모리가 필요합니다. 12GB GPU에서 동작하는지는 직접 확인해야 합니다.

작은 모델로 교체하려면 8B와 27B 각각에서 BF16·FP8·NVFP4로 생성한 수정안을 같은 목록에 적용하고, 별도 질문으로 다음 날 검색 정확도를 비교해야 합니다. 이 여섯 조건의 최종 순위는 아직 정해지지 않았습니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-13-cheap-curator-quantized-overnight-evolution)
- [관련 연구](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-11-12-quantized-reranker-size-precision-factorial)
