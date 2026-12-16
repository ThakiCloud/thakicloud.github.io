---
title: "Qwen3 30B에서 전문가 모듈을 더 줄일 때 잃는 것"
excerpt: "코딩 모델의 전문가 모듈을 3.1% 제거해 절약한 용량은 약 0.46GB였습니다. 제거 비율을 높이자 코드 평가 점수가 크게 떨어졌습니다."
seo_title: "Qwen3 30B에서 전문가 모듈을 더 줄일 때 잃는 것 | ThakiCloud"
seo_description: "코딩 모델의 전문가 모듈을 3.1% 제거해 절약한 용량은 약 0.46GB였습니다. 제거 비율을 높이자 코드 평가 점수가 크게 떨어졌습니다."
date: 2026-12-13
tags:
  - 양자화
  - NVFP4
  - W4A16
  - MoE
  - 전문가프루닝
  - Qwen3
  - modelopt
author_profile: true
toc: true
toc_label: "목차"
lang: ko
permalink: /ko/llmops/moe-30b-extra-step-payoff/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/moe-30b-extra-step-payoff/"
categories:
  - llmops
  - product
---

## 일반 모델에서는 양자화 방식을 비교했습니다

Qwen3-30B-A3B를 NVFP4로 변환할 때 기본 ModelOpt와 GPTQ 보정을 적용한 버전을 비교했습니다. MMLU 점수 차이는 0.0019였습니다. 이 차이만으로 추가 보정의 이점을 판단하기 어렵습니다.

| 빌드 | 레시피 | MMLU | GSM8K (strict) |
|---|---|---|---|
| Qwen3-30B-A3B (bf16 원본) | 양자화 없음 | 0.7779 | 0.8757 |
| ThakiCloud GPTQ NVFP4 | llm-compressor, GPTQ | 0.7643 | 0.8946 |
| **modelopt NVFP4 (이 모델)** | modelopt 0.43.0 | **0.7624** | **0.8734** |
| ThakiCloud RTN NVFP4 | llm-compressor, RTN | 0.7619 | 0.8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | llm-compressor, RTN | 0.7611 | 0.8954 |

## 코딩 모델에서는 전문가 수를 줄였습니다

Qwen3-Coder-30B-A3B는 입력에 따라 일부 신경망을 골라 쓰는 모델입니다. 이 신경망을 전문가라고 부릅니다. 사용 빈도가 낮은 전문가를 빼면 저장 공간이 줄지만, 드물게 쓰이던 기능까지 사라질 수 있습니다.

| 제거한 전문가 비율 | HumanEval pass@1 |
|---|---|
| 0% (원본) | 0.9267 |
| 3.1% | 0.9400 |
| 6.25% | 0.7733 |
| 7.8% | 0.7000 |
| 8.6% | 0.4467 |
| 10.16% | 0.3667 |

제거 비율을 3.1%에서 6.25%로 높인 비교에서 HumanEval 첫 시도 통과율은 94.0%에서 77.33%로 떨어졌습니다. 메모리 부족분이 수백 MB라면 먼저 작은 폭으로 줄인 뒤 실제 코드 테스트를 다시 돌리는 편이 좋습니다. 파일 크기 감소만으로 추론 속도 향상까지 기대할 수는 없습니다.

## 참고 자료

- [Qwen3-30B-A3B-NVFP4](https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4)
- [Qwen3-Coder-30B-A3B-Prune3-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16)
- [Qwen3-Coder-30B-A3B-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16)
