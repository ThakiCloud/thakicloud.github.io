---
title: "Qwen3-Coder의 전문가를 더 줄였더니 코드 통과율이 급락했습니다"
excerpt: "전문가 제거 비율을 7.8%에서 8.6%로 높였을 때 HumanEval 통과율이 70%에서 45%로 떨어졌습니다."
seo_title: "Qwen3-Coder의 전문가를 더 줄였더니 코드 통과율이 급락했습니다 | ThakiCloud"
seo_description: "전문가 제거 비율을 7.8%에서 8.6%로 높였을 때 HumanEval 통과율이 70%에서 45%로 떨어졌습니다."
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

Qwen3-Coder-30B-A3B에서 전문가 3.1%를 제거해 아낀 공간은 0.46GB였습니다. 몇백 MB가 모자라 모델을 올리지 못하는 경우에는 의미 있는 차이입니다. 이미 메모리에 들어가는 경우라면 얻을 수 있는 이점이 달라집니다.

## 어느 지점에서 코드가 깨졌나

MoE 모델은 토큰마다 일부 전문가만 선택합니다. 드물게 선택되는 전문가도 특정 코드 문제에서는 필요할 수 있습니다. 제거 비율을 높여 가며 첫 시도에 테스트를 통과한 비율을 비교했습니다.

| 제거한 전문가 비율 | HumanEval pass@1 |
|---|---|
| 0% (원본) | 0.9267 |
| 3.1% | 0.9400 |
| 6.25% | 0.7733 |
| 7.8% | 0.7000 |
| 8.6% | 0.4467 |
| 10.16% | 0.3667 |

![제거한 전문가 비율에 따른 HumanEval 결과](/tech-blog/assets/images/moe-30b-extra-step-payoff-fig-cliff.webp)

7.8%와 8.6% 사이에서 25%포인트가 떨어졌습니다. 이 경계는 해당 체크포인트와 평가 문제에서 관찰한 값입니다. 다른 모델에 같은 비율을 적용해도 된다는 근거로 삼기는 어렵습니다.

## 파일이 작아지면 응답도 빨라질까

| 동시성 | 3.1% 프루닝 | 6.25% 프루닝 | FP8 기준선 (29GB) |
|---|---|---|---|
| 1 | 206.97 tok/s | 206.99 tok/s | 284.66 tok/s |
| 10 | 1,346.8 tok/s | 1,368.17 tok/s | 1,704.2 tok/s |
| 50 | 4,169.99 tok/s | 4,401.59 tok/s | 5,974.8 tok/s |

전체 전문가 수가 줄어도 토큰 하나를 만들 때 호출하는 전문가 수가 그대로라면 연산량은 그만큼 줄지 않습니다. 실제 비교에서도 파일 크기 감소가 일관된 속도 향상으로 이어지지 않았습니다.

## 일반 모델의 양자화 결과는 따로 봐야 합니다

아래는 코드 전용 모델과 별도로 Qwen3-30B-A3B에서 비교한 결과입니다. 기본 NVFP4 변환과 GPTQ의 MMLU 점수가 비슷했습니다. 이 결과만으로 코드 모델의 전문가를 얼마나 제거해도 되는지는 알 수 없습니다.

| 빌드 | 변환 방식 | MMLU | GSM8K (strict) |
|---|---|---|---|
| Qwen3-30B-A3B (bf16 원본) | 양자화 없음 | 0.7779 | 0.8757 |
| ThakiCloud GPTQ NVFP4 | llm-compressor, GPTQ | 0.7643 | 0.8946 |
| **modelopt NVFP4 (이 모델)** | modelopt 0.43.0 | **0.7624** | **0.8734** |
| ThakiCloud RTN NVFP4 | llm-compressor, RTN | 0.7619 | 0.8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | llm-compressor, RTN | 0.7611 | 0.8954 |

## 참고 자료

- [NVFP4 캘리브레이션 글](/tech-blog/ko/llmops/nvfp4-vlm-calibration/)
- [4비트 두 형식 글](/tech-blog/ko/llmops/nvfp4-vs-fp8-two-four-bits/)
- [양자화 입문 글](/tech-blog/ko/llmops/quantization-easy-guide/)
- [7월 프루닝 글](/tech-blog/ko/research/moe-w4a16-pruned-30b-single-gpu/)
- [ThakiCloud/Qwen3-30B-A3B-NVFP4](https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4)
- [ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16)
- [ThakiCloud/Qwen3-Coder-30B-A3B-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16)

<details markdown="1">
<summary>그림 더 보기</summary>

- [성능 비교](/tech-blog/assets/images/moe-30b-extra-step-payoff-fig-bars.webp)
- [입출력 예시](/tech-blog/assets/images/moe-30b-extra-step-payoff-fig-io.webp)

</details>
