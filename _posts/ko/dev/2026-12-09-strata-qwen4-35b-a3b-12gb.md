---
title: "Strata와 llama.cpp, 긴 문서 요약에는 어느 쪽이 빠를까"
excerpt: "RTX 5090에서 Strata는 답변을 초당 2.3~2.5배 빠르게 생성했지만 긴 입력을 읽는 속도는 더 느렸습니다. 두 구간을 나눠 비교했습니다."
seo_title: "Strata와 llama.cpp, 긴 문서 요약에는 어느 쪽이 빠를까 | ThakiCloud"
seo_description: "RTX 5090에서 Strata는 답변을 초당 2.3~2.5배 빠르게 생성했지만 긴 입력을 읽는 속도는 더 느렸습니다. 두 구간을 나눠 비교했습니다."
date: 2026-12-09
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "rocket"
tags:
  - strata
  - llama-cpp
  - qwen4
  - moe
  - local-inference
  - quantization
  - self-hosting
categories:
  - dev
permalink: /ko/dev/strata-qwen4-35b-a3b-12gb/
canonical_url: "https://thakicloud.com/tech-blog/ko/dev/strata-qwen4-35b-a3b-12gb/"
header:
  teaser: /assets/images/strata-qwen4-35b-a3b-12gb-hero.webp
---

RTX 3080 Ti 12GB에서 Qwen4-35B-A3B의 생성 속도가 최대 초당 282.7토큰에 달했다는 사용자 보고가 있었습니다. 이 수치만으로 긴 문서를 요약하는 시간도 같은 비율로 단축된다고 볼 수는 없습니다.

## RTX 5090에서 입력과 출력을 나눠 보니

별도의 공개 벤치마크에서는 Ultra 구성을 사용했습니다. 표에서 prefill은 입력 문서를 읽는 단계이고 decode는 답변을 한 토큰씩 만드는 단계입니다.

| 구분 | llama.c%p | Strata | 배율 |
|---|---|---|---|
| prefill · 44K | 3,520 tok/s | 약 3,120 tok/s | 0.89× |
| prefill · 176K | 3,488 tok/s | 약 1,920 tok/s | 0.55× |
| decode · 44K | 62.8 tok/s | 약 157 tok/s | 2.5× |
| decode · 176K | 57.7 tok/s | 약 133 tok/s | 2.3× |

17만 6천 토큰을 읽는 데 표의 속도를 단순 적용하면 llama.cpp은 약 50초, Strata는 약 92초가 걸립니다. 반대로 답변 1천 토큰을 생성하는 데는 각각 약 17초와 8초입니다. 이 예에서는 생성 단계에서 아낀 시간보다 입력 단계에서 더 쓴 시간이 깁니다.

## 내 작업과 비교할 때

12GB 카드의 사용자 보고와 5090 벤치마크는 GPU와 양자화 구성이 다릅니다. 같은 장비에서 모델 파일과 문맥 길이를 고정한 뒤 첫 토큰이 나올 때까지 걸린 시간과 출력 속도를 따로 재야 합니다.

## 참고 자료

- [GSQ-RCO 양자화 설명](https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [Strata 모델](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- [Strata 엔진](https://github.com/Niko1221/Strata)
- [RTX 5090 비교 측정](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4/)
- [RTX 3080 Ti 설정 예시](https://github.com/xinhi6716/strata-qwen4-12gb-tuning)
- [GSQ-RCO 논문](https://arxiv.org/abs/2604.18556)
- [GSQ 코드](https://github.com/IST-DASLab/GSQ)
