---
title: "Qwen4의 MTP가 코드보다 긴 JSON을 더 빠르게 만든 이유"
seo_title: "Qwen4의 MTP가 코드보다 긴 JSON을 더 빠르게 만든 이유 | ThakiCloud"
seo_description: "같은 모델에서 다음 토큰을 미리 예측하는 기능을 켰더니 코드 생성은 초당 112개에서 116개로, 긴 JSON은 110개에서 149개로 늘었습니다."
excerpt: "같은 모델에서 다음 토큰을 미리 예측하는 기능을 켰더니 코드 생성은 초당 112개에서 116개로, 긴 JSON은 110개에서 149개로 늘었습니다."
date: 2026-12-10
lang: ko
tags:
  - qwen4
  - mtp
  - speculative-decoding
  - llm-serving
  - gguf
  - llama.cpp
  - inference-optimization
permalink: /ko/llmops/qwen4-35b-a3b-mtp-refresh/
categories: [llmops]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/"
---

## 미리 만든 토큰이 채택돼야 시간이 줄어듭니다

Qwen4-35B-A3B의 MTP 모듈은 다음에 나올 토큰 여러 개를 먼저 제안합니다. 본 모델은 이 후보들을 한꺼번에 검증합니다. 앞부분부터 예측이 빗나가면 미리 계산한 나머지 후보를 버립니다.

MindStudio의 공개 비교에서 긴 JSON을 생성하는 시간은 27초에서 20초로 줄었습니다. 키 이름과 구두점이 반복되는 출력은 후보를 예측하기 쉽습니다. 반면 코딩 예시의 속도 개선은 약 4%였습니다. 두 프롬프트만으로 모든 코딩 작업의 효과를 추정하기는 어렵습니다.

## 업데이트 전에 확인할 파일

12월 7일 변경 대상은 MTP 가중치였습니다. 이전 GGUF를 받았다면 본 모델의 이름만 확인하지 말고 함께 불러오는 MTP 파일의 버전을 확인하세요. 효과를 비교할 때는 같은 요청을 두 설정에서 실행하고 초당 생성 토큰 수와 전체 응답 시간을 함께 기록합니다.

## 참고 자료

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [MindStudio MTP 비교](https://www.mindstudio.ai/blog/qwen4-35b-a3b-mtp-speedup-gguf)
