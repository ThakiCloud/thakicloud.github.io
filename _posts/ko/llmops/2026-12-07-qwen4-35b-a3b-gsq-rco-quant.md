---
title: "Qwen4를 12GB에 올린 빌드와 원본 점수 99.6%를 유지한 빌드"
excerpt: "GSQ-RCO 공개 결과에서 GPU 메모리를 11.88GB 쓴 버전은 원본 평균 점수의 96.8%를 유지했습니다. 99.6%를 기록한 버전은 14.03GB를 썼습니다."
seo_title: "Qwen4를 12GB에 올린 빌드와 원본 점수 99.6%를 유지한 빌드 | ThakiCloud"
seo_description: "GSQ-RCO 공개 결과에서 GPU 메모리를 11.88GB 쓴 버전은 원본 평균 점수의 96.8%를 유지했습니다. 99.6%를 기록한 버전은 14.03GB를 썼습니다."
date: 2026-12-07
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - qwen4
  - quantization
  - gsq-rco
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - self-hosting
categories:
  - llmops
permalink: /ko/llmops/qwen4-35b-a3b-gsq-rco-quant/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-gsq-rco-quant-hero.webp
---

12GB 카드에 Qwen4-35B-A3B를 올리고 원본 성능도 거의 그대로 유지할 수 있을까요? GSQ-RCO 모델 카드에서 두 조건을 가장 잘 만족한 파일은 서로 다릅니다.

## 파일 이름과 메모리 열을 함께 봅니다

| 빌드 | bpw | 파일 크기 | on-GPU | task avg | BF16 대비 | AIME25 | GPQA-D | LCB v6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_S | 2.75 | 13.39GB | 11.88GB | 82.25 | 96.8% | 92.33 | 86.03 | 68.38 |
| Q2_K_XL | 3.00 | 14.46GB | 12.96GB | 83.05 | 97.7% | 92.67 | 87.54 | 68.95 |
| IQ3_XXS | 3.25 | 15.54GB | 14.03GB | 84.59 | 99.6% | 95.00 | 87.54 | 71.24 |
| IQ3_S | 3.50 | 16.61GB | 15.11GB | 84.24 | 99.1% | 94.33 | 86.20 | 72.19 |
| Base (BF16) | 16 | n/a | 69.06GB | 84.97 | 100.0% | 95.33 | 88.72 | 70.86 |

파일 크기는 저장 공간을 뜻하고, GPU에 상주하는 양은 장비의 그래픽 메모리에서 가중치가 차지하는 부분입니다. 표의 과제 평균은 수학과 과학, 코드 문제를 종합한 점수입니다.

IQ2_S는 파일이 13.39GB이고 GPU에 올라간 부분은 11.88GB입니다. 12GB에 가까워 입력이 길어지거나 다른 프로그램이 그래픽 메모리를 쓰면 여유가 부족할 수 있습니다.

![빌드별 GPU 사용량과 원본 대비 과제 평균](/tech-blog/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-bars.webp)

## 파일이 더 크다고 모든 점수가 오르지는 않았습니다

IQ3_XXS는 과제 평균 84.59로 BF16 기준의 99.6%였습니다. 더 큰 IQ3_S의 평균은 84.24였지만 코드 평가인 LCB v6에서는 오히려 IQ3_S가 높았습니다. 과제 평균만 보고 선택하면 이 차이를 놓칩니다.

## 내 장비에서 확인할 순서

먼저 원하는 컨텍스트 길이로 메모리가 부족하지 않은지 확인합니다. 그다음 자주 쓰는 코드나 수학 질문으로 후보를 좁힙니다. 마지막으로 첫 토큰을 받기까지의 시간과 생성 속도를 분리해 보면 작은 파일을 선택한 대가가 어느 구간에 있는지 알 수 있습니다.

## 참고 자료

- [Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까?](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)
- [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Michael Helcig @mhelcig](https://x.com/mhelcig/status/2129493071955972108)
- [GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling](https://arxiv.org/abs/2604.18556)
- [Model Compression with Exact Budget Constraints via Riemannian Manifolds](https://arxiv.org/abs/2605.00649)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-arch.webp)
- [입출력 예시](/tech-blog/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-io.webp)

</details>
