---
title: "Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드"
seo_title: "Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드 | ThakiCloud"
seo_description: "데이터센터 GPU, 일반 그래픽카드, Apple Silicon에서 시작할 수 있는 파일 형식과 실행 환경을 정리했습니다."
excerpt: "데이터센터 GPU, 일반 그래픽카드, Apple Silicon에서 시작할 수 있는 파일 형식과 실행 환경을 정리했습니다."
date: 2026-12-05
lang: ko
tags:
  - qwen4
  - moe
  - quantization
  - gguf
  - mlx
  - vllm
  - sglang
  - local-inference
  - llm-serving
permalink: /ko/llmops/qwen4-35b-a3b-day-zero-inference/
categories: [llmops]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/"
---

Qwen4-35B-A3B를 내려받기 전에 어떤 프로그램으로 실행할지부터 정하는 편이 좋습니다. 같은 4비트라도 일반 그래픽카드용으로 받은 파일을 맥에서 쓰는 추론 프로그램이 그대로 읽을 수 있다는 보장은 없습니다.

## 실행 환경별로 고를 파일

| 형식 | 비트 | 런타임 | 대상 |
|---|---|---|---|
| BF16 | 16비트 고정 | vLLM·SGLang·transformers | 데이터센터 GPU, 품질 기준 |
| FP8 | 8비트 | vLLM·SGLang | 데이터센터 GPU, 용량 절감 |
| GGUF | Q4_K_M(4)·Q6_K(6)·Q8_0(8) | llama.cpp·Llama App | 소비자·온디바이스 |
| OMLX | oQ(예: oQ4e) | oMLX·MLX | Apple Silicon, MTP 지원 |

데이터센터에서 여러 요청을 동시에 처리한다면 먼저 기준 모델의 답변을 저장해 둡니다. 다음으로 장비가 지원하는 저정밀 형식으로 같은 요청을 실행합니다. 가중치를 줄인 뒤에도 답변 내용과 도구 호출에 쓰는 인자가 유지되는지 비교할 수 있습니다. 개인 장비에서는 실행 프로그램이 해당 모델 구조와 추가 가중치 파일을 지원하는지부터 확인합니다.

## 텍스트가 나와도 영상 입력은 따로 확인합니다

모델 자체는 텍스트와 이미지, 영상을 입력받을 수 있습니다. 특정 변환 파일과 런타임 조합이 이 기능을 모두 지원하는지는 별도 문제입니다. 이미지 한 장을 설명하는 요청과 여러 프레임의 순서를 묻는 요청을 따로 실행해 보면 차이를 확인할 수 있습니다.

![입력 형식별로 나눈 Qwen4의 처리 과정](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-day-zero-inference/qwen4-35b-a3b-day-zero-inference-fig-io.webp)

## 동시 요청 수를 늘리기 전에

모델을 올린 직후 남은 메모리는 요청별 캐시와 작업 공간에 쓰입니다. 짧은 요청 한 건을 처리한 뒤 실제 업무에서 긴 편에 속하는 입력으로 바꿔 봅니다. 그 상태에서 동시 요청을 늘려야 첫 토큰 지연과 최대 메모리가 어떻게 달라지는지 알 수 있습니다.

![동시에 처리하는 요청 수에 따른 메모리 사용 예시](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-day-zero-inference/qwen4-35b-a3b-day-zero-inference-fig-bars.webp)

## 참고 자료

- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Hugging Face 블로그 (Qwen4)](https://huggingface.co/blog/qwen4)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-day-zero-inference/qwen4-35b-a3b-day-zero-inference-fig-arch.webp)

</details>
