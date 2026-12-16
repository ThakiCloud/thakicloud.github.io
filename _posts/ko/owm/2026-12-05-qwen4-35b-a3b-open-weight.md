---
title: "Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까?"
excerpt: "모델 이름의 35B와 전체 가중치 약 57B, 토큰당 활성 파라미터 약 3.8B는 각각 다른 범위를 셉니다."
seo_title: "Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까? | ThakiCloud"
seo_description: "모델 이름의 35B와 전체 가중치 약 57B, 토큰당 활성 파라미터 약 3.8B는 각각 다른 범위를 셉니다."
date: 2026-12-05
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - qwen4
  - open-weight
  - moe
  - hybrid-attention
  - 1m-context
  - speculative-decoding
  - self-hosting
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/"
header:
  teaser: /assets/images/qwen4-35b-a3b-open-weight-hero.webp
---

Qwen4-35B-A3B를 실행할 장비를 고르려고 모델 카드를 읽으면 35B, 57B, 3.8B라는 숫자가 함께 나옵니다. 메모리 용량을 가늠할 때와 토큰 하나를 만드는 연산량을 비교할 때 봐야 할 숫자가 다릅니다.

## 35B에 어떤 가중치가 더해지나

Qwen4에는 전문가를 선택해 계산하는 MoE 본체 외에 각 층에서 사용하는 임베딩 테이블이 있습니다. 이 부분까지 포함한 전체 파라미터 수가 약 570억 개입니다. 파일 형식과 정밀도에 따라 본체와 테이블이 따로 배포되기도 합니다.

![MoE 본체와 층별 임베딩의 구성](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-title.webp)

## 토큰 하나에는 일부 전문가만 참여합니다

입력에 따라 선택된 전문가가 계산에 참여하므로 한 토큰을 처리할 때 활성화되는 파라미터는 약 38억 개입니다. 다음 토큰에서 다른 전문가가 선택될 수 있어 나머지 가중치도 접근할 수 있는 곳에 있어야 합니다.

## BF16으로 저장하면 가중치만 약 114GB입니다

파라미터 하나에 2바이트를 곱한 단순 계산입니다. 긴 대화를 위한 캐시와 이미지·영상 처리에 필요한 메모리는 별도입니다. 100만 토큰까지 입력을 지원한다는 사양과 현재 장비에서 그 길이를 감당할 수 있는지는 따로 확인해야 합니다.

![텍스트와 이미지, 영상을 함께 받는 Qwen4의 입력 구조](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-io.webp)

## 참고 자료

- [27B를 16GB에 넣는 수학](/tech-blog/ko/llmops/qwen4-27b-16gb/)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Welcome Qwen 4: Cutting-edge intelligence on-device](https://huggingface.co/blog/qwen4)
- [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)
- [mlx-community/Qwen4-35B-A3B-oQ4e](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/qwen4-35b-a3b-open-weight-fig-bars.webp)

</details>
