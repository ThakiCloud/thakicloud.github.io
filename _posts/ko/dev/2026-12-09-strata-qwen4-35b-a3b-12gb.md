---
title: "Strata로 Qwen4를 실행하면 긴 문서도 더 빨리 읽을까?"
excerpt: "RTX 5090 비교에서는 답을 쓰는 속도가 2배 이상 빨라졌지만, 긴 입력을 읽는 속도는 오히려 느려졌습니다. 12GB 카드 실험과 조건을 나눠 봅니다."
seo_title: "Strata로 Qwen4를 실행하면 긴 문서도 더 빨리 읽을까? | ThakiCloud"
seo_description: "RTX 5090 비교에서는 답을 쓰는 속도가 2배 이상 빨라졌지만, 긴 입력을 읽는 속도는 오히려 느려졌습니다. 12GB 카드 실험과 조건을 나눠 봅니다."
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

RTX 3080 Ti 12GB에서 Qwen4-35B-A3B의 생성 속도가 초당 60~70토큰에서 최대 282.7토큰으로 올랐다는 커뮤니티 사례가 나왔습니다. 긴 코드 저장소를 읽고 짧은 패치만 내놓는 작업에서도 그만큼 빨라질까요?

## 첫 토큰을 기다리는 시간과 이후의 생성 속도

모델은 먼저 입력 전체를 처리하고 그다음 답을 한 토큰씩 생성합니다. 입력 처리는 표에서 prefill, 이후 생성은 decode로 표시했습니다. 같은 문서를 읽더라도 한 줄을 답할 때와 여러 페이지를 쓸 때 두 구간의 비중이 달라집니다.

아래는 앞의 12GB 사례와 별개로 32GB 카드에서 공개된 비교입니다.

| 구분 | llama.c%p | Strata | 배율 |
|---|---|---|---|
| prefill · 44K | 3,520 tok/s | 약 3,120 tok/s | 0.89× |
| prefill · 176K | 3,488 tok/s | 약 1,920 tok/s | 0.55× |
| decode · 44K | 62.8 tok/s | 약 157 tok/s | 2.5× |
| decode · 176K | 57.7 tok/s | 약 133 tok/s | 2.3× |

이 표에 사용한 장비는 RTX 5090이고 모델은 Ultra 팩입니다. 176K 입력에서 Strata의 생성 속도는 약 2.3배였습니다. 반면 입력 처리 속도는 llama.cpp의 55% 수준이었습니다. 입력이 길고 출력이 짧으면 첫 구간에서 더 오래 기다릴 수 있습니다.

![RTX 5090에서 입력 길이에 따른 생성 속도 비교](/tech-blog/assets/images/strata-qwen4-35b-a3b-12gb-fig-bars.webp)

## 12GB에 맞출 때 바뀌는 것

Strata는 일부 전문가 가중치를 GPU에 유지하고 다음에 필요할 데이터를 미리 불러옵니다. 여러 토큰을 한꺼번에 제안하고 검증하는 방식도 함께 씁니다. 선택한 팩에 따라 메모리와 출력 차이가 달라집니다.

| 팩 | 추천 카드 | 크기 |
|---|---|---|
| Compact | 12GB | 11.49GB |
| Balanced | 24GB | 22.64GB |
| Ultra | 32GB | 28.08GB |

| 지표 | Ultra | Balanced | Compact |
|---|---|---|---|
| 다음 말 1위 일치율 | 97.6% | 96.8% | 89.3% |
| 상위 5위 일치율 | 100.0% | 99.98% | 99.51% |
| KL drift | 0.013 | 0.027 | 0.213 |

## 엔진 교체를 판단하는 기준

자주 쓰는 요청을 긴 문서 요약과 긴 코드 생성으로 나눈 뒤 첫 토큰 지연과 마지막 토큰까지의 시간을 기록합니다. 이때 양자화 파일과 컨텍스트 길이, MTP 사용 여부를 맞춰야 엔진을 바꾼 효과가 보입니다.

## 참고 자료

- [Qwen4를 12GB에 올린 빌드와 원본 점수 99.6%를 유지한 빌드](https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- [Niko1221/Strata](https://github.com/Niko1221/Strata)
- [mykolaaleksandrov.dev](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4/)
- [xinhi6716/strata-qwen4-12gb-tuning](https://github.com/xinhi6716/strata-qwen4-12gb-tuning)
- [arXiv 2604.18556](https://arxiv.org/abs/2604.18556)
- [IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/strata-qwen4-35b-a3b-12gb-fig-arch.webp)
- [입출력 예시](/tech-blog/assets/images/strata-qwen4-35b-a3b-12gb-fig-io.webp)

</details>
