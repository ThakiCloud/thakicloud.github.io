---
title: "Qwen4의 MTP 업데이트, 코드보다 긴 JSON에서 효과가 컸습니다"
seo_title: "Qwen4의 MTP 업데이트, 코드보다 긴 JSON에서 효과가 컸습니다 | ThakiCloud"
seo_description: "12월 7일 변경된 파일과 기존 GGUF 사용자가 확인할 항목을 정리했습니다. 같은 환경에서 코드 생성은 4%, 긴 JSON 생성은 약 35% 빨라졌습니다."
excerpt: "12월 7일 변경된 파일과 기존 GGUF 사용자가 확인할 항목을 정리했습니다. 같은 환경에서 코드 생성은 4%, 긴 JSON 생성은 약 35% 빨라졌습니다."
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

Qwen4-35B-A3B의 12월 7일 업데이트는 본체 가중치를 그대로 두고 다음 토큰을 여러 개 예측하는 MTP 모듈을 바꿨습니다. 저장소에서 어떤 파일을 다시 받을지는 MTP를 사용하는지에 달려 있습니다.

## 본체와 추가 모듈의 역할

MTP가 뒤따를 토큰을 미리 제안하면 본체가 이를 검증합니다. 제안이 연속해서 맞을수록 한 번에 더 많은 토큰을 확정할 수 있습니다. 예측용 모듈을 쓰지 않고 본체만 실행하는 경우에는 이번 변경으로 생성 속도가 달라질 이유가 없습니다.

GGUF 배포본에는 이 모듈을 여러 정밀도로 제공하므로 현재 로딩한 파일과 리비전을 확인해야 합니다.

![본체가 MTP의 제안을 검증하는 과정](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-arch.webp)

## 코드와 JSON에서 갈린 속도

MindStudio가 48GB 카드와 64K 컨텍스트 설정에서 3비트 GGUF를 비교했습니다. 코드 생성은 초당 112토큰에서 116토큰으로, 긴 JSON은 110토큰에서 149토큰으로 바뀌었습니다.

![동일한 장비에서 MTP를 켜고 끈 결과](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-bars.webp)

정해진 키와 구두점이 반복되는 출력은 다음 토큰을 예측하기 쉽습니다. 다만 위 결과는 MTP를 켜고 끈 비교입니다. 구버전 모듈을 신버전으로 교체한 효과만 따로 잰 수치는 아닙니다.

## 업데이트 효과만 확인하려면

본체와 실행 옵션을 고정하고 이전 모듈, 새 모듈, 모듈 미사용 순서로 같은 입력을 돌려 봅니다. 출력 길이가 달라질 수 있으므로 초당 토큰과 전체 완료 시간을 함께 기록합니다.

```bash
# MTP 모듈이 담긴 GGUF (ggml-org). 다시 받으면 12/7 업데이트를 반영합니다.
huggingface-cli download ggml-org/Qwen4-35B-A3B-GGUF

# llama.cpp에서 메인 모델 + MTP 모듈을 함께 적재하면 speculative decoding이 켜집니다.
# (구체적 플래그는 llama.cpp MTP 문서와 저장소 README를 따릅니다.)
```

## 참고 자료

- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [MindStudio Qwen4 35B-A3B MTP speedup](https://www.mindstudio.ai/blog/qwen4-35b-a3b-mtp-speedup-gguf)
- [Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [입출력 예시](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-io.webp)

</details>
